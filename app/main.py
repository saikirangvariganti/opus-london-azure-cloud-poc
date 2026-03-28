"""
Opus Azure Cloud Engineering Platform - Demo Application
Demonstrates Azure cloud engineering patterns: AKS, Key Vault, ACR, VNet, App Gateway
"""

import os
import time
import logging
import json
from datetime import datetime, timezone
from typing import Optional

from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s", "service": "opus-azure-cloud-app"}',
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ─── Prometheus Metrics ─────────────────────────────────────────────────────────
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status_code"],
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["method", "endpoint"],
    buckets=[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0],
)

ACTIVE_CONNECTIONS = Gauge(
    "active_connections_total",
    "Current active connections",
)

APP_INFO = Gauge(
    "app_info",
    "Application information",
    ["version", "environment", "region"],
)

# Application configuration from environment
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "production")
AZURE_REGION = os.getenv("AZURE_REGION", "uksouth")
KEY_VAULT_URI = os.getenv("KEY_VAULT_URI", "")
ACR_LOGIN_SERVER = os.getenv("ACR_LOGIN_SERVER", "")
AKS_CLUSTER_NAME = os.getenv("AKS_CLUSTER_NAME", "aks-prod-001")

# Set app info metric
APP_INFO.labels(
    version=APP_VERSION,
    environment=APP_ENV,
    region=AZURE_REGION,
).set(1)

START_TIME = time.time()


def track_request(method: str, endpoint: str, status_code: int, duration: float) -> None:
    """Record Prometheus metrics for a request."""
    REQUEST_COUNT.labels(
        method=method,
        endpoint=endpoint,
        status_code=str(status_code),
    ).inc()
    REQUEST_LATENCY.labels(method=method, endpoint=endpoint).observe(duration)


@app.before_request
def before_request():
    request.start_time = time.time()
    ACTIVE_CONNECTIONS.inc()


@app.after_request
def after_request(response):
    duration = time.time() - getattr(request, "start_time", time.time())
    ACTIVE_CONNECTIONS.dec()
    track_request(
        method=request.method,
        endpoint=request.endpoint or "unknown",
        status_code=response.status_code,
        duration=duration,
    )
    return response


# ─── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Main endpoint — returns platform overview."""
    return jsonify({
        "service": "Opus Azure Cloud Engineering Platform",
        "version": APP_VERSION,
        "environment": APP_ENV,
        "azure_region": AZURE_REGION,
        "aks_cluster": AKS_CLUSTER_NAME,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "components": {
            "aks": "Azure Kubernetes Service — Managed cluster with AGIC",
            "acr": "Azure Container Registry — Premium tier with geo-replication",
            "key_vault": "Azure Key Vault — Premium tier with HSM",
            "vnet": "Azure Virtual Network — Hub-spoke with NSG/UDR",
            "app_gateway": "Azure Application Gateway WAF v2",
        },
        "observability": {
            "prometheus": "enabled",
            "grafana": "enabled",
            "azure_monitor": "enabled",
            "defender_for_cloud": "enabled",
        },
        "gitops": {
            "argocd": "enabled",
            "sync_policy": "automated",
            "repository": "https://github.com/saikirangvariganti/opus-london-azure-cloud-poc",
        },
    })


@app.route("/health")
def health():
    """Liveness probe — used by Kubernetes and Application Gateway."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": round(time.time() - START_TIME, 2),
    })


@app.route("/ready")
def ready():
    """Readiness probe — signals pod is ready to receive traffic."""
    checks = {
        "app": "ok",
        "config": "ok" if APP_ENV else "missing",
    }
    all_ok = all(v == "ok" for v in checks.values())
    status_code = 200 if all_ok else 503
    return jsonify({
        "status": "ready" if all_ok else "not_ready",
        "checks": checks,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }), status_code


@app.route("/metrics")
def metrics():
    """Prometheus metrics endpoint — scraped by Prometheus."""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.route("/api/platform-info")
def platform_info():
    """Returns detailed Azure platform configuration info."""
    return jsonify({
        "infrastructure": {
            "terraform": {
                "modules": ["aks", "app_gateway", "key_vault", "acr", "vnet"],
                "backend": "Azure Storage",
                "state_locking": "enabled",
                "version": ">=1.5.0",
            },
            "bicep": {
                "templates": ["aks.bicep", "key_vault.bicep", "acr.bicep", "vnet.bicep"],
                "api_version": "2023-*",
            },
        },
        "security": {
            "checkov": "IaC security scanning",
            "trivy": "Container vulnerability scanning",
            "semgrep": "SAST static analysis",
            "azure_policy": "Governance enforcement",
            "defender_for_cloud": "Runtime threat detection",
            "key_vault": KEY_VAULT_URI or "configured",
            "workload_identity": "enabled",
        },
        "cicd": {
            "azure_devops": "azure-pipelines.yml",
            "github_actions": ".github/workflows/ci.yml",
            "argocd": "GitOps — automated sync with self-heal",
        },
        "finops": {
            "cost_tagging_policy": "enforced",
            "budget_alerts": ["50%", "80%", "90%-forecast", "100%"],
            "reserved_instances": "1-year term",
            "auto_shutdown_dev": "18:00-08:00 UTC",
        },
    })


@app.route("/api/iac-modules")
def iac_modules():
    """Lists available IaC modules and their configurations."""
    return jsonify({
        "terraform_modules": [
            {
                "name": "aks",
                "description": "Azure Kubernetes Service with AGIC, Key Vault CSI, workload identity",
                "resources": [
                    "azurerm_kubernetes_cluster",
                    "azurerm_kubernetes_cluster_node_pool",
                ],
            },
            {
                "name": "app_gateway",
                "description": "Application Gateway WAF v2 with OWASP 3.2 rules",
                "resources": ["azurerm_application_gateway", "azurerm_public_ip"],
            },
            {
                "name": "key_vault",
                "description": "Key Vault Premium with HSM, purge protection, audit logging",
                "resources": [
                    "azurerm_key_vault",
                    "azurerm_key_vault_access_policy",
                    "azurerm_monitor_diagnostic_setting",
                ],
            },
            {
                "name": "acr",
                "description": "Container Registry Premium with geo-replication, content trust",
                "resources": [
                    "azurerm_container_registry",
                    "azurerm_role_assignment",
                    "azurerm_monitor_diagnostic_setting",
                ],
            },
            {
                "name": "vnet",
                "description": "Virtual Network with NSG, UDR, service endpoints",
                "resources": [
                    "azurerm_virtual_network",
                    "azurerm_subnet",
                    "azurerm_network_security_group",
                    "azurerm_route_table",
                ],
            },
        ],
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    debug = os.getenv("APP_ENV", "production") != "production"
    logger.info(f"Starting Opus Azure Cloud App on port {port} in {APP_ENV} mode")
    app.run(host="0.0.0.0", port=port, debug=debug)
