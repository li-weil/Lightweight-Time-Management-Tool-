@echo off
echo ================================================
echo            Focus Time Manager
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.6 or higher
    echo Download: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM Check dependencies
echo [INFO] Checking dependencies...
pip show pygame >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        echo.
        pause
        exit /b 1
    )
)

REM Check music file
if not exist "Deep Sleep Music - Waterfall.mp3" (
    echo [WARNING] Music file "Deep Sleep Music - Waterfall.mp3" not found
    echo [WARNING] Background music will not be available
    echo.
)

echo [INFO] Starting application...
echo ================================================
python focus_timer.py

pause
