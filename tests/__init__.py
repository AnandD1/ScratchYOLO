"""Test runner script."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

if __name__ == "__main__":
    import pytest

    # Run tests with coverage
    sys.exit(
        pytest.main(
            [
                "tests",
                "-v",
                "--cov=src",
                "--cov-report=term-missing",
                "--cov-report=html",
            ]
        )
    )
