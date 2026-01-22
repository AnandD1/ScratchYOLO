"""Unit tests for bounding box deduplication."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.detection import deduplicate_boxes


class TestDeduplicateBoxes:
    """Test cases for bounding box deduplication."""

    def test_empty_list(self):
        """Test deduplication with empty list."""
        result = deduplicate_boxes([])
        assert result == []

    def test_single_detection(self):
        """Test deduplication with single detection."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"}
        ]
        result = deduplicate_boxes(detections)
        assert len(result) == 1
        assert result == detections

    def test_no_overlap(self):
        """Test deduplication with non-overlapping boxes."""
        detections = [
            {"bbox": [0, 0, 50, 50], "confidence": 0.9, "class": "scratch"},
            {"bbox": [100, 100, 150, 150], "confidence": 0.8, "class": "scratch"},
            {"bbox": [200, 200, 250, 250], "confidence": 0.7, "class": "scratch"},
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        assert len(result) == 3

    def test_complete_overlap(self):
        """Test deduplication with completely overlapping boxes."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [0, 0, 100, 100], "confidence": 0.8, "class": "scratch"},
            {"bbox": [0, 0, 100, 100], "confidence": 0.7, "class": "scratch"},
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        # Should keep only highest confidence
        assert len(result) == 1
        assert result[0]["confidence"] == 0.9

    def test_partial_overlap_keep_both(self):
        """Test deduplication with low overlap (below threshold)."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [80, 80, 180, 180], "confidence": 0.8, "class": "scratch"},
        ]
        # Very low IoU threshold means boxes are considered duplicates only if IoU >= threshold
        # These boxes have IoU ~0.04 which is less than 0.1, so both should be kept
        result = deduplicate_boxes(detections, iou_threshold=0.1)
        # Since IoU is below threshold, both boxes should be kept
        assert len(result) == 2

    def test_partial_overlap_remove_one(self):
        """Test deduplication with high overlap (above threshold)."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [10, 10, 110, 110], "confidence": 0.8, "class": "scratch"},
        ]
        # High overlap, should remove lower confidence box
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        assert len(result) == 1
        assert result[0]["confidence"] == 0.9

    def test_confidence_sorting(self):
        """Test that highest confidence detections are kept."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.5, "class": "scratch"},
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [0, 0, 100, 100], "confidence": 0.7, "class": "scratch"},
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        assert len(result) == 1
        assert result[0]["confidence"] == 0.9

    def test_multiple_groups(self):
        """Test deduplication with multiple separate groups of overlapping boxes."""
        detections = [
            # Group 1
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [10, 10, 110, 110], "confidence": 0.8, "class": "scratch"},
            # Group 2
            {"bbox": [200, 200, 300, 300], "confidence": 0.85, "class": "scratch"},
            {"bbox": [210, 210, 310, 310], "confidence": 0.75, "class": "scratch"},
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        # Should keep one from each group
        assert len(result) == 2
        confidences = sorted([d["confidence"] for d in result], reverse=True)
        assert confidences == [0.9, 0.85]

    def test_chain_overlap(self):
        """Test deduplication with chain of overlapping boxes."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [50, 0, 150, 100], "confidence": 0.8, "class": "scratch"},
            {"bbox": [100, 0, 200, 100], "confidence": 0.7, "class": "scratch"},
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.3)
        # First box (0.9) is kept
        # Second box (0.8) overlaps with first, removed
        # Third box (0.7) overlaps with second (but second is already removed)
        # Need to check if third overlaps with first
        assert len(result) >= 1
        assert result[0]["confidence"] == 0.9

    def test_different_iou_thresholds(self):
        """Test behavior with different IoU thresholds."""
        detections = [
            {"bbox": [0, 0, 100, 100], "confidence": 0.9, "class": "scratch"},
            {"bbox": [50, 50, 150, 150], "confidence": 0.8, "class": "scratch"},
        ]

        # Low threshold - more aggressive deduplication
        result_low = deduplicate_boxes(detections, iou_threshold=0.1)

        # High threshold - less aggressive deduplication
        result_high = deduplicate_boxes(detections, iou_threshold=0.9)

        # High threshold should keep more boxes
        assert len(result_high) >= len(result_low)

    def test_preserves_detection_structure(self):
        """Test that deduplication preserves all detection fields."""
        detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            }
        ]
        result = deduplicate_boxes(detections, iou_threshold=0.5)
        assert "id" in result[0]
        assert "bbox" in result[0]
        assert "confidence" in result[0]
        assert "class" in result[0]
        assert "area" in result[0]
