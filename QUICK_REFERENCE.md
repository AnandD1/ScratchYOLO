# Quick Reference - Development Commands

## Essential Commands

### Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
pip install -e ".[dev]"
```

### Code Quality

```bash
# Format code
black .

# Lint code
ruff check .
ruff check --fix .

# Pre-commit checks
pre-commit run --all-files
```

### Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test
pytest tests/test_detection.py::TestDeduplicateBoxes::test_empty_list
```

### Running Application

```bash
# Run Streamlit app
streamlit run app/streamlit_app.py

# Or use legacy entry point
streamlit run app.py
```

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/my-feature

# Stage changes
git add .

# Commit with conventional format
git commit -m "feat: add new feature"

# Push to remote
git push origin feature/my-feature
```

## Before Committing

✅ Format: `black .`  
✅ Lint: `ruff check --fix .`  
✅ Test: `pytest`  
✅ Coverage: Check it's ≥90%  

## CI Pipeline Jobs

1. **Lint & Format** - Black + Ruff checks
2. **Tests** - Multi-OS, multi-Python version
3. **Integration** - Import and config checks
4. **Security** - Vulnerability scanning
5. **Build** - Package validation

## File Structure

```
ScratchYOLO/
├── .github/workflows/ci.yml   # CI/CD pipeline
├── src/                       # Source code
├── tests/                     # Test files
├── app/                       # Streamlit app
├── pyproject.toml             # Tool configuration
├── .pre-commit-config.yaml    # Pre-commit hooks
├── STYLE_GUIDE.md             # Code style guide
├── CONTRIBUTING.md            # Contribution guidelines
└── CI_CD_SETUP.md             # CI/CD documentation
```

## Test Coverage

Current: **100%** ✅

```
src/__init__.py       100%
src/config.py         100%
src/detection.py      100%
src/reporting.py      100%
src/utils.py          100%
src/visualization.py  100%
```

## Common Issues

**Black formatting fails**: Check line endings  
**Ruff shows errors**: Run `ruff check --fix .`  
**Tests fail in CI**: Check Python version compatibility  
**Pre-commit slow**: Run `pre-commit autoupdate`  

## Resources

📚 [Style Guide](STYLE_GUIDE.md)  
🤝 [Contributing](CONTRIBUTING.md)  
🔧 [CI/CD Setup](CI_CD_SETUP.md)  
📖 [README](README.md)  
