terraform {
  required_version = ">= 1.5.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }

  backend "azurerm" {
    resource_group_name  = "rg-terraform-state"
    storage_account_name = "stterraformstate001"
    container_name       = "tfstate"
    key                  = "opus-azure-cloud.tfstate"
  }
}

provider "azurerm" {
  features {
    key_vault {
      purge_soft_delete_on_destroy    = false
      recover_soft_deleted_key_vaults = true
    }
    resource_group {
      prevent_deletion_if_contains_resources = true
    }
  }
}

resource "azurerm_resource_group" "main" {
  name     = var.resource_group_name
  location = var.location

  tags = local.common_tags
}

locals {
  common_tags = {
    project     = "opus-azure-cloud"
    environment = var.environment
    managed_by  = "terraform"
    cost_center = var.cost_center
    owner       = var.owner
    created_at  = "2024-01-01"
  }
}

module "vnet" {
  source              = "./modules/vnet"
  vnet_name           = "vnet-${var.environment}-001"
  location            = var.location
  resource_group_name = azurerm_resource_group.main.name
  address_space       = ["10.0.0.0/8"]
  aks_subnet_prefix   = "10.1.0.0/16"
  agw_subnet_prefix   = "10.2.0.0/24"
  pe_subnet_prefix    = "10.3.0.0/24"
  common_tags         = local.common_tags
}

module "app_gateway" {
  source              = "./modules/app_gateway"
  name                = "agw-${var.environment}-001"
  location            = var.location
  resource_group_name = azurerm_resource_group.main.name
  subnet_id           = module.vnet.agw_subnet_id
  capacity            = 2
  common_tags         = local.common_tags
}

module "key_vault" {
  source                     = "./modules/key_vault"
  key_vault_name             = "kv-${var.environment}-001"
  location                   = var.location
  resource_group_name        = azurerm_resource_group.main.name
  allowed_subnet_ids         = [module.vnet.aks_subnet_id]
  aks_kubelet_identity_id    = module.aks.kubelet_identity[0].object_id
  log_analytics_workspace_id = azurerm_log_analytics_workspace.main.id
  common_tags                = local.common_tags
}

module "acr" {
  source                        = "./modules/acr"
  registry_name                 = "acr${var.environment}001"
  location                      = var.location
  resource_group_name           = azurerm_resource_group.main.name
  allowed_subnet_id             = module.vnet.aks_subnet_id
  cmk_key_id                    = ""
  encryption_identity_client_id = ""
  user_assigned_identity_id     = ""
  aks_kubelet_principal_id      = module.aks.kubelet_identity[0].object_id
  log_analytics_workspace_id    = azurerm_log_analytics_workspace.main.id
  common_tags                   = local.common_tags
}

module "aks" {
  source                     = "./modules/aks"
  cluster_name               = "aks-${var.environment}-001"
  location                   = var.location
  resource_group_name        = azurerm_resource_group.main.name
  dns_prefix                 = "opus-${var.environment}"
  kubernetes_version         = "1.28.5"
  node_count                 = 2
  vm_size                    = "Standard_DS2_v2"
  min_count                  = 2
  max_count                  = 5
  app_gateway_id             = module.app_gateway.gateway_id
  log_analytics_workspace_id = azurerm_log_analytics_workspace.main.id
  environment                = var.environment
  cost_center                = var.cost_center
  common_tags                = local.common_tags
}

resource "azurerm_log_analytics_workspace" "main" {
  name                = "law-${var.environment}-001"
  location            = var.location
  resource_group_name = azurerm_resource_group.main.name
  sku                 = "PerGB2018"
  retention_in_days   = 90

  tags = local.common_tags
}
