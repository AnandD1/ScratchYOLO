"""pytest configuration and fixtures."""

import pytest


@pytest.fixture
def sample_detection():
    """Sample detection for testing."""
    return {
        "id": 1,
        "bbox": [10, 20, 110, 120],
        "confidence": 0.85,
        "class": "scratch",
        "area": 10000,
    }


@pytest.fixture
def sample_detections():
    """Multiple sample detections for testing."""
    return [
        {"id": 1, "bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch", "area": 10000},
        {"id": 2, "bbox": [50, 50, 150, 150], "confidence": 0.8, "class": "scratch", "area": 10000},
        {"id": 3, "bbox": [200, 200, 300, 300], "confidence": 0.7, "class": "dent", "area": 10000},
    ]
