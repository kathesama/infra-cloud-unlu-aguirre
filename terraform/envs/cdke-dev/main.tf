terraform {
  required_version = ">= 1.6"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "= 6.40.0"
    }
  }

  backend "gcs" {
    prefix = "cdke/dev"
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

locals {
  wi_principal = "principal://iam.googleapis.com/projects/${var.project_number}/locations/global/workloadIdentityPools/${var.project_id}.svc.id.goog/subject/ns"
  workloads = {
    api        = "${local.wi_principal}/cdke/sa/cdke-api"
    prometheus = "${local.wi_principal}/observability/sa/cdke-prometheus"
    writer     = "${local.wi_principal}/cdke/sa/cdke-evaluation-writer"
    reader     = "${local.wi_principal}/cdke/sa/cdke-evaluation-reader"
  }
  secret_owners = {
    cdke-inference-access-id     = local.workloads.api
    cdke-inference-access-secret = local.workloads.api
    cdke-gateway-bearer          = local.workloads.api
    cdke-monitor-access-id       = local.workloads.prometheus
    cdke-monitor-access-secret   = local.workloads.prometheus
  }
}

resource "google_compute_network" "cdke" {
  name                    = "cdke-dev"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "cdke" {
  name                     = "cdke-dev"
  region                   = var.region
  network                  = google_compute_network.cdke.id
  ip_cidr_range            = var.node_cidr
  private_ip_google_access = true

  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = var.pod_cidr
  }

  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = var.service_cidr
  }
}

resource "google_compute_router" "cdke" {
  name    = "cdke-dev"
  region  = var.region
  network = google_compute_network.cdke.id
}

resource "google_compute_address" "egress" {
  name   = "cdke-dev-egress"
  region = var.region
}

resource "google_compute_router_nat" "cdke" {
  name                               = "cdke-dev"
  region                             = var.region
  router                             = google_compute_router.cdke.name
  nat_ip_allocate_option             = "MANUAL_ONLY"
  nat_ips                            = [google_compute_address.egress.self_link]
  source_subnetwork_ip_ranges_to_nat = "LIST_OF_SUBNETWORKS"

  subnetwork {
    name                    = google_compute_subnetwork.cdke.id
    source_ip_ranges_to_nat = ["ALL_IP_RANGES"]
  }

  log_config {
    enable = true
    filter = "ERRORS_ONLY"
  }
}

resource "google_service_account" "nodes" {
  account_id   = "cdke-dev-gke-nodes"
  display_name = "CDKE development GKE nodes"
}

resource "google_project_iam_member" "nodes" {
  project = var.project_id
  role    = "roles/container.defaultNodeServiceAccount"
  member  = "serviceAccount:${google_service_account.nodes.email}"
}

resource "google_container_cluster" "cdke" {
  name                     = "cdke-dev-gke"
  location                 = var.zone
  network                  = google_compute_network.cdke.id
  subnetwork               = google_compute_subnetwork.cdke.id
  initial_node_count       = 1
  remove_default_node_pool = true
  deletion_protection      = true
  networking_mode          = "VPC_NATIVE"

  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
  }

  private_cluster_config {
    enable_private_nodes = true
  }

  control_plane_endpoints_config {
    dns_endpoint_config {
      allow_external_traffic = true
    }
    ip_endpoints_config {
      enabled = false
    }
  }

  node_config {
    service_account = google_service_account.nodes.email
    oauth_scopes    = ["https://www.googleapis.com/auth/cloud-platform"]
  }

  release_channel {
    channel = "REGULAR"
  }

  workload_identity_config {
    workload_pool = "${var.project_id}.svc.id.goog"
  }

  lifecycle {
    # Google 6.40 synthesizes this legacy field from the disabled IP endpoints.
    ignore_changes = [private_cluster_config[0].enable_private_endpoint]
  }

  depends_on = [google_project_iam_member.nodes]
}

resource "google_container_node_pool" "cdke" {
  name       = "cdke-dev-cpu"
  cluster    = google_container_cluster.cdke.name
  location   = var.zone
  node_count = 2

  node_config {
    machine_type    = "e2-standard-4"
    disk_size_gb    = 30
    disk_type       = "pd-balanced"
    service_account = google_service_account.nodes.email
    oauth_scopes    = ["https://www.googleapis.com/auth/cloud-platform"]

    workload_metadata_config {
      mode = "GKE_METADATA"
    }
  }

  management {
    auto_repair  = true
    auto_upgrade = true
  }

  upgrade_settings {
    max_surge       = 0
    max_unavailable = 1
  }

  depends_on = [google_project_iam_member.nodes]
}

resource "google_artifact_registry_repository" "cdke" {
  location      = var.region
  repository_id = "cdke-dev"
  description   = "CDKE application and CPU embedding images"
  format        = "DOCKER"
}

resource "google_artifact_registry_repository_iam_member" "registry" {
  for_each = {
    node = {
      role   = "roles/artifactregistry.reader"
      member = "serviceAccount:${google_service_account.nodes.email}"
    }
    deploy = {
      role   = "roles/artifactregistry.writer"
      member = "serviceAccount:${var.deploy_service_account}"
    }
  }
  location   = var.region
  repository = google_artifact_registry_repository.cdke.name
  role       = each.value.role
  member     = each.value.member
}

resource "google_secret_manager_secret" "access" {
  for_each  = local.secret_owners
  secret_id = each.key

  replication {
    user_managed {
      replicas {
        location = var.region
      }
    }
  }
}

resource "google_secret_manager_secret_iam_member" "access" {
  for_each  = local.secret_owners
  secret_id = google_secret_manager_secret.access[each.key].id
  role      = "roles/secretmanager.secretAccessor"
  member    = each.value

  # GKE creates this managed Workload Identity pool during cluster creation.
  depends_on = [google_container_cluster.cdke]
}

resource "google_storage_bucket" "evaluations" {
  name                        = var.artifact_bucket_name
  location                    = var.region
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false

  versioning {
    enabled = true
  }

  lifecycle_rule {
    action {
      type = "Delete"
    }
    condition {
      days_since_noncurrent_time = 30
      with_state                 = "ARCHIVED"
    }
  }
}

resource "google_storage_bucket_iam_member" "evaluations" {
  for_each = {
    "roles/storage.objectCreator" = local.workloads.writer
    "roles/storage.objectViewer"  = local.workloads.reader
  }
  bucket = google_storage_bucket.evaluations.name
  role   = each.key
  member = each.value

  # GKE creates this managed Workload Identity pool during cluster creation.
  depends_on = [google_container_cluster.cdke]
}
