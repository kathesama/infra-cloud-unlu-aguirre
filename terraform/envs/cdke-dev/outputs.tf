output "cluster_name" {
  value       = google_container_cluster.cdke.name
  description = "Name for the authorized DNS-endpoint deployment."
}

output "registry_name" {
  value       = google_artifact_registry_repository.cdke.name
  description = "Repository for digest-pinned CDKE images."
}

output "artifact_bucket_name" {
  value       = google_storage_bucket.evaluations.name
  description = "Private versioned evaluation artifact bucket."
}
