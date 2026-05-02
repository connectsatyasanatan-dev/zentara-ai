# Zentara AI - Setup Guide

> Complete setup instructions for local development

---

## 📋 Prerequisites

### Required Software
- **Node.js**: >= 18.0.0 ([Download](https://nodejs.org/))
- **pnpm**: >= 8.0.0 (`npm install -g pnpm`)
- **Python**: >= 3.11 ([Download](https://www.python.org/downloads/))
- **PostgreSQL**: >= 16 ([Download](https://www.postgresql.org/download/))
- **Git**: Latest version ([Download](https://git-scm.com/))

### Optional (Recommended)
- **VS Code**: For best development experience
- **Docker**: For containerized development
- **Redis**: For caching (optional)

---

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/[username]/zentara-ai.git
cd zentara-ai
```

### 2. Install Dependencies
```bash
# Install root dependencies
pnpm install

# This will automatically install dependencies for all workspaces
```

### 3. Setup Backend

#### Create Python Virtual Environment
```bash
cd apps/backend
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

#### Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Configure Environment
```bash
# Copy example environment file
copy .env.example .env.development

# Edit .env.development and add your API keys
```

### 4. Setup Database

#### Create PostgreSQL Database
```bash
# Connect to PostgreSQL
psql -U postgres

# Run the following SQL commands:
```

```sql
-- Create database
CREATE DATABASE zentara_ai_db;

-- Create schema
\c zentara_ai_db
CREATE SCHEMA IF NOT EXISTS zentara;

-- Create users
CREATE USER zentara_admin WITH PASSWORD 'zentara_admin_password';
CREATE USER zentara_app WITH PASSWORD 'Z3nt@r4App#2026!';
CREATE USER zentara_readonly WITH PASSWORD 'zentara_readonly_password';

-- Grant permissions
GRANT ALL PRIVILEGES ON DATABASE zentara_ai_db TO zentara_admin;
GRANT ALL PRIVILEGES ON SCHEMA zentara TO zentara_admin;

GRANT CONNECT ON DATABASE zentara_ai_db TO zentara_app;
GRANT USAGE, CREATE ON SCHEMA zentara TO zentara_app;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA zentara TO zentara_app;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA zentara TO zentara_app;

GRANT CONNECT ON DATABASE zentara_ai_db TO zentara_readonly;
GRANT USAGE ON SCHEMA zentara TO zentara_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA zentara TO zentara_readonly;

-- Set default privileges
ALTER DEFAULT PRIVILEGES IN SCHEMA zentara GRANT ALL ON TABLES TO zentara_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA zentara GRANT ALL ON SEQUENCES TO zentara_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA zentara GRANT SELECT ON TABLES TO zentara_readonly;

\q
```

#### Run Database Migrations
```bash
cd apps/backend

# Initialize Alembic (if not already done)
alembic upgrade head
```

### 5. Setup Frontend
```bash
cd apps/Frontend

# Dependencies are already installed via root pnpm install
# Just verify the setup
pnpm --version
```

### 6. Get AI Provider API Keys

#### Groq (Primary Provider)
1. Visit: https://console.groq.com
2. Sign up for free account
3. Generate API key
4. Add to `.env.development`: `GROQ_API_KEY=your_key_here`

#### Google Gemini (Secondary Provider)
1. Visit: https://ai.google.dev
2. Get API key
3. Add to `.env.development`: `GEMINI_API_KEY=your_key_here`

#### DeepSeek (Code Specialist)
1. Visit: https://platform.deepseek.com
2. Create account and get API key
3. Add to `.env.development`: `DEEPSEEK_API_KEY=your_key_here`

#### HuggingFace (Fallback)
1. Visit: https://huggingface.co/settings/tokens
2. Create access token
3. Add to `.env.development`: `HUGGINGFACE_API_KEY=your_key_here`

---

## 🏃 Running the Application

### Development Mode

#### Option 1: Run Both (Recommended)
```bash
# From root directory
pnpm dev
```

#### Option 2: Run Separately

**Terminal 1 - Backend:**
```bash
cd apps/backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd apps/Frontend
pnpm dev
```

### Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **API Redoc**: http://localhost:8000/redoc

---

## 🧪 Testing

### Backend Tests
```bash
cd apps/backend
venv\Scripts\activate
pytest
pytest --cov=src tests/  # With coverage
```

### Frontend Tests
```bash
cd apps/Frontend
pnpm test
pnpm test:coverage  # With coverage
```

### Run All Tests
```bash
# From root
pnpm test
```

---

## 🐳 Docker Setup (Optional)

### Development with Docker
```bash
# Build and start services
docker-compose -f docker/development/docker-compose.dev.yml up --build

# Stop services
docker-compose -f docker/development/docker-compose.dev.yml down
```

### Production with Docker
```bash
# Build and start
docker-compose -f docker/production/docker-compose.prod.yml up --build -d

# Stop
docker-compose -f docker/production/docker-compose.prod.yml down
```

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Windows - Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

#### 2. Python Virtual Environment Issues
```bash
# Delete and recreate venv
cd apps/backend
rmdir /s venv  # Windows
# rm -rf venv  # Linux/Mac
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Database Connection Issues
- Verify PostgreSQL is running
- Check database credentials in `.env.development`
- Ensure database and schema exist
- Check firewall settings

#### 4. pnpm Installation Issues
```bash
# Clear pnpm cache
pnpm store prune

# Reinstall dependencies
rm -rf node_modules
pnpm install
```

#### 5. Module Not Found Errors (Python)
```bash
# Ensure PYTHONPATH is set
set PYTHONPATH=%CD%  # Windows
# export PYTHONPATH=$(pwd)  # Linux/Mac
```

---

## 📝 Environment Variables

### Backend (.env.development)
See `apps/backend/.env.example` for all available variables.

**Critical Variables:**
- `ZENTARA_DB_*`: Database connection settings
- `GROQ_API_KEY`: Primary AI provider
- `CORS_ORIGINS`: Frontend URL for CORS
- `SECRET_KEY`: JWT token signing (change in production)

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME="Zentara AI"
NEXT_PUBLIC_ENABLE_ANALYTICS=false
```

---

## 🎯 Next Steps

After successful setup:

1. **Verify Backend**: Visit http://localhost:8000/docs
2. **Verify Frontend**: Visit http://localhost:3000
3. **Test Chat**: Send a test message
4. **Check Logs**: Monitor console for errors
5. **Read Documentation**: Check `/docs` folder

---

## 📚 Additional Resources

- [Architecture Overview](../architecture/OVERVIEW.md)
- [API Documentation](../architecture/API.md)
- [Contributing Guide](./CONTRIBUTING.md)
- [Deployment Guide](./DEPLOYMENT.md)

---

## 🆘 Getting Help

- **GitHub Issues**: Report bugs and request features
- **GitHub Discussions**: Ask questions and share ideas
- **Discord**: Join our community (coming soon)

---

**Setup Complete!** 🎉  
You're ready to start developing Zentara AI.

*"Many AIs. One Zentara."*
