# ✅ Pre-Commit Checklist

> **IMPORTANT**: Review this checklist before every commit to GitHub!

---

## 🔒 Security Check (CRITICAL)

### Secrets & Credentials
- [ ] No API keys in any files
- [ ] No database passwords in code
- [ ] No `.env` files (except `.env.example`)
- [ ] No private keys or certificates
- [ ] No hardcoded secrets or tokens
- [ ] No real email addresses or phone numbers

### Verify with Commands
```bash
# Check what will be committed
git status

# Review all changes
git diff

# Check staged files
git diff --cached

# Search for potential secrets (run these!)
git diff --cached | grep -i "api_key"
git diff --cached | grep -i "password"
git diff --cached | grep -i "secret"
git diff --cached | grep -i "token"
```

---

## 📁 Files to NEVER Commit

### Environment Files
- ❌ `.env`
- ❌ `.env.local`
- ❌ `.env.development`
- ❌ `.env.production`
- ❌ `.env.test`
- ✅ `.env.example` (OK - no real values)

### Python Files
- ❌ `__pycache__/`
- ❌ `*.pyc`
- ❌ `venv/`
- ❌ `.pytest_cache/`

### Node Files
- ❌ `node_modules/`
- ❌ `.next/`
- ❌ `dist/`
- ❌ `build/`

### Database Files
- ❌ `*.db`
- ❌ `*.sqlite`
- ❌ Database dumps with real data

### IDE Files
- ❌ `.vscode/launch.json.user`
- ❌ `.idea/` (except shared configs)
- ❌ `*.swp`, `*.swo`

---

## ✅ Files That SHOULD Be Committed

### Configuration
- ✅ `.gitignore`
- ✅ `.prettierrc`
- ✅ `.eslintrc.js`
- ✅ `package.json`
- ✅ `pnpm-workspace.yaml`
- ✅ `turbo.json`
- ✅ `.env.example`

### VS Code (Shared)
- ✅ `.vscode/settings.json`
- ✅ `.vscode/extensions.json`
- ✅ `.vscode/tasks.json`
- ✅ `.vscode/launch.json`

### Documentation
- ✅ `README.md`
- ✅ `CONTRIBUTING.md`
- ✅ `LICENSE`
- ✅ All files in `docs/`

### Source Code
- ✅ All `.py` files
- ✅ All `.ts`, `.tsx` files
- ✅ All `.css` files
- ✅ All `.json` config files

---

## 🧪 Code Quality Check

### Before Committing
```bash
# Format code
pnpm format

# Lint code
pnpm lint

# Type check
pnpm type-check

# Run tests (if applicable)
pnpm test
```

### Python Specific
```bash
cd apps/backend
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Format
black src/

# Sort imports
isort src/

# Lint
ruff check src/

# Type check
mypy src/
```

---

## 📝 Commit Message Check

### Format
```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Maintenance

### Examples
```bash
# Good ✅
git commit -m "feat(chat): add streaming response support"
git commit -m "fix(api): resolve CORS configuration issue"
git commit -m "docs(setup): update installation instructions"

# Bad ❌
git commit -m "fixed stuff"
git commit -m "updates"
git commit -m "WIP"
```

---

## 🔍 Final Verification

### Run These Commands
```bash
# 1. Check git status
git status

# 2. Review changes
git diff

# 3. Check staged files
git diff --cached

# 4. Search for secrets
git diff --cached | grep -iE "(api_key|password|secret|token|credential)"

# 5. Verify .gitignore is working
git check-ignore -v node_modules/
git check-ignore -v .env
git check-ignore -v venv/
```

### Expected Output
- `node_modules/` should be ignored
- `.env` should be ignored
- `venv/` should be ignored
- No secrets in diff output

---

## 🚨 If You Find Secrets in Staged Files

### STOP! Don't Commit!

1. **Unstage the file**
   ```bash
   git reset HEAD <file>
   ```

2. **Remove the secret**
   - Edit the file
   - Move secret to `.env` file
   - Use environment variable instead

3. **Verify it's gone**
   ```bash
   git diff <file>
   ```

4. **Stage again**
   ```bash
   git add <file>
   ```

---

## ✅ Ready to Commit?

### Final Checklist
- [ ] All secrets removed
- [ ] Code formatted
- [ ] Code linted
- [ ] Tests passing
- [ ] Documentation updated
- [ ] Commit message follows convention
- [ ] `.gitignore` working correctly
- [ ] Reviewed all changes

### Commit Commands
```bash
# Stage files
git add .

# Commit with message
git commit -m "type(scope): description"

# Push to GitHub
git push origin main
```

---

## 🎯 Quick Reference

### Safe to Commit
✅ Source code  
✅ Configuration files  
✅ Documentation  
✅ `.env.example`  
✅ Tests  

### Never Commit
❌ `.env` files  
❌ API keys  
❌ Passwords  
❌ `node_modules/`  
❌ `venv/`  
❌ Build artifacts  

---

## 📞 Need Help?

If unsure about committing a file:
1. Check `.gitignore`
2. Ask in GitHub Discussions
3. Review [SECURITY.md](.github/SECURITY.md)

---

**Remember**: Once pushed to GitHub, it's public forever (even if deleted later)!

*"Many AIs. One Zentara."*
