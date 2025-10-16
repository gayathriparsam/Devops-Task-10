# 🎓 Student Performance Prediction System

A complete MLOps pipeline for predicting student academic performance based on study habits, deployed with Docker and Kubernetes.

## 🚀 Quick Start with Automation Scripts

### 🔁 Automatic Startup
Use the provided batch files to automatically start and stop the entire system:

1. **Start Everything**: Double-click `START_SYSTEM.bat`
   - Checks Kubernetes status
   - Ensures deployment is running
   - Sets up port forwarding
   - Verifies system health

2. **Stop Everything**: Double-click `STOP_SYSTEM.bat`
   - Stops port forwarding
   - Cleans up background processes
   - Preserves deployment and data

## 📁 Clean Project Structure

```
.
├── app/                        # Application source code
│   ├── train_student_model.py  # Model training with student data
│   ├── student_app.py          # Flask API with health check and web UI
│   ├── student_model.pkl       # Trained model file
│   └── templates/              # HTML templates
│       └── student_index.html  # Web interface
├── docs/                       # Organized documentation
│   ├── deployment/             # Deployment guides and configurations
│   ├── guides/                 # Usage guides and tutorials
│   └── technical/              # Technical documentation
├── k8s/                        # Kubernetes manifests
│   ├── deployment.yaml         # Deployment with probes and resources
│   ├── service.yaml            # NodePort service
│   └── hpa.yaml                # Horizontal Pod Autoscaler
├── test/                       # Test scripts and verification tools
├── Dockerfile                  # Docker image definition
├── requirements.txt            # Python dependencies
├── START_SYSTEM.bat            # 🔄 Automatic startup script
├── STOP_SYSTEM.bat             # 🛑 Automatic shutdown script
└── README.md                   # This file
```

## 🎯 Key Features

- **Real-world Problem**: Predicts student performance (A/B/C/D/F grades) based on study habits
- **Machine Learning**: LogisticRegression model trained on educational data
- **API**: Flask with health check and prediction endpoints
- **Web UI**: Educator-friendly interface for making predictions
- **Containerization**: Docker with security best practices
- **Orchestration**: Kubernetes deployment with autoscaling
- **Monitoring**: Health checks and resource management

## 🧪 API Endpoints

Once the system is running (via START_SYSTEM.bat), access these endpoints:

- `GET /` - Web UI for making predictions
- `GET /health` - Health check endpoint
- `POST /predict` - Prediction endpoint accepting JSON with "features" array
- `POST /explain` - Feature importance explanation endpoint

## 🖥️ Usage Instructions

### After Restarting Your Laptop:
1. Double-click `START_SYSTEM.bat`
2. Wait for the script to complete (takes about 10-15 seconds)
3. Access the system at:
   - Web Interface: http://localhost:8081/
   - Health Check: http://localhost:8081/health
   - API: http://localhost:8081/predict

### When Finished:
1. Double-click `STOP_SYSTEM.bat` to cleanly shut down
2. All your data and deployment will be preserved

## 📚 Documentation

All documentation has been organized into logical categories in the [docs/](docs/) directory for easy navigation.

---

**Ready for your professor's demonstration!** 🎓