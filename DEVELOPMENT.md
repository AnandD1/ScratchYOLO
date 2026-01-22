# Development Guide

## Getting Started with Development

### Setting Up Development Environment

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd ScratchYOLO
   ```

2. **Create and activate virtual environment**:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies with dev tools**:
   ```bash
   pip install -e ".[dev]"
   ```

## Running the Application

### Production Mode
```bash
streamlit run app/streamlit_app.py
```

### Development Mode
The legacy `app.py` file will redirect to the new structure:
```bash
streamlit run app.py  # Shows migration notice, then redirects
```

## Testing

### Run All Tests
```bash
pytest
```

### Run with Coverage
```bash
pytest --cov=src --cov-report=term-missing --cov-report=html
```

### Run Specific Test Files
```bash
pytest tests/test_iou.py -v
pytest tests/test_deduplication.py -v
pytest tests/test_reporting.py -v
```

### View Coverage Report
After running tests with HTML coverage:
```bash
# Windows
start htmlcov/index.html

# Linux
xdg-open htmlcov/index.html

# macOS
open htmlcov/index.html
```

## Code Quality

### Format Code
```bash
black src/ app/ tests/
```

### Lint Code
```bash
flake8 src/ app/ tests/
```

### Type Checking
```bash
mypy src/
```

## Project Architecture

### Module Organization

```
src/
├── config.py        # Configuration and constants
├── detection.py     # Core detection logic (IoU, NMS, inference)
├── visualization.py # Drawing and annotations
├── utils.py         # Utilities (GPU check, model loading)
└── reporting.py     # Analytics and reporting
```

### Adding New Features

1. **Add functionality to appropriate module**:
   - Detection logic → `src/detection.py`
   - Visualization → `src/visualization.py`
   - UI components → `app/streamlit_app.py`

2. **Write tests**:
   - Create test file in `tests/` directory
   - Follow naming convention: `test_<module_name>.py`
   - Use fixtures from `tests/conftest.py`

3. **Update documentation**:
   - Add docstrings to functions
   - Update README.md if needed

## Testing Guidelines

### Writing Tests

```python
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.detection import your_function


class TestYourFunction:
    """Test cases for your_function."""
    
    def test_basic_case(self):
        """Test basic functionality."""
        result = your_function(input_data)
        assert result == expected_output
    
    def test_edge_case(self):
        """Test edge case."""
        result = your_function(edge_input)
        assert result == expected_edge_output
```

### Using Fixtures

```python
def test_with_fixture(sample_detection):
    """Test using a fixture from conftest.py."""
    # sample_detection is automatically provided
    assert "bbox" in sample_detection
```

## Git Workflow

### Before Committing

1. **Run tests**:
   ```bash
   pytest
   ```

2. **Format code**:
   ```bash
   black src/ app/ tests/
   ```

3. **Check for issues**:
   ```bash
   flake8 src/ app/ tests/
   ```

### Commit Messages

Follow conventional commit format:
```
type(scope): subject

body (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `test`: Adding tests
- `refactor`: Code refactoring
- `style`: Formatting changes
- `chore`: Maintenance

Examples:
```
feat(detection): add new IoU calculation method
fix(visualization): correct bounding box color logic
docs(readme): update installation instructions
test(deduplication): add edge case tests
```

## Troubleshooting Development Issues

### Import Errors

If you get import errors when running tests:
```python
# Add to top of test file
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
```

### Streamlit Caching Issues

Clear Streamlit cache:
```bash
# Delete cache directory
rm -rf .streamlit/cache  # Linux/macOS
rmdir /s .streamlit\cache  # Windows
```

### Model Path Issues

Ensure `best.pt` is in the project root, or update path in `src/config.py`:
```python
MODEL_PATH = Path(__file__).parent.parent / "best.pt"
```

## Performance Optimization

### Profiling

Use cProfile for performance analysis:
```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()

# Your code here

profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(10)
```

### Memory Profiling

Use memory_profiler:
```bash
pip install memory_profiler
python -m memory_profiler your_script.py
```

## Documentation

### Writing Docstrings

Follow Google style:
```python
def function_name(param1: type, param2: type) -> return_type:
    """Short description.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ExceptionType: When this exception is raised
    """
    pass
```

## Continuous Integration (Future)

### GitHub Actions Template

Create `.github/workflows/test.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -e ".[dev]"
    
    - name: Run tests
      run: |
        pytest --cov=src --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v2
```

## Release Process

1. **Update version** in `src/__init__.py` and `pyproject.toml`
2. **Update CHANGELOG.md**
3. **Run full test suite**
4. **Tag release**: `git tag v1.0.0`
5. **Push tags**: `git push --tags`
6. **Create GitHub release**
