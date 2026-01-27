"""Unit tests for dashboard and table creation functions."""

import sys
from pathlib import Path
from unittest.mock import Mock, patch

import pandas as pd

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.reporting import create_detections_table, create_metrics_dashboard


class TestCreateDetectionsTable:
    """Test cases for creating detections table."""

    def test_create_table_empty_detections(self):
        """Test creating table with no detections."""
        detections = []
        df = create_detections_table(detections)

        assert isinstance(df, pd.DataFrame)
        assert len(df) == 0
        assert df.empty

    def test_create_table_single_detection(self):
        """Test creating table with single detection."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.85,
                "bbox": [10.5, 20.5, 110.5, 120.5],
                "area": 10000.0,
            }
        ]

        df = create_detections_table(detections)

        assert isinstance(df, pd.DataFrame)
        assert len(df) == 1
        assert "ID" in df.columns
        assert "Class" in df.columns
        assert "Confidence" in df.columns
        assert "X1" in df.columns
        assert "Y1" in df.columns
        assert "X2" in df.columns
        assert "Y2" in df.columns
        assert "Area (px^2)" in df.columns

    def test_create_table_column_names(self):
        """Test that table has correct column names."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.85,
                "bbox": [10, 20, 110, 120],
                "area": 10000,
            }
        ]

        df = create_detections_table(detections)
        expected_columns = ["ID", "Class", "Confidence", "X1", "Y1", "X2", "Y2", "Area (px^2)"]

        assert list(df.columns) == expected_columns

    def test_create_table_data_values(self):
        """Test that table contains correct data values."""
        detections = [
            {
                "id": 5,
                "class": "scratch",
                "confidence": 0.8567,
                "bbox": [100.5, 200.7, 300.2, 400.9],
                "area": 40123.45,
            }
        ]

        df = create_detections_table(detections)

        assert df.iloc[0]["ID"] == 5
        assert df.iloc[0]["Class"] == "scratch"
        assert df.iloc[0]["Confidence"] == "85.67%"
        assert df.iloc[0]["X1"] == "100"
        assert df.iloc[0]["Y1"] == "201"
        assert df.iloc[0]["X2"] == "300"
        assert df.iloc[0]["Y2"] == "401"
        assert df.iloc[0]["Area (px^2)"] == "40123"

    def test_create_table_multiple_detections(self):
        """Test creating table with multiple detections."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [10, 20, 110, 120],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "dent",
                "confidence": 0.85,
                "bbox": [200, 300, 250, 350],
                "area": 2500,
            },
            {
                "id": 3,
                "class": "crack",
                "confidence": 0.75,
                "bbox": [400, 500, 600, 700],
                "area": 40000,
            },
        ]

        df = create_detections_table(detections)

        assert len(df) == 3
        assert df.iloc[0]["Class"] == "scratch"
        assert df.iloc[1]["Class"] == "dent"
        assert df.iloc[2]["Class"] == "crack"

    def test_create_table_confidence_formatting(self):
        """Test that confidence is formatted as percentage."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.5,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "scratch",
                "confidence": 0.999,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 3,
                "class": "scratch",
                "confidence": 0.123,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
        ]

        df = create_detections_table(detections)

        assert df.iloc[0]["Confidence"] == "50.00%"
        assert df.iloc[1]["Confidence"] == "99.90%"
        assert df.iloc[2]["Confidence"] == "12.30%"

    def test_create_table_coordinate_rounding(self):
        """Test that coordinates are rounded to integers."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.85,
                "bbox": [10.1, 20.5, 110.9, 120.4],
                "area": 10000,
            }
        ]

        df = create_detections_table(detections)

        # Should be rounded to nearest integer
        assert df.iloc[0]["X1"] == "10"
        assert df.iloc[0]["Y1"] == "20"  # 20.5 rounds to 20 with .0f format
        assert df.iloc[0]["X2"] == "111"
        assert df.iloc[0]["Y2"] == "120"

    def test_create_table_area_formatting(self):
        """Test that area is formatted without decimals."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.85,
                "bbox": [0, 0, 100, 100],
                "area": 10000.789,
            }
        ]

        df = create_detections_table(detections)

        assert df.iloc[0]["Area (px^2)"] == "10001"

    def test_create_table_preserves_order(self):
        """Test that detection order is preserved."""
        detections = [
            {
                "id": 3,
                "class": "scratch",
                "confidence": 0.7,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {"id": 1, "class": "dent", "confidence": 0.9, "bbox": [0, 0, 100, 100], "area": 10000},
            {"id": 2, "class": "crack", "confidence": 0.8, "bbox": [0, 0, 100, 100], "area": 10000},
        ]

        df = create_detections_table(detections)

        assert df.iloc[0]["ID"] == 3
        assert df.iloc[1]["ID"] == 1
        assert df.iloc[2]["ID"] == 2


class TestCreateMetricsDashboard:
    """Test cases for creating metrics dashboard."""

    @patch("src.reporting.st")
    def test_dashboard_empty_detections(self, mock_st):
        """Test dashboard with no detections."""
        detections = []
        unique_detections = []

        create_metrics_dashboard(detections, unique_detections)

        # Should call st.info with "No detections found."
        mock_st.info.assert_called_once_with("No detections found.")

    @patch("src.reporting.st")
    def test_dashboard_single_detection(self, mock_st):
        """Test dashboard with single detection."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.85,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            }
        ]
        unique_detections = detections.copy()

        # Mock columns
        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # Should create 4 columns
        mock_st.columns.assert_called()

        # Should call metric on each column
        mock_cols[0].metric.assert_called_once_with("Total detections", 1)
        mock_cols[1].metric.assert_called_once_with("Unique detections", 1)

    @patch("src.reporting.st")
    def test_dashboard_multiple_detections(self, mock_st):
        """Test dashboard with multiple detections."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "scratch",
                "confidence": 0.8,
                "bbox": [10, 10, 110, 110],
                "area": 10000,
            },
            {
                "id": 3,
                "class": "dent",
                "confidence": 0.7,
                "bbox": [200, 200, 300, 300],
                "area": 10000,
            },
        ]
        unique_detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 3,
                "class": "dent",
                "confidence": 0.7,
                "bbox": [200, 200, 300, 300],
                "area": 10000,
            },
        ]

        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # Check metrics
        mock_cols[0].metric.assert_called_once_with("Total detections", 3)
        mock_cols[1].metric.assert_called_once_with("Unique detections", 2)

    @patch("src.reporting.st")
    @patch("src.reporting.go.Figure")
    @patch("src.reporting.go.Histogram")
    def test_dashboard_creates_histogram(self, mock_histogram, mock_figure, mock_st):
        """Test that dashboard creates confidence histogram."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "scratch",
                "confidence": 0.8,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
        ]
        unique_detections = detections.copy()

        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # Should create histogram
        mock_histogram.assert_called_once()
        mock_st.plotly_chart.assert_called()

    @patch("src.reporting.st")
    @patch("src.reporting.go.Figure")
    @patch("src.reporting.go.Bar")
    def test_dashboard_creates_bar_chart_multiple_classes(self, mock_bar, mock_figure, mock_st):
        """Test that dashboard creates bar chart when multiple classes exist."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {"id": 2, "class": "dent", "confidence": 0.8, "bbox": [0, 0, 100, 100], "area": 10000},
        ]
        unique_detections = detections.copy()

        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # Should create bar chart for multiple classes
        mock_bar.assert_called_once()

    @patch("src.reporting.st")
    def test_dashboard_no_bar_chart_single_class(self, mock_st):
        """Test that dashboard doesn't create bar chart for single class."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "scratch",
                "confidence": 0.8,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
        ]
        unique_detections = detections.copy()

        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # plotly_chart should be called only once (for histogram, not bar chart)
        assert mock_st.plotly_chart.call_count == 1

    @patch("src.reporting.st")
    def test_dashboard_confidence_calculations(self, mock_st):
        """Test that dashboard calculates confidence statistics correctly."""
        detections = [
            {
                "id": 1,
                "class": "scratch",
                "confidence": 0.5,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 2,
                "class": "scratch",
                "confidence": 0.7,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
            {
                "id": 3,
                "class": "scratch",
                "confidence": 0.9,
                "bbox": [0, 0, 100, 100],
                "area": 10000,
            },
        ]
        unique_detections = detections.copy()

        mock_cols = [Mock(), Mock(), Mock(), Mock()]
        mock_st.columns.return_value = mock_cols

        create_metrics_dashboard(detections, unique_detections)

        # Average: (0.5 + 0.7 + 0.9) / 3 = 0.7
        # Min: 0.5 (50%), Max: 0.9 (90%)
        mock_cols[2].metric.assert_called_once()
        call_args = mock_cols[2].metric.call_args[0]
        assert call_args[0] == "Average confidence"
        assert "70.00%" in call_args[1]

        mock_cols[3].metric.assert_called_once()
        call_args = mock_cols[3].metric.call_args[0]
        assert call_args[0] == "Confidence range"
        assert "50%" in call_args[1] and "90%" in call_args[1]
