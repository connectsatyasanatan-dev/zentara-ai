@echo off
REM ============================================
REM Zentara AI - Development Setup Script (Windows)
REM ============================================

echo.
echo ========================================
echo   ZENTARA AI - Development Setup
echo ========================================
echo.

REM Check Node.js
echo [1/8] Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed!
    echo Please install Node.js from https://nodejs.org/
    exit /b 1
)
echo ✓ Node.js found

REM Check pnpm
echo [2/8] Checking pnpm...
pnpm --version >nul 2>&1
if errorlevel 1 (
    echo Installing pnpm...
    npm install -g pnpm
)
echo ✓ pnpm found

REM Check Python
echo [3/8] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.11+ from https://www.python.org/
    exit /b 1
)
echo ✓ Python found

REM Check PostgreSQL
echo [4/8] Checking PostgreSQL...
psql --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: PostgreSQL not found in PATH
    echo Please ensure PostgreSQL 16 is installed
)
echo ✓ PostgreSQL check complete

REM Install root dependencies
echo [5/8] Installing root dependencies...
pnpm install
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    exit /b 1
)
echo ✓ Root dependencies installed

REM Setup Backend
echo [6/8] Setting up backend...
cd apps\backend

REM Create virtual environment
if not exist venv (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate and install Python dependencies
echo Installing Python dependencies...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    exit /b 1
)

REM Copy environment file if not exists
if not exist .env.development (
    echo Creating .env.development...
    copy .env.example .env.development
    echo.
    echo ⚠️  IMPORTANT: Edit apps\backend\.env.development and add your API keys!
    echo.
)

cd ..\..
echo ✓ Backend setup complete

REM Setup Frontend
echo [7/8] Setting up frontend...
cd apps\Frontend

REM Create environment file if not exists
if not exist .env.local (
    echo Creating .env.local...
    (
        echo NEXT_PUBLIC_API_URL=http://localhost:8000
        echo NEXT_PUBLIC_APP_NAME="Zentara AI"
        echo NEXT_PUBLIC_ENABLE_ANALYTICS=false
    ) > .env.local
)

cd ..\..
echo ✓ Frontend setup complete

REM Final instructions
echo [8/8] Setup complete!
echo.
echo ========================================
echo   NEXT STEPS
echo ========================================
echo.
echo 1. Setup PostgreSQL database:
echo    - Run: psql -U postgres
echo    - Execute SQL from docs\guides\SETUP.md
echo.
echo 2. Add API keys to apps\backend\.env.development:
echo    - GROQ_API_KEY
echo    - GEMINI_API_KEY
echo    - DEEPSEEK_API_KEY
echo    - HUGGINGFACE_API_KEY
echo.
echo 3. Run database migrations:
echo    cd apps\backend
echo    venv\Scripts\activate
echo    alembic upgrade head
echo.
echo 4. Start development servers:
echo    pnpm dev
echo.
echo ========================================
echo   SETUP COMPLETE! 🎉
echo ========================================
echo.
echo For detailed instructions, see: docs\guides\SETUP.md
echo.

pause
