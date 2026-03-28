@description('Name of the Virtual Network')
param vnetName string

@description('Azure region')
param location string = resourceGroup().location

@description('Address space for the VNet')
param addressSpace array = ['10.0.0.0/8']

@description('Address prefix for AKS subnet')
param aksSubnetPrefix string = '10.1.0.0/16'

@description('Address prefix for Application Gateway subnet')
param agwSubnetPrefix string = '10.2.0.0/24'

@description('Address prefix for Private Endpoints subnet')
param peSubnetPrefix string = '10.3.0.0/24'

@description('Environment tag')
param environment string = 'production'

@description('Common tags')
param tags object = {}

var allTags = union(tags, {
  component: 'vnet'
  environment: environment
  managedBy: 'bicep'
})

resource nsgAks 'Microsoft.Network/networkSecurityGroups@2023-09-01' = {
  name: 'nsg-aks'
  location: location
  tags: allTags
  properties: {
    securityRules: [
      {
        name: 'allow-https-inbound'
        properties: {
          priority: 100
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourcePortRange: '*'
          destinationPortRange: '443'
          sourceAddressPrefix: 'AzureLoadBalancer'
          destinationAddressPrefix: '*'
        }
      }
      {
        name: 'deny-all-inbound'
        properties: {
          priority: 4096
          direction: 'Inbound'
          access: 'Deny'
          protocol: '*'
          sourcePortRange: '*'
          destinationPortRange: '*'
          sourceAddressPrefix: '*'
          destinationAddressPrefix: '*'
        }
      }
    ]
  }
}

resource routeTableAks 'Microsoft.Network/routeTables@2023-09-01' = {
  name: 'rt-aks'
  location: location
  tags: allTags
  properties: {
    disableBgpRoutePropagation: false
  }
}

resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-09-01' = {
  name: vnetName
  location: location
  tags: allTags
  properties: {
    addressSpace: {
      addressPrefixes: addressSpace
    }
    subnets: [
      {
        name: 'snet-aks'
        properties: {
          addressPrefix: aksSubnetPrefix
          networkSecurityGroup: {
            id: nsgAks.id
          }
          routeTable: {
            id: routeTableAks.id
          }
          serviceEndpoints: [
            { service: 'Microsoft.ContainerRegistry' }
            { service: 'Microsoft.KeyVault' }
            { service: 'Microsoft.Storage' }
          ]
        }
      }
      {
        name: 'snet-agw'
        properties: {
          addressPrefix: agwSubnetPrefix
        }
      }
      {
        name: 'snet-private-endpoints'
        properties: {
          addressPrefix: peSubnetPrefix
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
    ]
  }
}

output vnetId string = virtualNetwork.id
output vnetName string = virtualNetwork.name
output aksSubnetId string = virtualNetwork.properties.subnets[0].id
output agwSubnetId string = virtualNetwork.properties.subnets[1].id
output peSubnetId string = virtualNetwork.properties.subnets[2].id
