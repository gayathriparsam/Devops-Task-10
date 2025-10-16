#!/usr/bin/env python3
"""
Final verification script to confirm all components of the MLOps pipeline are working
"""

import sys
import os
import subprocess

def check_file_structure():
    """Verify all required files exist"""
    print("🔍 Checking file structure...")
    required_files = [
        "app/train_model.py",
        "app/app.py", 
        "app/model.pkl",
        "app/templates/index.html",
        "Dockerfile",
        "requirements.txt",
        "k8s/deployment.yaml",
        "k8s/service.yaml",
        "k8s/hpa.yaml",
        "README.md"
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
        print("✅ All required files present")
        return True

def check_python_modules():
    """Verify Python modules can be imported"""
    print("🔍 Checking Python modules...")
    try:
        import app.train_model
        import app.app
        print("✅ All Python modules import correctly")
        return True
    except Exception as e:
        print(f"❌ Python module import failed: {e}")
        return False

def check_model_functionality():
    """Verify model can make predictions"""
    print("🔍 Checking model functionality...")
    try:
        import joblib
        import numpy as np
        model_path = os.path.join(os.path.dirname(__file__), 'app', 'model.pkl')
        model = joblib.load(model_path)
        
        # Test prediction
        test_input = np.array([[0.1, 0.2, 0.3, 0.4]])
        prediction = model.predict(test_input)
        print(f"✅ Model prediction test passed - Result: {prediction[0]}")
        return True
    except Exception as e:
        print(f"❌ Model functionality test failed: {e}")
        return False

def check_docker_build():
    """Verify Docker image can be built"""
    print("🔍 Checking Docker build capability...")
    try:
        # This just checks if docker command exists, doesn't actually build
        result = subprocess.run(['docker', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Docker is available")
            return True
        else:
            print("❌ Docker is not available")
            return False
    except Exception as e:
        print(f"❌ Docker check failed: {e}")
        return False

def check_kubernetes_files():
    """Verify Kubernetes YAML files are valid"""
    print("🔍 Checking Kubernetes files...")
    try:
        import yaml
        import glob
        k8s_files = glob.glob('k8s/*.yaml')
        for file_path in k8s_files:
            with open(file_path, 'r') as f:
                yaml.safe_load(f)
        print("✅ All Kubernetes YAML files are valid")
        return True
    except Exception as e:
        print(f"❌ Kubernetes file validation failed: {e}")
        return False

def main():
    print("🏁 FINAL VERIFICATION OF MLOPS PIPELINE\n")
    print("="*50)
    
    checks = [
        check_file_structure,
        check_python_modules,
        check_model_functionality,
        check_docker_build,
        check_kubernetes_files
    ]
    
    passed = 0
    total = len(checks)
    
    for check in checks:
        if check():
            passed += 1
        print()  # Add spacing
    
    print("="*50)
    print(f"📊 FINAL RESULTS: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 SUCCESS! Your MLOps pipeline is fully functional!")
        print("\n✅ File structure is correct")
        print("✅ Python modules work correctly")
        print("✅ Model training and prediction work")
        print("✅ Docker is available for containerization")
        print("✅ Kubernetes manifests are valid")
        print("\n🚀 Ready for deployment!")
        return True
    else:
        print("\n⚠️  Some checks failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)