@echo off
echo ========================================
echo Event Registration System
echo ========================================
echo.

echo Checking if Python is installed...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    echo.
    pause
    exit /b 1
)

echo Python found! Checking dependencies...
pip install -r requirements.txt

echo.
echo Starting the application...
echo The app will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
