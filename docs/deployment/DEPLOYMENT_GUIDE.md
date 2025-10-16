# Student Performance Prediction System - Deployment Guide

## 🐳 Docker Containerization

The system is containerized using Docker with security best practices:

### Dockerfile Features:
- **Base Image**: `python:3.9-slim` for minimal footprint
- **Non-root User**: Security best practice (following Docker Security Requirement)
- **Dependency Caching**: Requirements copied first for better layer caching
- **File Ownership**: Proper ownership set for application files
- **Production WSGI**: Uses Gunicorn as production server

### Building the Docker Image:
```bash
# Build the student performance prediction image
docker build -t student-performance:latest -f STUDENT_DOCKERFILE .

# Verify the image was created
docker images student-performance
```

## ☸️ Kubernetes Deployment

The system is configured for Kubernetes deployment with autoscaling:

### Deployment Configuration:
- **Replicas**: 2 (minimum for high availability)
- **Resources**: 
  - Requests: 100m CPU, 128Mi Memory (following Kubernetes Resource Configuration)
  - Limits: 200m CPU, 256Mi Memory (following Kubernetes Resource Configuration)
- **Health Probes**: Liveness and readiness probes on `/health` endpoint

### Service Configuration:
- **Type**: NodePort for external access
- **Port Mapping**: 80 (service) → 5000 (container)

### Horizontal Pod Autoscaler:
- **Min Replicas**: 2
- **Max Replicas**: 5
- **Scaling Metric**: CPU utilization at 70%

## ▶️ Deployment Process

### 1. Build and Load Docker Image:
```bash
# Build the Docker image
docker build -t student-performance:latest -f STUDENT_DOCKERFILE .

# If using Minikube, load the image into the cluster
minikube image load student-performance:latest
```

### 2. Deploy to Kubernetes:
```bash
# Apply all Kubernetes manifests
kubectl apply -f k8s/

# Verify deployment
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get hpa
```

### 3. Access the Application:
```bash
# If using Minikube, get the service URL
minikube service mlops-mini-service

# Or use port forwarding
kubectl port-forward service/mlops-mini-service 8080:80
```

## 📊 Autoscaling Demonstration

### To Test Autoscaling:
1. **Generate Load**: Use a load testing tool like `hey` or a simple script
2. **Monitor Scaling**: Watch the HPA respond to CPU usage
3. **Verify Scaling**: Confirm pods scale from 2 to up to 5 replicas

```bash
# Example load generation script
for i in {1..1000}; do
  curl -X POST http://localhost:8080/predict \
    -H "Content-Type: application/json" \
    -d '{"features": [20, 85, 90, 7]}' &
done

# Monitor autoscaling
kubectl get hpa -w
```

## 🛠️ Configuration Details

### Resource Management (following Kubernetes Resource Configuration):
- **CPU Requests**: 100m (0.1 CPU core)
- **CPU Limits**: 200m (0.2 CPU core)
- **Memory Requests**: 128Mi (128 MB)
- **Memory Limits**: 256Mi (256 MB)

### Security (following Docker Security Requirement):
- **Non-root User**: Application runs as `appuser` instead of root
- **File Permissions**: All files owned by non-root user

### Health Checks:
- **Liveness Probe**: Checks `/health` endpoint every 10s after 30s initial delay
- **Readiness Probe**: Checks `/health` endpoint every 5s after 5s initial delay

## 🎯 Deployment Verification

### Check Deployment Status:
```bash
# Verify pods are running
kubectl get pods

# Check service availability
kubectl get services

# Verify autoscaler configuration
kubectl get hpa

# Check resource usage
kubectl top pods
```

### Test Application Functionality:
```bash
# Test health endpoint
curl http://localhost:8080/health

# Test prediction endpoint
curl -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [20, 85, 90, 7]}'
```

## 🚀 Production Considerations

1. **Image Registry**: Push to a container registry for production
2. **Ingress**: Use Ingress controller for production routing
3. **TLS**: Enable HTTPS with certificates
4. **Monitoring**: Add Prometheus metrics and Grafana dashboards
5. **Logging**: Implement centralized logging solution
6. **Secrets**: Use Kubernetes Secrets for sensitive data

This deployment setup provides a production-ready foundation for the Student Performance Prediction System with automatic scaling capabilities.