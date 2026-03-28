# Opus London Azure Cloud Engineering Platform POC

[![CI](https://github.com/saikirangvariganti/opus-london-azure-cloud-poc/actions/workflows/ci.yml/badge.svg)](https://github.com/saikirangvariganti/opus-london-azure-cloud-poc/actions/workflows/ci.yml)
[![Checkov](https://img.shields.io/badge/IaC%20Security-Checkov-blue)](https://www.checkov.io/)
[![Terraform](https://img.shields.io/badge/IaC-Terraform%201.6+-purple)](https://www.terraform.io/)
[![Bicep](https://img.shields.io/badge/IaC-Bicep-blue)](https://docs.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
[![ArgoCD](https://img.shields.io/badge/GitOps-ArgoCD-orange)](https://argo-cd.readthedocs.io/)

**GitHub Repository:** [https://github.com/saikirangvariganti/opus-london-azure-cloud-poc](https://github.com/saikirangvariganti/opus-london-azure-cloud-poc)

A production-grade Azure cloud engineering platform demonstrating expertise in **Terraform & Bicep IaC**, **AKS**, **Azure DevOps CI/CD**, **GitHub Actions**, **ArgoCD GitOps**, **Azure Policy**, **Defender for Cloud**, **Prometheus/Grafana observability**, and **Azure FinOps** cost management.

---

## Architecture Overview

```
Internet
    │
    ▼
Azure Application Gateway (WAF v2, OWASP 3.2)
    │
    ▼
AKS Cluster (aks-prod-001)
├── System Node Pool (Standard_DS2_v2, autoscale 2-5)
└── User Node Pool (Standard_DS3_v2, autoscale 1-10)
    │
    ├── Namespace: production
    │   ├── Deployment: opus-azure-cloud-app (3 replicas, HPA 3-20)
    │   ├── Service: ClusterIP
    │   ├── Ingress: AGIC-backed
    │   └── SecretProviderClass: Azure Key Vault CSI
    │
    └── Namespace: monitoring
        ├── Prometheus (scrape: 15s)
        └── Grafana (dashboards: latency, cost, availability)

Azure PaaS
├── Azure Container Registry (Premium, geo-replicated UK South/West)
├── Azure Key Vault (Premium, HSM, purge-protected)
├── Azure Virtual Network (10.0.0.0/8, hub-spoke)
│   ├── snet-aks (10.1.0.0/16)
│   ├── snet-agw (10.2.0.0/24)
│   └── snet-private-endpoints (10.3.0.0/24)
└── Log Analytics Workspace (90-day retention)
```

---

## Repository Structure

```
opus-london-azure-cloud-poc/
├── terraform/                  # Terraform IaC
│   ├── modules/
│   │   ├── aks/                # AKS cluster + node pools
│   │   ├── app_gateway/        # Application Gateway WAF v2
│   │   ├── key_vault/          # Key Vault Premium
│   │   ├── acr/                # Container Registry Premium
│   │   └── vnet/               # Virtual Network + NSG + UDR
│   ├── main.tf                 # Root module — wires all modules
│   ├── variables.tf
│   └── outputs.tf
├── bicep/                      # Bicep IaC (alternative to Terraform)
│   ├── aks.bicep
│   ├── key_vault.bicep
│   ├── acr.bicep
│   └── vnet.bicep
├── k8s/                        # Kubernetes manifests
│   ├── deployment.yaml         # Deployment + PDB + HPA
│   ├── service.yaml            # Service + ServiceAccount + ConfigMap
│   └── ingress.yaml            # Ingress + SecretProviderClass
├── argocd/                     # GitOps configuration
│   └── application.yaml        # ArgoCD Application + AppProject
├── azure-devops/               # Azure DevOps pipeline
│   └── azure-pipelines.yml     # Checkov → Build → TF Plan → Apply → Deploy
├── .github/workflows/          # GitHub Actions pipeline
│   └── ci.yml                  # Checkov + Trivy + Semgrep → Build → TF → ArgoCD
├── monitoring/                 # Observability
│   ├── prometheus.yml          # Prometheus scrape config
│   └── grafana_dashboard.json  # Grafana dashboard: CPU, memory, latency, cost
├── finops/                     # Cost management
│   ├── cost_tagging_policy.json # Azure Policy for mandatory tags
│   └── budget_alert.json       # Budget alerts at 50/80/90/100%
├── app/                        # Demo Python application
│   ├── main.py                 # Flask app with Prometheus metrics
│   ├── Dockerfile              # Multi-stage, non-root container
│   └── requirements.txt
├── tests/                      # Pytest test suite
│   └── test_poc.py             # 85+ tests covering all components
├── .gitignore
└── README.md
```

---

## Key Engineering Decisions

### IaC: Terraform + Bicep Dual Strategy
- **Terraform** used for multi-cloud portability and state management via Azure Storage backend
- **Bicep** used for Azure-native features and ARM API parity
- Both approaches provision identical infrastructure for maximum flexibility

### Security: Defence-in-Depth
| Layer | Technology | Configuration |
|-------|-----------|---------------|
| Network | Azure VNet + NSG + UDR | Default-deny NSGs, private endpoints |
| Identity | Azure AD Workload Identity | No secrets in pods, OIDC federation |
| Secrets | Azure Key Vault CSI Driver | Secret rotation every 2 minutes |
| Container | ACR Content Trust + Trivy | Image signing, vulnerability scanning |
| Runtime | Azure Defender for Containers | Threat detection on AKS |
| Policy | Azure Policy + Checkov | Governance enforcement + IaC scanning |
| WAF | Application Gateway WAF v2 | OWASP 3.2 Prevention mode |

### GitOps: ArgoCD
- **Automated sync** with prune and self-heal enabled
- **Retry logic**: 5 retries with exponential backoff
- **Separation of concerns**: App manifests in `k8s/`, ArgoCD config in `argocd/`

### Observability: Prometheus + Grafana
- Pod-level scraping via annotations
- Custom dashboards: request rate, P99 latency, cluster CPU/memory, cost
- Azure Monitor integration for AKS node metrics

### FinOps: Cost Governance
- **Mandatory tags**: `environment`, `cost_center`, `owner`, `project`, `managed_by`
- **Budget alerts**: 50%, 80%, 90% (forecasted), 100% of monthly budget
- **Cost anomaly alerts**: deviation >20% from baseline
- **Auto-shutdown**: Dev resources off-hours (saves ~60%)
- **Reserved instances**: 1-year term (~40% savings)

---

## CI/CD Pipeline

```
Push to main
    │
    ├── Checkov (Terraform + Bicep + Kubernetes IaC scan)
    ├── Trivy (Container + filesystem vulnerability scan)
    └── Semgrep (SAST — Python, security-audit, OWASP Top 10)
         │
         ▼ (all pass)
    Build & Push → ACR (multi-arch, cached)
    Trivy image scan (CRITICAL severity = fail)
         │
         ▼
    Terraform Init → Plan → Apply
         │
         ▼
    ArgoCD Sync → Wait for healthy
```

---

## Running Tests

```bash
cd tests/
pip install pytest pyyaml
pytest test_poc.py -v
```

Expected: **85+ tests passing**

---

## Prerequisites

- Azure subscription with Owner role
- Terraform >= 1.5.0
- Azure CLI >= 2.50
- kubectl >= 1.28
- ArgoCD CLI
- Python 3.11+ (for app and tests)
