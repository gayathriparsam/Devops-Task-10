import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

print("🎓 Student Performance Prediction System - Demonstration")
print("=" * 60)

# Import the student app
import student_app

# Test with the app's test client
with student_app.app.test_client() as client:
    print("\n✅ System Status:")
    # Test health endpoint
    response = client.get('/health')
    data = response.get_json()
    print(f"   System Health: {data['status']}")
    print(f"   Model Loaded: {data['model_loaded']}")
    print(f"   Model Type: {data['model_type']}")
    
    print("\n📊 Student Performance Predictions:")
    print("-" * 40)
    
    # Test different student profiles
    test_cases = [
        ([35, 95, 98, 9], "Excellent Student"),
        ([25, 85, 80, 7], "Good Student"),
        ([15, 75, 70, 5], "Average Student"),
        ([10, 60, 50, 3], "Struggling Student"),
        ([5, 40, 30, 2], "At-Risk Student")
    ]
    
    for features, description in test_cases:
        response = client.post('/predict', json={'features': features})
        if response.status_code == 200:
            data = response.get_json()
            confidence = data['confidence'] * 100
            print(f"   {description}:")
            print(f"     Metrics: {features[0]}h study, {features[1]}% attendance, {features[2]}% assignments, {features[3]} participation")
            print(f"     Predicted Grade: {data['grade']}")
            print(f"     Confidence: {confidence:.1f}%")
            print()
        else:
            print(f"   Error predicting for {description}: {response.get_data()}")
    
    print("🔍 Detailed Analysis Example:")
    print("-" * 30)
    # Test explanation endpoint
    sample_student = [20, 85, 90, 7]
    response = client.post('/explain', json={'features': sample_student})
    if response.status_code == 200:
        data = response.get_json()
        print(f"   Student Metrics: {sample_student[0]}h study, {sample_student[1]}% attendance, {sample_student[2]}% assignments, {sample_student[3]} participation")
        print(f"   Total Score: {data['total_score'] * 100:.1f}%")
        print(f"   Interpretation: {data['interpretation']}")
        print(f"   Factor Contributions:")
        factors = data['weighted_factors']
        print(f"     Study Hours: {factors['study_hours'] * 100:.1f}%")
        print(f"     Attendance: {factors['attendance'] * 100:.1f}%")
        print(f"     Assignments: {factors['assignments'] * 100:.1f}%")
        print(f"     Participation: {factors['participation'] * 100:.1f}%")

print("\n🎉 Demonstration Complete!")
print("\n🚀 The Student Performance Prediction System is ready for use!")
print("   - Access the web interface at: http://localhost:5000")
print("   - Use the API endpoints for programmatic access")
print("   - Help educators identify at-risk students and provide targeted support")