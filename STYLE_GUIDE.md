# Code Style Guide

This document outlines the coding standards and best practices for the ScratchYOLO project.

## Table of Contents

- [Python Version](#python-version)
- [Code Formatting](#code-formatting)
- [Linting](#linting)
- [Import Order](#import-order)
- [Naming Conventions](#naming-conventions)
- [Documentation](#documentation)
- [Type Hints](#type-hints)
- [Testing](#testing)
- [Pre-commit Checks](#pre-commit-checks)

## Python Version

- **Minimum**: Python 3.8
- **Recommended**: Python 3.10+
- **Type Hints**: Use modern type hints compatible with Python 3.8+

## Code Formatting

We use **Black** as our primary code formatter with the following configuration:

```bash
# Format all Python files
black .

# Check formatting without making changes
black --check .
```

### Black Configuration

- **Line Length**: 100 characters
- **Target Versions**: Python 3.8, 3.9, 3.10, 3.11
- **String Quotes**: Double quotes (Black default)

### Formatting Rules

1. **Line Length**: Maximum 100 characters (enforced by Black)
2. **Indentation**: 4 spaces (no tabs)
3. **Blank Lines**:
   - 2 blank lines before top-level functions and classes
   - 1 blank line between methods in a class
4. **Trailing Commas**: Use trailing commas in multi-line data structures
5. **Parentheses**: Black will add parentheses where necessary for clarity

## Linting

We use **Ruff** as our primary linter for fast, comprehensive checking:

```bash
# Run linting
ruff check .

# Fix auto-fixable issues
ruff check --fix .
```

### Enabled Lint Rules

- **E/W**: pycodestyle errors and warnings
- **F**: Pyflakes (undefined names, unused imports)
- **I**: isort (import sorting)
- **N**: pep8-naming (naming conventions)
- **UP**: pyupgrade (use modern Python syntax)
- **B**: flake8-bugbear (common bugs)
- **C4**: flake8-comprehensions (better comprehensions)
- **SIM**: flake8-simplify (code simplification)

### Ignored Rules

- **E501**: Line too long (handled by Black)
- **B008**: Function calls in argument defaults (used in FastAPI/Streamlit)
- **B904**: Raise from None (sometimes intentional)

## Import Order

Imports should be organized in the following order (enforced by ruff/isort):

```python
# 1. Standard library imports
import json
import sys
from pathlib import Path
from typing import Dict, List

# 2. Third-party imports
import cv2
import numpy as np
import streamlit as st
import torch
from ultralytics import YOLO

# 3. Local application imports
from src.config import COLORS, MODEL_PATH
from src.detection import run_inference
from src.utils import check_gpu
```

### Import Guidelines

- Use absolute imports for clarity
- Group imports by category with blank lines
- Sort imports alphabetically within each group
- Avoid wildcard imports (`from module import *`)
- Prefer explicit imports over importing entire modules when only using a few items

## Naming Conventions

### Variables and Functions

- **Variables**: `snake_case`
  ```python
  image_path = "path/to/image.jpg"
  detection_count = 5
  ```

- **Functions**: `snake_case`
  ```python
  def calculate_iou(box1, box2):
      pass
  
  def run_inference(model, image):
      pass
  ```

- **Private Functions/Variables**: Prefix with single underscore
  ```python
  def _get_class_name(model, cls_id):
      pass
  
  _internal_cache = {}
  ```

### Classes

- **Class Names**: `PascalCase`
  ```python
  class DetectionModel:
      pass
  
  class YOLOInference:
      pass
  ```

### Constants

- **Constants**: `UPPER_SNAKE_CASE`
  ```python
  MODEL_PATH = Path("best.pt")
  CONF_THRESHOLD = 0.25
  MAX_DETECTIONS = 100
  ```

### File Names

- **Modules**: `snake_case.py`
  - `detection.py`
  - `visualization.py`
  - `streamlit_app.py`

## Documentation

### Docstrings

Use Google-style docstrings for all public functions and classes:

```python
def calculate_iou(box1: List[float], box2: List[float]) -> float:
    """Calculate Intersection over Union between two bounding boxes.
    
    Args:
        box1: First bounding box [x1, y1, x2, y2]
        box2: Second bounding box [x1, y1, x2, y2]
        
    Returns:
        IoU value between 0 and 1
        
    Raises:
        ValueError: If boxes have invalid coordinates
        
    Example:
        >>> iou = calculate_iou([0, 0, 100, 100], [50, 50, 150, 150])
        >>> print(f"IoU: {iou:.2f}")
        IoU: 0.14
    """
    # Implementation
```

### Comments

- Use comments sparingly; prefer self-documenting code
- Comments should explain "why", not "what"
- Keep comments up-to-date with code changes
- Use `# TODO:` for temporary solutions
- Use `# FIXME:` for known issues
- Use `# NOTE:` for important clarifications

```python
# Good: Explains why
# Use BGR format because OpenCV loads images in BGR by default
image_bgr = cv2.imread(image_path)

# Bad: Explains what (obvious from code)
# Convert image to RGB
image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
```

## Type Hints

Use type hints for function signatures to improve code clarity and enable static type checking:

```python
from typing import Dict, List, Optional, Tuple, Union
import numpy as np

def run_inference(
    model: YOLO, 
    image_bgr: np.ndarray, 
    conf_thresh: float
) -> List[Dict[str, Union[int, str, float, List[float]]]]:
    """Run YOLO inference on an image."""
    pass

def check_gpu() -> Tuple[bool, str, Dict[str, Optional[str]]]:
    """Check GPU availability."""
    pass
```

### Type Hint Guidelines

- Use built-in types when possible: `list`, `dict`, `tuple` (Python 3.9+)
- Use `typing` module for older Python versions
- Use `Optional[T]` for nullable values
- Use `Union[A, B]` for multiple possible types
- Use `Any` sparingly; prefer specific types
- For NumPy arrays: `np.ndarray` (use comments for shape if important)

## Testing

### Test Structure

- One test file per source file: `test_*.py`
- Use classes to group related tests: `TestClassName`
- Name tests descriptively: `test_function_with_specific_scenario`

```python
class TestDeduplicateBoxes:
    """Test cases for bounding box deduplication."""
    
    def test_empty_list(self):
        """Test deduplication with empty list."""
        result = deduplicate_boxes([])
        assert result == []
    
    def test_single_detection(self):
        """Test deduplication with single detection."""
        detections = [{"bbox": [0, 0, 100, 100], "confidence": 0.9}]
        result = deduplicate_boxes(detections)
        assert len(result) == 1
```

### Testing Guidelines

- Aim for 90%+ code coverage
- Test edge cases and error conditions
- Use fixtures for common test data
- Mock external dependencies (YOLO, GPU, file I/O)
- Use `pytest.approx()` for floating-point comparisons
- Keep tests independent and idempotent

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

## Pre-commit Checks

Before committing code, ensure it passes all checks:

```bash
# 1. Format code with Black
black .

# 2. Fix linting issues
ruff check --fix .

# 3. Check remaining linting issues
ruff check .

# 4. Run tests
pytest

# 5. Type check (optional but recommended)
mypy src/
```

### Automated Pre-commit

Install pre-commit hooks (optional):

```bash
pip install pre-commit
pre-commit install
```

## Code Quality Checklist

Before submitting a pull request, verify:

- [ ] Code is formatted with Black
- [ ] No linting errors from Ruff
- [ ] All tests pass with `pytest`
- [ ] Code coverage is maintained or improved
- [ ] New functions have docstrings
- [ ] Type hints are added to function signatures
- [ ] No debug print statements or commented-out code
- [ ] Imports are organized and unused imports removed
- [ ] Variable names are descriptive
- [ ] Complex logic has explanatory comments

## Project-Specific Conventions

### Streamlit Applications

- Use `st.cache_resource` for model loading
- Use `st.cache_data` for data transformations
- Keep session state minimal and well-organized
- Use descriptive keys for session state

### Image Processing

- Always document color format (BGR vs RGB)
- Use type hints to indicate array shapes when critical
- Copy images before modification to preserve originals

```python
def draw_annotations(image_bgr: np.ndarray, detections: List[Dict]) -> np.ndarray:
    """Draw bounding boxes on image.
    
    Args:
        image_bgr: Input image in BGR format (H, W, 3)
        detections: List of detection dictionaries
        
    Returns:
        Annotated image in BGR format
    """
    annotated = image_bgr.copy()  # Preserve original
    # ... drawing logic
    return annotated
```

### Error Handling

- Use specific exception types
- Provide helpful error messages
- Log errors when appropriate
- Fail gracefully in user-facing applications

```python
try:
    model = load_model_cached(str(MODEL_PATH))
except FileNotFoundError as e:
    st.error(f"Model file not found: {MODEL_PATH}")
    st.stop()
except Exception as e:
    st.error(f"Error loading model: {str(e)}")
    st.stop()
```

## Resources

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Black Documentation](https://black.readthedocs.io/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Type Hints (PEP 484)](https://peps.python.org/pep-0484/)
- [pytest Documentation](https://docs.pytest.org/)

---

**Last Updated**: January 2026  
**Maintained by**: ScratchYOLO Team
