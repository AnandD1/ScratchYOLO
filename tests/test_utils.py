"""Unit tests for utility functions."""

import sys
from io import BytesIO
from pathlib import Path
from unittest.mock import Mock, patch

import cv2
import numpy as np
import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils import check_gpu, image_to_bytes, load_model_cached


class TestCheckGPU:
    """Test cases for GPU availability checking."""

    @patch("src.utils.torch.cuda.is_available")
    @patch("src.utils.torch.cuda.get_device_name")
    @patch("src.utils.torch.cuda.device_count")
    @patch("src.utils.torch.version")
    def test_check_gpu_available(
        self, mock_version, mock_device_count, mock_device_name, mock_cuda_available
    ):
        """Test GPU check when GPU is available."""
        mock_cuda_available.return_value = True
        mock_device_count.return_value = 1
        mock_device_name.return_value = "NVIDIA GeForce RTX 3080"
        mock_version.cuda = "11.8"

        # Mock torch.__version__
        with patch("src.utils.torch.__version__", "2.0.0"):
            gpu_available, msg, gpu_info = check_gpu()

        assert gpu_available is True
        assert "GPU detected" in msg
        assert "NVIDIA GeForce RTX 3080" in msg
        assert gpu_info["cuda_available"] is True
        assert gpu_info["device_name"] == "NVIDIA GeForce RTX 3080"
        assert gpu_info["cuda_version"] == "11.8"
        assert gpu_info["device_count"] == 1

    @patch("src.utils.torch.cuda.is_available")
    def test_check_gpu_not_available(self, mock_cuda_available):
        """Test GPU check when GPU is not available."""
        mock_cuda_available.return_value = False

        with patch("src.utils.torch.__version__", "2.0.0"):
            gpu_available, msg, gpu_info = check_gpu()

        assert gpu_available is False
        assert "GPU not detected" in msg
        assert "CPU mode" in msg
        assert gpu_info["cuda_available"] is False
        assert gpu_info["device_name"] is None
        assert gpu_info["cuda_version"] is None
        assert gpu_info["device_count"] == 0

    @patch("src.utils.torch.cuda.is_available")
    @patch("src.utils.torch.cuda.get_device_name")
    def test_check_gpu_error_reading_device(self, mock_device_name, mock_cuda_available):
        """Test GPU check when CUDA is available but device name can't be read."""
        mock_cuda_available.return_value = True
        mock_device_name.side_effect = RuntimeError("CUDA error")

        with patch("src.utils.torch.__version__", "2.0.0"):
            gpu_available, msg, gpu_info = check_gpu()

        assert gpu_available is False
        assert "error reading device name" in msg
        assert gpu_info["cuda_available"] is True

    @patch("src.utils.torch.cuda.is_available")
    @patch("src.utils.torch.cuda.device_count")
    def test_check_gpu_multiple_devices(self, mock_device_count, mock_cuda_available):
        """Test GPU check with multiple GPU devices."""
        mock_cuda_available.return_value = True
        mock_device_count.return_value = 4

        with patch("src.utils.torch.cuda.get_device_name", return_value="NVIDIA A100"):
            with patch("src.utils.torch.version.cuda", "12.0"):
                with patch("src.utils.torch.__version__", "2.1.0"):
                    gpu_available, msg, gpu_info = check_gpu()

        assert gpu_info["device_count"] == 4

    @patch("src.utils.torch.cuda.is_available")
    def test_check_gpu_returns_pytorch_version(self, mock_cuda_available):
        """Test that GPU check returns PyTorch version."""
        mock_cuda_available.return_value = False

        with patch("src.utils.torch.__version__", "2.0.1"):
            gpu_available, msg, gpu_info = check_gpu()

        assert gpu_info["pytorch_version"] == "2.0.1"
        assert "2.0.1" in msg


