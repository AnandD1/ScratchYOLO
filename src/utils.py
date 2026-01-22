"""Utility functions for ScratchYOLO."""

from io import BytesIO
from pathlib import Path
from typing import Dict, Tuple

import cv2
import numpy as np
import streamlit as st
import torch
from PIL import Image
from ultralytics import YOLO


def check_gpu() -> Tuple[bool, str, Dict]:
    """Check GPU availability and return system information.

    Returns:
        Tuple of (gpu_available, message, gpu_info_dict)
    """
    gpu_info = {
        "cuda_available": torch.cuda.is_available(),
        "cuda_version": torch.version.cuda if torch.cuda.is_available() else None,
        "device_count": torch.cuda.device_count() if torch.cuda.is_available() else 0,
        "device_name": None,
        "pytorch_version": torch.__version__,
    }

    if torch.cuda.is_available():
        try:
            gpu_info["device_name"] = torch.cuda.get_device_name(0)
            msg = f"GPU detected: {gpu_info['device_name']} | CUDA {gpu_info['cuda_version']} | PyTorch {gpu_info['pytorch_version']}"
            return True, msg, gpu_info
        except Exception as e:
            return False, f"CUDA available, but error reading device name: {str(e)}", gpu_info

    msg = f"GPU not detected (CPU mode) | PyTorch {gpu_info['pytorch_version']}"
    return False, msg, gpu_info


@st.cache_resource(show_spinner=False)
def load_model_cached(model_path: str) -> YOLO:
    """Load YOLO model with caching.

    Args:
        model_path: Path to the YOLO model file

    Returns:
        Loaded YOLO model instance

    Raises:
        FileNotFoundError: If model file doesn't exist
    """
    if not Path(model_path).exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    return YOLO(model_path)


def image_to_bytes(image_bgr: np.ndarray, fmt: str = "PNG") -> bytes:
    """Convert OpenCV image to bytes for download.

    Args:
        image_bgr: Image in BGR format
        fmt: Output format (PNG, JPEG, etc.)

    Returns:
        Image bytes
    """
    rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(rgb)
    buf = BytesIO()
    img_pil.save(buf, format=fmt)
    return buf.getvalue()
