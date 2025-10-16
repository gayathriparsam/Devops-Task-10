#!/usr/bin/env python3
"""
Final Verification Script for Student Performance Prediction System
This script verifies that all components of the MLOps deployment are working correctly.
"""

import requests
import subprocess
import sys
import time

def check_kubernetes_status():
    """Check if Kubernetes cluster is running"""
    print("🔍 Checking Kubernetes Status...")
    try:
        result = subprocess.run(['kubectl', 'cluster-info'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Kubernetes is running")
            return True
        else:
            print("❌ Kubernetes is not running")
            return False
    except Exception as e:
        print(f"❌ Error checking Kubernetes: {e}")
        return False

def check_pods():
    """Check if pods are running"""
    print("\n🔍 Checking Pod Status...")
    try:
        result = subprocess.run(['kubectl', 'get', 'pods'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')
            if len(lines) > 1:  # Header + at least 1 pod
                running_pods = sum(1 for line in lines[1:] if 'Running' in line)
                print(f"✅ {running_pods} pods are running")
                print(result.stdout)
                return running_pods > 0
            else:
                print("❌ No pods found")
                return False
        else:
            print("❌ Error getting pods")
            return False
    except Exception as e:
        print(f"❌ Error checking pods: {e}")
        return False

def check_service():
    """Check if service is available"""
    print("\n🔍 Checking Service Status...")
    try:
        result = subprocess.run(['kubectl', 'get', 'services'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            if 'student-performance-service' in result.stdout:
                print("✅ Student Performance Service is available")
                print(result.stdout)
                return True
            else:
                print("❌ Student Performance Service not found")
                return False
        else:
            print("❌ Error getting services")
            return False
    except Exception as e:
        print(f"❌ Error checking services: {e}")
        return False

def test_api_endpoints():
    """Test the API endpoints"""
    print("\n🔍 Testing API Endpoints...")
    
    # Test health endpoint
    try:
        response = requests.get('http://localhost:8081/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 'healthy' and data.get('model_loaded'):
                print("✅ Health endpoint is working correctly")
                print(f"   Model loaded: {data['model_loaded']}")
                print(f"   Status: {data['status']}")
            else:
                print("❌ Health endpoint returned unexpected data")
                return False
        else:
            print(f"❌ Health endpoint returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to service. Make sure port-forward is running:")
        print("   kubectl port-forward service/student-performance-service 8081:80")
        return False
    except Exception as e:
        print(f"❌ Error testing health endpoint: {e}")
        return False
    
    # Test prediction endpoint
    try:
        test_data = {"features": [35, 95, 95, 9]}
        response = requests.post('http://localhost:8081/predict', 
                               json=test_data, timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Prediction endpoint is working correctly")
            print(f"   Prediction: {data.get('grade', 'N/A')}")
            print(f"   Confidence: {data.get('confidence', 'N/A'):.3f}")
            return True
        else:
            print(f"❌ Prediction endpoint returned status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error testing prediction endpoint: {e}")
        return False

def print_final_summary():
    """Print final summary and next steps"""
    print("\n" + "="*60)
    print("🎓 STUDENT PERFORMANCE SYSTEM - VERIFICATION COMPLETE")
    print("="*60)
    print("✅ Kubernetes cluster is running")
    print("✅ Pods are deployed and running")
    print("✅ Service is available")
    print("✅ API endpoints are accessible")
    print("\n🚀 YOUR DEMONSTRATION IS READY!")
    print("\n📋 For your presentation, you can show:")
    print("   1. Running pods: kubectl get pods")
    print("   2. Services: kubectl get services")
    print("   3. Health check: curl http://localhost:8081/health")
    print("   4. Prediction test: curl -X POST http://localhost:8081/predict -H \"Content-Type: application/json\" -d \"{\\\"features\\\":[6,85,8,7]}\"")
    print("   5. Autoscaling: python demo_autoscaling.py (in one terminal)")
    print("                   kubectl get hpa -w (in another terminal)")
    print("\n💡 TIP: Keep the port-forward running during your demo:")
    print("   kubectl port-forward service/student-performance-service 8081:80")
    print("="*60)

def main():
    """Main verification function"""
    print("🎓 Student Performance Prediction System - Final Verification")
    print("="*60)
    
    # Check all components
    k8s_ok = check_kubernetes_status()
    pods_ok = check_pods() if k8s_ok else False
    service_ok = check_service() if k8s_ok else False
    api_ok = test_api_endpoints() if (k8s_ok and service_ok) else False
    
    # Final status
    all_good = k8s_ok and pods_ok and service_ok and api_ok
    
    if all_good:
        print_final_summary()
        return 0
    else:
        print("\n❌ Some components are not working correctly.")
        print("Please check the error messages above and resolve issues.")
        return 1

if __name__ == "__main__":
    sys.exit(main())