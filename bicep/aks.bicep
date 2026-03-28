@description('Name of the AKS cluster')
param clusterName string

@description('Azure region')
param location string = resourceGroup().location

@description('Kubernetes version')
param kubernetesVersion string = '1.28.5'

@description('System node pool VM size')
param systemNodeVmSize string = 'Standard_DS2_v2'

@description('System node pool initial count')
param systemNodeCount int = 2

@description('System node pool minimum count')
param systemNodeMinCount int = 2

@description('System node pool maximum count')
param systemNodeMaxCount int = 5

@description('Log Analytics Workspace resource ID')
param logAnalyticsWorkspaceId string

@description('Application Gateway resource ID for AGIC')
param appGatewayId string

@description('Environment tag')
param environment string = 'production'

@description('Cost center for FinOps tagging')
param costCenter string = 'engineering'

@description('Common tags')
param tags object = {}

var allTags = union(tags, {
  component: 'aks'
  environment: environment
  costCenter: costCenter
  managedBy: 'bicep'
})

resource aksCluster 'Microsoft.ContainerService/managedClusters@2023-10-01' = {
  name: clusterName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  tags: allTags
  properties: {
    kubernetesVersion: kubernetesVersion
    dnsPrefix: '${clusterName}-dns'
    enableRBAC: true

    aadProfile: {
      managed: true
      enableAzureRBAC: true
    }

    agentPoolProfiles: [
      {
        name: 'system'
        count: systemNodeCount
        vmSize: systemNodeVmSize
        osDiskSizeGB: 128
        type: 'VirtualMachineScaleSets'
        mode: 'System'
        enableAutoScaling: true
        minCount: systemNodeMinCount
        maxCount: systemNodeMaxCount
        upgradeSettings: {
          maxSurge: '10%'
        }
        nodeTaints: [
          'CriticalAddonsOnly=true:NoSchedule'
        ]
      }
    ]

    networkProfile: {
      networkPlugin: 'azure'
      networkPolicy: 'calico'
      loadBalancerSku: 'standard'
      outboundType: 'loadBalancer'
    }

    addonProfiles: {
      azurepolicy: {
        enabled: true
      }
      omsAgent: {
        enabled: true
        config: {
          logAnalyticsWorkspaceResourceID: logAnalyticsWorkspaceId
        }
      }
      ingressApplicationGateway: {
        enabled: true
        config: {
          applicationGatewayId: appGatewayId
        }
      }
    }

    securityProfile: {
      defender: {
        logAnalyticsWorkspaceResourceId: logAnalyticsWorkspaceId
        securityMonitoring: {
          enabled: true
        }
      }
      workloadIdentity: {
        enabled: true
      }
    }

    oidcIssuerProfile: {
      enabled: true
    }

    autoUpgradeProfile: {
      upgradeChannel: 'stable'
    }
  }
}

output clusterName string = aksCluster.name
output clusterId string = aksCluster.id
output oidcIssuerUrl string = aksCluster.properties.oidcIssuerProfile.issuerURL
output kubeletClientId string = aksCluster.properties.identityProfile.kubeletidentity.clientId
