"""Unit tests for report JSON structure and creation."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.reporting import create_report


class TestReportJSON:
    """Test cases for report JSON structure and validation."""

    def test_empty_report_structure(self):
        """Test report structure with no detections."""
        report = create_report([], [], 0.25, 0.45)

        # Verify top-level keys
        assert "analysis_summary" in report
        assert "detections" in report

        # Verify analysis_summary structure
        assert "total_detections" in report["analysis_summary"]
        assert "unique_detections" in report["analysis_summary"]
        assert "confidence_threshold" in report["analysis_summary"]
        assert "iou_threshold" in report["analysis_summary"]

        # Verify values
        assert report["analysis_summary"]["total_detections"] == 0
        assert report["analysis_summary"]["unique_detections"] == 0
        assert report["analysis_summary"]["confidence_threshold"] == 0.25
        assert report["analysis_summary"]["iou_threshold"] == 0.45
        assert report["detections"] == []

    def test_report_with_detections(self):
        """Test report structure with actual detections."""
        detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
            {
                "id": 2,
                "bbox": [10, 10, 110, 110],
                "confidence": 0.8,
                "class": "scratch",
                "area": 10000,
            },
        ]
        unique_detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
        ]

        report = create_report(detections, unique_detections, 0.3, 0.5)

        # Verify counts
        assert report["analysis_summary"]["total_detections"] == 2
        assert report["analysis_summary"]["unique_detections"] == 1
        assert len(report["detections"]) == 1

    def test_report_preserves_detection_data(self):
        """Test that report preserves all detection fields."""
        unique_detections = [
            {
                "id": 1,
                "bbox": [10.5, 20.5, 110.5, 120.5],
                "confidence": 0.87,
                "class": "scratch",
                "area": 10000.0,
            }
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        # Verify detection data is preserved
        detection = report["detections"][0]
        assert detection["id"] == 1
        assert detection["bbox"] == [10.5, 20.5, 110.5, 120.5]
        assert detection["confidence"] == 0.87
        assert detection["class"] == "scratch"
        assert detection["area"] == 10000.0

    def test_report_threshold_values(self):
        """Test that threshold values are correctly stored."""
        report = create_report([], [], 0.15, 0.65)

        assert report["analysis_summary"]["confidence_threshold"] == 0.15
        assert report["analysis_summary"]["iou_threshold"] == 0.65

    def test_report_multiple_classes(self):
        """Test report with multiple detection classes."""
        unique_detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
            {
                "id": 2,
                "bbox": [200, 200, 300, 300],
                "confidence": 0.85,
                "class": "dent",
                "area": 10000,
            },
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        assert len(report["detections"]) == 2
        classes = [d["class"] for d in report["detections"]]
        assert "scratch" in classes
        assert "dent" in classes

    def test_report_is_json_serializable(self):
        """Test that report can be serialized to JSON."""
        import json

        unique_detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        # Should not raise an exception
        json_str = json.dumps(report)
        assert isinstance(json_str, str)

        # Should be able to parse it back
        parsed = json.loads(json_str)
        assert parsed == report

    def test_report_nested_structure(self):
        """Test proper nesting of report structure."""
        unique_detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        # Verify structure types
        assert isinstance(report, dict)
        assert isinstance(report["analysis_summary"], dict)
        assert isinstance(report["detections"], list)
        assert isinstance(report["detections"][0], dict)

    def test_report_field_types(self):
        """Test that report fields have correct types."""
        unique_detections = [
            {
                "id": 1,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        # Check analysis_summary field types
        assert isinstance(report["analysis_summary"]["total_detections"], int)
        assert isinstance(report["analysis_summary"]["unique_detections"], int)
        assert isinstance(report["analysis_summary"]["confidence_threshold"], float)
        assert isinstance(report["analysis_summary"]["iou_threshold"], float)

    def test_report_with_high_detection_count(self):
        """Test report with many detections."""
        unique_detections = [
            {
                "id": i,
                "bbox": [i * 10, i * 10, i * 10 + 100, i * 10 + 100],
                "confidence": 0.5 + i * 0.01,
                "class": "scratch",
                "area": 10000,
            }
            for i in range(50)
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        assert report["analysis_summary"]["unique_detections"] == 50
        assert len(report["detections"]) == 50

    def test_report_detection_ordering(self):
        """Test that detection order is preserved in report."""
        unique_detections = [
            {
                "id": 3,
                "bbox": [0, 0, 100, 100],
                "confidence": 0.7,
                "class": "scratch",
                "area": 10000,
            },
            {
                "id": 1,
                "bbox": [100, 100, 200, 200],
                "confidence": 0.9,
                "class": "scratch",
                "area": 10000,
            },
            {
                "id": 2,
                "bbox": [200, 200, 300, 300],
                "confidence": 0.8,
                "class": "scratch",
                "area": 10000,
            },
        ]

        report = create_report(unique_detections, unique_detections, 0.25, 0.45)

        # Order should be preserved
        ids = [d["id"] for d in report["detections"]]
        assert ids == [3, 1, 2]
