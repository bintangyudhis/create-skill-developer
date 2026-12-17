terraform {
  required_version = ">= 1.6"
}

variable "app_name" {
  description = "Nama aplikasi untuk contoh ini"
  type        = string
  default     = "demo-app"
}

variable "replicas" {
  description = "Jumlah replika yang diinginkan"
  type        = number
  default     = 3
}

locals {
  label = "${var.app_name}-dev"
}

output "label" {
  description = "Label contoh dari nilai lokal"
  value       = local.label
}

output "replicas" {
  description = "Jumlah replika dari variabel"
  value       = var.replicas
}
