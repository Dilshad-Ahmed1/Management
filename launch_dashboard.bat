@echo off
echo ========================================
echo   Streamlit Dashboard Launcher
echo ========================================
echo.

cd Python_files

echo Starting Streamlit application...
echo.
echo Navigate to:
echo   - Main Dashboard: Click "Dashboard" in sidebar
echo   - Analytics Hub: Click "Analytics_Hub" in sidebar
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

streamlit run Home.py
