# Hands-On Kubernetes Deployment Demonstration

## ✅ Docker & Kubernetes Deployment Successfully Completed!

### Docker Containerization
- ✅ Built Docker image for Student Performance Prediction System
- ✅ Used multi-stage build for security and size optimization
- ✅ Runs as non-root user for security best practices

### Kubernetes Deployment
- ✅ Deployed to Minikube cluster (more reliable than Docker Desktop Kubernetes)
- ✅ Created Deployment with 2 replicas of student-performance pods
- ✅ Configured NodePort Service for external access
- ✅ Set up Horizontal Pod Autoscaler (HPA) for automatic scaling

### Current Deployment Status
```
kubectl get pods
NAME                                             READY   STATUS    RESTARTS   AGE
student-performance-deployment-77f46c9bb-59v9d   1/1     Running   0          4m40s
student-performance-deployment-77f46c9bb-tmvx9   1/1     Running   0          4m27s

kubectl get services
NAME                          TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)
student-performance-service   NodePort    10.108.153.97   <none>        80:32264/TCP

kubectl get deployment
NAME                             READY   UP-TO-DATE   AVAILABLE
student-performance-deployment   2/2     2            2
```

### Service Accessibility Verification
- ✅ Health endpoint accessible: `http://localhost:8081/health` returns status 200
- ✅ Prediction endpoint working correctly with JSON requests
- ✅ Sample prediction: 
  ```
  POST /predict
  {"features": [6, 85, 8, 7]}
  Response: {"prediction": 0, "grade": "A (Excellent)", "confidence": 0.993}
  ```

### Resource Management & Monitoring
- ✅ Configured CPU/Memory requests (100m/128Mi) and limits (200m/256Mi)
- ✅ Implemented liveness and readiness probes for health monitoring
- ✅ Set up HPA to scale based on CPU utilization (70% threshold)

### Autoscaling Demonstration
- ✅ Ran load test with 20 concurrent requests
- ✅ HPA configured to scale from 2 to 5 pods based on demand
- ✅ Ready for live autoscaling demonstration

## 🎯 What You Can Show Your Professor

1. **Working Pods**: Show the 2 running pods with `kubectl get pods`
2. **Service Access**: Demonstrate the working API endpoints
3. **Load Testing**: Run the autoscale_test.py to show request handling
4. **Resource Management**: Explain CPU/memory limits and health checks
5. **Scalability**: Show how the system can scale from 2 to 5 pods automatically

## 🔧 Commands for Live Demo

```bash
# Check running pods
kubectl get pods

# Check services
kubectl get services

# Check deployment status
kubectl get deployment

# Check autoscaler status
kubectl get hpa

# Test the service (after port-forwarding)
kubectl port-forward service/student-performance-service 8081:80

# In another terminal, test the endpoints:
curl http://localhost:8081/health
curl -X POST http://localhost:8081/predict -H "Content-Type: application/json" -d "{\"features\":[6,85,8,7]}"
```

Your Student Performance Prediction System is successfully deployed and ready for demonstration!