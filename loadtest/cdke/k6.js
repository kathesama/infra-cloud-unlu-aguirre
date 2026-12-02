import http from 'k6/http';
import { Counter, Trend } from 'k6/metrics';
import { randomBytes } from 'k6/crypto';

const ENDPOINT = 'http://cdke-api.cdke.svc.cluster.local:8081/predict';
const fixture = JSON.parse(open('/fixtures/case.json'));
const replicas = Number(__ENV.CDKE_REPLICAS);
const concurrency = Number(__ENV.CDKE_CONCURRENCY);
const batches = 3;

if (![1, 2, 3].includes(replicas) || ![1, 2, 5, 10].includes(concurrency)) {
  throw new Error('Invalid fixed DEI-14 cell');
}
if (!fixture.answerable || !fixture.question || !fixture.source_id) {
  throw new Error('Expected an approved answerable development fixture');
}

const fields = [
  'successes', 'api429', 'gateway429', 'unknown429',
  'queueTimeouts', 'clientTimeouts', 'unavailable', 'otherErrors',
];
const counts = Object.fromEntries(fields.map(field => [field, new Counter("cdke_" + field)]));
const successfulLatency = new Trend('cdke_success_latency_ms', true);
const body = JSON.stringify({
  question: fixture.question,
  corpus_version: 'v1',
  model: 'qwen3-14b-awq',
  evaluation_mode: true,
});

export const options = {
  batch: 10,
  batchPerHost: 10,
  scenarios: {
    fixed_cell: { executor: 'per-vu-iterations', vus: 1, iterations: batches, maxDuration: '4m' },
  },
  summaryTrendStats: ['p(50)', 'p(95)', 'max'],
  systemTags: ['expected_response', 'status'],
};

function classify(response, requestId) {
  let document;
  try {
    document = response.json();
  } catch (_) {
    document = {};
  }
  const code = document?.error?.code;

  if (response.status === 200 && document?.outcome === 'answered' &&
      document.request_id === requestId && response.headers['X-Request-Id'] === requestId &&
      document.citations?.some(citation => citation.source_id === fixture.source_id)) {
    return 'successes';
  }
  if (response.status === 429) {
    if (code === 'api_capacity_full') return 'api429';
    if (code === 'queue_full' || code === 'runtime_capacity') return 'gateway429';
    return 'unknown429';
  }
  if (response.status === 504 && code === 'queue_timeout') return 'queueTimeouts';
  if (response.status === 0 && response.error_code === 1050) return 'clientTimeouts';
  if (response.status === 503 && code === 'backend_unavailable') return 'unavailable';
  return 'otherErrors';
}

export default function () {
  const identifiers = Array.from({ length: concurrency }, (_, index) =>
    'dei14-' + replicas + '-' + concurrency + '-' + __ITER + '-' + index + '-' + Array.from(new Uint8Array(randomBytes(6)), byte => byte.toString(16).padStart(2, '0')).join('')
  );
  const requests = identifiers.map(id => ({
    method: 'POST',
    url: ENDPOINT,
    body,
    params: {
      headers: { 'Content-Type': 'application/json', 'X-Request-ID': id },
      redirects: 0,
      timeout: '65s',
    },
  }));
  const responses = http.batch(requests);
  responses.forEach((response, index) => {
    const result = classify(response, identifiers[index]);
    counts[result].add(1);
    if (result === 'successes') successfulLatency.add(response.timings.duration);
  });
}

export function handleSummary(data) {
  const result = { plannedReplicas: replicas, concurrency, batches, durationSeconds: data.state.testRunDurationMs / 1000 };
  for (const field of fields) result[field] = data.metrics["cdke_" + field]?.values?.count || 0;
  const latency = data.metrics.cdke_success_latency_ms?.values;
  result.successLatencyMs = latency ? { p50: latency['p(50)'], p95: latency['p(95)'], max: latency.max } : null;
  return { stdout: 'CDKE_MATRIX ' + JSON.stringify(result) + '\n' };
}
