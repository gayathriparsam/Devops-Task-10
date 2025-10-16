import app.student_app
import json

# Test the running Flask application
with app.student_app.app.test_client() as client:
    # Test health endpoint
    response = client.get('/health')
    print(f"Health endpoint status: {response.status_code}")
    print(f"Health endpoint response: {response.get_json()}")
    
    # Test prediction endpoint
    test_data = {'features': [20, 85, 90, 7]}
    response = client.post('/predict', json=test_data)
    print(f"\nPrediction endpoint status: {response.status_code}")
    print(f"Prediction endpoint response: {response.get_json()}")
    
    # Test with different student profiles
    print("\n--- Testing Different Student Profiles ---")
    
    # Excellent student
    excellent_student = {'features': [35, 95, 98, 9]}
    response = client.post('/predict', json=excellent_student)
    result = response.get_json()
    print(f"Excellent student [35h, 95%, 98%, 9]: Grade {result['grade']} (Confidence: {result['confidence']:.2f})")
    
    # Average student
    average_student = {'features': [15, 75, 70, 5]}
    response = client.post('/predict', json=average_student)
    result = response.get_json()
    print(f"Average student [15h, 75%, 70%, 5]: Grade {result['grade']} (Confidence: {result['confidence']:.2f})")
    
    # Struggling student
    struggling_student = {'features': [5, 50, 40, 3]}
    response = client.post('/predict', json=struggling_student)
    result = response.get_json()
    print(f"Struggling student [5h, 50%, 40%, 3]: Grade {result['grade']} (Confidence: {result['confidence']:.2f})")
    
    # Test explanation endpoint
    print("\n--- Testing Explanation Endpoint ---")
    response = client.post('/explain', json=test_data)
    result = response.get_json()
    print(f"Explanation for [20h, 85%, 90%, 7]:")
    print(f"  Total Score: {result['total_score']:.2f}")
    print(f"  Interpretation: {result['interpretation']}")