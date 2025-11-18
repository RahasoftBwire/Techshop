@echo off
echo ========================================
echo    TechShop - Full Setup Script
echo ========================================
echo.

cd /d "%~dp0"

echo Step 1: Setting up Python environment...
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created!
) else (
    echo Virtual environment already exists.
)

echo.
echo Step 2: Installing Python dependencies...
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install Flask Flask-SQLAlchemy Flask-CORS Flask-JWT-Extended python-dotenv bcrypt openai Pillow email-validator

echo.
echo Step 3: Setting up database...
if not exist ".env" (
    copy .env.example .env
    echo Created .env file. Please update OPENAI_API_KEY if needed.
)

if not exist "ecommerce.db" (
    echo Creating database and seeding products...
    .venv\Scripts\python.exe seed_data.py
) else (
    echo Database already exists.
)

echo.
echo Step 4: Setting up frontend...
cd frontend
if not exist "node_modules" (
    echo Installing Node.js dependencies...
    call npm install
) else (
    echo Node modules already installed.
)

cd ..

echo.
echo ========================================
echo          Setup Complete! ✓
echo ========================================
echo.
echo To start the application:
echo.
echo 1. Backend:  Double-click start-backend.bat
echo 2. Frontend: Double-click start-frontend.bat
echo.
echo Or use PowerShell commands from QUICKSTART.md
echo.
pause
