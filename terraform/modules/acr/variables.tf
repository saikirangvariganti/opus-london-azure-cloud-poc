variable "registry_name" {
  description = "Name of the Azure Container Registry"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "uksouth"
}

variable "resource_group_name" {
  description = "Resource group name"
  type        = string
}

variable "geo_replication_location" {
  description = "Secondary region for geo-replication"
  type        = string
  default     = "ukwest"
}

variable "allowed_subnet_id" {
  description = "Subnet ID allowed to access ACR"
  type        = string
}

variable "cmk_key_id" {
  description = "Key Vault key ID for customer-managed encryption"
  type        = string
}

variable "encryption_identity_client_id" {
  description = "Client ID of the user-assigned identity for encryption"
  type        = string
}

variable "user_assigned_identity_id" {
  description = "Resource ID of the user-assigned managed identity"
  type        = string
}

variable "aks_kubelet_principal_id" {
  description = "Principal ID of AKS kubelet identity for AcrPull role"
  type        = string
}

variable "log_analytics_workspace_id" {
  description = "Log Analytics Workspace ID for diagnostics"
  type        = string
}

variable "common_tags" {
  description = "Common tags"
  type        = map(string)
  default     = {}
}
