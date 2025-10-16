# Project Overview

This is a complete MLOps pipeline that demonstrates how to train a machine learning model, serve it via a REST API, containerize it with Docker, and deploy it to Kubernetes.

## Key Components

1. **Machine Learning Model**: A LogisticRegression model trained on synthetic classification data
2. **Flask API**: A REST API server that serves predictions and provides a web interface
3. **Docker Containerization**: A Docker image for packaging the application
4. **Kubernetes Deployment**: Kubernetes manifests for deploying the application with autoscaling

## Project Structure

```
.
├── app/
│   ├── train_model.py      # Model training with synthetic data
│   ├── app.py              # Flask API with health check and web UI
│   ├── model.pkl           # Trained model file
│   └── templates/          # HTML templates
│       └── index.html      # Web interface
├── k8s/                    # Kubernetes manifests
│   ├── deployment.yaml     # Deployment with probes and resources
│   ├── service.yaml        # NodePort service
│   └── hpa.yaml            # Horizontal Pod Autoscaler
├── docs/                   # Documentation files
├── Dockerfile              # Docker image definition
├── requirements.txt        # Python dependencies
└── README.md               # Main documentation
```

## Features

- **Model**: LogisticRegression trained on synthetic classification data
- **API**: Flask with health check and prediction endpoints
- **Web UI**: Simple HTML interface for making predictions
- **Containerization**: Docker with non-root user and gunicorn
- **Orchestration**: Kubernetes deployment with probes and autoscaling
- **Security**: Non-root user in Docker container