#!/usr/bin/env python3
"""
Verification script to test all components of the MLOps pipeline
"""

import sys
import os
import importlib.util

def check_file_exists(filepath, description):
    """Check if a file exists and report"""
    if os.path.exists(filepath):
        print(f"✅ {description} exists")
        return True
    else:
        print(f"❌ {description} missing")
        return False

def check_module_import(module_path, module_name):
    """Try to import a module and report"""
    try:
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        print(f"✅ {module_name} module imported successfully")
        return True
    except Exception as e:
        print(f"❌ {module_name} module import failed: {e}")
        return False

def main():
    print("🔍 Verifying MLOps Pipeline Setup...\n")
    
    # Check directory structure
    required_files = [
        ("app/train_model.py", "Model training script"),
        ("app/app.py", "Flask API script"),
        ("app/model.pkl", "Trained model file"),
        ("app/templates/index.html", "Web template"),
        ("Dockerfile", "Docker configuration"),
        ("requirements.txt", "Python dependencies"),
        ("k8s/deployment.yaml", "Kubernetes deployment"),
        ("k8s/service.yaml", "Kubernetes service"),
        ("k8s/hpa.yaml", "Kubernetes HPA"),
        ("README.md", "Main documentation"),
        ("docs/PROJECT_OVERVIEW.md", "Project overview documentation"),
        ("docs/MODEL_TRAINING.md", "Model training documentation"),
        ("docs/API_DOCUMENTATION.md", "API documentation"),
        ("docs/DOCKER_DEPLOYMENT.md", "Docker deployment documentation"),
        ("docs/KUBERNETES_DEPLOYMENT.md", "Kubernetes deployment documentation"),
        ("docs/TESTING.md", "Testing documentation"),
        ("docs/TROUBLESHOOTING.md", "Troubleshooting documentation")
    ]
    
    all_files_exist = True
    for filepath, description in required_files:
        full_path = os.path.join(os.path.dirname(__file__), filepath)
        if not check_file_exists(full_path, description):
            all_files_exist = False
    
    print("\n" + "="*50)
    
    # Check Python module imports
    print("\n🔍 Testing Python Module Imports...\n")
    
    modules_to_test = [
        ("app/train_model.py", "train_model"),
        ("app/app.py", "app")
    ]
    
    all_modules_import = True
    for module_path, module_name in modules_to_test:
        full_path = os.path.join(os.path.dirname(__file__), module_path)
        if not check_module_import(full_path, module_name):
            all_modules_import = False
    
    print("\n" + "="*50)
    
    # Final report
    print("\n📋 FINAL VERIFICATION REPORT:")
    if all_files_exist:
        print("✅ All required files are present")
    else:
        print("❌ Some required files are missing")
        
    if all_modules_import:
        print("✅ All Python modules can be imported")
    else:
        print("❌ Some Python modules failed to import")
        
    if all_files_exist and all_modules_import:
        print("\n🎉 SETUP VERIFICATION PASSED!")
        print("Your MLOps pipeline is ready to use.")
    else:
        print("\n⚠️  SETUP VERIFICATION FAILED!")
        print("Please check the errors above and fix the issues.")
        
    return all_files_exist and all_modules_import

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)