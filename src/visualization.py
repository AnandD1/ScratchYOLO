"""Visualization functions for drawing annotations on images."""

from typing import Dict, List

import cv2
import numpy as np

from .config import COLORS, hex_to_bgr


def draw_annotations(image_bgr: np.ndarray, detections: List[Dict]) -> np.ndarray:
    """Draw bounding boxes and labels on an image.

    Args:
        image_bgr: Input image in BGR format
        detections: List of detection dictionaries with bbox, confidence, and class

    Returns:
        Annotated image in BGR format
    """
    annotated = image_bgr.copy()

    color_default = hex_to_bgr(COLORS["light_blue"])
    color_accent = hex_to_bgr(COLORS["purple"])

    h, w = annotated.shape[:2]
    thickness = max(2, int(min(h, w) / 300))

    for det in detections:
        x1, y1, x2, y2 = map(int, det["bbox"])
        conf = float(det["confidence"])
        class_name = str(det["class"])

        # Use accent color for high confidence detections
        color = color_accent if conf >= 0.6 else color_default

        # Draw bounding box
        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, thickness)

        # Prepare label text
        label = f"{class_name} {conf:.2f}"
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = max(0.5, min(h, w) / 1100)
        font_thickness = max(1, thickness // 2)

        # Get text size
        (text_w, text_h), baseline = cv2.getTextSize(label, font, font_scale, font_thickness)
        y_label_top = max(0, y1 - text_h - baseline - 6)

        # Draw label background
        cv2.rectangle(
            annotated,
            (x1, y_label_top),
            (x1 + text_w + 6, y1),
            color,
            -1,
        )

        # Draw label text
        cv2.putText(
            annotated,
            label,
            (x1 + 3, y1 - 5),
            font,
            font_scale,
            (255, 255, 255),
            font_thickness,
            cv2.LINE_AA,
        )

    return annotated
