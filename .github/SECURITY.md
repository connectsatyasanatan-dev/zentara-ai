# Security Policy

## 🔒 Reporting Security Vulnerabilities

If you discover a security vulnerability in Zentara AI, please report it responsibly:

1. **DO NOT** open a public GitHub issue
2. Email: [your-email@example.com] (replace with actual email)
3. Include detailed information about the vulnerability
4. Allow reasonable time for a fix before public disclosure

## 🛡️ Security Best Practices

### For Contributors

#### Never Commit Secrets
- ❌ API keys
- ❌ Database passwords
- ❌ Private keys
- ❌ Access tokens
- ❌ Any `.env` files (except `.env.example`)

#### Before Committing
```bash
# Check what will be committed
git status

# Review changes
git diff

# Ensure no secrets in staged files
git diff --cached
```

#### If You Accidentally Commit Secrets
1. **Immediately** rotate/revoke the exposed credentials
2. Remove from git history:
   ```bash
   git filter-branch --force --index-filter \
   "git rm --cached --ignore-unmatch PATH-TO-FILE" \
   --prune-empty --tag-name-filter cat -- --all
   ```
3. Force push (if already pushed)
4. Notify maintainers

### Environment Variables

#### Safe to Commit
- ✅ `.env.example` (template with placeholder values)
- ✅ Documentation about environment variables

#### Never Commit
- ❌ `.env`
- ❌ `.env.local`
- ❌ `.env.development`
- ❌ `.env.production`
- ❌ Any file with real API keys or passwords

### API Keys

#### Obtaining API Keys
All API keys should be obtained from official sources:
- **Groq**: https://console.groq.com
- **Gemini**: https://ai.google.dev
- **DeepSeek**: https://platform.deepseek.com
- **HuggingFace**: https://huggingface.co/settings/tokens

#### Storing API Keys
- Store in `.env.development` (local only)
- Use environment variables in production
- Never hardcode in source code
- Use secret management tools in production

### Database Security

#### Development
- Use separate credentials for development
- Never use production credentials locally
- Keep database passwords in `.env` files

#### Production
- Use strong, unique passwords
- Enable SSL/TLS connections
- Restrict network access
- Regular backups
- Use read-only users where appropriate

## 🔍 Security Checklist

### Before Every Commit
- [ ] No API keys in code
- [ ] No passwords in code
- [ ] No `.env` files (except `.env.example`)
- [ ] No private keys or certificates
- [ ] No database credentials
- [ ] No hardcoded secrets

### Before Every Push
- [ ] Review all commits
- [ ] Check for sensitive data
- [ ] Verify `.gitignore` is working
- [ ] Test with fresh clone

### Regular Security Practices
- [ ] Rotate API keys periodically
- [ ] Update dependencies regularly
- [ ] Review security advisories
- [ ] Monitor for unusual activity
- [ ] Keep production secrets separate

## 🚨 Known Security Considerations

### Current Implementation
- API keys stored in environment variables ✅
- Database credentials in `.env` files ✅
- CORS configured for specific origins ✅
- Rate limiting implemented ✅

### Future Enhancements
- [ ] Add authentication/authorization
- [ ] Implement API key rotation
- [ ] Add request signing
- [ ] Enable audit logging
- [ ] Add intrusion detection

## 📚 Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [GitHub Security Best Practices](https://docs.github.com/en/code-security)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security_warnings.html)
- [Node.js Security Best Practices](https://nodejs.org/en/docs/guides/security/)

## 🆘 Support

For security-related questions:
- GitHub Discussions (for general questions)
- Email (for sensitive issues)

---

**Remember**: Security is everyone's responsibility. When in doubt, ask!

*"Many AIs. One Zentara."*
