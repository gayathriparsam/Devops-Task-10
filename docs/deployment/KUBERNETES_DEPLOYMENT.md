# Kubernetes Deployment

## Overview

The application can be deployed to a Kubernetes cluster using the provided manifests. The deployment includes proper resource management, health checks, and autoscaling capabilities.

## Kubernetes Manifests

### 1. Deployment (`k8s/deployment.yaml`)

The deployment configuration includes:

- **Replicas**: 2 pods for high availability
- **Container Image**: `mlops-mini:latest`
- **Resource Requests**: 100m CPU, 128Mi memory
- **Resource Limits**: 200m CPU, 256Mi memory
- **Health Checks**: 
  - Liveness probe on `/health` endpoint
  - Readiness probe on `/health` endpoint

### 2. Service (`k8s/service.yaml`)

The service configuration includes:

- **Type**: NodePort for external access
- **Port Mapping**: Port 80 (service) to 5000 (container)
- **Selector**: Matches pods with label `app: mlops-mini`

### 3. Horizontal Pod Autoscaler (`k8s/hpa.yaml`)

The HPA configuration includes:

- **Scale Target**: The deployment
- **Min Replicas**: 2
- **Max Replicas**: 5
- **Metrics**: CPU utilization target of 70%

## Deployment Steps

1. **Start Minikube** (if using local cluster):
   ```bash
   minikube start
   ```

2. **Build and Load Docker Image**:
   ```bash
   docker build -t mlops-mini:latest .
   minikube image load mlops-mini:latest
   ```

3. **Apply Kubernetes Manifests**:
   ```bash
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   kubectl apply -f k8s/hpa.yaml
   ```

4. **Verify Deployment**:
   ```bash
   kubectl get pods
   kubectl get svc
   kubectl get hpa
   ```

## Accessing the Application

### Using Minikube Service
```bash
minikube service mlops-mini-service
```

### Using Port Forwarding
```bash
kubectl port-forward svc/mlops-mini-service 9000:80
```
Then access the application at `http://localhost:9000`.

## Resource Management

The deployment includes proper resource management:

- **Requests**: Guarantee minimum resources for stable scheduling
- **Limits**: Prevent resource exhaustion and protect nodes
- **CPU**: 100m request, 200m limit
- **Memory**: 128Mi request, 256Mi limit

## Health Checks

The deployment includes both liveness and readiness probes:

- **Liveness Probe**: Checks if the application is running correctly
  - Initial delay: 30 seconds
  - Period: 10 seconds
- **Readiness Probe**: Checks if the application is ready to serve traffic
  - Initial delay: 5 seconds
  - Period: 5 seconds

## Autoscaling

The Horizontal Pod Autoscaler automatically adjusts the number of pods based on CPU utilization:

- **Minimum Pods**: 2
- **Maximum Pods**: 5
- **Target CPU Utilization**: 70%