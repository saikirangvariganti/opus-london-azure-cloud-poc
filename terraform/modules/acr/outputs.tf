output "registry_id" {
  description = "ACR resource ID"
  value       = azurerm_container_registry.acr.id
}

output "registry_name" {
  description = "ACR name"
  value       = azurerm_container_registry.acr.name
}

output "login_server" {
  description = "ACR login server URL"
  value       = azurerm_container_registry.acr.login_server
}
