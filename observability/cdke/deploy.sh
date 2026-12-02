#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 || ! $2 =~ ^[a-z][a-z0-9-]{4,28}[a-z0-9]$ ]]; then
  echo 'usage: bash observability/cdke/deploy.sh KUBE_CONTEXT GCP_PROJECT_ID' >&2
  exit 2
fi
context=$1
project=$2
cd -- "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
stack=observability/cdke
kube=(kubectl --context "$context")
helm_args=(--kube-context "$context" -n observability --atomic --wait --timeout 7m)

"${kube[@]}" get namespace cdke >/dev/null
"${kube[@]}" apply -f "$stack/prometheus.yaml" -f "$stack/alloy-rbac.yaml"
"${kube[@]}" -n observability create configmap cdke-monitoring-bootstrap \
  --from-literal="project=$project" \
  --from-file=access_credentials.py=helm/charts/cdke/files/access_credentials.py \
  --dry-run=client -o yaml | "${kube[@]}" apply -f -
"${kube[@]}" -n observability create configmap cdke-prometheus-config \
  --from-file="$stack/prometheus.yml" --from-file="$stack/alerts.yml" \
  --dry-run=client -o yaml | "${kube[@]}" apply -f -
"${kube[@]}" -n observability rollout restart deployment/cdke-prometheus

helm upgrade --install loki loki --repo https://grafana.github.io/helm-charts --version 7.3.0 \
  "${helm_args[@]}" -f observability/loki-values.yaml -f "$stack/loki-gke-values.yaml"
helm upgrade --install cdke-alloy alloy --repo https://grafana.github.io/helm-charts --version 1.13.0 \
  "${helm_args[@]}" -f "$stack/alloy-gke-values.yaml" --set-file "alloy.configMap.content=$stack/alloy-logs.alloy"
helm upgrade --install cdke-grafana grafana --repo https://grafana-community.github.io/helm-charts --version 10.5.15 \
  "${helm_args[@]}" -f "$stack/grafana-gke-values.yaml" --set-file "dashboards.cdke.observability.json=$stack/dashboard.json"
"${kube[@]}" -n observability rollout status deployment/cdke-prometheus --timeout=120s
