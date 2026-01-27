"""Reporting and analytics functions for ScratchYOLO."""

from typing import Dict, List

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .config import COLORS


def create_metrics_dashboard(detections: List[Dict], unique_detections: List[Dict]):
    """Create and display metrics dashboard with visualizations.

    Args:
        detections: All detections before deduplication
        unique_detections: Deduplicated detections
    """
    if not detections:
        st.info("No detections found.")
        return

    total_detections = len(detections)
    unique_count = len(unique_detections)

    confidences = [float(d["confidence"]) for d in detections]
    avg_conf = float(np.mean(confidences)) if confidences else 0.0
    min_conf = float(np.min(confidences)) if confidences else 0.0
    max_conf = float(np.max(confidences)) if confidences else 0.0

    # Display metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total detections", total_detections)
    col2.metric("Unique detections", unique_count)
    col3.metric("Average confidence", f"{avg_conf:.2%}")
    col4.metric("Confidence range", f"{min_conf:.0%} - {max_conf:.0%}")

    st.markdown("")

    # Confidence distribution histogram
    if confidences:
        fig = go.Figure()
        fig.add_trace(
            go.Histogram(
                x=[c * 100 for c in confidences],
                nbinsx=20,
                marker_color=COLORS["purple"],
                opacity=0.85,
            )
        )
        fig.update_layout(
            title="Confidence distribution",
            xaxis_title="Confidence (%)",
            yaxis_title="Count",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": COLORS["off_white"], "size": 12},
            height=320,
            margin={"l": 50, "r": 30, "t": 55, "b": 50},
        )
        fig.update_xaxes(gridcolor="rgba(255,255,255,0.08)")
        fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)")
        st.plotly_chart(fig, use_container_width=True)

    # Class distribution bar chart
    class_counts: Dict[str, int] = {}
    for det in unique_detections:
        cls = str(det["class"])
        class_counts[cls] = class_counts.get(cls, 0) + 1

    if len(class_counts) > 1:
        fig2 = go.Figure(
            data=[
                go.Bar(
                    x=list(class_counts.keys()),
                    y=list(class_counts.values()),
                    marker_color=COLORS["light_blue"],
                    opacity=0.9,
                )
            ]
        )
        fig2.update_layout(
            title="Detections by class",
            xaxis_title="Class",
            yaxis_title="Count",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": COLORS["off_white"], "size": 12},
            height=320,
            margin={"l": 50, "r": 30, "t": 55, "b": 50},
        )
        fig2.update_xaxes(gridcolor="rgba(255,255,255,0.08)")
        fig2.update_yaxes(gridcolor="rgba(255,255,255,0.08)")
        st.plotly_chart(fig2, use_container_width=True)


def create_detections_table(detections: List[Dict]) -> pd.DataFrame:
    """Create a formatted DataFrame from detections.

    Args:
        detections: List of detection dictionaries

    Returns:
        Pandas DataFrame with formatted detection information
    """
    if not detections:
        return pd.DataFrame()

    rows = []
    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        rows.append(
            {
                "ID": det["id"],
                "Class": det["class"],
                "Confidence": f"{det['confidence']:.2%}",
                "X1": f"{x1:.0f}",
                "Y1": f"{y1:.0f}",
                "X2": f"{x2:.0f}",
                "Y2": f"{y2:.0f}",
                "Area (px^2)": f"{det['area']:.0f}",
            }
        )
    return pd.DataFrame(rows)


def create_report(
    detections: List[Dict],
    unique_detections: List[Dict],
    conf_threshold: float,
    iou_threshold: float,
) -> Dict:
    """Create a comprehensive JSON report.

    Args:
        detections: All detections before deduplication
        unique_detections: Deduplicated detections
        conf_threshold: Confidence threshold used
        iou_threshold: IoU threshold used for deduplication

    Returns:
        Dictionary containing analysis summary and detections
    """
    return {
        "analysis_summary": {
            "total_detections": len(detections),
            "unique_detections": len(unique_detections),
            "confidence_threshold": conf_threshold,
            "iou_threshold": iou_threshold,
        },
        "detections": unique_detections,
    }
