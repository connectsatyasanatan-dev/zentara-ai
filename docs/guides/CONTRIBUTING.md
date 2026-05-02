# Contributing to Zentara AI

> Thank you for your interest in contributing to Zentara AI! 🎉

---

## 📋 Table of Contents
1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Workflow](#development-workflow)
4. [Coding Standards](#coding-standards)
5. [Commit Guidelines](#commit-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Testing Guidelines](#testing-guidelines)

---

## 🤝 Code of Conduct

### Our Pledge
We are committed to providing a welcoming and inclusive environment for all contributors.

### Expected Behavior
- Be respectful and considerate
- Welcome newcomers and help them get started
- Accept constructive criticism gracefully
- Focus on what is best for the community

### Unacceptable Behavior
- Harassment, discrimination, or offensive comments
- Trolling or insulting/derogatory comments
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

---

## 🚀 Getting Started

### 1. Fork the Repository
```bash
# Click "Fork" on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/zentara-ai.git
cd zentara-ai
```

### 2. Add Upstream Remote
```bash
git remote add upstream https://github.com/ORIGINAL_OWNER/zentara-ai.git
git fetch upstream
```

### 3. Setup Development Environment
Follow the [Setup Guide](./SETUP.md) to configure your local environment.

---

## 🔄 Development Workflow

### 1. Create a Feature Branch
```bash
# Update your main branch
git checkout main
git pull upstream main

# Create feature branch
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### Branch Naming Convention
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `refactor/` - Code refactoring
- `test/` - Adding tests
- `chore/` - Maintenance tasks

### 2. Make Your Changes
- Write clean, readable code
- Follow coding standards (see below)
- Add tests for new features
- Update documentation as needed

### 3. Test Your Changes
```bash
# Backend tests
cd apps/backend
pytest

# Frontend tests
cd apps/Frontend
pnpm test

# Run all tests
pnpm test
```

### 4. Commit Your Changes
Follow our [Commit Guidelines](#commit-guidelines)

### 5. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```
Then create a Pull Request on GitHub.

---

## 💻 Coding Standards

### Python (Backend)

#### Style Guide
- Follow **PEP 8** style guide
- Use **Black** for formatting (line length: 88)
- Use **isort** for import sorting
- Use **type hints** everywhere

#### Example
```python
from typing import Optional, List
from pydantic import BaseModel


class User(BaseModel):
    """User model with type hints."""
    
    id: int
    email: str
    name: Optional[str] = None
    is_active: bool = True


async def get_user(user_id: int) -> Optional[User]:
    """
    Retrieve user by ID.
    
    Args:
        user_id: The user's unique identifier
        
    Returns:
        User object if found, None otherwise
    """
    # Implementation
    pass
```

#### Tools
```bash
# Format code
black src/

# Sort imports
isort src/

# Lint code
ruff check src/

# Type check
mypy src/
```

### TypeScript/JavaScript (Frontend)

#### Style Guide
- Use **TypeScript** for all new code
- Follow **Airbnb Style Guide** principles
- Use **Prettier** for formatting
- Use **ESLint** for linting

#### Example
```typescript
interface User {
  id: number;
  email: string;
  name?: string;
  isActive: boolean;
}

/**
 * Fetch user by ID
 * @param userId - The user's unique identifier
 * @returns Promise resolving to User or null
 */
async function getUser(userId: number): Promise<User | null> {
  // Implementation
  return null;
}
```

#### Tools
```bash
# Format code
pnpm format

# Lint code
pnpm lint

# Type check
pnpm type-check
```

### CSS

#### Guidelines
- Use **plain CSS** (no Tailwind)
- Use **CSS custom properties** for theming
- Follow **BEM naming convention** for classes
- Mobile-first responsive design

#### Example
```css
/* Component: chat-message */
.chat-message {
  padding: var(--spacing-md);
  border-radius: var(--radius-md);
  background-color: var(--surface);
}

.chat-message__content {
  color: var(--text);
  font-size: var(--font-size-base);
}

.chat-message--user {
  background-color: var(--primary);
}

/* Responsive */
@media (max-width: 768px) {
  .chat-message {
    padding: var(--spacing-sm);
  }
}
```

---

## 📝 Commit Guidelines

### Conventional Commits
We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification.

### Format
```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks
- `perf`: Performance improvements

### Examples
```bash
# Feature
git commit -m "feat(chat): add streaming response support"

# Bug fix
git commit -m "fix(api): resolve CORS issue with frontend"

# Documentation
git commit -m "docs(setup): update installation instructions"

# Multiple lines
git commit -m "feat(auth): implement JWT authentication

- Add login endpoint
- Add token validation middleware
- Update user model with password hash

Closes #123"
```

### Rules
- Use present tense ("add" not "added")
- Use imperative mood ("move" not "moves")
- First line max 72 characters
- Reference issues and PRs when applicable

---

## 🔀 Pull Request Process

### Before Submitting
- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No console.log or print statements
- [ ] Branch is up to date with main

### PR Title
Follow conventional commit format:
```
feat(chat): add message editing functionality
```

### PR Description Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How to test these changes

## Screenshots (if applicable)
Add screenshots here

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or documented)

## Related Issues
Closes #123
```

### Review Process
1. Automated checks must pass (CI/CD)
2. At least one maintainer approval required
3. All review comments addressed
4. Branch up to date with main
5. Squash and merge (maintainers will handle)

---

## 🧪 Testing Guidelines

### Backend Testing

#### Unit Tests
```python
import pytest
from src.services.chat import ChatService


@pytest.mark.asyncio
async def test_send_message():
    """Test sending a chat message."""
    service = ChatService()
    result = await service.send_message("Hello")
    assert result is not None
    assert result.content == "Hello"
```

#### Integration Tests
```python
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_endpoint():
    """Test health check endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

### Frontend Testing

#### Component Tests
```typescript
import { render, screen } from "@testing-library/react";
import { ChatMessage } from "./chat-message";

describe("ChatMessage", () => {
  it("renders message content", () => {
    render(<ChatMessage content="Hello" role="user" />);
    expect(screen.getByText("Hello")).toBeInTheDocument();
  });
});
```

#### Integration Tests
```typescript
import { renderHook, waitFor } from "@testing-library/react";
import { useChatStream } from "./use-chat-stream";

describe("useChatStream", () => {
  it("streams messages correctly", async () => {
    const { result } = renderHook(() => useChatStream());
    
    result.current.sendMessage("Hello");
    
    await waitFor(() => {
      expect(result.current.messages).toHaveLength(2);
    });
  });
});
```

### Test Coverage
- Aim for **80%+ coverage**
- All new features must have tests
- Bug fixes should include regression tests

---

## 🎯 Areas to Contribute

### Good First Issues
Look for issues labeled `good-first-issue` - these are great for newcomers!

### High Priority Areas
- AI provider integrations
- Smart routing improvements
- UI/UX enhancements
- Documentation improvements
- Test coverage
- Performance optimizations

### Feature Requests
Check existing issues before creating new feature requests.

---

## 📚 Resources

### Documentation
- [Setup Guide](./SETUP.md)
- [Architecture Overview](../architecture/OVERVIEW.md)
- [API Documentation](../architecture/API.md)

### External Resources
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Next.js Documentation](https://nextjs.org/docs)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Python PEP 8](https://pep8.org/)

---

## 🆘 Getting Help

### Questions?
- Check existing [GitHub Discussions](https://github.com/[username]/zentara-ai/discussions)
- Ask in our Discord (coming soon)
- Comment on related issues

### Found a Bug?
1. Check if it's already reported
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - Environment details

---

## 🎉 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to Zentara AI!** 🚀

*"Many AIs. One Zentara."*
