from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import os

app = Flask(__name__, template_folder='templates')

# Load the trained model
try:
    MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
    model = joblib.load(MODEL_PATH)
    print(f"✅ Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.get_json()
        if not data or 'features' not in data:
            return jsonify({'error': 'Missing features in request.'}), 400
        features = data['features']
        if not isinstance(features, list) or len(features) != 4:
            return jsonify({'error': 'Features must be a list of 4 numbers.'}), 400
        
        features_array = np.array(features, dtype=float).reshape(1, -1)
        prediction = model.predict(features_array)
        probabilities = model.predict_proba(features_array)
        confidence = np.max(probabilities)
        
        return jsonify({
            'prediction': int(prediction[0]),
            'confidence': float(confidence)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)