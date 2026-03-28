variable "resource_group_name" {
  description = "Resource group name"
  type        = string
  default     = "rg-opus-azure-cloud-prod"
}

variable "location" {
  description = "Primary Azure region"
  type        = string
  default     = "uksouth"
}

variable "environment" {
  description = "Environment (prod/staging/dev)"
  type        = string
  default     = "prod"
}

variable "cost_center" {
  description = "Cost center for FinOps tagging"
  type        = string
  default     = "engineering"
}

variable "owner" {
  description = "Owner of the resources"
  type        = string
  default     = "platform-team"
}
