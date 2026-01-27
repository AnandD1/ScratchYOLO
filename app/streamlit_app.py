"""Streamlit application for ScratchYOLO."""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import json

# Import from src package
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import COLORS, MODEL_PATH, CONF_THRESHOLD, IOU_THRESHOLD
from src.detection import run_inference, deduplicate_boxes
from src.visualization import draw_annotations
from src.utils import check_gpu, load_model_cached, image_to_bytes
from src.reporting import create_metrics_dashboard, create_detections_table, create_report


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Scratch Detection System",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Custom CSS styling
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {COLORS['dark_bg']};
        }}

        [data-testid="stSidebar"] {{
            background-color: rgba(37, 46, 138, 0.22);
            border-right: 1px solid rgba(247, 246, 247, 0.08);
        }}

        html, body, [class*="css"] {{
            color: {COLORS['off_white']};
        }}

        h1, h2, h3 {{
            color: {COLORS['off_white']} !important;
            letter-spacing: 0.3px;
        }}

        .title-wrap {{
            padding: 10px 0 2px 0;
            border-bottom: 1px solid rgba(247, 246, 247, 0.10);
            margin-bottom: 18px;
        }}

        .subtle {{
            color: rgba(247, 246, 247, 0.72);
            margin-top: -6px;
            margin-bottom: 0px;
        }}

        .card {{
            background: rgba(37, 46, 138, 0.16);
            border: 1px solid rgba(247, 246, 247, 0.10);
            border-radius: 14px;
            padding: 14px;
        }}

        .stButton>button {{
            background: {COLORS['purple']};
            color: {COLORS['off_white']};
            border: none;
            border-radius: 10px;
            padding: 0.6rem 1rem;
            font-weight: 600;
        }}

        .stButton>button:hover {{
            background: {COLORS['light_blue']};
            color: {COLORS['off_white']};
        }}

        .stDownloadButton>button {{
            background: rgba(90, 127, 200, 0.25);
            border: 1px solid rgba(247, 246, 247, 0.14);
            color: {COLORS['off_white']};
            border-radius: 10px;
            padding: 0.55rem 0.9rem;
            font-weight: 600;
            width: 100%;
        }}

        .stDownloadButton>button:hover {{
            background: rgba(154, 77, 135, 0.28);
        }}

        /* Slider styling - change from red to white */
        .stSlider > div[data-baseweb="slider"] > div > div {{
            background-color: white;
        }}

        .stSlider > div[data-baseweb="slider"] > div > div > div {{
            background-color: white;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Header
    st.markdown(
        """
        <div class="title-wrap">
            <h1>Scratch Detection System</h1>
            <p class="subtle">YOLO-based detection with a minimal analysis interface</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Sidebar
    with st.sidebar:
        st.header("Configuration")

        gpu_available, gpu_msg, gpu_info = check_gpu()
        st.caption(gpu_msg)

        with st.expander("System diagnostics", expanded=False):
            st.json(gpu_info)

        st.markdown("---")
        st.subheader("Detection parameters")

        conf_threshold = st.slider(
            "Confidence threshold",
            min_value=0.10,
            max_value=0.90,
            value=float(CONF_THRESHOLD),
            step=0.05,
        )

        iou_threshold = st.slider(
            "IoU threshold (deduplication)",
            min_value=0.10,
            max_value=0.90,
            value=float(IOU_THRESHOLD),
            step=0.05,
        )

        st.markdown("---")
        st.caption("Model path")
        st.code(str(MODEL_PATH))

    # Load model
    try:
        with st.spinner("Loading model..."):
            model = load_model_cached(str(MODEL_PATH))
    except FileNotFoundError as e:
        st.error(str(e))
        st.stop()
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        st.stop()

    # File upload
    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "bmp", "tiff"],
    )

    # Reset results when a new file is uploaded
    if uploaded_file is not None:
        current_file_key = (uploaded_file.name, uploaded_file.size)
        if st.session_state.get("last_file_key") != current_file_key:
            for k in [
                "detections",
                "unique_detections",
                "annotated_image_bgr",
                "annotated_rgb",
                "conf_threshold",
                "iou_threshold",
            ]:
                st.session_state.pop(k, None)
            st.session_state["last_file_key"] = current_file_key

    if uploaded_file is None:
        st.info("Upload an image to run detection.")
        return

    try:
        # Load and process image
        image_pil = Image.open(uploaded_file).convert("RGB")
        image_rgb = np.array(image_pil)
        image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

        # Display original and result side by side
        left, right = st.columns(2, gap="large")

        with left:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("Original")
            st.image(image_pil, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with right:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("Result")
            if "annotated_rgb" in st.session_state:
                st.image(st.session_state["annotated_rgb"], use_container_width=True)
            else:
                st.caption("Run analysis to generate the annotated result.")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("")

        # Run analysis button
        center_l, center_c, center_r = st.columns([1, 1.2, 1])
        with center_c:
            if st.button("Run analysis"):
                with st.spinner("Running inference..."):
                    detections = run_inference(model, image_bgr, conf_threshold)

                    if not detections:
                        st.warning("No detections found.")
                        for k in [
                            "detections",
                            "unique_detections",
                            "annotated_image_bgr",
                            "annotated_rgb",
                            "conf_threshold",
                            "iou_threshold",
                        ]:
                            st.session_state.pop(k, None)
                    else:
                        unique_detections = deduplicate_boxes(detections, iou_threshold)
                        annotated_bgr = draw_annotations(image_bgr, unique_detections)
                        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

                        st.session_state["detections"] = detections
                        st.session_state["unique_detections"] = unique_detections
                        st.session_state["annotated_image_bgr"] = annotated_bgr
                        st.session_state["annotated_rgb"] = annotated_rgb
                        st.session_state["conf_threshold"] = conf_threshold
                        st.session_state["iou_threshold"] = iou_threshold

                st.rerun()

        # Display results tabs
        if "annotated_rgb" in st.session_state:
            st.markdown("")
            tab1, tab2, tab3 = st.tabs(["Overview", "Detections", "Report"])

            with tab1:
                create_metrics_dashboard(
                    st.session_state["detections"],
                    st.session_state["unique_detections"],
                )

            with tab2:
                unique_dets = st.session_state.get("unique_detections", [])
                if not unique_dets:
                    st.info("No detections to display.")
                else:
                    min_conf_filter = st.slider(
                        "Minimum confidence filter",
                        0.0, 1.0, 0.0, 0.05
                    )
                    filtered = [d for d in unique_dets if d["confidence"] >= min_conf_filter]
                    df = create_detections_table(filtered)
                    st.dataframe(df, use_container_width=True, hide_index=True)

            with tab3:
                report = create_report(
                    st.session_state.get("detections", []),
                    st.session_state.get("unique_detections", []),
                    st.session_state.get("conf_threshold"),
                    st.session_state.get("iou_threshold"),
                )

                st.subheader("JSON report")
                st.json(report)

                st.markdown("")
                dl1, dl2 = st.columns(2)

                with dl1:
                    img_bytes = image_to_bytes(st.session_state["annotated_image_bgr"])
                    st.download_button(
                        label="Download annotated image",
                        data=img_bytes,
                        file_name="scratch_detection_result.png",
                        mime="image/png",
                        use_container_width=True,
                    )

                with dl2:
                    json_str = json.dumps(report, indent=2)
                    st.download_button(
                        label="Download JSON report",
                        data=json_str,
                        file_name="scratch_detection_report.json",
                        mime="application/json",
                        use_container_width=True,
                    )

    except Exception as e:
        st.error(f"Error processing image: {str(e)}")


if __name__ == "__main__":
    main()
