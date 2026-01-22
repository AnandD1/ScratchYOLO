# CI/CD and Code Quality Setup

This document describes the continuous integration and code quality tools configured for the ScratchYOLO project.

## Overview

The project uses modern Python tooling for code quality, testing, and continuous integration:

- **Black**: Code formatting
- **Ruff**: Fast linting and code analysis
- **pytest**: Testing framework with coverage
- **GitHub Actions**: Automated CI/CD pipeline
- **pre-commit**: Git hooks for quality checks

## Quick Start

### Install Development Tools

```bash
# Install all development dependencies
pip install -e ".[dev]"

# Or manually install individual tools
pip install black ruff pytest pytest-cov pytest-mock pre-commit
```

### Pre-commit Hooks (Optional)

Install pre-commit hooks to automatically check code quality before commits:

```bash
# Install pre-commit
pip install pre-commit

# Install the git hooks
pre-commit install

# Run manually on all files
pre-commit run --all-files
```

## Code Formatting

### Black

Black is an opinionated code formatter that ensures consistent code style.

**Configuration** (in `pyproject.toml`):
- Line length: 100 characters
- Target Python versions: 3.8, 3.9, 3.10, 3.11

**Usage**:
```bash
# Format all files
black .

# Check formatting without making changes
black --check .

# Format specific file or directory
black src/detection.py
black tests/
```

**IDE Integration**:
- **VS Code**: Install "Black Formatter" extension
- **PyCharm**: Settings → Tools → Black → Enable
- **Vim/Neovim**: Use `ale` or `coc-python`

## Linting

### Ruff

Ruff is an extremely fast Python linter written in Rust, replacing Flake8, isort, and more.

**Enabled Rules**:
- `E/W`: pycodestyle (style guide enforcement)
- `F`: Pyflakes (logical errors)
- `I`: isort (import sorting)
- `N`: pep8-naming (naming conventions)
- `UP`: pyupgrade (modern Python syntax)
- `B`: flake8-bugbear (bug detection)
- `C4`: flake8-comprehensions (comprehension optimization)
- `SIM`: flake8-simplify (code simplification)

**Usage**:
```bash
# Check all files
ruff check .

# Auto-fix issues
ruff check --fix .

# Check specific directory
ruff check src/

# Show statistics
ruff check --statistics .
```

**Per-file Ignores**:
- `__init__.py`: Allows unused imports (F401)
- `tests/*`: Relaxed rules for test code

## Testing

### pytest

Comprehensive test suite with 93 tests and 100% code coverage.

**Configuration** (in `pyproject.toml`):
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --cov=src --cov-report=term-missing --cov-report=html"
```

**Usage**:
```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_detection.py

# Run specific test
pytest tests/test_detection.py::TestDeduplicateBoxes::test_empty_list

# Run tests in parallel (install pytest-xdist)
pytest -n auto

# Run only failed tests
pytest --lf

