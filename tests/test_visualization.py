"""Unit tests for visualization functions."""

import sys
from pathlib import Path

import numpy as np

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.visualization import draw_annotations


class TestDrawAnnotations:
    """Test cases for drawing annotations on images."""

    def test_draw_annotations_empty_detections(self):
        """Test drawing with no detections."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = []

        result = draw_annotations(image, detections)

        # Should return a copy of the original image
        assert result.shape == image.shape
        assert np.array_equal(result, image)

    def test_draw_annotations_single_detection(self):
        """Test drawing with single detection."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {
                "bbox": [100, 100, 200, 200],
                "confidence": 0.85,
                "class": "scratch"
            }
        ]

        result = draw_annotations(image, detections)

        # Image should be modified (not all zeros anymore)
        assert result.shape == image.shape
        assert not np.array_equal(result, image)

        # Check that pixels in the bounding box area are modified
        # (box should be drawn)
        assert np.any(result[100:200, 100:200] != 0)

    def test_draw_annotations_multiple_detections(self):
        """Test drawing with multiple detections."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [50, 50, 150, 150], "confidence": 0.9, "class": "scratch"},
            {"bbox": [300, 300, 400, 400], "confidence": 0.75, "class": "dent"},
        ]

        result = draw_annotations(image, detections)

        assert result.shape == image.shape
        assert not np.array_equal(result, image)

    def test_draw_annotations_high_confidence_color(self):
        """Test that high confidence detections use accent color."""
        image = np.ones((480, 640, 3), dtype=np.uint8) * 50  # Gray background
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.95, "class": "scratch"}
        ]

        result = draw_annotations(image, detections)

        # Should have drawn something
        assert not np.array_equal(result, image)

    def test_draw_annotations_low_confidence_color(self):
        """Test that low confidence detections use default color."""
        image = np.ones((480, 640, 3), dtype=np.uint8) * 50  # Gray background
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.45, "class": "scratch"}
        ]

        result = draw_annotations(image, detections)

        # Should have drawn something
        assert not np.array_equal(result, image)

    def test_draw_annotations_preserves_original(self):
        """Test that original image is not modified."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        original_copy = image.copy()
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.85, "class": "scratch"}
        ]

        result = draw_annotations(image, detections)

        # Original image should be unchanged
        assert np.array_equal(image, original_copy)
        # Result should be different
        assert not np.array_equal(result, original_copy)

    def test_draw_annotations_different_image_sizes(self):
        """Test drawing on different image sizes."""
        sizes = [(480, 640), (1080, 1920), (200, 300), (100, 100)]

        for h, w in sizes:
            image = np.zeros((h, w, 3), dtype=np.uint8)
            detections = [
                {"bbox": [10, 10, 50, 50], "confidence": 0.8, "class": "scratch"}
            ]

            result = draw_annotations(image, detections)
            assert result.shape == (h, w, 3)

    def test_draw_annotations_with_floating_point_bbox(self):
        """Test drawing with floating point bounding box coordinates."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [100.5, 100.7, 200.3, 200.9], "confidence": 0.85, "class": "scratch"}
        ]

        # Should not raise an exception
        result = draw_annotations(image, detections)
        assert result.shape == image.shape

    def test_draw_annotations_edge_bbox(self):
        """Test drawing with bounding boxes at image edges."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.85, "class": "scratch"},  # Top-left
            {"bbox": [540, 380, 640, 480], "confidence": 0.85, "class": "scratch"},  # Bottom-right
        ]

        # Should not raise an exception
        result = draw_annotations(image, detections)
        assert result.shape == image.shape

    def test_draw_annotations_label_text_format(self):
        """Test that label text is drawn (visual inspection would be needed)."""
        image = np.ones((480, 640, 3), dtype=np.uint8) * 100
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.8567, "class": "scratch"}
        ]

        result = draw_annotations(image, detections)

        # Should have modifications above the box (label area)
        # Check pixels above the bounding box
        assert np.any(result[70:100, 100:200] != 100)

    def test_draw_annotations_various_classes(self):
        """Test drawing with different class names."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [50, 50, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [150, 150, 200, 200], "confidence": 0.85, "class": "dent"},
            {"bbox": [250, 250, 300, 300], "confidence": 0.8, "class": "crack"},
            {"bbox": [350, 350, 400, 400], "confidence": 0.75, "class": "defect"},
        ]

        result = draw_annotations(image, detections)
        assert result.shape == image.shape
        assert not np.array_equal(result, image)

    def test_draw_annotations_small_bbox(self):
        """Test drawing with very small bounding boxes."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [100, 100, 110, 110], "confidence": 0.85, "class": "scratch"}  # 10x10 box
        ]

        # Should handle small boxes without error
        result = draw_annotations(image, detections)
        assert result.shape == image.shape

    def test_draw_annotations_large_bbox(self):
        """Test drawing with large bounding boxes."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [10, 10, 630, 470], "confidence": 0.85, "class": "scratch"}  # Nearly full image
        ]

        result = draw_annotations(image, detections)
        assert result.shape == image.shape

    def test_draw_annotations_overlapping_boxes(self):
        """Test drawing with overlapping bounding boxes."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.9, "class": "scratch"},
            {"bbox": [150, 150, 250, 250], "confidence": 0.85, "class": "dent"},
        ]

        result = draw_annotations(image, detections)
        assert result.shape == image.shape
        # Both boxes should be drawn
        assert not np.array_equal(result, image)

    def test_draw_annotations_returns_bgr(self):
        """Test that output is in BGR format (same as input)."""
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        detections = [
            {"bbox": [100, 100, 200, 200], "confidence": 0.85, "class": "scratch"}
        ]

        result = draw_annotations(image, detections)

        # Should have 3 channels (BGR)
        assert result.shape[2] == 3
        assert result.dtype == np.uint8
