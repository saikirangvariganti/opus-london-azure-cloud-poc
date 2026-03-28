output "vnet_id" {
  description = "VNet resource ID"
  value       = azurerm_virtual_network.vnet.id
}

output "vnet_name" {
  description = "VNet name"
  value       = azurerm_virtual_network.vnet.name
}

output "aks_subnet_id" {
  description = "AKS subnet ID"
  value       = azurerm_subnet.aks.id
}

output "agw_subnet_id" {
  description = "Application Gateway subnet ID"
  value       = azurerm_subnet.agw.id
}

output "pe_subnet_id" {
  description = "Private endpoints subnet ID"
  value       = azurerm_subnet.private_endpoints.id
}

output "nsg_aks_id" {
  description = "NSG for AKS subnet ID"
  value       = azurerm_network_security_group.aks.id
}