# Verbose output
pytest -vv
```

**Coverage**:
- HTML report: Open `htmlcov/index.html` in browser
- Terminal report: Shows missing lines
- Current coverage: **100%**

## GitHub Actions CI

Automated CI pipeline runs on every push and pull request.

**File**: `.github/workflows/ci.yml`

### Pipeline Jobs

1. **Lint and Format Check**
   - Checks code formatting with Black
   - Runs Ruff linting
   - Runs on: Ubuntu (latest Python 3.10)

2. **Test Matrix**
   - Tests on multiple OS: Ubuntu, Windows, macOS
   - Tests on Python versions: 3.8, 3.9, 3.10, 3.11, 3.12
   - Generates coverage reports
   - Uploads to Codecov (optional)

3. **Integration Tests**
   - Verifies imports work correctly
   - Checks configuration files
   - Runs after lint and test jobs

4. **Security Check**
   - Scans dependencies for vulnerabilities
   - Uses `safety` tool

5. **Build Check**
   - Builds distribution packages
   - Validates package metadata with `twine`
   - Uploads artifacts for download

### CI Status Badge

Add to your README.md:

```markdown
![CI](https://github.com/your-username/scratchy/workflows/CI/badge.svg)
```

### Local CI Simulation

Run all CI checks locally before pushing:

```bash
# Using Make (if on Linux/macOS)
make ci

# Manual commands
black --check .
ruff check .
pytest --cov=src --cov-report=term
```

## Makefile Commands

Convenient shortcuts for common tasks (Linux/macOS/WSL):

```bash
make help          # Show all available commands
make install       # Install production dependencies
make install-dev   # Install development dependencies
make format        # Format code with Black and Ruff
make lint          # Run linting checks
make test          # Run tests
make test-cov      # Run tests with HTML coverage report
make clean         # Remove build artifacts and cache
make run           # Run Streamlit application
make check         # Run format + lint + test
make ci            # Simulate CI pipeline locally
make build         # Build distribution packages
```

## Code Quality Metrics

### Current Status

✅ **Formatting**: 100% Black compliant  
✅ **Linting**: 0 Ruff errors  
✅ **Testing**: 93/93 tests passing  
✅ **Coverage**: 100% code coverage  
✅ **Security**: No known vulnerabilities  

### Quality Gates

Before merging to main:
- [ ] All tests pass
- [ ] Code coverage ≥ 90%
- [ ] No linting errors
- [ ] Code formatted with Black
- [ ] Documentation updated
- [ ] CHANGELOG updated (if applicable)

## Troubleshooting

### Common Issues

**Issue**: `black --check` fails after running `black .`
```bash
# Solution: Check git line endings
git config core.autocrlf false
```

**Issue**: Ruff shows errors that seem incorrect
```bash
# Solution: Update ruff to latest version
pip install --upgrade ruff
```

**Issue**: Tests fail only in CI
```bash
# Solution: Check Python version compatibility
# Ensure code works on minimum supported version (3.8)
```

**Issue**: Pre-commit hooks are slow
```bash
# Solution: Update pre-commit hooks
pre-commit autoupdate
```

### Getting Help

- **Documentation**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Style Guide**: See [STYLE_GUIDE.md](STYLE_GUIDE.md)
- **Issues**: Create a GitHub issue
- **Discussions**: Use GitHub Discussions

## Best Practices

### Development Workflow

1. **Start work**: Pull latest changes
   ```bash
   git pull origin main
   ```

2. **Create branch**: Use descriptive name
   ```bash
   git checkout -b feature/new-feature
   ```

3. **Code**: Write code following style guide
   
4. **Format**: Run Black
   ```bash
   black .
   ```

5. **Lint**: Fix Ruff issues
   ```bash
   ruff check --fix .
   ```

6. **Test**: Ensure tests pass
   ```bash
   pytest
   ```

7. **Commit**: Use conventional commits
   ```bash
   git commit -m "feat: add new detection feature"
   ```

8. **Push**: Push to your branch
   ```bash
   git push origin feature/new-feature
   ```

9. **PR**: Create pull request on GitHub

### Commit Message Format

Follow conventional commits:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Formatting
- `refactor:` Code restructuring
- `test:` Adding tests
- `chore:` Maintenance

Examples:
```bash
git commit -m "feat: add GPU acceleration support"
git commit -m "fix: resolve bounding box overlap calculation"
git commit -m "docs: update API documentation"
git commit -m "test: add tests for image preprocessing"
```

## Configuration Files

### `pyproject.toml`

Central configuration for all tools:
- Black settings
- Ruff rules and exclusions
- pytest configuration
- Project metadata

### `.pre-commit-config.yaml`

Pre-commit hooks configuration:
- Formatting checks
- Linting checks
- File checks (trailing whitespace, etc.)
- Type checking with mypy

### `.github/workflows/ci.yml`

GitHub Actions workflow:
- Multi-OS testing
- Multi-Python version testing
- Coverage reporting
- Security scanning
- Build validation

### `.gitignore`

Excludes:
- Virtual environments
- Cache files (`__pycache__`, `.pytest_cache`)
- IDE settings
- Build artifacts
- Model files (*.pt)
- Data files

## Integration with IDEs

### Visual Studio Code

**Recommended Extensions**:
- Python (Microsoft)
- Black Formatter
- Ruff
- Test Explorer UI
- Coverage Gutters

**Settings** (`.vscode/settings.json`):
```json
{
    "python.formatting.provider": "black",
    "python.linting.enabled": true,
    "python.linting.ruffEnabled": true,
    "python.testing.pytestEnabled": true,
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    }
}
```

### PyCharm

**Settings**:
1. Tools → Black → Enable on code reformat
2. Tools → External Tools → Add Ruff
3. Run → Edit Configurations → Add pytest
4. Enable auto-import organization

## Resources

- [Black Documentation](https://black.readthedocs.io/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Pre-commit Documentation](https://pre-commit.com/)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

**Last Updated**: January 2026  
**Maintained by**: ScratchYOLO Team
