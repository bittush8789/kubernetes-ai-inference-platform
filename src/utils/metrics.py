from prometheus_client import Counter, Histogram, Summary
import time
from starlette.requests import Request

# Define Prometheus metrics
REQUEST_COUNT = Counter(
    'http_requests_total', 
    'Total HTTP Requests', 
    ['method', 'endpoint', 'http_status']
)

REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds', 
    'HTTP Request Duration', 
    ['method', 'endpoint']
)

PREDICTION_COUNT = Counter(
    'model_predictions_total',
    'Total number of predictions made',
    ['model_version']
)

async def metrics_middleware(request: Request, call_next):
    method = request.method
    endpoint = request.url.path
    
    start_time = time.time()
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    status_code = response.status_code
    
    # Do not track /metrics in prometheus counters to avoid noise
    if endpoint != "/metrics":
        REQUEST_COUNT.labels(method=method, endpoint=endpoint, http_status=status_code).inc()
        REQUEST_LATENCY.labels(method=method, endpoint=endpoint).observe(process_time)
        
    return response
