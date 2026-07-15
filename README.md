# Kubernetes AI Inference Platform

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Python](https://img.shields.io/badge/python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.103.1-009688?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue?logo=docker)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Ready-326ce5?logo=kubernetes)
![KServe](https://img.shields.io/badge/KServe-Supported-orange)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-e6522c?logo=prometheus)

An enterprise-grade, highly available, and scalable AI inference platform built with Kubernetes, FastAPI, Docker, and KServe.

## 🎯 Business Problem Solved
Many organizations successfully train machine learning models but struggle to deploy and operate them in production. Common challenges include manual model deployment, lack of scalability, single points of failure, slow release cycles, and poor observability.

This platform solves these problems by providing an **automated, cloud-native AI inference solution** capable of serving ML models at an enterprise scale. It offers:
- Horizontal autoscaling based on traffic and resource usage.
- High availability with rolling deployments.
- Standardized, Dockerized model serving via FastAPI.
- Deep observability with Prometheus and Grafana.
- CI/CD automation for frictionless model releases.

## 🏗️ High-Level Design (HLD)
The platform follows a scalable, microservices-based architecture pattern tailored for AI workloads:

```mermaid
graph TD
    Client[Client Applications] -->|HTTPS Requests| Ingress[NGINX Ingress]
    Ingress -->|Load Balancing| Service[FastAPI Service]
    Service -->|Inference| Pods[API Pods]
    Pods -->|Load Artifacts| Storage[Model Artifacts / S3]
    
    Prometheus[Prometheus] -->|Scrape /metrics| Pods
    Grafana[Grafana] -->|Query Dashboards| Prometheus
```

## 📁 Project Structure

```text
kubernetes-ai-inference-platform/
├── model/                     # ML model training script and generated artifacts (.pkl, .json)
├── src/                       # FastAPI serving layer source code
│   ├── api/                   # API routing and main application entry points
│   ├── schemas/               # Pydantic data validation schemas
│   ├── services/              # Model loading and inference logic (Singleton)
│   └── utils/                 # Logging and Prometheus metrics utilities
├── kubernetes/                # Kubernetes deployment manifests (Deployment, HPA, Ingress, etc.)
├── kserve/                    # KServe InferenceService definitions for serverless serving
├── monitoring/                # Prometheus ServiceMonitor and Grafana dashboards
├── .github/workflows/         # GitHub Actions CI/CD pipelines
├── docs/                      # Extensive architecture, operations, and API documentation
├── Dockerfile                 # Multi-stage optimized Docker build instructions
├── docker-compose.yml         # Local development environment setup
├── requirements.txt           # Python dependencies
└── README.md                  # This documentation file
```

## 🚀 Quick Start (Local Docker)

1. Generate the model artifacts:
   ```bash
   python model/train.py
   ```
2. Start the services using Docker Compose:
   ```bash
   docker-compose up --build
   ```
3. Test the inference API:
   ```bash
   curl -X POST http://localhost:8000/predict \
     -H "Content-Type: application/json" \
     -d '{"income": 55000, "credit_score": 720, "loan_amount": 10000}'
   ```
4. View metrics in Grafana at `http://localhost:3000` (admin/admin).

## ☁️ Deployment to Kubernetes

See `docs/operations/Deployment-Guide.md` for detailed instructions on deploying the full stack to your Kubernetes cluster.
