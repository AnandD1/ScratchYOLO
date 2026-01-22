# Scratch Detection System

A professional-grade, GPU-accelerated scratch detection system built with YOLOv8 and Streamlit. This application provides an intuitive web interface for detecting and analyzing surface defects in images using state-of-the-art computer vision technology.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-FF4B4B.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Overview

The Scratch Detection System leverages the power of YOLO (You Only Look Once) object detection to identify and localize scratches, defects, and surface imperfections in uploaded images. The application features a modern, dark-themed user interface with real-time GPU detection, comprehensive analytics dashboards, and detailed reporting capabilities.

### Key Features

- **🚀 GPU Acceleration**: Automatic GPU detection and utilization for faster inference (falls back to CPU if GPU unavailable)
- **🎨 Modern UI**: Clean, professional interface with custom color theming and responsive design
- **📊 Real-time Analytics**: Interactive visualizations including confidence distributions and class-based statistics
- **🔍 Smart Detection**: Advanced bounding box deduplication using IoU (Intersection over Union)
- **📈 Comprehensive Metrics**: Detailed detection statistics, confidence analysis, and area calculations
- **💾 Export Capabilities**: Download annotated images and JSON reports for further analysis
- **⚙️ Configurable Parameters**: Adjustable confidence and IoU thresholds via interactive sliders
- **🎯 High Precision**: YOLOv8-based detection with customizable confidence levels

## 📋 Table of Contents

- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Guide](#usage-guide)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Technical Details](#technical-details)
- [Model Information](#model-information)
- [Dependencies](#dependencies)
- [Troubleshooting](#troubleshooting)
- [Performance Tips](#performance-tips)
- [Contributing](#contributing)
- [License](#license)

## 💻 System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, Linux (Ubuntu 18.04+), macOS 10.14+
- **Python**: 3.8 or higher
- **RAM**: 4 GB minimum (8 GB recommended)
- **Storage**: 2 GB free space
- **Processor**: Multi-core CPU (Intel i5/AMD Ryzen 5 or better)

### Recommended for GPU Acceleration
- **GPU**: NVIDIA GPU with CUDA Compute Capability 3.5+
- **VRAM**: 4 GB minimum (8 GB recommended)
- **CUDA**: Version 11.7 or higher
- **cuDNN**: Compatible version with your CUDA installation

### Supported Image Formats
- JPEG/JPG
- PNG
- BMP
- TIFF

## 🔧 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/scratch-detection-system.git
cd scratch-detection-system
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv MainProjectVenv
MainProjectVenv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv MainProjectVenv
source MainProjectVenv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt

# For development (includes testing tools)
pip install -e ".[dev]"
```

**Note**: If you encounter issues with PyTorch installation, visit [PyTorch's official website](https://pytorch.org/get-started/locally/) to get the installation command specific to your system and CUDA version.

### Step 4: Verify Installation

```bash
# Run tests to verify everything is working
pytest

# Or run the app
streamlit run app/streamlit_app.py
```

## 🚀 Quick Start

1. **Activate the virtual environment** (if not already activated):
   ```bash
   # Windows
   MainProjectVenv\Scripts\activate
   
   # Linux/macOS
   source MainProjectVenv/bin/activate
   ```

2. **Run the application**:
   ```bash
   streamlit run app/streamlit_app.py
   ```

3. **Access the interface**:
   - The application will automatically open in your default browser
   - Default URL: `http://localhost:8501`

4. **Upload and analyze**:
   - Click "Browse files" to upload an image
   - Adjust detection parameters in the sidebar
   - Click "Run analysis" to process the image
   - View results, metrics, and download reports

## 🧪 Running Tests

The project includes comprehensive unit tests covering core functionality:

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/test_iou.py -v

# Run tests with HTML coverage report
pytest --cov=src --cov-report=html
```

### Test Coverage

- **31 unit tests** covering:
  - IoU calculation (10 tests): edge cases, overlaps, floating points
  - Box deduplication (11 tests): NMS algorithm, thresholds, ordering
  - Report generation (10 tests): JSON structure, serialization, validation

## 📖 Usage Guide

### Main Interface

1. **Configuration Sidebar**
   - **System Diagnostics**: View GPU/CPU status and PyTorch version
   - **Confidence Threshold**: Minimum detection confidence (0.10 - 0.90)
   - **IoU Threshold**: Deduplication sensitivity (0.10 - 0.90)
   - **Model Path**: Current YOLO model location

2. **Image Upload**
   - Click the file uploader to select an image
   - Supported formats: JPG, JPEG, PNG, BMP, TIFF
   - Preview appears in the "Original" panel

3. **Analysis Execution**
   - Click "Run analysis" to start detection
   - Processing time varies based on image size and hardware
   - Results appear in the "Result" panel with bounding boxes

4. **Results Tabs**

   **Overview Tab**:
   - Total and unique detection counts
   - Average confidence and confidence range
   - Confidence distribution histogram
   - Detections by class bar chart

   **Detections Tab**:
   - Detailed table of all detections
   - Filterable by minimum confidence
   - Columns: ID, Class, Confidence, Bounding Box coordinates, Area

   **Report Tab**:
   - JSON-formatted analysis summary
   - Complete detection data
   - Download options for annotated images and JSON reports

### Understanding the Results

**Bounding Boxes**:
- **Purple boxes**: High confidence detections (≥60%)
- **Light blue boxes**: Standard confidence detections (<60%)
- **Labels**: Display class name and confidence percentage

**Metrics Explained**:
- **Total detections**: Raw number of detections before deduplication
- **Unique detections**: Filtered detections after IoU-based deduplication
- **Average confidence**: Mean confidence score across all detections
- **Confidence range**: Minimum and maximum confidence values

## ⚙️ Configuration

### Application Settings

Configuration is centralized in [src/config.py](src/config.py):

```python
from pathlib import Path

# Model Configuration  
MODEL_PATH = Path(__file__).parent.parent / "best.pt"
CONF_THRESHOLD = 0.25  # Default confidence threshold (0.0 - 1.0)
IOU_THRESHOLD = 0.45   # Default IoU threshold for deduplication (0.0 - 1.0)

# Color Theme (Hex Codes)
COLORS = {
    "dark_bg": "#0E0E34",        # Main background
    "medium_blue": "#252E8A",    # Secondary elements
    "purple": "#9A4D87",         # Accent/highlights
    "light_blue": "#5A7FC8",     # Links and interactive elements
    "off_white": "#F7F6F7",      # Text color
}
```

### Runtime Parameters

Adjust these via the sidebar during runtime:
- **Confidence Threshold**: Higher values = fewer, more confident detections
- **IoU Threshold**: Higher values = less aggressive deduplication

### Environment Variables

For production deployment, consider using environment variables:

```python
import os

MODEL_PATH = os.getenv("MODEL_PATH", "ScratchYOLO/best.pt")
CONF_THRESHOLD = float(os.getenv("CONF_THRESHOLD", "0.25"))
IOU_THRESHOLD = float(os.getenv("IOU_THRESHOLD", "0.45"))
```

## 📁 Project Structure

```
ScratchYOLO/
│
├── app/                           # Application directory
│   └── streamlit_app.py          # Main Streamlit application
│
├── src/                          # Source code modules
│   ├── __init__.py              # Package initialization
│   ├── config.py                # Configuration and constants
│   ├── detection.py             # Detection and IoU functions
│   ├── visualization.py         # Annotation drawing
│   ├── utils.py                 # Utility functions
│   └── reporting.py             # Metrics and reporting
│
├── tests/                        # Unit tests
│   ├── __init__.py              # Test package initialization
│   ├── conftest.py              # Pytest fixtures
│   ├── test_iou.py              # IoU calculation tests
│   ├── test_deduplication.py    # Deduplication tests
│   └── test_reporting.py        # Reporting tests
│
├── best.pt                       # Trained YOLO model weights
├── app.py                        # Legacy app (for backward compatibility)
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── pyproject.toml               # Project metadata and build config
│
└── .gitignore                    # Git ignore rules
```

### Directory Descriptions

- **app/**: Contains the Streamlit web application
  - `streamlit_app.py`: Main application entry point with UI and workflow logic

- **src/**: Core functionality organized into modules
  - `config.py`: Configuration constants, colors, and helper functions
  - `detection.py`: YOLO inference, IoU calculation, and box deduplication
  - `visualization.py`: Drawing bounding boxes and annotations on images
  - `utils.py`: GPU detection, model loading, and image conversion utilities
  - `reporting.py`: Metrics dashboard, tables, and JSON report generation

- **tests/**: Comprehensive test suite
  - `test_iou.py`: 10 tests for IoU calculation edge cases
  - `test_deduplication.py`: 11 tests for deduplication algorithm
  - `test_reporting.py`: 10 tests for report structure and validation
  - `conftest.py`: Shared pytest fixtures

- **Configuration files**:
  - `requirements.txt`: Minimal dependencies for production
  - `pyproject.toml`: Project metadata, build config, and dev dependencies

## 🔬 Technical Details

### Architecture

The application follows a modular architecture with clear separation of concerns:

1. **Configuration Layer**: Global settings and color theme definitions
2. **Utility Layer**: Helper functions for color conversion, GPU detection, IoU calculation
3. **Model Layer**: YOLO model loading and caching using Streamlit's resource caching
4. **Inference Layer**: Detection execution, post-processing, and deduplication
5. **Visualization Layer**: Annotation drawing, chart generation, and UI components
6. **Presentation Layer**: Streamlit interface with tabs, metrics, and download capabilities

### Detection Pipeline

```
Image Upload → PIL/CV2 Conversion → YOLO Inference → Post-Processing → 
Deduplication → Annotation → Visualization → Export
```

**Detailed Steps**:

1. **Image Loading**: PIL converts uploaded file to RGB array
2. **Color Conversion**: RGB to BGR for OpenCV/YOLO compatibility
3. **Inference**: YOLO model predicts bounding boxes and classes
4. **Detection Parsing**: Extract coordinates, confidence, class, and area
5. **Deduplication**: IoU-based non-maximum suppression
6. **Annotation**: Draw boxes and labels with dynamic sizing
7. **Analytics**: Generate metrics, charts, and tables
8. **Export**: Convert to downloadable formats

### Deduplication Algorithm

The application uses a custom IoU-based deduplication algorithm:

```python
def calculate_iou(box1, box2):
    # Calculate intersection area
    intersection = max(0, min(x2_1, x2_2) - max(x1_1, x1_2)) * 
                   max(0, min(y2_1, y2_2) - max(y1_1, y1_2))
    
    # Calculate union area
    union = area1 + area2 - intersection
    
    # Return IoU ratio
    return intersection / union if union > 0 else 0
```

Boxes with IoU above the threshold are considered duplicates, and only the highest-confidence detection is retained.

### GPU Acceleration

The application automatically detects and utilizes GPU when available:

```python
def check_gpu():
    # Checks torch.cuda.is_available()
    # Returns GPU info: name, CUDA version, device count
    # Falls back to CPU if GPU unavailable
```

**Performance Gains**:
- GPU: ~50-200ms per image (depending on size and GPU)
- CPU: ~500-2000ms per image (depending on size and CPU)

## 🤖 Model Information

### YOLO Model Specifications

- **Framework**: Ultralytics YOLOv8
- **Model File**: `best.pt` (custom-trained weights)
- **Input Format**: RGB images (any resolution, auto-scaled)
- **Output Format**: Bounding boxes (xyxy format), class labels, confidence scores

### Training Your Own Model

If you want to train a custom model for your specific use case:

1. **Prepare Dataset**:
   - Collect images of scratched/defective surfaces
   - Annotate using tools like [Roboflow](https://roboflow.com/) or [LabelImg](https://github.com/heartexlabs/labelImg)
   - Export in YOLO format

2. **Train Model**:
   ```python
   from ultralytics import YOLO
   
   # Load pretrained model
   model = YOLO('yolov8n.pt')
   
   # Train on custom dataset
   results = model.train(
       data='dataset.yaml',
       epochs=100,
       imgsz=640,
       batch=16
   )
   ```

3. **Export Weights**:
   - Save `best.pt` to `ScratchYOLO/` directory
   - Update `MODEL_PATH` in `app.py`

### Model Performance Optimization

- Use smaller models (yolov8n, yolov8s) for faster inference
- Use larger models (yolov8m, yolov8l, yolov8x) for higher accuracy
- Adjust image size during training for speed/accuracy tradeoff

## 📦 Dependencies

### Core Libraries

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | Latest | Web application framework |
| opencv-python | Latest | Image processing and annotation |
| numpy | 2.3.5+ | Numerical operations and array handling |
| Pillow | 12.0+ | Image loading and conversion |
| torch | Latest | Deep learning framework |
| ultralytics | Latest | YOLO model implementation |
| pandas | 2.3+ | Data manipulation and tables |
| plotly | 6.5+ | Interactive visualizations |

### Full Requirements

Create a `requirements.txt` file:

```txt
streamlit>=1.31.0
opencv-python>=4.9.0
numpy>=2.3.5
Pillow>=12.0.0
torch>=2.0.0
torchvision>=0.15.0
ultralytics>=8.0.0
pandas>=2.3.0
plotly>=6.5.0
```

### Optional Dependencies

For GPU support:
```bash
# CUDA 11.8
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# CUDA 12.1
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

## 🐛 Troubleshooting

### Common Issues

**Issue**: Model file not found
```
FileNotFoundError: Model file not found: D:\LLM\PROJECT\ScratchYOLO\best.pt
```
**Solution**: 
- Verify `best.pt` exists in `ScratchYOLO/` directory
- Update `MODEL_PATH` in `app.py` to correct location
- Check file permissions

---

**Issue**: GPU not detected
```
GPU not detected (CPU mode) | PyTorch 2.x.x
```
**Solution**:
- Install CUDA toolkit: [NVIDIA CUDA Downloads](https://developer.nvidia.com/cuda-downloads)
- Install compatible PyTorch version with CUDA support
- Verify GPU drivers are up to date: `nvidia-smi`

---

**Issue**: Out of memory error
```
RuntimeError: CUDA out of memory
```
**Solution**:
- Resize images to smaller dimensions before upload
- Close other GPU-intensive applications
- Use CPU mode by modifying inference code
- Reduce batch size (for batch processing implementations)

---

**Issue**: Streamlit not found
```
'streamlit' is not recognized as an internal or external command
```
**Solution**:
- Activate virtual environment: `MainProjectVenv\Scripts\activate`
- Reinstall streamlit: `pip install streamlit`
- Verify installation: `pip show streamlit`

---

**Issue**: Low detection accuracy
```
No detections found or very few detections
```
**Solution**:
- Lower confidence threshold (try 0.15-0.20)
- Ensure model is trained on similar data
- Check image quality and lighting
- Verify image preprocessing steps

---

**Issue**: Slow inference on CPU
```
Processing takes several seconds per image
```
**Solution**:
- Install GPU support (see GPU installation above)
- Reduce image resolution before processing
- Use smaller YOLO model variant (yolov8n)
- Close background applications

## ⚡ Performance Tips

### Optimization Strategies

1. **Use GPU Acceleration**
   - Fastest option for inference
   - 10-40x speedup compared to CPU

2. **Image Preprocessing**
   - Resize large images (>1920px) before upload
   - Optimal size: 640-1280px for balance of speed/accuracy

3. **Model Selection**
   - YOLOv8n: Fastest, good for real-time applications
   - YOLOv8s/m: Balanced speed and accuracy
   - YOLOv8l/x: Highest accuracy, slower inference

4. **Threshold Tuning**
   - Higher confidence threshold = faster post-processing
   - Lower IoU threshold = faster deduplication

5. **Caching**
   - Model is cached using `@st.cache_resource`
   - Reuses loaded model across runs
   - Clear cache if model updates: Ctrl+C and restart

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs
1. Check existing issues to avoid duplicates
2. Provide detailed description with steps to reproduce
3. Include system information (OS, Python version, GPU)
4. Attach screenshots or error logs

### Suggesting Features
1. Open an issue with "Feature Request" label
2. Describe the feature and its benefits
3. Provide examples or mockups if applicable

### Pull Requests
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes with clear commit messages
4. Test thoroughly on your system
5. Submit PR with description of changes

### Development Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/scratch-detection-system.git

# Create branch
git checkout -b feature/my-feature

# Make changes and test
streamlit run app.py

# Commit and push
git add .
git commit -m "Add amazing feature"
git push origin feature/my-feature
```

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2026 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 Acknowledgments

- **Ultralytics**: For the amazing YOLOv8 implementation
- **Streamlit**: For the intuitive web framework
- **PyTorch**: For the powerful deep learning framework
- **OpenCV**: For comprehensive computer vision tools
- **Plotly**: For beautiful interactive visualizations

## 📧 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/scratch-detection-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/scratch-detection-system/discussions)
- **Email**: your.email@example.com

## 🔄 Changelog

### Version 1.0.0 (Current)
- Initial release
- YOLOv8 integration
- GPU/CPU auto-detection
- Interactive UI with real-time analytics
- Export capabilities (images & JSON)
- IoU-based deduplication
- Custom color theming
- Comprehensive documentation

---

**Built with ❤️ using Python, PyTorch, and Streamlit**
