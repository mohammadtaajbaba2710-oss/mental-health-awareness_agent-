@echo off
REM ============================================================
REM  MindBridge AI — Windows Setup Helper
REM  Run this script in the mental_health_agent directory after
REM  installing Python 3.10+ from https://python.org
REM ============================================================

echo.
echo ===================================================
echo  MindBridge AI — Dependency Installer
echo ===================================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found in PATH.
    echo Please install Python 3.10+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [OK] Python found:
python --version
echo.

REM Create venv
echo Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
)
echo [OK] Virtual environment created.
echo.

REM Activate and install
echo Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Pip install failed. Check your internet connection.
    pause
    exit /b 1
)

echo.
echo ===================================================
echo  [SUCCESS] All dependencies installed!
echo ===================================================
echo.
echo To run the application:
echo   venv\Scripts\activate.bat
echo   python app.py
echo.
echo Then open: http://localhost:5000
echo.
pause
