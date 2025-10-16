# Troubleshooting Guide

## Overview

This guide provides solutions to common issues you might encounter when running the MLOps pipeline.

## Common Issues and Solutions

### 1. Python Dependency Issues

**Problem**: `ModuleNotFoundError` when running Python scripts
**Solution**: 
```bash
pip install -r requirements.txt
```

**Problem**: Issues with gunicorn on Windows
**Solution**: Gunicorn is not supported on Windows. Use the Flask development server instead:
```bash
python app/app.py
```

### 2. Docker Issues

**Problem**: `docker: command not found`
**Solution**: Install Docker Desktop and ensure it's running

**Problem**: Permission denied when running Docker commands
**Solution**: Add your user to the docker group or run with sudo (Linux/macOS)

**Problem**: Docker build fails with "The command could not be located"
**Solution**: Restart your terminal or reload your shell configuration

### 3. Model Loading Issues

**Problem**: "Model not loaded" error in API
**Solution**: 
1. Ensure `model.pkl` exists in the [app/](file:///c%3A/Users/DELL/Downloads/MLops-mini/mlops-complete-project/app) directory
2. Run the training script: `python app/train_model.py`

**Problem**: Model loading fails with pickle error
**Solution**: The model file may be corrupted. Re-run the training script to regenerate it.

### 4. Flask API Issues

**Problem**: Flask app fails to start
**Solution**: 
1. Check that all dependencies are installed
2. Verify the model file exists
3. Check for syntax errors in [app/app.py](file:///c%3A/Users/DELL/Downloads/MLops-mini/mlops-complete-project/app/app.py)

**Problem**: "Address already in use" error
**Solution**: Change the port or stop the process using port 5000:
```bash
# On Linux/macOS
lsof -i :5000
kill -9 <PID>

# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### 5. Kubernetes Issues

**Problem**: `kubectl: command not found`
**Solution**: Install kubectl and ensure it's in your PATH

**Problem**: Minikube fails to start
**Solution**: 
1. Ensure Docker Desktop is running
2. Check Minikube installation
3. Try: `minikube delete` followed by `minikube start`

**Problem**: Pods stuck in "Pending" state
**Solution**: Check resource availability on your cluster nodes

**Problem**: Pods crashing or restarting frequently
**Solution**: Check pod logs for errors:
```bash
kubectl logs <pod-name>
kubectl describe pod <pod-name>
```

### 6. Web Interface Issues

**Problem**: Web page loads but predictions fail
**Solution**: 
1. Check browser console for JavaScript errors
2. Verify the API server is running
3. Check network tab for failed requests

**Problem**: Health status shows "Application is not healthy"
**Solution**: 
1. Check if the model loaded successfully
2. Verify the Flask app is running without errors

### 7. HPA (Horizontal Pod Autoscaler) Issues

**Problem**: HPA shows "unknown" for metrics
**Solution**: Ensure metrics-server is installed in your cluster:
```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
```

**Problem**: HPA not scaling despite high CPU usage
**Solution**: 
1. Check HPA configuration
2. Verify metrics-server is working
3. Ensure resource requests are set on pods

## Debugging Commands

### Python Debugging
```bash
# Check Python version
python --version

# Check installed packages
pip list

# Verify specific package installation
python -c "import flask; print(flask.__version__)"
```

### Docker Debugging
```bash
# Check Docker version
docker --version

# Check running containers
docker ps

# Check Docker logs
docker logs <container-id>

# Inspect container
docker inspect <container-id>
```

### Kubernetes Debugging
```bash
# Check cluster status
kubectl cluster-info

# Check pod status
kubectl get pods

# Check pod logs
kubectl logs <pod-name>

# Check pod details
kubectl describe pod <pod-name>

# Check HPA status
kubectl get hpa

# Check resource usage
kubectl top pods
```

## Environment Variables

Some issues may be related to environment variables. Ensure these are set correctly:

- `FLASK_ENV`: Should be `development` for local testing
- `FLASK_APP`: Should point to your Flask application

## Log Files

Check these log locations for more information:

1. **Flask logs**: Console output when running the Flask app
2. **Docker logs**: `docker logs <container-id>`
3. **Kubernetes logs**: `kubectl logs <pod-name>`
4. **System logs**: OS-specific application logs

## Performance Issues

### High Memory Usage
**Solution**: 
1. Check for memory leaks in the application
2. Adjust resource limits in Kubernetes deployment
3. Optimize model size if possible

### Slow Predictions
**Solution**: 
1. Profile the prediction code
2. Consider model optimization techniques
3. Check for network latency issues

## Network Issues

### Cannot Access Application
**Solution**: 
1. Check if the application is running
2. Verify port mappings
3. Check firewall settings
4. For Kubernetes, verify service configuration

### API Calls Failing
**Solution**: 
1. Check network connectivity
2. Verify CORS settings if applicable
3. Check for proxy or SSL issues

## Getting Help

If you're still experiencing issues:

1. Check the project documentation
2. Search for similar issues in community forums
3. Provide detailed information when asking for help:
   - Error messages
   - Steps to reproduce
   - Environment details (OS, Python version, etc.)
   - What you've already tried