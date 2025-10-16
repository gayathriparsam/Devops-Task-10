# Testing

## Overview

This document describes how to test the various components of the MLOps pipeline to ensure everything is working correctly.

## Prerequisites

Before running tests, ensure you have:

1. Python 3.9+ installed
2. Required Python packages installed (`pip install -r requirements.txt`)
3. Docker installed (for container testing)
4. Kubernetes cluster available (for Kubernetes testing)

## Local Testing

### 1. Model Training Test

Test the model training script:

```bash
cd app
python train_model.py
```

Expected output:
- Model trained and saved confirmation
- Model accuracy score
- Sample prediction probabilities

### 2. API Server Test

Test the Flask API server:

```bash
python app/app.py
```

Then test the endpoints:

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test prediction endpoint
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.1, 0.2, 0.3, 0.4]}'

# Access web interface
# Open browser at http://localhost:5000
```

### 3. Python Test Script

Run the provided test script:

```bash
python test_app.py
```

Expected output:
- Successful import of app module
- Successful import of train_model module
- Confirmation message

## Docker Testing

### 1. Build Docker Image

```bash
docker build -t mlops-mini:latest .
```

### 2. Run Docker Container

```bash
docker run -p 5000:5000 mlops-mini:latest
```

### 3. Test Dockerized Application

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test prediction endpoint
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.1, 0.2, 0.3, 0.4]}'
```

## Kubernetes Testing

### 1. Deploy to Kubernetes

```bash
# Start Minikube
minikube start

# Build and load image
docker build -t mlops-mini:latest .
minikube image load mlops-mini:latest

# Apply manifests
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
```

### 2. Verify Deployment

```bash
# Check pods
kubectl get pods

# Check services
kubectl get svc

# Check HPA
kubectl get hpa
```

### 3. Test Kubernetes Deployment

```bash
# Access via Minikube service
minikube service mlops-mini-service

# Or use port forwarding
kubectl port-forward svc/mlops-mini-service 9000:80
```

## Automated Testing

### Unit Tests

Create unit tests for critical components:

1. Model loading functionality
2. Prediction accuracy
3. API endpoint responses
4. Error handling

### Integration Tests

Test the complete workflow:

1. Model training and saving
2. API server startup
3. End-to-end prediction flow
4. Health check functionality

## Common Issues and Solutions

### 1. Module Import Errors

**Issue**: `ModuleNotFoundError` when running scripts
**Solution**: Ensure you're in the correct directory and have installed dependencies

### 2. Port Conflicts

**Issue**: Port 5000 already in use
**Solution**: Change the port in the Flask app or stop the conflicting process

### 3. Docker Build Failures

**Issue**: Docker build fails with permission errors
**Solution**: Ensure Docker daemon is running and you have proper permissions

### 4. Kubernetes Deployment Issues

**Issue**: Pods fail to start or crash
**Solution**: Check pod logs with `kubectl logs <pod-name>`

## Performance Testing

### Load Testing

Use tools like `wrk` or `k6` to test the application under load:

```bash
# Example with wrk
wrk -t4 -c100 -d30s http://localhost:5000/health
```

### Autoscaling Test

Generate load to trigger autoscaling:

```bash
# Simple load generation script
for i in {1..1000}; do
  curl -X POST http://localhost:5000/predict \
    -H "Content-Type: application/json" \
    -d '{"features": [0.1, 0.2, 0.3, 0.4]}' &
done
```

Monitor HPA during load:
```bash
kubectl get hpa -w
```