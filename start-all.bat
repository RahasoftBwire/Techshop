@echo off
echo ========================================
echo   TechShop - Starting Full Application
echo ========================================
echo.

cd /d "%~dp0"

echo Starting Backend Server (Flask)...
start "TechShop Backend" cmd /k "C:/Users/Afronic/Desktop/Bil4/.venv/Scripts/python.exe app.py"

timeout /t 3 /nobreak >nul

echo.
echo Starting Frontend Server (React)...
cd frontend

if not exist "node_modules" (
    echo Installing frontend dependencies (first time only)...
    call npm install
)

start "TechShop Frontend" cmd /k "npm start"

echo.
echo ========================================
echo   Both servers are starting!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000 (opens automatically)
echo.
echo Both terminal windows will open separately.
echo Close them to stop the servers.
echo.
pause
