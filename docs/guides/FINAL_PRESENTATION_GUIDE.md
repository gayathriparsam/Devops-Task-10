# 🎓 Student Performance Prediction System - MLOps Deployment

## 🎯 Project Overview

This system predicts student academic performance based on four key factors:
- **Study Hours**: Weekly study time (0-40 hours)
- **Attendance**: Class attendance percentage (0-100%)
- **Assignments**: Assignment completion rate (0-100%)
- **Participation**: Classroom participation level (1-10 scale)

Predictions are categorized as:
- **A (Excellent)**: Strong academic performance
- **B/C (Average)**: Moderate academic performance
- **D/F (Needs Support)**: Requires additional assistance

## 🚀 Docker & Kubernetes Deployment

### Docker Containerization
We've containerized the application using a secure multi-stage Dockerfile:
- **Base Stage**: Uses Python 3.9 slim image for minimal footprint
- **Dependencies**: Installs only required packages from requirements.txt
- **Security**: Runs as non-root user (UID 1000) for enhanced security
- **Optimization**: Copies only necessary files to reduce image size

### Kubernetes Orchestration
Deployed to Minikube with production-ready configurations:

#### Deployment Configuration
- **Replicas**: 2 initial pods for high availability
- **Resources**: 
  - Requests: 100m CPU, 128Mi Memory
  - Limits: 200m CPU, 256Mi Memory
- **Health Checks**:
  - Liveness Probe: Monitors `/health` endpoint every 10s
  - Readiness Probe: Ensures pod readiness every 5s

#### Service Configuration
- **Type**: NodePort for external accessibility
- **Port Mapping**: Internal port 5000 mapped to external port 32264

#### Horizontal Pod Autoscaler (HPA)
- **Scaling Range**: 2 to 5 pods
- **Trigger**: CPU utilization at 70%
- **Response**: Automatic scaling based on load

## 📊 Live Demo Components

### 1. Running Infrastructure
```
PODS: 2/2 Running
SERVICES: 1 NodePort service
DEPLOYMENT: Healthy with 2 replicas
HPA: Configured and monitoring
```

### 2. API Endpoints
- **Health Check**: `GET /health`
- **Prediction**: `POST /predict` with JSON payload
- **Explanation**: `POST /explain` for feature importance

### 3. Sample Request/Response
```json
// Request
POST /predict
{
  "features": [35, 95, 95, 9]
}

// Response
{
  "prediction": 0,
  "grade": "A (Excellent)",
  "confidence": 0.993,
  "features": {
    "study_hours": 35,
    "attendance": 95,
    "assignments": 95,
    "participation": 9
  }
}
```

## 🛠️ Hands-On Commands for Demonstration

### Check Deployment Status
```bash
kubectl get pods                    # View running pods
kubectl get services               # View service configuration
kubectl get deployment             # View deployment status
kubectl get hpa                    # View autoscaler status
```

### Test Application Functionality
```bash
# Port forward to access service locally
kubectl port-forward service/student-performance-service 8081:80

# Test health endpoint
curl http://localhost:8081/health

# Test prediction endpoint
curl -X POST http://localhost:8081/predict \
  -H "Content-Type: application/json" \
  -d "{\"features\":[35,95,95,9]}"
```

### Demonstrate Autoscaling
Run the load test script to generate traffic and observe autoscaling:
```bash
python demo_autoscaling.py
```

In another terminal, monitor the HPA:
```bash
kubectl get hpa -w
```

Watch as the replica count increases from 2 to 5 under load!

## 🏆 Key Learning Outcomes

1. **MLOps Pipeline**: Complete workflow from model training to production deployment
2. **Containerization**: Docker best practices for security and efficiency
3. **Orchestration**: Kubernetes deployment with resource management
4. **Observability**: Health checks and monitoring capabilities
5. **Scalability**: Automatic horizontal scaling based on demand
6. **Reliability**: High availability through multiple replicas

## 🎯 Presentation Tips

1. **Start Simple**: Show the 2 running pods first
2. **Demonstrate Functionality**: Make a prediction request to show it works
3. **Explain Components**: Walk through each Kubernetes resource
4. **Show Scalability**: Run the load test and watch pods scale
5. **Highlight Benefits**: Emphasize reliability, scalability, and monitoring

This deployment showcases a production-ready MLOps system that you can confidently present to your professor!