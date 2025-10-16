@echo off
title Student Performance System - Shutdown
color 0C

echo ===========================================================
echo 🎓 STUDENT PERFORMANCE PREDICTION SYSTEM - SHUTDOWN
echo ===========================================================
echo.

echo 🛑 Stopping Port Forwarding...
echo ------------------------
echo Finding and terminating port-forward processes...
for /f "tokens=2" %%i in ('tasklist ^| findstr "kubectl.exe"') do (
    echo Terminating process %%i
    taskkill /pid %%i /f >nul 2>&1
)

echo.
echo 🧹 Cleaning up background processes...
echo ----------------------------
taskkill /im kubectl.exe /f >nul 2>&1

echo.
echo 📊 Current Deployment Status:
echo -----------------------
kubectl get pods -l app=student-performance >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Deployment still exists (not deleted)
    echo    To delete deployment: kubectl delete -f k8s/
) else (
    echo ⚠️  No deployment found
)

echo.
echo 🔄 Minikube Status:
echo --------------
minikube status | findstr "Running" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Minikube is still running
    echo    To stop minikube: minikube stop
) else (
    echo ⚠️  Minikube is not running
)

echo.
echo ===========================================================
echo 🛑 STUDENT PERFORMANCE SYSTEM HAS BEEN STOPPED
echo ===========================================================
echo.
echo 💡 REMINDER:
echo    - Your deployment is still active in Kubernetes
echo    - Minikube cluster is still running
echo    - Data and configuration are preserved
echo    - Use START_SYSTEM.bat to restart when needed
echo.

pause