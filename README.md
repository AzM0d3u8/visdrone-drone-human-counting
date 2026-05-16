# VisDrone Drone Human Counting System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-red.svg)](https://github.com/ultralytics/ultralytics)

A Colab-ready end-to-end system for **human and car detection** in aerial drone imagery using **YOLOv8**. Designed for the Antlings Internship Program AI/ML assessment, this project demonstrates state-of-the-art object detection on the **VisDrone dataset**.

## 🎯 Project Overview

This notebook provides a complete pipeline for:
- **Dataset Understanding**: VisDrone annotation inspection and class distribution analysis
- **Preprocessing**: Label conversion for human (pedestrian + people) and car classes
- **Model Training**: YOLOv8-based detector fine-tuning on aerial imagery
- **Inference**: Real-time detection with bounding boxes on drone footage
- **Counting Logic**: Simple yet effective human and car counting
- **Optional Tracking**: ByteTrack integration for multi-frame tracking
- **Evaluation**: Precision, recall, mAP metrics and visualization

## 🚀 Key Features

- ✅ **Small-Object Detection**: Optimized for aerial detection where objects are small
- ✅ **Colab Compatible**: Runs seamlessly on Google Colab with GPU support
- ✅ **Two-Class Focus**: Detects humans and cars (filtering from 11 VisDrone classes)
- ✅ **End-to-End Pipeline**: Data → Training → Inference → Evaluation
- ✅ **Modular Design**: Easy to adapt for custom datasets or classes
- ✅ **Export-Ready**: Trained weights and artifacts saved for deployment

## 📊 Dataset

### VisDrone 2019 Object Detection

The project uses the **VisDrone 2019 Object Detection Dataset**:
- **Train**: 6,471 images
- **Validation**: 548 images  
- **Test**: 1,610 images
- **Spatial Resolution**: High-resolution aerial images from drones
- **Classes Used**: Human (merged from pedestrian + people) and Car

**Original VisDrone Classes** (filtered to 2 classes):
- 1, 2 → **Human**
- 4 → **Car**

