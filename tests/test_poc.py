"""
Pytest test suite for Opus London Azure Cloud Engineering Platform POC.
85+ tests covering Terraform, Bicep, Kubernetes, ArgoCD, CI/CD pipelines,
monitoring, FinOps, and application code — no live API calls, no cloud SDK imports.
"""

import json
import re
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).parent.parent


# ─── Helpers ─────────────────────────────────────────────────────────────────


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def read_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def read_yaml_all(path: Path) -> list:
    return list(yaml.safe_load_all(path.read_text(encoding="utf-8")))


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1: Folder / File Existence
# ═══════════════════════════════════════════════════════════════════════════════


class TestFolderStructure:
    def test_terraform_dir_exists(self):
        assert (REPO_ROOT / "terraform").is_dir()

    def test_terraform_modules_dir_exists(self):
        assert (REPO_ROOT / "terraform" / "modules").is_dir()

    def test_terraform_module_aks_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "aks").is_dir()

    def test_terraform_module_app_gateway_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "app_gateway").is_dir()

    def test_terraform_module_key_vault_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "key_vault").is_dir()

    def test_terraform_module_acr_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "acr").is_dir()

    def test_terraform_module_vnet_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "vnet").is_dir()

    def test_bicep_dir_exists(self):
        assert (REPO_ROOT / "bicep").is_dir()

    def test_k8s_dir_exists(self):
        assert (REPO_ROOT / "k8s").is_dir()

    def test_argocd_dir_exists(self):
        assert (REPO_ROOT / "argocd").is_dir()

    def test_azure_devops_dir_exists(self):
        assert (REPO_ROOT / "azure-devops").is_dir()

    def test_github_workflows_dir_exists(self):
        assert (REPO_ROOT / ".github" / "workflows").is_dir()

    def test_monitoring_dir_exists(self):
        assert (REPO_ROOT / "monitoring").is_dir()

    def test_finops_dir_exists(self):
        assert (REPO_ROOT / "finops").is_dir()

    def test_app_dir_exists(self):
        assert (REPO_ROOT / "app").is_dir()

    def test_tests_dir_exists(self):
        assert (REPO_ROOT / "tests").is_dir()

    def test_readme_exists(self):
        assert (REPO_ROOT / "README.md").exists()

    def test_gitignore_exists(self):
        assert (REPO_ROOT / ".gitignore").exists()


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2: Terraform Files
# ═══════════════════════════════════════════════════════════════════════════════


class TestTerraformFiles:
    def test_root_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "main.tf").exists()

    def test_root_variables_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "variables.tf").exists()

    def test_root_outputs_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "outputs.tf").exists()

    def test_aks_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf").exists()

    def test_aks_variables_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "aks" / "variables.tf").exists()

    def test_aks_outputs_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "aks" / "outputs.tf").exists()

    def test_app_gateway_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "app_gateway" / "main.tf").exists()

    def test_key_vault_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "key_vault" / "main.tf").exists()

    def test_acr_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "acr" / "main.tf").exists()

    def test_vnet_main_tf_exists(self):
        assert (REPO_ROOT / "terraform" / "modules" / "vnet" / "main.tf").exists()


