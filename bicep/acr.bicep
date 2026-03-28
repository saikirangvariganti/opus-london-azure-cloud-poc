@description('Name of the Azure Container Registry')
param registryName string

@description('Azure region')
param location string = resourceGroup().location

@description('Secondary region for geo-replication')
param geoReplicationLocation string = 'ukwest'

@description('Subnet ID allowed to access ACR')
param allowedSubnetId string

@description('AKS kubelet managed identity principal ID for AcrPull')
param aksKubeletPrincipalId string

@description('Log Analytics Workspace resource ID for diagnostics')
param logAnalyticsWorkspaceId string

@description('Environment tag')
param environment string = 'production'

@description('Common tags')
param tags object = {}

var allTags = union(tags, {
  component: 'acr'
  environment: environment
  managedBy: 'bicep'
})

resource containerRegistry 'Microsoft.ContainerRegistry/registries@2023-07-01' = {
  name: registryName
  location: location
  tags: allTags
  sku: {
    name: 'Premium'
  }
  properties: {
    adminUserEnabled: false
    publicNetworkAccess: 'Disabled'
    zoneRedundancy: 'Enabled'
    networkRuleSet: {
      defaultAction: 'Deny'
      virtualNetworkRules: [
        {
          action: 'Allow'
          id: allowedSubnetId
        }
      ]
    }
    retentionPolicy: {
      days: 30
      status: 'enabled'
    }
    trustPolicy: {
      status: 'enabled'
      type: 'Notary'
    }
    policies: {
      quarantinePolicy: {
        status: 'enabled'
      }
      softDeletePolicy: {
        retentionDays: 7
        status: 'enabled'
      }
    }
  }
}

resource geoReplication 'Microsoft.ContainerRegistry/registries/replications@2023-07-01' = {
  parent: containerRegistry
  name: geoReplicationLocation
  location: geoReplicationLocation
  properties: {
    zoneRedundancy: 'Enabled'
  }
}

resource acrPullRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(containerRegistry.id, aksKubeletPrincipalId, 'AcrPull')
  scope: containerRegistry
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7f951dda-4ed3-4680-a7ca-43fe172d538d')
    principalId: aksKubeletPrincipalId
    principalType: 'ServicePrincipal'
  }
}

resource acrDiagnostics 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
  name: '${registryName}-diagnostics'
  scope: containerRegistry
  properties: {
    workspaceId: logAnalyticsWorkspaceId
    logs: [
      {
        category: 'ContainerRegistryRepositoryEvents'
        enabled: true
      }
      {
        category: 'ContainerRegistryLoginEvents'
        enabled: true
      }
    ]
    metrics: [
      {
        category: 'AllMetrics'
        enabled: true
      }
    ]
  }
}

output registryId string = containerRegistry.id
output registryName string = containerRegistry.name
output loginServer string = containerRegistry.properties.loginServer
