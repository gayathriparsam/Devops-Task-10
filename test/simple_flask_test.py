import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

# Test importing the student app
try:
    import student_app
    print("✅ Student app imported successfully")
    
    # Test with the app's test client
    with student_app.app.test_client() as client:
        # Test health endpoint
        response = client.get('/health')
        print(f"Health endpoint status: {response.status_code}")
        data = response.get_json()
        print(f"Health data: {data}")
        
        # Test prediction endpoint
        test_data = {'features': [20, 85, 90, 7]}
        response = client.post('/predict', json=test_data)
        print(f"Prediction endpoint status: {response.status_code}")
        if response.status_code == 200:
            data = response.get_json()
            print(f"Prediction result: {data}")
        else:
            print(f"Prediction error: {response.get_data()}")
            
except Exception as e:
    print(f"❌ Error importing student app: {e}")
    import traceback
    traceback.print_exc()