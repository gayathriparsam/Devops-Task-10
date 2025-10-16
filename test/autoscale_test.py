import requests
import time
import threading

def make_request(url, data, request_id):
    """Make a single prediction request"""
    try:
        response = requests.post(url, json=data)
        print(f"Request {request_id}: Status {response.status_code}, Prediction: {response.json().get('prediction', 'N/A')}")
    except Exception as e:
        print(f"Request {request_id}: Error - {e}")

def load_test():
    """Generate load to trigger autoscaling"""
    url = "http://localhost:8081/predict"
    data = {"features": [20, 85, 90, 7]}
    
    print("🚀 Starting load test to demonstrate autoscaling...")
    print("This will send multiple concurrent requests to the service")
    print("=" * 60)
    
    # Create multiple threads to send concurrent requests
    threads = []
    for i in range(20):
        thread = threading.Thread(target=make_request, args=(url, data, i+1))
        threads.append(thread)
        thread.start()
        time.sleep(0.1)  # Small delay between requests
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("=" * 60)
    print("✅ Load test completed!")
    print("💡 To see autoscaling in action, run:")
    print("   kubectl get hpa -w")
    print("   (in a separate terminal while the load test is running)")

if __name__ == "__main__":
    load_test()