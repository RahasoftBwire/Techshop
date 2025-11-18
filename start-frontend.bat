@echo off
echo ========================================
echo   TechShop - Starting Frontend Server
echo ========================================
echo.

cd /d "%~dp0\frontend"

echo Checking Node modules...
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

echo.
echo Starting React frontend on http://localhost:3000
echo Browser will open automatically
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

call npm start

pause
