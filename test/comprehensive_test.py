#!/usr/bin/env python3
"""
Comprehensive test to verify all components of the MLOps pipeline work together
"""

import sys
import os
import json
import numpy as np

def test_model_training():
    """Test that we can train a model"""
    print("🔍 Testing model training...")
    try:
        import app.train_model
        print("✅ Model training test passed")
        return True
    except Exception as e:
        print(f"❌ Model training test failed: {e}")
        return False

def test_model_loading():
    """Test that we can load the trained model"""
    print("🔍 Testing model loading...")
    try:
        import joblib
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'model.pkl')
        model = joblib.load(model_path)
        print("✅ Model loading test passed")
        return True
    except Exception as e:
        print(f"❌ Model loading test failed: {e}")
        return False

def test_model_prediction():
    """Test that we can make predictions with the model"""
    print("🔍 Testing model prediction...")
    try:
        import joblib
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'model.pkl')
        model = joblib.load(model_path)
        
        # Make a prediction with sample data
        sample_data = np.array([[0.1, 0.2, 0.3, 0.4]])
        prediction = model.predict(sample_data)
        probabilities = model.predict_proba(sample_data)
        
        print(f"✅ Prediction test passed - Predicted class: {prediction[0]}")
        print(f"   Confidence: {np.max(probabilities):.4f}")
        return True
    except Exception as e:
        print(f"❌ Prediction test failed: {e}")
        return False

def test_flask_app_import():
    """Test that we can import the Flask app"""
    print("🔍 Testing Flask app import...")
    try:
        import app.app
        print("✅ Flask app import test passed")
        return True
    except Exception as e:
        print(f"❌ Flask app import test failed: {e}")
        return False

def test_health_endpoint():
    """Test the health endpoint logic"""
    print("🔍 Testing health endpoint logic...")
    try:
        import app.app
        with app.app.app.test_client() as client:
            response = client.get('/health')
            data = json.loads(response.data)
            
            if response.status_code == 200 and 'status' in data:
                print("✅ Health endpoint test passed")
                return True
            else:
                print(f"❌ Health endpoint test failed - Unexpected response: {data}")
                return False
    except Exception as e:
        print(f"❌ Health endpoint test failed: {e}")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint logic"""
    print("🔍 Testing prediction endpoint logic...")
    try:
        import app.app
        with app.app.app.test_client() as client:
            test_data = {
                'features': [0.1, 0.2, 0.3, 0.4]
            }
            response = client.post('/predict', 
                                 json=test_data,
                                 content_type='application/json')
            
            if response.status_code == 200:
                data = json.loads(response.data)
                if 'prediction' in data and 'confidence' in data:
                    print(f"✅ Prediction endpoint test passed - Prediction: {data['prediction']}")
                    return True
            
            print(f"❌ Prediction endpoint test failed - Status: {response.status_code}, Data: {response.data}")
            return False
    except Exception as e:
        print(f"❌ Prediction endpoint test failed: {e}")
        return False

def main():
    print("🧪 Running Comprehensive MLOps Pipeline Tests...\n")
    
    tests = [
        test_model_training,
        test_model_loading,
        test_model_prediction,
        test_flask_app_import,
        test_health_endpoint,
        test_prediction_endpoint
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()  # Add spacing between tests
    
    print("="*50)
    print(f"🏁 TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! Your MLOps pipeline is working correctly.")
        return True
    else:
        print("⚠️  SOME TESTS FAILED! Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)