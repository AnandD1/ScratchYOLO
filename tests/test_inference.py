"""Unit tests for YOLO inference functions."""

import sys
from pathlib import Path
from unittest.mock import Mock, patch

import numpy as np
import pytest
import torch

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.detection import _get_class_name, run_inference


class TestGetClassName:
    """Test cases for class name retrieval."""

    def test_get_class_name_with_dict(self):
        """Test getting class name when model.names is a dict."""
        model = Mock()
        model.names = {0: "scratch", 1: "dent", 2: "crack"}

        assert _get_class_name(model, 0) == "scratch"
        assert _get_class_name(model, 1) == "dent"
        assert _get_class_name(model, 2) == "crack"

    def test_get_class_name_with_list(self):
        """Test getting class name when model.names is a list."""
        model = Mock()
        model.names = ["scratch", "dent", "crack"]

        assert _get_class_name(model, 0) == "scratch"
        assert _get_class_name(model, 1) == "dent"
        assert _get_class_name(model, 2) == "crack"

    def test_get_class_name_missing_id_dict(self):
        """Test getting class name with missing ID in dict."""
        model = Mock()
        model.names = {0: "scratch", 1: "dent"}

        result = _get_class_name(model, 99)
        assert result == "Class_99"

    def test_get_class_name_out_of_bounds_list(self):
        """Test getting class name with out of bounds index in list."""
        model = Mock()
        model.names = ["scratch", "dent"]

        result = _get_class_name(model, 5)
        assert result == "Class_5"

    def test_get_class_name_no_names(self):
        """Test getting class name when model has no names attribute."""
        model = Mock()
        model.names = None

        result = _get_class_name(model, 0)
        assert result == "Class_0"


class TestRunInference:
    """Test cases for YOLO inference."""

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_empty_results(self, mock_cuda):
        """Test inference when model returns no detections."""
        mock_cuda.return_value = False

        # Create mock model
        model = Mock()
        model.predict.return_value = []

        # Create test image
        image = np.zeros((640, 640, 3), dtype=np.uint8)

        # Run inference
        detections = run_inference(model, image, 0.25)

        assert detections == []
        model.predict.assert_called_once()

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_no_boxes(self, mock_cuda):
        """Test inference when result has no boxes."""
        mock_cuda.return_value = False

        # Create mock result with no boxes
        mock_result = Mock()
        mock_result.boxes = None

        model = Mock()
        model.predict.return_value = [mock_result]

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        detections = run_inference(model, image, 0.25)

        assert detections == []

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_single_detection(self, mock_cuda):
        """Test inference with single detection."""
        mock_cuda.return_value = False

        # Create mock box
        mock_box = Mock()
        mock_box.xyxy = torch.tensor([[10.0, 20.0, 110.0, 120.0]])
        mock_box.conf = torch.tensor([0.85])
        mock_box.cls = torch.tensor([0])

        # Create mock result
        mock_result = Mock()
        mock_result.boxes = [mock_box]

        # Create mock model
        model = Mock()
        model.predict.return_value = [mock_result]
        model.names = {0: "scratch"}

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        detections = run_inference(model, image, 0.25)

        assert len(detections) == 1
        assert detections[0]["id"] == 1
        assert detections[0]["class"] == "scratch"
        assert pytest.approx(detections[0]["confidence"], abs=1e-6) == 0.85
        assert detections[0]["bbox"] == [10.0, 20.0, 110.0, 120.0]
        assert detections[0]["area"] == 10000.0

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_multiple_detections(self, mock_cuda):
        """Test inference with multiple detections."""
        mock_cuda.return_value = False

        # Create mock boxes
        mock_box1 = Mock()
        mock_box1.xyxy = torch.tensor([[10.0, 20.0, 110.0, 120.0]])
        mock_box1.conf = torch.tensor([0.9])
        mock_box1.cls = torch.tensor([0])

        mock_box2 = Mock()
        mock_box2.xyxy = torch.tensor([[200.0, 300.0, 250.0, 350.0]])
        mock_box2.conf = torch.tensor([0.75])
        mock_box2.cls = torch.tensor([1])

        # Create mock result
        mock_result = Mock()
        mock_result.boxes = [mock_box1, mock_box2]

        # Create mock model
        model = Mock()
        model.predict.return_value = [mock_result]
        model.names = {0: "scratch", 1: "dent"}

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        detections = run_inference(model, image, 0.3)

        assert len(detections) == 2
        assert detections[0]["id"] == 1
        assert detections[0]["class"] == "scratch"
        assert detections[1]["id"] == 2
        assert detections[1]["class"] == "dent"

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_uses_gpu_when_available(self, mock_cuda):
        """Test that inference uses GPU when available."""
        mock_cuda.return_value = True

        model = Mock()
        model.predict.return_value = []

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        run_inference(model, image, 0.25)

        # Check that predict was called with device="0"
        call_kwargs = model.predict.call_args[1]
        assert call_kwargs["device"] == "0"

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_uses_cpu_when_no_gpu(self, mock_cuda):
        """Test that inference uses CPU when GPU not available."""
        mock_cuda.return_value = False

        model = Mock()
        model.predict.return_value = []

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        run_inference(model, image, 0.25)

        # Check that predict was called with device="cpu"
        call_kwargs = model.predict.call_args[1]
        assert call_kwargs["device"] == "cpu"

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_respects_confidence_threshold(self, mock_cuda):
        """Test that confidence threshold is passed to model."""
        mock_cuda.return_value = False

        model = Mock()
        model.predict.return_value = []

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        conf_thresh = 0.35
        run_inference(model, image, conf_thresh)

        # Check that predict was called with correct confidence
        call_kwargs = model.predict.call_args[1]
        assert call_kwargs["conf"] == conf_thresh

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_calculates_area_correctly(self, mock_cuda):
        """Test that bounding box area is calculated correctly."""
        mock_cuda.return_value = False

        # Create mock box with known dimensions
        mock_box = Mock()
        mock_box.xyxy = torch.tensor([[0.0, 0.0, 50.0, 100.0]])  # 50x100 = 5000
        mock_box.conf = torch.tensor([0.9])
        mock_box.cls = torch.tensor([0])

        mock_result = Mock()
        mock_result.boxes = [mock_box]

        model = Mock()
        model.predict.return_value = [mock_result]
        model.names = {0: "scratch"}

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        detections = run_inference(model, image, 0.25)

        assert detections[0]["area"] == 5000.0

    @patch('src.detection.torch.cuda.is_available')
    def test_run_inference_verbose_false(self, mock_cuda):
        """Test that verbose is set to False."""
        mock_cuda.return_value = False

        model = Mock()
        model.predict.return_value = []

        image = np.zeros((640, 640, 3), dtype=np.uint8)
        run_inference(model, image, 0.25)

        # Check that predict was called with verbose=False
        call_kwargs = model.predict.call_args[1]
        assert call_kwargs["verbose"] is False
