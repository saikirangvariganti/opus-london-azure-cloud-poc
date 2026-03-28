variable "cluster_name" {
  description = "Name of the AKS cluster"
  type        = string
}

variable "location" {
  description = "Azure region for AKS cluster"
  type        = string
  default     = "uksouth"
}

variable "resource_group_name" {
  description = "Resource group name"
  type        = string
}

variable "dns_prefix" {
  description = "DNS prefix for the AKS cluster"
  type        = string
}

variable "kubernetes_version" {
  description = "Kubernetes version"
  type        = string
  default     = "1.28.5"
}

variable "node_count" {
  description = "Initial node count for system node pool"
  type        = number
  default     = 2
}

variable "vm_size" {
  description = "VM size for system node pool"
  type        = string
  default     = "Standard_DS2_v2"
}

variable "min_count" {
  description = "Minimum node count for autoscaler"
  type        = number
  default     = 2
}

variable "max_count" {
  description = "Maximum node count for autoscaler"
  type        = number
  default     = 5
}

variable "user_node_vm_size" {
  description = "VM size for user node pool"
  type        = string
  default     = "Standard_DS3_v2"
}

variable "user_node_count" {
  description = "Initial user node count"
  type        = number
  default     = 2
}

variable "log_analytics_workspace_id" {
  description = "Log Analytics Workspace ID for monitoring"
  type        = string
}

variable "app_gateway_id" {
  description = "Application Gateway ID for AGIC"
  type        = string
}

variable "admin_group_object_ids" {
  description = "AAD group object IDs for AKS admins"
  type        = list(string)
  default     = []
}

variable "environment" {
  description = "Environment tag"
  type        = string
  default     = "production"
}

variable "cost_center" {
  description = "Cost center for FinOps tagging"
  type        = string
  default     = "engineering"
}

variable "common_tags" {
  description = "Common tags to apply to all resources"
  type        = map(string)
  default     = {}
}
