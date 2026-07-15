# Deployment Guide

## Prerequisites
1. A running Kubernetes cluster (v1.24+)
2. `kubectl` installed and configured
3. NGINX Ingress Controller installed
4. Prometheus Operator installed (optional, for monitoring)

## Step-by-Step Deployment

1. **Create Namespace**
   ```bash
   kubectl apply -f kubernetes/namespace.yaml
   ```

2. **Apply Configurations**
   ```bash
   kubectl apply -f kubernetes/configmap.yaml
   kubectl apply -f kubernetes/secret.yaml
   ```

3. **Deploy Application**
   ```bash
   kubectl apply -f kubernetes/deployment.yaml
   kubectl apply -f kubernetes/service.yaml
   ```

4. **Setup Autoscaling & Quotas**
   ```bash
   kubectl apply -f kubernetes/resource-quota.yaml
   kubectl apply -f kubernetes/hpa.yaml
   ```

5. **Expose Application**
   ```bash
   kubectl apply -f kubernetes/ingress.yaml
   ```

6. **Deploy KServe (Optional)**
   Ensure KServe is installed on your cluster first.
   ```bash
   kubectl apply -f kserve/inference-service.yaml
   ```