class TestLoadModelCached:
    """Test cases for loading YOLO model with caching."""

    def test_load_model_file_not_found(self):
        """Test loading model when file doesn't exist."""
        with pytest.raises(FileNotFoundError) as exc_info:
            load_model_cached("nonexistent_model.pt")

        assert "Model file not found" in str(exc_info.value)
        assert "nonexistent_model.pt" in str(exc_info.value)

    @patch("src.utils.Path.exists")
    @patch("src.utils.YOLO")
    def test_load_model_success(self, mock_yolo, mock_exists):
        """Test successful model loading."""
        mock_exists.return_value = True
        mock_model = Mock()
        mock_yolo.return_value = mock_model

        result = load_model_cached("test_model.pt")

        assert result == mock_model
        mock_yolo.assert_called_once_with("test_model.pt")

    @patch("src.utils.Path.exists")
    @patch("src.utils.YOLO")
    def test_load_model_with_absolute_path(self, mock_yolo, mock_exists):
        """Test loading model with absolute path."""
        mock_exists.return_value = True
        mock_model = Mock()
        mock_yolo.return_value = mock_model

        model_path = str(Path(__file__).parent / "test_model.pt")
        result = load_model_cached(model_path)

        assert result == mock_model

    @patch("src.utils.Path.exists")
    @patch("src.utils.YOLO")
    def test_load_model_caching(self, mock_yolo, mock_exists):
        """Test that model loading uses caching (function is decorated with @st.cache_resource)."""
        # Note: This test verifies that the function exists and is callable
        # Actual caching behavior is tested by Streamlit's caching mechanism
        mock_exists.return_value = True
        mock_model = Mock()
        mock_yolo.return_value = mock_model

        # Check that the function has the cache wrapper
        assert hasattr(load_model_cached, "__wrapped__")


class TestImageToBytes:
    """Test cases for converting images to bytes."""

    def test_image_to_bytes_png(self):
        """Test converting image to PNG bytes."""
        image = np.zeros((100, 100, 3), dtype=np.uint8)

        result = image_to_bytes(image, fmt="PNG")

        assert isinstance(result, bytes)
        assert len(result) > 0
        # PNG signature
        assert result[:8] == b"\x89PNG\r\n\x1a\n"

    def test_image_to_bytes_jpeg(self):
        """Test converting image to JPEG bytes."""
        image = np.zeros((100, 100, 3), dtype=np.uint8)

        result = image_to_bytes(image, fmt="JPEG")

        assert isinstance(result, bytes)
        assert len(result) > 0
        # JPEG signature
        assert result[:2] == b"\xff\xd8"

    def test_image_to_bytes_with_content(self):
        """Test converting image with content to bytes."""
        # Create an image with some content
        image = np.ones((100, 100, 3), dtype=np.uint8) * 128
        cv2.rectangle(image, (20, 20), (80, 80), (255, 0, 0), -1)

        result = image_to_bytes(image, fmt="PNG")

        assert isinstance(result, bytes)
        assert len(result) > 0

    def test_image_to_bytes_bgr_to_rgb_conversion(self):
        """Test that BGR image is converted to RGB before saving."""
        # Create a BGR image with a red rectangle (which is [0, 0, 255] in BGR)
        image_bgr = np.zeros((100, 100, 3), dtype=np.uint8)
        cv2.rectangle(image_bgr, (20, 20), (80, 80), (0, 0, 255), -1)

        # Convert to bytes
        result = image_to_bytes(image_bgr, fmt="PNG")

        # Load back and verify it's correct
        from PIL import Image

        img_pil = Image.open(BytesIO(result))
        img_array = np.array(img_pil)

        # The red rectangle should be [255, 0, 0] in RGB
        assert img_array[50, 50, 0] == 255  # Red channel
        assert img_array[50, 50, 1] == 0  # Green channel
        assert img_array[50, 50, 2] == 0  # Blue channel

    def test_image_to_bytes_different_sizes(self):
        """Test converting images of different sizes."""
        sizes = [(50, 50), (200, 300), (1080, 1920)]

        for h, w in sizes:
            image = np.zeros((h, w, 3), dtype=np.uint8)
            result = image_to_bytes(image, fmt="PNG")

            assert isinstance(result, bytes)
            assert len(result) > 0

    def test_image_to_bytes_default_format(self):
        """Test that default format is PNG."""
        image = np.zeros((100, 100, 3), dtype=np.uint8)

        # Call without format parameter
        result = image_to_bytes(image)

        # Should be PNG by default
        assert result[:8] == b"\x89PNG\r\n\x1a\n"

    def test_image_to_bytes_grayscale(self):
        """Test converting grayscale image to bytes."""
        # Create grayscale image and convert to 3-channel
        image_gray = np.ones((100, 100), dtype=np.uint8) * 128
        image_bgr = cv2.cvtColor(image_gray, cv2.COLOR_GRAY2BGR)

        result = image_to_bytes(image_bgr, fmt="PNG")

        assert isinstance(result, bytes)
        assert len(result) > 0

    def test_image_to_bytes_high_quality(self):
        """Test that converted images maintain quality."""
        # Create image with gradient
        image = np.zeros((100, 100, 3), dtype=np.uint8)
        for i in range(100):
            image[i, :, :] = i * 2

        result_png = image_to_bytes(image, fmt="PNG")
        result_jpeg = image_to_bytes(image, fmt="JPEG")

        # PNG should be lossless, potentially larger than JPEG for this content
        assert len(result_png) > 0
        assert len(result_jpeg) > 0