class TestTerraformContent:
    def test_root_main_references_aks_module(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert 'module "aks"' in content

    def test_root_main_references_vnet_module(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert 'module "vnet"' in content

    def test_root_main_references_app_gateway_module(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert 'module "app_gateway"' in content

    def test_root_main_references_key_vault_module(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert 'module "key_vault"' in content

    def test_root_main_references_acr_module(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert 'module "acr"' in content

    def test_root_main_has_azurerm_backend(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert "backend" in content and "azurerm" in content

    def test_aks_module_has_identity_system_assigned(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf")
        assert "SystemAssigned" in content

    def test_aks_module_has_rbac_enabled(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf")
        assert "role_based_access_control_enabled" in content

    def test_aks_module_has_azure_policy_addon(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf")
        assert "azure_policy" in content

    def test_aks_module_has_key_vault_secrets_provider(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf")
        assert "key_vault_secrets_provider" in content

    def test_aks_module_has_autoscaling(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf")
        assert "enable_auto_scaling" in content

    def test_app_gateway_has_waf_configuration(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "app_gateway" / "main.tf")
        assert "waf_configuration" in content

    def test_app_gateway_waf_in_prevention_mode(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "app_gateway" / "main.tf")
        assert "Prevention" in content

    def test_app_gateway_owasp_rule_set(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "app_gateway" / "main.tf")
        assert "OWASP" in content

    def test_key_vault_purge_protection_enabled(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "key_vault" / "main.tf")
        assert "purge_protection_enabled" in content
        assert "true" in content

    def test_key_vault_soft_delete_retention(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "key_vault" / "main.tf")
        assert "soft_delete_retention_days" in content

    def test_key_vault_network_acls_default_deny(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "key_vault" / "main.tf")
        assert "Deny" in content

    def test_acr_has_premium_sku(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "acr" / "main.tf")
        assert "Premium" in content

    def test_acr_admin_disabled(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "acr" / "main.tf")
        assert "admin_enabled" in content
        assert "false" in content

    def test_acr_geo_replication(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "acr" / "main.tf")
        assert "georeplications" in content

    def test_acr_has_acrpull_role_assignment(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "acr" / "main.tf")
        assert "AcrPull" in content

    def test_vnet_has_nsg(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "vnet" / "main.tf")
        assert "azurerm_network_security_group" in content

    def test_vnet_has_route_table(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "vnet" / "main.tf")
        assert "azurerm_route_table" in content

    def test_vnet_has_service_endpoints(self):
        content = read_text(REPO_ROOT / "terraform" / "modules" / "vnet" / "main.tf")
        assert "service_endpoints" in content

    def test_terraform_common_tags_have_cost_center(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert "cost_center" in content

    def test_terraform_common_tags_have_environment(self):
        content = read_text(REPO_ROOT / "terraform" / "main.tf")
        assert "environment" in content


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3: Bicep Files
# ═══════════════════════════════════════════════════════════════════════════════


class TestBicepFiles:
    def test_aks_bicep_exists(self):
        assert (REPO_ROOT / "bicep" / "aks.bicep").exists()

    def test_key_vault_bicep_exists(self):
        assert (REPO_ROOT / "bicep" / "key_vault.bicep").exists()

    def test_acr_bicep_exists(self):
        assert (REPO_ROOT / "bicep" / "acr.bicep").exists()

    def test_vnet_bicep_exists(self):
        assert (REPO_ROOT / "bicep" / "vnet.bicep").exists()

    def test_aks_bicep_has_managed_cluster_resource(self):
        content = read_text(REPO_ROOT / "bicep" / "aks.bicep")
        assert "Microsoft.ContainerService/managedClusters" in content

    def test_aks_bicep_has_rbac(self):
        content = read_text(REPO_ROOT / "bicep" / "aks.bicep")
        assert "enableRBAC" in content

    def test_aks_bicep_has_workload_identity(self):
        content = read_text(REPO_ROOT / "bicep" / "aks.bicep")
        assert "workloadIdentity" in content or "workload_identity" in content

    def test_aks_bicep_has_oidc(self):
        content = read_text(REPO_ROOT / "bicep" / "aks.bicep")
        assert "oidcIssuerProfile" in content

    def test_aks_bicep_has_defender(self):
        content = read_text(REPO_ROOT / "bicep" / "aks.bicep")
        assert "defender" in content

    def test_key_vault_bicep_has_vault_resource(self):
        content = read_text(REPO_ROOT / "bicep" / "key_vault.bicep")
        assert "Microsoft.KeyVault/vaults" in content

    def test_key_vault_bicep_has_purge_protection(self):
        content = read_text(REPO_ROOT / "bicep" / "key_vault.bicep")
        assert "enablePurgeProtection" in content

    def test_key_vault_bicep_has_rbac_authorization(self):
        content = read_text(REPO_ROOT / "bicep" / "key_vault.bicep")
        assert "enableRbacAuthorization" in content

    def test_key_vault_bicep_has_diagnostic_settings(self):
        content = read_text(REPO_ROOT / "bicep" / "key_vault.bicep")
        assert "Microsoft.Insights/diagnosticSettings" in content

    def test_acr_bicep_has_registry_resource(self):
        content = read_text(REPO_ROOT / "bicep" / "acr.bicep")
        assert "Microsoft.ContainerRegistry/registries" in content

    def test_acr_bicep_has_premium_sku(self):
        content = read_text(REPO_ROOT / "bicep" / "acr.bicep")
        assert "Premium" in content

    def test_acr_bicep_has_acrpull_role(self):
        content = read_text(REPO_ROOT / "bicep" / "acr.bicep")
        # AcrPull role definition ID
        assert "7f951dda" in content

    def test_vnet_bicep_has_virtual_network_resource(self):
        content = read_text(REPO_ROOT / "bicep" / "vnet.bicep")
        assert "Microsoft.Network/virtualNetworks" in content

    def test_vnet_bicep_has_nsg(self):
        content = read_text(REPO_ROOT / "bicep" / "vnet.bicep")
        assert "Microsoft.Network/networkSecurityGroups" in content

    def test_vnet_bicep_has_subnets(self):
        content = read_text(REPO_ROOT / "bicep" / "vnet.bicep")
        assert "snet-aks" in content

    def test_vnet_bicep_has_service_endpoints(self):
        content = read_text(REPO_ROOT / "bicep" / "vnet.bicep")
        assert "Microsoft.ContainerRegistry" in content


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4: Kubernetes Manifests
# ═══════════════════════════════════════════════════════════════════════════════


class TestKubernetesDeployment:
    def test_deployment_yaml_exists(self):
        assert (REPO_ROOT / "k8s" / "deployment.yaml").exists()

    def test_deployment_has_correct_kind(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "Deployment" in kinds

    def test_deployment_has_replicas(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        assert dep["spec"]["replicas"] >= 2

    def test_deployment_has_resource_limits(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        assert "limits" in container["resources"]

    def test_deployment_has_resource_requests(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        assert "requests" in container["resources"]

    def test_deployment_has_liveness_probe(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        assert "livenessProbe" in container

    def test_deployment_has_readiness_probe(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        assert "readinessProbe" in container

    def test_deployment_runs_as_non_root(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        sec = dep["spec"]["template"]["spec"]["securityContext"]
        assert sec.get("runAsNonRoot") is True

    def test_deployment_has_no_privilege_escalation(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        sec = container.get("securityContext", {})
        assert sec.get("allowPrivilegeEscalation") is False

    def test_deployment_has_read_only_root_fs(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        container = dep["spec"]["template"]["spec"]["containers"][0]
        sec = container.get("securityContext", {})
        assert sec.get("readOnlyRootFilesystem") is True

    def test_deployment_has_prometheus_annotations(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        annotations = dep["spec"]["template"]["metadata"].get("annotations", {})
        assert "prometheus.io/scrape" in annotations

    def test_deployment_has_hpa(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "HorizontalPodAutoscaler" in kinds

    def test_deployment_has_pdb(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "PodDisruptionBudget" in kinds

    def test_deployment_has_rolling_update_strategy(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        assert dep["spec"]["strategy"]["type"] == "RollingUpdate"

    def test_deployment_has_acr_image(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "deployment.yaml")
        dep = next(d for d in docs if d and d["kind"] == "Deployment")
        image = dep["spec"]["template"]["spec"]["containers"][0]["image"]
        assert "azurecr.io" in image


class TestKubernetesService:
    def test_service_yaml_exists(self):
        assert (REPO_ROOT / "k8s" / "service.yaml").exists()

    def test_service_has_correct_kind(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "service.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "Service" in kinds

    def test_service_has_service_account(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "service.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "ServiceAccount" in kinds

    def test_service_account_has_workload_identity_annotation(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "service.yaml")
        sa = next(d for d in docs if d and d["kind"] == "ServiceAccount")
        annotations = sa.get("metadata", {}).get("annotations", {})
        assert any("workload.identity" in k for k in annotations)

    def test_service_has_configmap(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "service.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "ConfigMap" in kinds

    def test_configmap_has_key_vault_uri(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "service.yaml")
        cm = next(d for d in docs if d and d["kind"] == "ConfigMap")
        assert "key_vault_uri" in cm["data"]


class TestKubernetesIngress:
    def test_ingress_yaml_exists(self):
        assert (REPO_ROOT / "k8s" / "ingress.yaml").exists()

    def test_ingress_has_agic_annotation(self):
        content = read_text(REPO_ROOT / "k8s" / "ingress.yaml")
        assert "azure/application-gateway" in content

    def test_ingress_has_tls(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "ingress.yaml")
        ing = next(d for d in docs if d and d["kind"] == "Ingress")
        assert "tls" in ing["spec"]

    def test_ingress_has_ssl_redirect(self):
        content = read_text(REPO_ROOT / "k8s" / "ingress.yaml")
        assert "ssl-redirect" in content

    def test_ingress_has_waf_policy(self):
        content = read_text(REPO_ROOT / "k8s" / "ingress.yaml")
        assert "waf-policy" in content

    def test_secret_provider_class_exists(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "ingress.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "SecretProviderClass" in kinds

    def test_secret_provider_class_uses_azure(self):
        docs = read_yaml_all(REPO_ROOT / "k8s" / "ingress.yaml")
        spc = next(d for d in docs if d and d["kind"] == "SecretProviderClass")
        assert spc["spec"]["provider"] == "azure"


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5: ArgoCD
# ═══════════════════════════════════════════════════════════════════════════════


class TestArgoCD:
    def test_argocd_application_yaml_exists(self):
        assert (REPO_ROOT / "argocd" / "application.yaml").exists()

    def test_argocd_has_application_kind(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "Application" in kinds

    def test_argocd_has_app_project(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        kinds = [d["kind"] for d in docs if d]
        assert "AppProject" in kinds

    def test_argocd_app_has_automated_sync(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert "automated" in app["spec"]["syncPolicy"]

    def test_argocd_app_has_self_heal(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert app["spec"]["syncPolicy"]["automated"]["selfHeal"] is True

    def test_argocd_app_has_prune(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert app["spec"]["syncPolicy"]["automated"]["prune"] is True

    def test_argocd_app_points_to_k8s_path(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert "k8s" in app["spec"]["source"]["path"]

    def test_argocd_app_has_retry_policy(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert "retry" in app["spec"]["syncPolicy"]

    def test_argocd_app_source_is_github(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert "github.com" in app["spec"]["source"]["repoURL"]

    def test_argocd_app_targets_production_namespace(self):
        docs = read_yaml_all(REPO_ROOT / "argocd" / "application.yaml")
        app = next(d for d in docs if d and d["kind"] == "Application")
        assert app["spec"]["destination"]["namespace"] == "production"


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6: Azure DevOps Pipeline
# ═══════════════════════════════════════════════════════════════════════════════


class TestAzureDevOpsPipeline:
    def test_azure_pipelines_yml_exists(self):
        assert (REPO_ROOT / "azure-devops" / "azure-pipelines.yml").exists()

    def test_pipeline_has_checkov_job(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "checkov" in content.lower() or "Checkov" in content

    def test_pipeline_has_trivy_job(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "trivy" in content.lower() or "Trivy" in content

    def test_pipeline_has_sast_job(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "SAST" in content or "semgrep" in content.lower()

    def test_pipeline_has_terraform_stages(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "terraform" in content.lower()

    def test_pipeline_has_terraform_plan(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "plan" in content

    def test_pipeline_has_terraform_apply(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "apply" in content

    def test_pipeline_has_build_stage(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "Build" in content

    def test_pipeline_has_deploy_stage(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "Deploy" in content

    def test_pipeline_has_argocd_sync(self):
        content = read_text(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        assert "argocd" in content.lower()

    def test_pipeline_triggers_on_main(self):
        pipeline_yaml = read_yaml(REPO_ROOT / "azure-devops" / "azure-pipelines.yml")
        trigger = pipeline_yaml.get("trigger", {})
        branches = trigger.get("branches", {}).get("include", [])
        assert "main" in branches


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 7: GitHub Actions Workflow
# ═══════════════════════════════════════════════════════════════════════════════


class TestGitHubActionsWorkflow:
    def test_ci_yml_exists(self):
        assert (REPO_ROOT / ".github" / "workflows" / "ci.yml").exists()

    def test_workflow_has_checkov_job(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "checkov" in content.lower()

    def test_workflow_has_trivy_job(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "trivy" in content.lower()

    def test_workflow_has_sast_job(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "sast" in content.lower() or "semgrep" in content.lower()

    def test_workflow_has_build_job(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "build:" in content or "Build" in content

    def test_workflow_triggers_on_push_main(self):
        pipeline_yaml = read_yaml(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        trigger = pipeline_yaml.get("on", pipeline_yaml.get(True, {}))
        push_config = trigger.get("push", {})
        branches = push_config.get("branches", [])
        assert "main" in branches

    def test_workflow_triggers_on_pull_request(self):
        pipeline_yaml = read_yaml(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        trigger = pipeline_yaml.get("on", pipeline_yaml.get(True, {}))
        assert "pull_request" in trigger

    def test_workflow_has_sarif_upload(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "sarif" in content.lower()

    def test_workflow_has_terraform_steps(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "terraform" in content.lower()

    def test_workflow_has_acr_login(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "azurecr.io" in content or "acr" in content.lower()

    def test_workflow_has_argocd_deploy(self):
        content = read_text(REPO_ROOT / ".github" / "workflows" / "ci.yml")
        assert "argocd" in content.lower()


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 8: Monitoring
# ═══════════════════════════════════════════════════════════════════════════════


class TestMonitoring:
    def test_prometheus_yml_exists(self):
        assert (REPO_ROOT / "monitoring" / "prometheus.yml").exists()

    def test_grafana_dashboard_json_exists(self):
        assert (REPO_ROOT / "monitoring" / "grafana_dashboard.json").exists()

    def test_prometheus_has_global_config(self):
        prom = read_yaml(REPO_ROOT / "monitoring" / "prometheus.yml")
        assert "global" in prom
        assert "scrape_interval" in prom["global"]

    def test_prometheus_has_scrape_configs(self):
        prom = read_yaml(REPO_ROOT / "monitoring" / "prometheus.yml")
        assert "scrape_configs" in prom
        assert len(prom["scrape_configs"]) > 0

    def test_prometheus_scrapes_kubernetes_pods(self):
        prom = read_yaml(REPO_ROOT / "monitoring" / "prometheus.yml")
        job_names = [sc.get("job_name", "") for sc in prom["scrape_configs"]]
        assert any("pod" in j.lower() for j in job_names)

    def test_prometheus_scrapes_app(self):
        prom = read_yaml(REPO_ROOT / "monitoring" / "prometheus.yml")
        job_names = [sc.get("job_name", "") for sc in prom["scrape_configs"]]
        assert any("opus" in j.lower() or "app" in j.lower() for j in job_names)

    def test_prometheus_has_alertmanager_config(self):
        prom = read_yaml(REPO_ROOT / "monitoring" / "prometheus.yml")
        assert "alerting" in prom

    def test_grafana_dashboard_is_valid_json(self):
        dashboard = read_json(REPO_ROOT / "monitoring" / "grafana_dashboard.json")
        assert isinstance(dashboard, dict)

    def test_grafana_dashboard_has_title(self):
        dashboard = read_json(REPO_ROOT / "monitoring" / "grafana_dashboard.json")
        assert "title" in dashboard
        assert len(dashboard["title"]) > 0

    def test_grafana_dashboard_has_panels(self):
        dashboard = read_json(REPO_ROOT / "monitoring" / "grafana_dashboard.json")
        assert "panels" in dashboard
        assert len(dashboard["panels"]) >= 4

    def test_grafana_dashboard_has_templating(self):
        dashboard = read_json(REPO_ROOT / "monitoring" / "grafana_dashboard.json")
        assert "templating" in dashboard

    def test_grafana_dashboard_has_uid(self):
        dashboard = read_json(REPO_ROOT / "monitoring" / "grafana_dashboard.json")
        assert "uid" in dashboard


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 9: FinOps
# ═══════════════════════════════════════════════════════════════════════════════


class TestFinOps:
    def test_cost_tagging_policy_json_exists(self):
        assert (REPO_ROOT / "finops" / "cost_tagging_policy.json").exists()

    def test_budget_alert_json_exists(self):
        assert (REPO_ROOT / "finops" / "budget_alert.json").exists()

    def test_cost_tagging_policy_is_valid_json(self):
        policy = read_json(REPO_ROOT / "finops" / "cost_tagging_policy.json")
        assert isinstance(policy, dict)

    def test_cost_tagging_policy_has_required_tags(self):
        policy = read_json(REPO_ROOT / "finops" / "cost_tagging_policy.json")
        assert "required_tags" in policy
        tag_names = [t["name"] for t in policy["required_tags"]]
        assert "environment" in tag_names
        assert "cost_center" in tag_names
        assert "owner" in tag_names

    def test_cost_tagging_policy_has_azure_policies(self):
        policy = read_json(REPO_ROOT / "finops" / "cost_tagging_policy.json")
        assert "azure_policy_definitions" in policy
        assert len(policy["azure_policy_definitions"]) > 0

    def test_budget_alert_is_valid_json(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        assert isinstance(budget, dict)

    def test_budget_alert_has_budgets(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        assert "budgets" in budget
        assert len(budget["budgets"]) > 0

    def test_budget_alert_has_notifications(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        for b in budget["budgets"]:
            assert "notifications" in b, f"Budget '{b.get('name')}' missing notifications"

    def test_budget_alert_has_80_percent_threshold(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        all_thresholds = []
        for b in budget["budgets"]:
            for n in b.get("notifications", []):
                all_thresholds.append(n.get("threshold", 0))
        assert 80 in all_thresholds

    def test_budget_alert_has_optimization_recommendations(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        assert "optimization_recommendations" in budget

    def test_budget_alert_has_anomaly_alerts(self):
        budget = read_json(REPO_ROOT / "finops" / "budget_alert.json")
        assert "cost_anomaly_alerts" in budget


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 10: Application
# ═══════════════════════════════════════════════════════════════════════════════


class TestApplication:
    def test_app_main_py_exists(self):
        assert (REPO_ROOT / "app" / "main.py").exists()

    def test_app_dockerfile_exists(self):
        assert (REPO_ROOT / "app" / "Dockerfile").exists()

    def test_app_requirements_txt_exists(self):
        assert (REPO_ROOT / "app" / "requirements.txt").exists()

    def test_app_has_health_endpoint(self):
        content = read_text(REPO_ROOT / "app" / "main.py")
        assert "/health" in content

    def test_app_has_ready_endpoint(self):
        content = read_text(REPO_ROOT / "app" / "main.py")
        assert "/ready" in content

    def test_app_has_metrics_endpoint(self):
        content = read_text(REPO_ROOT / "app" / "main.py")
        assert "/metrics" in content

    def test_app_has_prometheus_instrumentation(self):
        content = read_text(REPO_ROOT / "app" / "main.py")
        assert "prometheus_client" in content or "prometheus" in content.lower()

    def test_app_has_structured_logging(self):
        content = read_text(REPO_ROOT / "app" / "main.py")
        assert "logging" in content

    def test_dockerfile_uses_nonroot_user(self):
        content = read_text(REPO_ROOT / "app" / "Dockerfile")
        assert "USER" in content
        # Should NOT be root
        assert "USER root" not in content

    def test_dockerfile_has_healthcheck(self):
        content = read_text(REPO_ROOT / "app" / "Dockerfile")
        assert "HEALTHCHECK" in content

    def test_dockerfile_is_multistage(self):
        content = read_text(REPO_ROOT / "app" / "Dockerfile")
        assert content.count("FROM") >= 2

    def test_requirements_has_flask(self):
        content = read_text(REPO_ROOT / "app" / "requirements.txt")
        assert "flask" in content.lower()

    def test_requirements_has_prometheus_client(self):
        content = read_text(REPO_ROOT / "app" / "requirements.txt")
        assert "prometheus" in content.lower()


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 11: README and .gitignore
# ═══════════════════════════════════════════════════════════════════════════════


class TestReadmeAndGitignore:
    def test_readme_has_architecture_section(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Architecture" in content or "architecture" in content

    def test_readme_mentions_terraform(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Terraform" in content or "terraform" in content

    def test_readme_mentions_bicep(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Bicep" in content or "bicep" in content

    def test_readme_mentions_aks(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "AKS" in content or "Kubernetes" in content

    def test_readme_mentions_argocd(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "ArgoCD" in content or "argocd" in content

    def test_readme_has_github_link(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "github.com/saikirangvariganti" in content

    def test_readme_mentions_checkov(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Checkov" in content or "checkov" in content

    def test_readme_mentions_prometheus(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Prometheus" in content or "prometheus" in content

    def test_readme_mentions_grafana(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "Grafana" in content or "grafana" in content

    def test_readme_mentions_finops(self):
        content = read_text(REPO_ROOT / "README.md")
        assert "FinOps" in content or "finops" in content or "cost" in content.lower()

    def test_gitignore_ignores_terraform_state(self):
        content = read_text(REPO_ROOT / ".gitignore")
        assert "*.tfstate" in content

    def test_gitignore_ignores_terraform_dir(self):
        content = read_text(REPO_ROOT / ".gitignore")
        assert ".terraform/" in content

    def test_gitignore_ignores_pycache(self):
        content = read_text(REPO_ROOT / ".gitignore")
        assert "__pycache__" in content

    def test_gitignore_ignores_dotenv(self):
        content = read_text(REPO_ROOT / ".gitignore")
        assert ".env" in content

    def test_gitignore_ignores_kubeconfig(self):
        content = read_text(REPO_ROOT / ".gitignore")
        assert "kubeconfig" in content
