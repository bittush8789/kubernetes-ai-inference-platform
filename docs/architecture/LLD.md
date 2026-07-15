# Low Level Design (LLD)

## 1. Service Design
The core service is a FastAPI application running on Uvicorn.
- **Singleton Model Service**: Ensures the model and scaler are loaded only once per pod to save memory.
- **Metrics Middleware**: Intercepts HTTP requests to record latency and counts in Prometheus format.

## 2. API Design
- `GET /health`: Liveness probe.
- `GET /ready`: Readiness probe, checks if the model is loaded.
- `POST /predict`: Main inference endpoint.
- `GET /metrics`: Prometheus metrics scraping endpoint.

## 3. Kubernetes Resources
- **Deployment**: Manages ReplicaSets. Uses `RollingUpdate` strategy to ensure zero downtime.
- **ConfigMap & Secret**: Decouple configuration from code.
- **HPA**: Configured to maintain 75% CPU and 80% Memory utilization.

## 4. KServe Components
- **InferenceService**: Uses the `sklearn` predictor.
- **Storage**: Models are fetched from an S3 bucket (or local PV).

## 5. Monitoring Design
- **ServiceMonitor**: Configures Prometheus Operator to scrape `/metrics` every 15s.
- **Grafana Dashboard**: Uses PromQL queries like `sum(rate(http_requests_total[5m])) by (endpoint)`.
