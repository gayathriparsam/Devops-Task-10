import requests
import time

print("🎓 Student Performance Prediction System - Live Demo")
print("=" * 55)

# Test the running system
try:
    # Check health status
    print("\n✅ System Health Check:")
    health_response = requests.get('http://localhost:5000/health')
    if health_response.status_code == 200:
        health_data = health_response.json()
        print(f"   Status: {health_data['status']}")
        print(f"   Model Loaded: {health_data['model_loaded']}")
        print(f"   Model Type: {health_data['model_type']}")
    else:
        print(f"   Error: {health_response.status_code}")
    
    # Test predictions with different student profiles
    print("\n📊 Live Predictions:")
    print("-" * 25)
    
    test_students = [
        ([35, 95, 98, 9], "Excellent Student"),
        ([20, 85, 90, 7], "Good Student"), 
        ([15, 75, 70, 5], "Average Student"),
        ([10, 60, 50, 3], "Struggling Student"),
        ([5, 40, 30, 2], "At-Risk Student")
    ]
    
    for features, description in test_students:
        print(f"\n   {description}:")
        print(f"     Input: {features[0]}h study, {features[1]}% attendance, {features[2]}% assignments, {features[3]} participation")
        
        # Make prediction
        data = {'features': features}
        pred_response = requests.post('http://localhost:5000/predict', json=data)
        
        if pred_response.status_code == 200:
            pred_data = pred_response.json()
            confidence = pred_data['confidence'] * 100
            print(f"     Predicted Grade: {pred_data['grade']}")
            print(f"     Confidence: {confidence:.1f}%")
        else:
            print(f"     Error: {pred_response.status_code}")
        
        # Small delay to simulate real usage
        time.sleep(0.5)
    
    print("\n🔍 Detailed Analysis:")
    print("-" * 20)
    sample_student = [20, 85, 90, 7]
    print(f"   Student: {sample_student[0]}h study, {sample_student[1]}% attendance, {sample_student[2]}% assignments, {sample_student[3]} participation")
    
    # Get explanation
    expl_response = requests.post('http://localhost:5000/explain', json={'features': sample_student})
    if expl_response.status_code == 200:
        expl_data = expl_response.json()
        print(f"   Total Score: {expl_data['total_score'] * 100:.1f}%")
        print(f"   Interpretation: {expl_data['interpretation']}")
    else:
        print(f"   Error getting explanation: {expl_response.status_code}")
    
    print("\n🎉 Live Demo Complete!")
    print("\n🚀 The Student Performance Prediction System is now running!")
    print("   - Access the web interface at: http://localhost:5000")
    print("   - Use the API endpoints for programmatic access")
    print("   - Help educators identify at-risk students and provide targeted support")

except Exception as e:
    print(f"\n❌ Error during demo: {e}")
    print("Please make sure the Flask server is running on http://localhost:5000")