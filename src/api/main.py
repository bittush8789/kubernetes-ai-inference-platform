from fastapi import FastAPI
from prometheus_client import make_asgi_app
from src.api.routes import router
from src.utils.logger import logger
from src.utils.metrics import metrics_middleware

app = FastAPI(
    title="Kubernetes AI Inference Platform",
    description="Enterprise-grade AI Inference Platform for model serving",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Prometheus metrics setup
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

# Add metrics middleware
@app.middleware("http")
async def add_metrics_middleware(request, call_next):
    return await metrics_middleware(request, call_next)

# Include API routes
app.include_router(router)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting API Service...")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down API Service...")
