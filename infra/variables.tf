variable "project_name" {
  description = "Base name for resources (must be lowercase alphanumeric, no special characters)"
  type        = string
  default     = "tfportafoglio"
}

variable "region" {
  description = "Azure region where resources will be deployed"
  type        = string
  default     = "switzerlandnorth"
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default = {
    environment = "dev"
    project     = "stocksimulator"
  }
}