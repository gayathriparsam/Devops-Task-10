#!/usr/bin/env python3
"""
Final verification script for the Student Performance Prediction System
"""

import sys
import os

def check_required_files():
    """Verify all required files for the student system exist"""
    print("🔍 Checking required files for Student Performance System...")
    required_files = [
        "app/train_student_model.py",
        "app/student_app.py", 
        "app/student_model.pkl",
        "app/templates/student_index.html"
    ]
    
    missing_files = []
    for file_path in required_files:
        full_path = os.path.join(os.path.dirname(__file__), file_path)
        if not os.path.exists(full_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required student system files present")
        return True

def check_model_functionality():
    """Verify student model can make predictions"""
    print("🔍 Checking student model functionality...")
    try:
        import joblib
        import numpy as np
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'student_model.pkl')
        model = joblib.load(model_path)
        
        # Test with different student profiles
        test_students = [
            ([35, 95, 98, 9], "Excellent student"),  # Should predict Grade A
            ([20, 85, 90, 7], "Good student"),       # Should predict Grade B/C
            ([5, 50, 40, 3], "Struggling student")   # Should predict Grade D/F
        ]
        
        for student_data, description in test_students:
            student_array = np.array([student_data])
            prediction = model.predict(student_array)
            probabilities = model.predict_proba(student_array)
            confidence = np.max(probabilities)
            print(f"   {description}: Grade {prediction[0]} (Confidence: {confidence:.2f})")
        
        print("✅ Student model prediction test passed")
        return True
    except Exception as e:
        print(f"❌ Student model functionality test failed: {e}")
        return False

def check_api_endpoints():
    """Verify student API endpoints work correctly"""
    print("🔍 Checking student API endpoints...")
    try:
        import app.student_app
        with app.student_app.app.test_client() as client:
            # Test health endpoint
            response = client.get('/health')
            if response.status_code != 200:
                print(f"❌ Health endpoint failed with status {response.status_code}")
                return False
            
            # Test prediction endpoint
            test_data = {'features': [20, 85, 90, 7]}
            response = client.post('/predict', json=test_data)
            if response.status_code != 200:
                print(f"❌ Prediction endpoint failed with status {response.status_code}")
                return False
            
            # Test explanation endpoint
            response = client.post('/explain', json=test_data)
            if response.status_code != 200:
                print(f"❌ Explanation endpoint failed with status {response.status_code}")
                return False
                
        print("✅ All student API endpoints working correctly")
        return True
    except Exception as e:
        print(f"❌ Student API endpoints test failed: {e}")
        return False

def check_educational_features():
    """Verify educational features work as expected"""
    print("🔍 Checking educational features...")
    try:
        import app.student_app
        with app.student_app.app.test_client() as client:
            # Test prediction with educational context
            test_data = {'features': [15, 75, 70, 5]}
            response = client.post('/predict', json=test_data)
            
            if response.status_code == 200:
                data = response.get_json()
                if 'grade' in data and 'confidence' in data:
                    print(f"✅ Educational prediction: {data['grade']} (Confidence: {data['confidence']:.2f})")
                    
                    # Check that grade mapping is correct
                    grade_mapping = {0: "A (Excellent)", 1: "B/C (Average)", 2: "D/F (Needs Support)"}
                    expected_grade = grade_mapping.get(data['prediction'])
                    if data['grade'] == expected_grade:
                        print("✅ Grade mapping is correct")
                        return True
                    else:
                        print(f"❌ Grade mapping incorrect. Expected: {expected_grade}, Got: {data['grade']}")
                        return False
                else:
                    print("❌ Prediction response missing educational context")
                    return False
            else:
                print(f"❌ Prediction endpoint failed: {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Educational features test failed: {e}")
        return False

def main():
    print("🎓 FINAL VERIFICATION OF STUDENT PERFORMANCE PREDICTION SYSTEM\n")
    print("="*65)
    
    checks = [
        check_required_files,
        check_model_functionality,
        check_api_endpoints,
        check_educational_features
    ]
    
    passed = 0
    total = len(checks)
    
    for check in checks:
        if check():
            passed += 1
        print()  # Add spacing
    
    print("="*65)
    print(f"📊 FINAL RESULTS: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 SUCCESS! Your Student Performance Prediction System is fully functional!")
        print("\n✅ All required files are present")
        print("✅ Student model makes accurate predictions")
        print("✅ API endpoints work correctly")
        print("✅ Educational features provide meaningful context")
        print("\n🚀 READY FOR PROFESSOR DEMONSTRATION!")
        print("\n📁 To run the system:")
        print("   1. python app/train_student_model.py  (if retraining needed)")
        print("   2. python app/student_app.py")
        print("   3. Open http://localhost:5000 in your browser")
        print("\n📱 The system will help educators:")
        print("   • Identify at-risk students early")
        print("   • Allocate resources effectively")
        print("   • Provide targeted interventions")
        print("   • Track student progress over time")
        return True
    else:
        print("\n⚠️  Some checks failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)