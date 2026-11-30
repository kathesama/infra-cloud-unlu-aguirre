variable "project_id" {
  type        = string
  description = "Approved CDKE GCP project ID."
}

variable "project_number" {
  type        = string
  description = "Numeric ID of the same approved project, for workload principal URIs."

  validation {
    condition     = can(regex("^[0-9]+$", var.project_number))
    error_message = "project_number must be numeric."
  }
}

variable "region" {
  type        = string
  description = "Approved GCP region."
  default     = "us-central1"
}

variable "zone" {
  type        = string
  description = "Approved single GKE zone, inside region."
  default     = "us-central1-a"
}

variable "node_cidr" {
  type        = string
  description = "Approved primary VPC range for nodes."

  validation {
    condition     = can(cidrnetmask(var.node_cidr))
    error_message = "node_cidr must be an IPv4 CIDR."
  }
}

variable "pod_cidr" {
  type        = string
  description = "Approved secondary VPC range for pods."

  validation {
    condition     = can(cidrnetmask(var.pod_cidr))
    error_message = "pod_cidr must be an IPv4 CIDR."
  }
}

variable "service_cidr" {
  type        = string
  description = "Approved secondary VPC range for Services."

  validation {
    condition     = can(cidrnetmask(var.service_cidr))
    error_message = "service_cidr must be an IPv4 CIDR."
  }
}

variable "deploy_service_account" {
  type        = string
  description = "Existing GitHub OIDC deploy service account approved for this workflow and environment."
}

variable "artifact_bucket_name" {
  type        = string
  description = "Approved globally unique private bucket name for CDKE versioned evaluation artifacts."
}
