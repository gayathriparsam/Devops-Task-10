# Student Performance Prediction System

## 🎓 Real-World Problem Statement

Educational institutions struggle to identify students who might be at risk of performing poorly, making it difficult to provide timely interventions. This system uses machine learning to predict student academic performance based on key behavioral indicators, enabling educators to:

- Identify at-risk students early
- Allocate resources more effectively
- Provide targeted interventions
- Track student progress over time

## 🚀 Key Features

- **Predictive Modeling**: LogisticRegression model trained on realistic student data
- **Educator-Friendly Interface**: Intuitive web UI designed for educational use
- **Detailed Explanations**: Understand why a prediction was made
- **Confidence Scoring**: Know how reliable each prediction is
- **MLOps Pipeline**: Containerized deployment with Kubernetes support

## 📊 Prediction Model

The system predicts one of three performance categories based on four key student metrics:

1. **Study Hours per Week** (0-40 hours)
2. **Attendance Rate** (0-100%)
3. **Assignment Completion** (0-100%)
4. **Participation Score** (1-10 scale)

**Predictions**:
- **Grade A** (Excellent Student)
- **Grade B/C** (Average Student)
- **Grade D/F** (Needs Support)

## 🛠️ Setup Instructions

### 1. Train the Student Performance Model
```bash
cd app
python train_student_model.py
```

### 2. Run Flask Application
```bash
python app/student_app.py
```

### 3. Access the Web Interface
Open your browser to `http://localhost:5000`

### 4. Make Predictions
Enter student metrics in the web form to get performance predictions.

## 🧪 API Endpoints

- `GET /` - Student performance prediction web interface
- `GET /health` - System health check
- `POST /predict` - Prediction endpoint accepting JSON with student metrics
- `POST /explain` - Detailed explanation of prediction factors

### Example API Usage
```bash
# Predict performance for a student
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [20, 85, 90, 7]}'

# Get detailed explanation
curl -X POST http://localhost:5000/explain \
  -H "Content-Type: application/json" \
  -d '{"features": [20, 85, 90, 7]}'
```

## 📁 Project Structure

```
app/
├── train_student_model.py     # Student performance model training
├── student_app.py             # Flask API for student predictions
├── student_model.pkl          # Trained student model
└── templates/
    └── student_index.html     # Educator web interface
```

## 🎯 Educational Impact

This system helps educators:
- **Identify at-risk students early** before they fall too far behind
- **Allocate resources effectively** by focusing on students who need the most support
- **Provide targeted interventions** based on specific areas of weakness
- **Track student progress** over time with consistent metrics
- **Make data-driven decisions** about educational strategies

## 🔧 Technical Implementation

- **Machine Learning**: LogisticRegression for classification
- **Web Framework**: Flask for API and web interface
- **Containerization**: Docker for consistent deployment
- **Orchestration**: Kubernetes for scalable deployment
- **Monitoring**: Health checks and performance metrics

## 📈 Model Performance

The model achieves high accuracy on test data by learning realistic patterns in student behavior. It provides confidence scores to help educators understand the reliability of each prediction.

## 🔄 MLOps Pipeline

This system follows modern MLOps practices:
- Model versioning and tracking
- Containerized deployment
- Kubernetes orchestration
- Health monitoring
- Scalable architecture

---

**Ready to help educators improve student outcomes!** 🎓