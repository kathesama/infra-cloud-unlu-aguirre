"""Validate the canonical deployment and KEDA query using a real chart render."""
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

CHART = Path(__file__).resolve().parents[3] / "helm/charts/cdke"


@pytest.fixture
def helm_binary():
    binary = os.environ.get("HELM_BINARY") or shutil.which("helm")
    if not binary:
        pytest.skip("Helm is required for the rendered chart checks")
    return binary


def render(helm, enabled):
    result = subprocess.run(
        [helm, "template", "cdke", str(CHART), "--namespace", "cdke",
         "--set", "api.enabled=true", "--set", "api.image=cdke-api:fixture",
         "--set", "api.assetsImage=cdke-assets:fixture",
         "--set", "api.gatewayURL=https://gateway.example.invalid",
         "--set", "api.gcpProjectId=fixture-project",
         "--set", f"api.autoscaling.enabled={str(enabled).lower()}"],
        text=True, capture_output=True, check=True,
    )
    return result.stdout.split("\n---\n")


def resource(documents, kind, name):
    return next((doc for doc in documents if f"\nkind: {kind}\n" in doc and
                 re.search(rf"(?m)^  name: {name}$", doc)), "")


def test_ac01_keda_wires_the_live_inflight_metric(helm_binary):
    docs = render(helm_binary, True)
    scaler = resource(docs, "ScaledObject", "cdke-api")
    assert scaler, "The enabled chart must render the CDKE ScaledObject"
    for field in (
        "apiVersion: keda.sh/v1alpha1",
        "scaleTargetRef:\n    apiVersion: apps/v1\n    kind: Deployment\n    name: cdke-api",
        "minReplicaCount: 1", "maxReplicaCount: 3",
        'serverAddress: http://cdke-prometheus.observability.svc.cluster.local:9090',
        'sum(cdke_api_inflight{job="cdke_api"} and on(instance) (up{job="cdke_api"} == 1))',
        'threshold: "2"', "metricType: AverageValue", 'ignoreNullValues: "false"',
        "scaleDown:\n          stabilizationWindowSeconds: 60",
    ):
        assert field in scaler
    assert not re.search(r"(?m)^  replicas:", resource(docs, "Deployment", "cdke-api"))


def test_ac01_keda_is_disabled_for_the_fixed_capacity_rehearsal(helm_binary):
    docs = render(helm_binary, False)
    assert not resource(docs, "ScaledObject", "cdke-api")
    assert "  replicas: 1" in resource(docs, "Deployment", "cdke-api")
