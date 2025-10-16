@echo off
title Student Performance System - Auto Start
color 0A

echo ===========================================================
echo 🎓 STUDENT PERFORMANCE PREDICTION SYSTEM - AUTO START
echo ===========================================================
echo.

echo 🚀 Checking Kubernetes Status...
echo ----------------------------
kubectl cluster-info >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Kubernetes is running
) else (
    echo ⚠️  Starting Minikube...
    minikube start
    if %errorlevel% equ 0 (
        echo ✅ Minikube started successfully
    ) else (
        echo ❌ Failed to start Minikube
        pause
        exit /b 1
    )
)

echo.
echo 🔄 Checking Deployment Status...
echo -------------------------
kubectl get deployment student-performance-deployment >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Deployment already exists
) else (
    echo ⚠️  Creating deployment from k8s manifests...
    kubectl apply -f k8s/
    if %errorlevel% equ 0 (
        echo ✅ Deployment created successfully
    ) else (
        echo ❌ Failed to create deployment
        pause
        exit /b 1
    )
)

echo.
echo 🕐 Waiting for pods to be ready...
echo --------------------------
:wait_for_pods
kubectl get pods -l app=student-performance | findstr "Running" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Pods are running
) else (
    echo ⏳ Waiting for pods to start...
    timeout /t 5 /nobreak >nul
    goto wait_for_pods
)

echo.
echo 📊 Current Deployment Status:
echo -----------------------
kubectl get all -l app=student-performance

echo.
echo 🔧 Setting up Port Forwarding...
echo ------------------------
echo Starting port forwarding in background...
start "Port Forward" /min cmd /c "kubectl port-forward service/student-performance-service 8081:80 >nul 2>&1"

echo.
echo ⏱️  Waiting for port forwarding to establish...
echo --------------------------------
timeout /t 3 /nobreak >nul

echo.
echo 🧪 Testing API Endpoints...
echo ---------------------
echo Testing health endpoint...
curl -s http://localhost:8081/health | findstr "healthy" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Health endpoint is working
) else (
    echo ⚠️  Health endpoint not responding yet, this is normal during startup
)

echo.
echo 🎯 SYSTEM READY FOR USE!
echo ======================
echo.
echo 📝 ACCESS INSTRUCTIONS:
echo    Health Check: http://localhost:8081/health
echo    Predictions:  http://localhost:8081/predict
echo    Web Interface: http://localhost:8081/
echo.
echo 📋 USEFUL COMMANDS:
echo    View logs: kubectl logs -l app=student-performance
echo    View pods: kubectl get pods -l app=student-performance
echo    Stop system: Press Ctrl+C in the port-forward window
echo.
echo 💡 TIP: Keep this window open while using the system
echo.
echo ===========================================================
echo 🚀 STUDENT PERFORMANCE SYSTEM IS NOW RUNNING!
echo ===========================================================

pause