# 🧪 Tests for AI-Driven Browser Agent

This directory contains all test files for the AI-Browser-Agent project.

## 📋 Test Structure

```
tests/
├── __init__.py                 # Test package initialization
├── conftest.py                # Pytest configuration and fixtures
├── test_browser_agent.py      # Main agent tests
├── test_executor.py           # Executor component tests
├── test_planner.py            # Planner component tests
├── test_utils.py              # Utility function tests
├── integration/               # Integration tests
│   ├── __init__.py
│   ├── test_youtube.py        # YouTube automation tests
│   ├── test_google.py         # Google search tests
│   └── test_websites.py       # Various website tests
├── unit/                      # Unit tests
│   ├── __init__.py
│   ├── test_javascript.py     # JavaScript injection tests
│   ├── test_selectors.py      # Element selector tests
│   └── test_ai_calls.py       # AI API interaction tests
└── fixtures/                  # Test data and fixtures
    ├── sample_pages.html
    ├── test_responses.json
    └── mock_data.py
```

## 🚀 Running Tests

### All Tests

```bash
pytest
```

### Specific Test Categories

```bash
# Unit tests only
pytest tests/unit/

# Integration tests only
pytest tests/integration/

# Specific test file
pytest tests/test_executor.py

# Specific test function
pytest tests/test_executor.py::test_goto_success
```

### With Coverage

```bash
pytest --cov=agent --cov-report=html
```

### Verbose Output

```bash
pytest -v
```

## 🧪 Test Categories

### Unit Tests

- Test individual functions and methods
- Mock external dependencies
- Fast execution
- High coverage

### Integration Tests

- Test component interactions
- Use real browser instances
- Test with real websites (carefully)
- End-to-end workflows

### Performance Tests

- Measure execution time
- Monitor memory usage
- API call efficiency
- Token usage optimization

## 🔧 Test Configuration

### Environment Variables

Create a `.env.test` file for test-specific configuration:

```env
GEMINI_API_KEY=test_api_key_here
HEADLESS_MODE=true
MIN_INTERVAL=0.1
LOG_LEVEL=DEBUG
```

### Fixtures

Common test fixtures are defined in `conftest.py`:

- `browser_agent`: Configured agent instance
- `mock_page`: Mocked browser page
- `sample_html`: Sample HTML content
- `mock_ai_response`: Mocked AI API responses

## 📝 Writing Tests

### Test Naming Convention

```python
def test_function_name_expected_outcome():
    """Test description."""
    pass

def test_handle_goto_success():
    """Test successful navigation to URL."""
    pass

def test_search_with_invalid_query_returns_error():
    """Test search with invalid query returns appropriate error."""
    pass
```

### Test Structure

```python
import pytest
from unittest.mock import AsyncMock, patch

class TestBrowserExecutor:
    """Test cases for BrowserExecutor class."""

    async def test_method_name(self, fixture_name):
        """Test description."""
        # Arrange
        expected_result = {"success": True}

        # Act
        result = await executor.method_under_test()

        # Assert
        assert result == expected_result
```

### Mocking Guidelines

- Mock external APIs (Gemini AI)
- Mock browser interactions when testing logic
- Use real browser for integration tests
- Mock time-sensitive operations

## 🎯 Test Coverage Goals

- **Overall Coverage**: > 90%
- **Critical Paths**: 100%
- **Error Handling**: 100%
- **New Features**: 100%

## 🔍 Debugging Tests

### Verbose Logging

```bash
pytest -v -s --log-level=DEBUG
```

### Run Single Test with Debugging

```bash
pytest tests/test_executor.py::test_specific_function -v -s
```

### Browser Debugging

For integration tests, you can run with headed browser:

```bash
HEADLESS_MODE=false pytest tests/integration/
```

## 🤝 Contributing Tests

When contributing new features:

1. **Write tests first** (TDD approach)
2. **Test both success and failure cases**
3. **Include edge cases**
4. **Mock external dependencies**
5. **Update this documentation**

### Test PR Checklist

- [ ] All new code has tests
- [ ] Tests pass locally
- [ ] Coverage maintains > 90%
- [ ] No flaky tests
- [ ] Tests are documented

## 🚨 Known Issues

### Flaky Tests

Some tests may be flaky due to:

- Network timeouts
- Browser timing issues
- AI API rate limiting

### Workarounds

- Retry failed tests
- Use appropriate timeouts
- Mock unreliable dependencies

## 📊 Test Reports

Test reports are generated in:

- `htmlcov/`: Coverage HTML reports
- `pytest_reports/`: Test execution reports
- `performance/`: Performance benchmarks

## 🔧 Continuous Integration

Tests run automatically on:

- Pull requests to master
- Pushes to master branch
- Scheduled nightly runs

See `.github/workflows/ci.yml` for CI configuration.
