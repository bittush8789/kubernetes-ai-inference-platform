# OpenAPI Specification

## Endpoints

### GET /health
Checks if the API container is running.
- **Response**: `200 OK` `{"status": "ok"}`

### GET /ready
Checks if the model artifacts are successfully loaded and the service is ready for inference.
- **Response**: `200 OK` `{"status": "ready"}`
- **Error**: `503 Service Unavailable` if model failed to load.

### POST /predict
Perform inference.
- **Request Body**:
```json
{
  "income": 55000.0,
  "credit_score": 720.0,
  "loan_amount": 10000.0
}
```
- **Response**:
```json
{
  "approved": true,
  "probability": 0.85,
  "model_version": "1.0.0"
}
```

### GET /metrics
Returns metrics in Prometheus text format.
