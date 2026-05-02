#!/bin/bash
# ============================================
# Zentara AI - Development Setup Script (Linux/Mac)
# ============================================

set -e  # Exit on error

echo ""
echo "========================================"
echo "  ZENTARA AI - Development Setup"
echo "========================================"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Node.js
echo "[1/8] Checking Node.js..."
if ! command -v node &> /dev/null; then
    echo -e "${RED}ERROR: Node.js is not installed!${NC}"
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi
echo -e "${GREEN}✓ Node.js found${NC}"

# Check pnpm
echo "[2/8] Checking pnpm..."
if ! command -v pnpm &> /dev/null; then
    echo "Installing pnpm..."
    npm install -g pnpm
fi
echo -e "${GREEN}✓ pnpm found${NC}"

# Check Python
echo "[3/8] Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}ERROR: Python is not installed!${NC}"
    echo "Please install Python 3.11+ from https://www.python.org/"
    exit 1
fi
echo -e "${GREEN}✓ Python found${NC}"

# Check PostgreSQL
echo "[4/8] Checking PostgreSQL..."
if ! command -v psql &> /dev/null; then
    echo -e "${YELLOW}WARNING: PostgreSQL not found in PATH${NC}"
    echo "Please ensure PostgreSQL 16 is installed"
fi
echo -e "${GREEN}✓ PostgreSQL check complete${NC}"

# Install root dependencies
echo "[5/8] Installing root dependencies..."
pnpm install
echo -e "${GREEN}✓ Root dependencies installed${NC}"

# Setup Backend
echo "[6/8] Setting up backend..."
cd apps/backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate and install Python dependencies
echo "Installing Python dependencies..."
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# Copy environment file if not exists
if [ ! -f ".env.development" ]; then
    echo "Creating .env.development..."
    cp .env.example .env.development
    echo ""
    echo -e "${YELLOW}⚠️  IMPORTANT: Edit apps/backend/.env.development and add your API keys!${NC}"
    echo ""
fi

cd ../..
echo -e "${GREEN}✓ Backend setup complete${NC}"

# Setup Frontend
echo "[7/8] Setting up frontend..."
cd apps/Frontend

# Create environment file if not exists
if [ ! -f ".env.local" ]; then
    echo "Creating .env.local..."
    cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME="Zentara AI"
NEXT_PUBLIC_ENABLE_ANALYTICS=false
EOF
fi

cd ../..
echo -e "${GREEN}✓ Frontend setup complete${NC}"

# Final instructions
echo "[8/8] Setup complete!"
echo ""
echo "========================================"
echo "  NEXT STEPS"
echo "========================================"
echo ""
echo "1. Setup PostgreSQL database:"
echo "   - Run: psql -U postgres"
echo "   - Execute SQL from docs/guides/SETUP.md"
echo ""
echo "2. Add API keys to apps/backend/.env.development:"
echo "   - GROQ_API_KEY"
echo "   - GEMINI_API_KEY"
echo "   - DEEPSEEK_API_KEY"
echo "   - HUGGINGFACE_API_KEY"
echo ""
echo "3. Run database migrations:"
echo "   cd apps/backend"
echo "   source venv/bin/activate"
echo "   alembic upgrade head"
echo ""
echo "4. Start development servers:"
echo "   pnpm dev"
echo ""
echo "========================================"
echo "  SETUP COMPLETE! 🎉"
echo "========================================"
echo ""
echo "For detailed instructions, see: docs/guides/SETUP.md"
echo ""
