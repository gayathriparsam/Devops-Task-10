#!/usr/bin/env python3
"""
Comprehensive test for the Student Performance Prediction System
"""

import sys
import os
import json
import numpy as np

def test_model_training():
    """Test that we can train the student model"""
    print("🔍 Testing student model training...")
    try:
        import app.train_student_model
        print("✅ Student model training test passed")
        return True
    except Exception as e:
        print(f"❌ Student model training test failed: {e}")
        return False

def test_model_loading():
    """Test that we can load the trained student model"""
    print("🔍 Testing student model loading...")
    try:
        import joblib
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'student_model.pkl')
        model = joblib.load(model_path)
        print("✅ Student model loading test passed")
        return True
    except Exception as e:
        print(f"❌ Student model loading test failed: {e}")
        return False

def test_model_prediction():
    """Test that we can make predictions with the student model"""
    print("🔍 Testing student model prediction...")
    try:
        import joblib
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'student_model.pkl')
        model = joblib.load(model_path)
        
        # Test with a sample student
        sample_student = np.array([[20, 85, 90, 7]])  # Good student
        prediction = model.predict(sample_student)
        probabilities = model.predict_proba(sample_student)
        
        print(f"✅ Student prediction test passed - Predicted grade: {prediction[0]}")
        print(f"   Confidence: {np.max(probabilities):.4f}")
        return True
    except Exception as e:
        print(f"❌ Student prediction test failed: {e}")
        return False

def test_flask_app_import():
    """Test that we can import the student Flask app"""
    print("🔍 Testing student Flask app import...")
    try:
        import app.student_app
        print("✅ Student Flask app import test passed")
        return True
    except Exception as e:
        print(f"❌ Student Flask app import test failed: {e}")
        return False

def test_health_endpoint():
    """Test the health endpoint logic"""
    print("🔍 Testing health endpoint logic...")
    try:
        import app.student_app
        with app.student_app.app.test_client() as client:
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
        import app.student_app
        with app.student_app.app.test_client() as client:
            test_data = {
                'features': [20, 85, 90, 7]  # Good student metrics
            }
            response = client.post('/predict', 
                                 json=test_data,
                                 content_type='application/json')
            
            if response.status_code == 200:
                data = json.loads(response.data)
                if 'prediction' in data and 'grade' in data:
                    print(f"✅ Prediction endpoint test passed - Predicted grade: {data['grade']}")
                    return True
            
            print(f"❌ Prediction endpoint test failed - Status: {response.status_code}, Data: {response.data}")
            return False
    except Exception as e:
        print(f"❌ Prediction endpoint test failed: {e}")
        return False

def test_explanation_endpoint():
    """Test the explanation endpoint logic"""
    print("🔍 Testing explanation endpoint logic...")
    try:
        import app.student_app
        with app.student_app.app.test_client() as client:
            test_data = {
                'features': [20, 85, 90, 7]  # Good student metrics
            }
            response = client.post('/explain', 
                                 json=test_data,
                                 content_type='application/json')
            
            if response.status_code == 200:
                data = json.loads(response.data)
                if 'interpretation' in data and 'total_score' in data:
                    print(f"✅ Explanation endpoint test passed - Total score: {data['total_score']}")
                    return True
            
            print(f"❌ Explanation endpoint test failed - Status: {response.status_code}, Data: {response.data}")
            return False
    except Exception as e:
        print(f"❌ Explanation endpoint test failed: {e}")
        return False

def main():
    print("🎓 Running Comprehensive Student Performance Prediction System Tests...\n")
    
    tests = [
        test_model_training,
        test_model_loading,
        test_model_prediction,
        test_flask_app_import,
        test_health_endpoint,
        test_prediction_endpoint,
        test_explanation_endpoint
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()  # Add spacing between tests
    
    print("="*60)
    print(f"🏁 STUDENT SYSTEM TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Your Student Performance Prediction System is working correctly.")
        print("\n🚀 Ready for demonstration to your professor!")
        return True
    else:
        print("\n⚠️  SOME TESTS FAILED! Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)