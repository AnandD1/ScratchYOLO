# Contributing to ScratchYOLO

Thank you for considering contributing to ScratchYOLO! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Reporting Bugs](#reporting-bugs)
- [Feature Requests](#feature-requests)

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the project's coding standards

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/scratchy.git
   cd scratchy
   ```
3. **Add upstream remote**:
   ```bash
   git remote add upstream https://github.com/original-owner/scratchy.git
   ```

## Development Setup

### 1. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install production dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -e ".[dev]"
```

### 3. Install Pre-commit Hooks (Recommended)

```bash
pip install pre-commit
pre-commit install
```

This will automatically run formatting and linting checks before each commit.

### 4. Verify Setup

```bash
# Run tests
pytest

# Check formatting
black --check .

# Check linting
ruff check .
```

## Coding Standards

Please read and follow our [Style Guide](STYLE_GUIDE.md). Key points:

### Formatting

- **Tool**: Black (line length: 100)
- **Command**: `black .`

### Linting

- **Tool**: Ruff
- **Command**: `ruff check .`
- **Auto-fix**: `ruff check --fix .`

### Type Hints

- Add type hints to all function signatures
- Use `from typing import ...` for complex types

### Documentation

- Use Google-style docstrings
- Document all public functions and classes
- Include examples in docstrings when helpful

### Testing

- Write tests for all new features
- Maintain or improve code coverage (aim for 90%+)
- Use descriptive test names
- One test file per source file

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_detection.py

# Run specific test
pytest tests/test_detection.py::TestDeduplicateBoxes::test_empty_list
```

### Writing Tests

Example test structure:

```python
"""Unit tests for feature X."""

import pytest
from src.module import function_to_test


class TestFeatureX:
    """Test cases for feature X."""
    
    def test_basic_case(self):
        """Test basic functionality."""
        result = function_to_test(input_data)
        assert result == expected_output
    
    def test_edge_case(self):
        """Test edge case handling."""
        result = function_to_test(edge_case_data)
        assert result == expected_edge_output
```

## Submitting Changes

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### 2. Make Your Changes

- Follow the coding standards
- Write tests for new features
- Update documentation if needed
- Keep commits focused and atomic

### 3. Run Quality Checks

```bash
# Format code
black .

# Fix linting issues
ruff check --fix .

# Run tests
pytest

# Or use the Makefile
make check
```

### 4. Commit Your Changes

Use clear, descriptive commit messages:

```bash
git add .
git commit -m "feat: Add support for new detection model"
```

**Commit Message Format**:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Adding or updating tests
- `refactor:` Code refactoring
- `style:` Formatting changes
- `chore:` Maintenance tasks

### 5. Update Your Branch

```bash
# Fetch latest changes from upstream
git fetch upstream

# Rebase on upstream/main
git rebase upstream/main

# If conflicts, resolve them and continue
git rebase --continue
```

### 6. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 7. Create a Pull Request

1. Go to the original repository on GitHub
2. Click "New Pull Request"
3. Select your fork and branch
4. Fill out the PR template:
   - **Title**: Clear, concise description
   - **Description**: What changed and why
   - **Related Issues**: Link to any related issues
   - **Testing**: How you tested the changes
   - **Screenshots**: If applicable

### Pull Request Checklist

- [ ] Code follows the style guide
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No merge conflicts
- [ ] Commit messages are clear
- [ ] PR description is complete

## Reporting Bugs

### Before Reporting

1. Check if the bug has already been reported
2. Try to reproduce the issue
3. Gather relevant information

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g., Windows 10, Ubuntu 22.04]
 - Python version: [e.g., 3.10.5]
 - Package version: [e.g., 1.0.0]

**Additional context**
Any other context about the problem.
```

## Feature Requests

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
Alternative solutions or features you've considered.

**Additional context**
Any other context or screenshots about the feature request.
```

## Development Workflow

### Typical Development Cycle

1. **Sync with upstream**:
   ```bash
   git fetch upstream
   git checkout main
   git merge upstream/main
   ```

2. **Create feature branch**:
   ```bash
   git checkout -b feature/my-feature
   ```

3. **Develop and test**:
   ```bash
   # Make changes
   # Run tests
   pytest
   ```

4. **Format and lint**:
   ```bash
   black .
   ruff check --fix .
   ```

5. **Commit changes**:
   ```bash
   git add .
   git commit -m "feat: description"
   ```

6. **Push and create PR**:
   ```bash
   git push origin feature/my-feature
   # Create PR on GitHub
   ```

## Questions?

- **GitHub Issues**: For bug reports and feature requests
- **GitHub Discussions**: For questions and general discussion
- **Email**: your.email@example.com

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to ScratchYOLO! 🚀