> **Note**: Download the dataset from [VisDrone Official Website](http://aiskyeye.com/)

## 🏗️ Project Structure

```
visdrone-drone-human-counting/
├── notebooks/
│   └── visdrone_human_counting.ipynb      # Main end-to-end notebook
├── docs/
│   ├── SETUP.md                            # Installation and setup guide
│   ├── DATASET.md                          # Dataset preparation details
│   └── RESULTS.md                          # Results and performance metrics
├── scripts/
│   ├── inference.py                        # Standalone inference script
│   ├── evaluate.py                         # Model evaluation utilities
│   └── preprocess.py                       # Data preprocessing utilities
├── assets/
│   ├── architecture_diagram.png            # System architecture
│   └── sample_detections.png               # Example predictions
├── outputs/
│   ├── predictions/                        # Annotated inference results
│   ├── tracking/                           # Tracking outputs (if enabled)
│   └── artifacts/                          # Model weights and configs
├── .gitignore                              # Git exclusion rules
├── requirements.txt                        # Python dependencies
├── LICENSE                                 # MIT License
└── README.md                               # This file
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8 or higher
- CUDA 11.8+ (for GPU acceleration, optional)
- 8GB+ RAM recommended
- Google Drive account (for Colab) or local storage

### Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR-USERNAME/visdrone-drone-human-counting.git
   cd visdrone-drone-human-counting
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the VisDrone dataset**:
   - Visit [VisDrone Official](http://aiskyeye.com/) and download:
     - `VisDrone2019-DET-train`
     - `VisDrone2019-DET-val`
     - `VisDrone2019-DET-test-dev`
   - Organize them as shown in the notebook

### Google Colab Setup

1. Open [Google Colab](https://colab.research.google.com/)
2. Upload or open the notebook: `notebooks/visdrone_human_counting.ipynb`
3. Mount your Google Drive in the first cell
4. Place the VisDrone folders in your Drive under `/MyDrive/visdrone_human_car/`
5. Run cells sequentially

**Recommended Colab Hardware**: GPU (NVIDIA T4 or better)

## 📖 Notebook Sections

### 1. **Colab Runtime Setup & Dependencies**
   - Install PyTorch, YOLOv8, and required libraries
   - Verify GPU availability
   - Set up project directories

### 2. **Dataset Access, Structure & Annotation Inspection**
   - Locate VisDrone split folders
   - Parse VisDrone `.txt` annotations
   - Verify data structure

### 3. **Sample Visualization & Class Distribution**
   - Display annotated sample images
   - Show class counts (human vs car)
   - Analyze objects per image

### 4. **Preprocessing, Label Filtering & Augmentation**
   - Convert VisDrone annotations to YOLO format
   - Filter to human and car classes only
   - Generate normalized coordinates

### 5. **Train/Validation/Test Split Preparation**
   - Organize data into train/val/test splits
   - Create YOLO dataset YAML config
   - Verify label files

### 6. **Model Selection, Configuration & Class Mapping**
   - Load YOLOv8n (nano) model
   - Set training hyperparameters
   - Define class name mapping

### 7. **Model Training / Fine-Tuning**
   - Train on the converted dataset
   - Save best weights during training
   - Log training metrics and visualizations

### 8. **Inference on Aerial Images**
   - Run inference on validation samples
   - Overlay bounding boxes on predictions
   - Display annotated results

### 9. **Human & Car Detection with Counting Logic**
   - Apply post-processing (NMS, confidence filtering)
   - Count detected humans and cars
   - Show per-class statistics

### 10. **Optional Object Tracking**
   - Enable ByteTrack for multi-frame tracking
   - Process video or sequential frames
   - Save tracking visualizations

### 11. **Evaluation, Metrics & Visualization**
   - Run validation with mAP calculation
   - Benchmark inference speed (FPS)
   - Export metrics summary

### 12. **Save Outputs, Export Model & Execution Summary**
   - Save trained weights to `outputs/artifacts/`
   - Export inference results
   - Generate metrics JSON for reporting

## 🎓 Class Mapping

| VisDrone ID | Class Name | YOLO ID |
|-------------|-----------|---------|
| 1           | human     | 0       |
| 2           | human     | 0       |
| 4           | car       | 1       |

## 📈 Model Configuration

| Parameter | Value | Notes |
|-----------|-------|-------|
| **Model** | YOLOv8n | Nano (lightweight) |
| **Image Size** | 640 | Standard for aerial detection |
| **Epochs** | 25 | Adjust for your GPU memory |
| **Batch Size** | 16 (GPU) / 4 (CPU) | Scales with device |
| **Optimizer** | SGD | Default YOLOv8 optimizer |
| **Learning Rate** | 0.01 | Initial learning rate |
| **Augmentation** | Mosaic, Flip, HSV, Scale | Built-in YOLOv8 augmentation |

### Augmentation Details

- **Mosaic**: Combines 4 images into one (effective for small objects)
- **Flips**: Horizontal and vertical (50% probability)
- **HSV Jitter**: `[0.015, 0.7, 0.4]` for aerial robustness
- **Scale Jitter**: `0.5` for altitude variation
- **Translate**: `0.1` for viewpoint shifts

## 📊 Expected Results

### Performance Metrics
- **Human Detection mAP@0.5**: ~60-70% (varies with dataset split)
- **Car Detection mAP@0.5**: ~75-85%
- **Inference Speed**: 15-25 FPS on Colab T4 GPU

### Challenges Addressed
- ✅ Small object detection (objects can be < 10 pixels)
- ✅ Occlusion (crowded scenes, overlap)
- ✅ Scale variation (altitude changes)
- ✅ Viewpoint changes (camera angles)

## 🔧 Usage Examples

### Running Inference Locally

```python
from ultralytics import YOLO

# Load trained model
model = YOLO("outputs/artifacts/best.pt")

# Predict on an image
results = model.predict(source="path/to/image.jpg", conf=0.25, imgsz=640)

# Count detections
for result in results:
    boxes = result.boxes
    humans = sum(1 for box in boxes if int(box.cls) == 0)
    cars = sum(1 for box in boxes if int(box.cls) == 1)
    print(f"Humans: {humans}, Cars: {cars}")
```

### Batch Processing

```python
# Process all images in a folder
results = model.predict(source="path/to/folder/", conf=0.25, save=True)
```

### Video Inference with Tracking

```python
# Track objects across frames
results = model.track(source="video.mp4", conf=0.25, tracker="bytetrack.yaml", save=True)
```

## 📚 Additional Resources

- **YOLOv8 Documentation**: https://docs.ultralytics.com/
- **VisDrone Dataset**: http://aiskyeye.com/
- **PyTorch**: https://pytorch.org/
- **Ultralytics**: https://github.com/ultralytics/ultralytics

## 🐛 Troubleshooting

### Out of Memory (OOM) Errors
- Reduce `BATCH_SIZE` (e.g., 8, 4)
- Reduce `IMG_SIZE` (e.g., 448, 320)
- Use `yolov8n` instead of larger models

### GPU Not Available in Colab
- Ensure GPU runtime is selected: `Runtime → Change runtime type → GPU`
- Check with `torch.cuda.is_available()`

### Dataset Not Found
- Verify folder structure matches expected layout
- Check file permissions
- Ensure annotations are in `.txt` format

### Poor Detection Performance
- Verify class mapping (`CATEGORY_TO_YOLO`)
- Check annotation parsing is correct
- Train longer (increase `EPOCHS`)
- Use a larger model (`yolov8s`, `yolov8m`)

See [SETUP.md](docs/SETUP.md) for detailed troubleshooting.

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

##  Acknowledgments

- **Dataset**: [VisDrone Team](http://aiskyeye.com/) for the public dataset
- **Model**: [Ultralytics](https://github.com/ultralytics/ultralytics) for YOLOv8
- **Framework**: [PyTorch](https://pytorch.org/) for deep learning



```
@software{ultralytics_yolov8,
  title={YOLOv8: A Real-Time Object Detection Model},
  author={Ultralytics},
  year={2023},
  url={https://github.com/ultralytics/ultralytics}
}
```
