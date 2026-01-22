"""Unit tests for IoU calculation."""

import sys
from pathlib import Path

import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.detection import calculate_iou


class TestCalculateIoU:
    """Test cases for IoU calculation."""

    def test_identical_boxes(self):
        """Test IoU of identical boxes should be 1.0."""
        box1 = [0, 0, 100, 100]
        box2 = [0, 0, 100, 100]
        assert calculate_iou(box1, box2) == 1.0

    def test_no_overlap(self):
        """Test IoU of non-overlapping boxes should be 0.0."""
        box1 = [0, 0, 50, 50]
        box2 = [100, 100, 150, 150]
        assert calculate_iou(box1, box2) == 0.0

    def test_partial_overlap(self):
        """Test IoU of partially overlapping boxes."""
        box1 = [0, 0, 100, 100]
        box2 = [50, 50, 150, 150]

        # Intersection: 50x50 = 2500
        # Union: 10000 + 10000 - 2500 = 17500
        # IoU: 2500 / 17500 = 0.142857...
        iou = calculate_iou(box1, box2)
        assert pytest.approx(iou, abs=1e-6) == 2500 / 17500

    def test_contained_box(self):
        """Test IoU when one box is completely inside another."""
        box1 = [0, 0, 100, 100]
        box2 = [25, 25, 75, 75]

        # Intersection: 50x50 = 2500
        # Union: 10000 + 2500 - 2500 = 10000
        # IoU: 2500 / 10000 = 0.25
        iou = calculate_iou(box1, box2)
        assert pytest.approx(iou, abs=1e-6) == 0.25

    def test_edge_touching(self):
        """Test IoU when boxes touch at edges (no area overlap)."""
        box1 = [0, 0, 50, 50]
        box2 = [50, 0, 100, 50]
        # Touching but no overlap
        assert calculate_iou(box1, box2) == 0.0

    def test_corner_overlap(self):
        """Test IoU with minimal corner overlap."""
        box1 = [0, 0, 10, 10]
        box2 = [5, 5, 15, 15]

        # Intersection: 5x5 = 25
        # Union: 100 + 100 - 25 = 175
        # IoU: 25 / 175 = 0.142857...
        iou = calculate_iou(box1, box2)
        assert pytest.approx(iou, abs=1e-6) == 25 / 175

    def test_floating_point_coordinates(self):
        """Test IoU with floating point coordinates."""
        box1 = [10.5, 20.5, 50.5, 60.5]
        box2 = [30.5, 40.5, 70.5, 80.5]

        # Should handle floats correctly
        iou = calculate_iou(box1, box2)
        assert 0.0 <= iou <= 1.0
        assert isinstance(iou, float)

    def test_large_boxes(self):
        """Test IoU with large coordinate values."""
        box1 = [1000, 1000, 2000, 2000]
        box2 = [1500, 1500, 2500, 2500]

        # Intersection: 500x500 = 250000
        # Union: 1000000 + 1000000 - 250000 = 1750000
        # IoU: 250000 / 1750000 = 0.142857...
        iou = calculate_iou(box1, box2)
        assert pytest.approx(iou, abs=1e-6) == 250000 / 1750000

    def test_thin_boxes(self):
        """Test IoU with very thin boxes (line-like)."""
        box1 = [0, 0, 100, 1]
        box2 = [0, 0, 100, 1]
        # Identical thin boxes
        assert calculate_iou(box1, box2) == 1.0

    def test_zero_area_boxes(self):
        """Test IoU with zero-area boxes (points)."""
        box1 = [50, 50, 50, 50]
        box2 = [50, 50, 50, 50]
        # Zero area boxes should return 0
        assert calculate_iou(box1, box2) == 0.0
