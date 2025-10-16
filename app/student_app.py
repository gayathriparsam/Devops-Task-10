from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import os

import os
app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

# Load the trained student performance model
try:
    MODEL_PATH = os.path.join(os.path.dirname(__file__), "student_model.pkl")
    model = joblib.load(MODEL_PATH)
    print(f"✅ Student Performance Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    print(f"❌ Error loading student model: {e}")
    model = None

@app.route('/')
def home():
    return render_template('student_index.html')

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'model_type': 'Student Performance Prediction'
    })

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Student Performance Model not loaded'}), 500
    
    try:
        data = request.get_json()
        if not data or 'features' not in data:
            return jsonify({'error': 'Missing features in request. Please provide study hours, attendance, assignments, and participation.'}), 400
        
        features = data['features']
        if not isinstance(features, list) or len(features) != 4:
            return jsonify({'error': 'Features must be a list of 4 numbers: [study_hours, attendance, assignments, participation]'}), 400
        
        # Validate feature ranges
        study_hours, attendance, assignments, participation = features
        if not (0 <= study_hours <= 40):
            return jsonify({'error': 'Study hours must be between 0 and 40'}), 400
        if not (0 <= attendance <= 100):
            return jsonify({'error': 'Attendance must be between 0 and 100'}), 400
        if not (0 <= assignments <= 100):
            return jsonify({'error': 'Assignments must be between 0 and 100'}), 400
        if not (1 <= participation <= 10):
            return jsonify({'error': 'Participation must be between 1 and 10'}), 400
        
        features_array = np.array(features, dtype=float).reshape(1, -1)
        prediction = model.predict(features_array)
        probabilities = model.predict_proba(features_array)
        confidence = np.max(probabilities)
        
        # Map prediction to grade
        grade_mapping = {0: "A (Excellent)", 1: "B/C (Average)", 2: "D/F (Needs Support)"}
        predicted_grade = grade_mapping.get(prediction[0], f"Unknown Grade ({prediction[0]})")
        
        return jsonify({
            'prediction': int(prediction[0]),
            'grade': predicted_grade,
            'confidence': float(confidence),
            'features': {
                'study_hours': study_hours,
                'attendance': attendance,
                'assignments': assignments,
                'participation': participation
            }
        })
    except ValueError as ve:
        return jsonify({'error': f'Invalid input values: {str(ve)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/explain', methods=['POST'])
def explain():
    """Provide explanation for the prediction"""
    if model is None:
        return jsonify({'error': 'Student Performance Model not loaded'}), 500
    
    try:
        data = request.get_json()
        if not data or 'features' not in data:
            return jsonify({'error': 'Missing features in request'}), 400
        
        features = data['features']
        if not isinstance(features, list) or len(features) != 4:
            return jsonify({'error': 'Features must be a list of 4 numbers'}), 400
        
        study_hours, attendance, assignments, participation = features
        
        # Calculate weighted score for explanation
        study_weight = (study_hours/40) * 0.3
        attend_weight = (attendance/100) * 0.3
        assign_weight = (assignments/100) * 0.3
        part_weight = (participation/10) * 0.1
        
        total_score = study_weight + attend_weight + assign_weight + part_weight
        
        explanation = {
            'weighted_factors': {
                'study_hours': round(study_weight, 3),
                'attendance': round(attend_weight, 3),
                'assignments': round(assign_weight, 3),
                'participation': round(part_weight, 3)
            },
            'total_score': round(total_score, 3),
            'interpretation': ''
        }
        
        if total_score >= 0.8:
            explanation['interpretation'] = "Strong performance across all areas. This student is likely to achieve an A grade."
        elif total_score >= 0.6:
            explanation['interpretation'] = "Moderate performance. This student is likely to achieve a B/C grade."
        else:
            explanation['interpretation'] = "Weak performance in multiple areas. This student may need additional support to improve."
        
        return jsonify(explanation)
    except Exception as e:
        return jsonify({'error': f'Explanation failed: {str(e)}'}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)