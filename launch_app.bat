@echo off
REM Management Dashboard - Automated Launch Script
REM This script validates the environment and launches the Streamlit application

echo ============================================================
echo  MANAGEMENT DASHBOARD - AUTOMATED LAUNCHER
echo ============================================================
echo.

REM Change to the script directory
cd /d "%~dp0"`

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo [INFO] Python found. Checking environment...
echo.

REM Run validation script
python validate_and_run.py
if errorlevel 1 (
    echo.
    echo [ERROR] Validation failed. Please fix the errors above.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  LAUNCHING STREAMLIT APPLICATION
echo ============================================================
echo.
echo The dashboard will open in your default browser...
echo Press Ctrl+C to stop the server when done.
echo.

REM Launch Streamlit
streamlit run Python_files\Home.py

pause
