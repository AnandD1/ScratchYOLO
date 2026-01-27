"""Core detection functions for ScratchYOLO."""

from typing import Dict, List

import numpy as np
import torch
from ultralytics import YOLO


def calculate_iou(box1: List[float], box2: List[float]) -> float:
    """Calculate Intersection over Union between two bounding boxes.

    Args:
        box1: First bounding box [x1, y1, x2, y2]
        box2: Second bounding box [x1, y1, x2, y2]

    Returns:
        IoU value between 0 and 1
    """
    x1_1, y1_1, x2_1, y2_1 = box1
    x1_2, y1_2, x2_2, y2_2 = box2

    # Calculate intersection coordinates
    x1_i = max(x1_1, x1_2)
    y1_i = max(y1_1, y1_2)
    x2_i = min(x2_1, x2_2)
    y2_i = min(y2_1, y2_2)

    # Check if boxes intersect
    if x2_i <= x1_i or y2_i <= y1_i:
        return 0.0

    # Calculate areas
    intersection = (x2_i - x1_i) * (y2_i - y1_i)
    area1 = (x2_1 - x1_1) * (y2_1 - y1_1)
    area2 = (x2_2 - x1_2) * (y2_2 - y1_2)
    union = area1 + area2 - intersection

    return float(intersection / union) if union > 0 else 0.0


def deduplicate_boxes(detections: List[Dict], iou_threshold: float = 0.5) -> List[Dict]:
    """Remove duplicate detections using Non-Maximum Suppression.

    Args:
        detections: List of detection dictionaries with 'bbox' and 'confidence'
        iou_threshold: IoU threshold for considering boxes as duplicates

    Returns:
        List of deduplicated detection dictionaries
    """
    if len(detections) <= 1:
        return detections

    # Sort by confidence (highest first)
    sorted_dets = sorted(detections, key=lambda x: x["confidence"], reverse=True)
    keep = []

    while sorted_dets:
        current = sorted_dets.pop(0)
        keep.append(current)
        # Remove overlapping boxes
        sorted_dets = [
            det
            for det in sorted_dets
            if calculate_iou(current["bbox"], det["bbox"]) < iou_threshold
        ]

    return keep


def _get_class_name(model: YOLO, cls_id: int) -> str:
    """Get class name from model and class ID.

    Args:
        model: YOLO model instance
        cls_id: Class ID

    Returns:
        Class name string
    """
    names = getattr(model, "names", None)
    if isinstance(names, dict):
        return str(names.get(cls_id, f"Class_{cls_id}"))
    if isinstance(names, (list, tuple)) and 0 <= cls_id < len(names):
        return str(names[cls_id])
    return f"Class_{cls_id}"


def run_inference(model: YOLO, image_bgr: np.ndarray, conf_thresh: float) -> List[Dict]:
    """Run YOLO inference on an image.

    Args:
        model: YOLO model instance
        image_bgr: Input image in BGR format
        conf_thresh: Confidence threshold for detections

    Returns:
        List of detection dictionaries containing id, class, confidence, bbox, and area
    """
    device = "0" if torch.cuda.is_available() else "cpu"
    results = model.predict(image_bgr, conf=conf_thresh, verbose=False, device=device)

    detections: List[Dict] = []
    if not results:
        return detections

    result = results[0]
    boxes = result.boxes
    if boxes is None or len(boxes) == 0:
        return detections

    for i, box in enumerate(boxes):
        x1, y1, x2, y2 = box.xyxy[0].detach().cpu().numpy().tolist()
        conf = float(box.conf[0].detach().cpu().numpy())
        cls = int(box.cls[0].detach().cpu().numpy())

        class_name = _get_class_name(model, cls)
        area = float((x2 - x1) * (y2 - y1))

        detections.append(
            {
                "id": i + 1,
                "class": class_name,
                "confidence": conf,
                "bbox": [float(x1), float(y1), float(x2), float(y2)],
                "area": area,
            }
        )

    return detections
