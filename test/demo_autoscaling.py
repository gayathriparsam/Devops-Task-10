import requests
import time
import threading
from concurrent.futures import ThreadPoolExecutor

def make_prediction_request(url, data, request_id):
    """Make a single prediction request"""
    try:
        response = requests.post(url, json=data, timeout=10)
        print(f"✅ Request {request_id:2d}: Status {response.status_code} - Prediction: {response.json().get('grade', 'N/A')}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Request {request_id:2d}: Error - {str(e)[:50]}...")
        return False

def continuous_load_test():
    """Generate continuous load to trigger autoscaling"""
    # Use the port-forwarded URL
    url = "http://localhost:8081/predict"
    # Data that should result in an "A (Excellent)" grade
    data = {"features": [35, 95, 95, 9]}
    
    print("🚀 Starting Continuous Load Test for Autoscaling Demo")
    print("=" * 60)
    print("This will send continuous requests to trigger CPU usage")
    print("Monitor HPA with: kubectl get hpa -w (in another terminal)")
    print("=" * 60)
    
    successful_requests = 0
    failed_requests = 0
    
    try:
        # Send requests continuously for 2 minutes
        start_time = time.time()
        request_count = 0
        
        while time.time() - start_time < 120:  # Run for 2 minutes
            request_count += 1
            if make_prediction_request(url, data, request_count):
                successful_requests += 1
            else:
                failed_requests += 1
            
            # Small delay but keep it high to generate load
            time.sleep(0.05)  # 20 requests per second
            
            # Print summary every 20 requests
            if request_count % 20 == 0:
                print(f"📊 Progress: {request_count} requests sent | Success: {successful_requests} | Failed: {failed_requests}")
                
    except KeyboardInterrupt:
        print("\n⏹️  Load test interrupted by user")
    except Exception as e:
        print(f"❌ Load test error: {e}")
    finally:
        print("=" * 60)
        print(f"📈 Final Results:")
        print(f"   Total Requests: {request_count}")
        print(f"   Successful: {successful_requests}")
        print(f"   Failed: {failed_requests}")
        print(f"   Success Rate: {successful_requests/request_count*100:.1f}%")
        print("=" * 60)
        print("💡 To see autoscaling in action:")
        print("   1. Run this in one terminal")
        print("   2. Run 'kubectl get hpa -w' in another terminal")
        print("   3. Watch the REPLICAS count increase from 2 to 5")
        print("   4. After load stops, replicas will scale back down")

if __name__ == "__main__":
    continuous_load_test()