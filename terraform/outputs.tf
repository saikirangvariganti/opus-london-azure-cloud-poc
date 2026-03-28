output "aks_cluster_name" {
  description = "AKS cluster name"
  value       = module.aks.cluster_name
}

output "acr_login_server" {
  description = "ACR login server"
  value       = module.acr.login_server
}

output "key_vault_uri" {
  description = "Key Vault URI"
  value       = module.key_vault.key_vault_uri
}

output "app_gateway_public_ip" {
  description = "Application Gateway public IP"
  value       = module.app_gateway.public_ip_address
}

output "vnet_id" {
  description = "VNet ID"
  value       = module.vnet.vnet_id
}
