@echo off
echo ========================================
echo    TechShop - Starting Backend Server
echo ========================================
echo.

cd /d "%~dp0"

echo Checking Python environment...
if not exist ".venv\Scripts\python.exe" (
    echo Error: Virtual environment not found!
    echo Please run setup first.
    pause
    exit /b 1
)

echo Starting Flask backend on http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

.venv\Scripts\python.exe app.py

pause
