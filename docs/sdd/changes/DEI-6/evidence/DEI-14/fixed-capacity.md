# DEI-14 fixed-capacity evidence

All 12 cells ran through the private GKE Service, FastAPI, Cloudflare
Tunnel and the real Qwen3 vLLM gateway on the RTX 5090. The pinned v1
development case was identical across the run. Three k6 batches were issued
per cell. Each batch used its declared concurrency, with one, two and
three ready API replicas verified during the corresponding cells. The
gateway remained at two active and four waiting requests, six per
consumer, 4,096 context tokens, six seconds of queue wait, 32 seconds for
upstream and a 45-second gateway deadline. The final split stayed sealed.

| API replicas | Concurrent requests | Cited successes | Successful req/s | p50 ms | p95 ms | API 429 | Gateway 429 | Other 429 | Timeouts | Infra 503 | Other errors |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 3/3 | 0.375 | 2607.0 | 2961.1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 6/6 | 0.695 | 2743.5 | 2988.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 5 | 15/15 | 0.847 | 4277.9 | 5874.3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 10 | 18/30 | 0.978 | 4410.7 | 6444.7 | 6 | 6 | 0 | 0 | 0 | 0 |
| 2 | 1 | 3/3 | 0.389 | 2449.7 | 2745.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 6/6 | 0.751 | 2509.5 | 2796.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 5 | 15/15 | 0.885 | 3945.2 | 5621.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10 | 18/30 | 0.991 | 4382.5 | 6300.9 | 0 | 12 | 0 | 0 | 0 | 0 |
| 3 | 1 | 3/3 | 0.381 | 2559.0 | 2939.2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2 | 6/6 | 0.733 | 2632.6 | 2832.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 5 | 15/15 | 0.862 | 4097.2 | 5881.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 10 | 18/30 | 1.021 | 4270.0 | 5962.5 | 0 | 12 | 0 | 0 | 0 | 0 |

## Attribution and restoration

- 126 of 162 attempted responses passed HTTP, citation
  and request ID checks. The latency and throughput columns use only
  those successful responses. Percentiles are descriptive for three bursts.
- API admission returned 6 typed rejections in cells
  1×10. The gateway returned 30 typed
  rejections in cells 1×10, 2×10, 3×10.
- The separately authenticated gateway scrape observed 30
  admission rejections, 131.787 seconds of total queue wait
  and 0 runtime timeouts across the cells. Gateway
  completions matched client successes in 12/12 cells.
- Observed 0 client or typed queue timeouts,
  0 typed infrastructure failures and
  0 other errors. Protected monitoring stayed
  available before and after all measured cells.
- Restored the original Helm KEDA settings and read back the ScaledObject
  and HPA. Confirmed the prior gateway containers and settings and removed
  the test-owned Jobs and their temporary fixture and script objects.

DEI-14 AC-01 passed both unchanged focused assertions after the initial
missing-harness failures. The full CDKE regression passed 34 tests and
the k6 script passed offline inspection. DEI-14 AC-02 passed the complete
live matrix and verified restoration.
