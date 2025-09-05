# 🤝 Contributing to AI-Driven Browser Agent

Thank you for your interest in contributing to the AI-Driven Browser Agent! We welcome contributions from developers of all skill levels. This document will guide you through the contribution process.

## 📋 Table of Contents

- [Code of Conduct](#-code-of-conduct)
- [Getting Started](#-getting-started)
- [Development Setup](#-development-setup)
- [Contributing Guidelines](#-contributing-guidelines)
- [Branch Strategy](#-branch-strategy)
- [Pull Request Process](#-pull-request-process)
- [Issue Guidelines](#-issue-guidelines)
- [Code Style](#-code-style)
- [Testing](#-testing)
- [Documentation](#-documentation)

## 🤝 Code of Conduct

This project adheres to a code of conduct that we expect all contributors to follow. Please be respectful, inclusive, and collaborative in all interactions.

### Our Standards

- Use welcoming and inclusive language
- Be respectful of differing viewpoints and experiences
- Gracefully accept constructive criticism
- Focus on what is best for the community
- Show empathy towards other community members

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic understanding of browser automation
- Familiarity with async/await programming

### Quick Setup

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/AI-Browser-Agent.git
   cd AI-Browser-Agent
   ```

3. **Set up the development environment**:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # Linux/Mac
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Add your GEMINI_API_KEY to .env
   ```

## 🛠️ Development Setup

### Environment Variables

Create a `.env` file with:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_API_URL=https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent
```

### Project Structure

```
Browser_agent/
├── agent/                  # Core AI agent modules
│   ├── browser_agent.py   # Main orchestrator
│   ├── executor.py        # Action execution engine
│   ├── planner.py         # AI planning logic
│   ├── task.py           # Task management
│   └── utils.py          # Utility functions
├── config/               # Configuration files
├── prompts/              # AI system prompts
├── tests/                # Test files
└── docs/                 # Documentation
```

## 📝 Contributing Guidelines

### Types of Contributions

We welcome several types of contributions:

1. **🐛 Bug Reports** - Help us identify and fix issues
2. **✨ Feature Requests** - Suggest new functionality
3. **🔧 Code Contributions** - Implement features or fix bugs
4. **📚 Documentation** - Improve or expand documentation
5. **🧪 Testing** - Add or improve test coverage
6. **🎨 UI/UX Improvements** - Enhance user experience

### What We're Looking For

- **AI Model Integration**: Support for additional AI models (OpenAI, Anthropic, etc.)
- **Browser Compatibility**: Support for Firefox, Safari, Edge
- **Error Handling**: Improved error recovery and resilience
- **Performance**: Speed and efficiency improvements
- **Security**: Security enhancements and best practices
- **Documentation**: Better examples, tutorials, and API docs

## 🌿 Branch Strategy

### Branch Naming Convention

Use descriptive branch names with prefixes:

```bash
feature/add-openai-support
bugfix/javascript-evaluation-error
docs/contributing-guidelines
hotfix/critical-security-patch
```

### Branch Rules

- **🔥 `master` branch**: This is our main development branch
- **📦 `main` branch**: Stable releases and production-ready code
- **🔧 Feature branches**: Create from `master`, merge back to `master`
- **🐛 Hotfix branches**: Create from `main` for critical fixes

### **Important: Always create pull requests targeting the `master` branch**

## 🔄 Pull Request Process

### Before Submitting

1. **Update from master**:
   ```bash
   git checkout master
   git pull origin master
   git checkout your-feature-branch
   git rebase master
   ```

2. **Run tests**:
   ```bash
   python -m pytest tests/
   ```

3. **Check code style**:
   ```bash
   python -m black agent/
   python -m flake8 agent/
   ```

### Pull Request Template

When creating a pull request, please include:

```markdown
## 📝 Description
Brief description of changes

## 🔧 Type of Change
- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## 🧪 Testing
- [ ] Tests pass locally
- [ ] Added tests for new functionality
- [ ] Manual testing completed

## 📚 Documentation
- [ ] Updated relevant documentation
- [ ] Added inline code comments
- [ ] Updated README if needed

## 🔗 Related Issues
Closes #(issue number)
```

### Review Process

1. **Automated Checks**: All PRs must pass automated tests
2. **Code Review**: At least one maintainer review required
3. **Testing**: Manual testing for significant changes
4. **Documentation**: Ensure documentation is updated

## 🐛 Issue Guidelines

### Bug Reports

Use the bug report template:

```markdown
**🐛 Bug Description**
A clear description of what the bug is.

**🔄 Steps to Reproduce**
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**✅ Expected Behavior**
What you expected to happen.

**❌ Actual Behavior**
What actually happened.

**🖥️ Environment**
- OS: [e.g. Windows 10]
- Python Version: [e.g. 3.9]
- Browser: [e.g. Chromium]

**📸 Screenshots**
If applicable, add screenshots.
```

### Feature Requests

Use the feature request template:

```markdown
**✨ Feature Description**
A clear description of the feature you'd like to see.

**🎯 Use Case**
Describe the use case and why this feature would be valuable.

**💡 Proposed Solution**
Describe your proposed solution.

**🔄 Alternatives**
Any alternative solutions you've considered.
```

## 🎨 Code Style

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: 100 characters
- **Imports**: Group imports (standard library, third-party, local)
- **Docstrings**: Use Google-style docstrings
- **Type hints**: Use type hints for function signatures

### Code Formatting

Use these tools for consistent formatting:

```bash
# Install dev dependencies
pip install black flake8 isort mypy

# Format code
black agent/ tests/
isort agent/ tests/

# Check style
flake8 agent/ tests/
mypy agent/
```

### Example Code Style

```python
from typing import Dict, List, Optional
import asyncio

from playwright.async_api import Page


class BrowserAgent:
    """AI-driven browser automation agent.
    
    This class provides intelligent browser automation capabilities
    using AI for decision-making and adaptive execution.
    
    Args:
        api_key: The Gemini API key for AI functionality
        headless: Whether to run browser in headless mode
    """
    
    def __init__(self, api_key: str, headless: bool = False) -> None:
        self.api_key = api_key
        self.headless = headless
        self._page: Optional[Page] = None
    
    async def execute_goal(self, goal: str) -> Dict[str, any]:
        """Execute a natural language goal using AI planning.
        
        Args:
            goal: Natural language description of what to accomplish
            
        Returns:
            Dictionary containing execution results and metadata
            
        Raises:
            ValueError: If goal is empty or invalid
        """
        if not goal.strip():
            raise ValueError("Goal cannot be empty")
            
        # Implementation here...
        return {"success": True, "message": "Goal completed"}
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=agent tests/

# Run specific test file
python -m pytest tests/test_executor.py

# Run tests with verbose output
python -m pytest -v
```

### Writing Tests

- Write tests for all new functionality
- Use descriptive test names
- Include both positive and negative test cases
- Mock external dependencies (AI API calls, browser interactions)

### Test Structure

```python
import pytest
from unittest.mock import AsyncMock, patch

from agent.executor import BrowserExecutor


class TestBrowserExecutor:
    """Test cases for BrowserExecutor class."""
    
    @pytest.fixture
    async def executor(self):
        """Create a test executor instance."""
        executor = BrowserExecutor()
        await executor.setup()
        yield executor
        await executor.cleanup()
    
    async def test_goto_success(self, executor):
        """Test successful navigation to URL."""
        result = await executor.handle_goto({"url": "https://example.com"})
        assert result["success"] is True
        assert "example.com" in result["url"]
    
    async def test_goto_invalid_url(self, executor):
        """Test navigation with invalid URL."""
        result = await executor.handle_goto({"url": "invalid-url"})
        assert result["success"] is False
        assert "error" in result
```

## 📚 Documentation

### Documentation Standards

- **Clear and concise**: Write for developers of all skill levels
- **Examples**: Include code examples for all major features
- **Up-to-date**: Keep documentation in sync with code changes
- **Comprehensive**: Cover both usage and API reference

### Documentation Types

1. **README.md**: Project overview and quick start
2. **API Documentation**: Detailed function/class documentation
3. **Tutorials**: Step-by-step guides for common use cases
4. **Contributing Guide**: This document
5. **Changelog**: Record of all notable changes

### Updating Documentation

When making changes:

1. Update relevant docstrings
2. Update README.md if needed
3. Add examples for new features
4. Update API documentation
5. Consider adding tutorial content

## 🏆 Recognition

### Contributors

We recognize all contributors in:

- **README.md**: Contributors section
- **GitHub**: Contributor graphs and statistics
- **Releases**: Credit in release notes
- **Special Recognition**: Outstanding contributions highlighted

### Types of Recognition

- **Code Contributors**: Those who submit merged PRs
- **Issue Reporters**: Those who report bugs or suggest features
- **Documentation Contributors**: Those who improve docs
- **Community Contributors**: Those who help others in issues/discussions

## 🆘 Getting Help

### Where to Get Help

1. **GitHub Issues**: For bugs and feature requests
2. **GitHub Discussions**: For questions and general discussion
3. **Documentation**: Check existing docs first
4. **Code Examples**: Look at existing code for patterns

### Questions

Before asking questions:

1. Check existing issues and discussions
2. Read the documentation
3. Look at code examples
4. Try debugging with verbose logging

When asking questions, include:

- Clear description of what you're trying to do
- Code you've tried
- Error messages (full stack traces)
- Environment details

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

<div align="center">

### 🙏 Thank You for Contributing!

**Your contributions make this project better for everyone.**

[![Contributors](https://img.shields.io/badge/Contributors-Welcome-brightgreen.svg?style=for-the-badge)](https://github.com/deekshithgowda85/AI-Browser-Agent/graphs/contributors)

</div>
