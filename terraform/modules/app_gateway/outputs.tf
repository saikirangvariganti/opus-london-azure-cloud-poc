output "gateway_id" {
  description = "Application Gateway resource ID"
  value       = azurerm_application_gateway.agw.id
}

output "gateway_name" {
  description = "Application Gateway name"
  value       = azurerm_application_gateway.agw.name
}

output "public_ip_address" {
  description = "Public IP address of the Application Gateway"
  value       = azurerm_public_ip.agw.ip_address
}

output "backend_pool_id" {
  description = "Backend address pool ID"
  value       = azurerm_application_gateway.agw.backend_address_pool[0].id
}
