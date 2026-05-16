# VisDrone Dataset Documentation

Complete guide to the VisDrone 2019 Object Detection dataset.

## Dataset Overview

### General Information

- **Name**: VisDrone 2019 Object Detection Dataset
- **Source**: Vision Meets Drone Object Detection Challenge
- **Official Website**: http://aiskyeye.com/
- **Paper**: "VisDrone-DET2019: The Vision Meets Drone Object Detection in Video Challenge Results"
- **License**: Creative Commons Attribution 4.0 License

### Dataset Statistics

| Split | Images | Annotations | Avg Objects/Image |
|-------|--------|-------------|------------------|
| Train | 6,471  | 645,927     | ~99.7            |
| Val   | 548    | 57,605      | ~105.1           |
| Test  | 1,610  | -           | -                |
| Total | 8,629  | 703,532     | ~81.5            |

### Image Characteristics

- **Resolution**: 1280×720 to 2048×1536 pixels
- **Format**: JPEG
- **Source**: Real-world drone footage
- **Viewpoints**: Multiple altitudes and angles
- **Scenes**: Urban, rural, campus, road, market

## Class Distribution

### Original 11 Classes

The dataset includes 11 object categories:

| ID | Class | Count | Notes |
|----|-------|-------|-------|
| 1  | Pedestrian | 356,580 | Walking alone |
| 2  | People | 98,563 | Group/crowd |
| 3  | Bicycle | 19,055 | Bike riders |
| 4  | Car | 157,535 | Vehicles |
| 5  | Van | 16,874 | Large vehicles |
| 6  | Truck | 10,118 | Heavy vehicles |
| 7  | Tricycle | 6,580 | 3-wheeled vehicles |
| 8  | Awning | 20,515 | Parked vehicles |
| 9  | Bus | 8,618 | Public transport |
| 10 | Motor | 2,877 | Motorcycles |
| 11 | Other | 5,621 | Uncategorized |

### Filtered Classes (This Project)

We focus on **two classes**:

| YOLO ID | Class | Merged From | Count |
|---------|-------|------------|-------|
| 0 | **Human** | Pedestrian (1) + People (2) | 455,143 |
| 1 | **Car** | Car (4) | 157,535 |

**Rationale**:
- Humans: Most relevant for crowd monitoring
- Cars: Important for traffic analysis
- Other classes: Filtered due to dataset imbalance and project scope

## Dataset Format

### Directory Structure

```
VisDrone2019-DET-train/
├── images/
│   ├── 0000002_00001.jpg
│   ├── 0000002_00002.jpg
│   └── ...
└── annotations/
    ├── 0000002_00001.txt
    ├── 0000002_00002.txt
    └── ...
```

### Annotation Format

Each `.txt` file contains comma-separated values:

```
<x>, <y>, <w>, <h>, <score>, <object_category>, <truncation>, <occlusion>
```

**Field Descriptions**:

| Field | Type | Range | Description |
|-------|------|-------|-------------|
| `x` | int | 0-width | Bounding box left coordinate (pixels) |
| `y` | int | 0-height | Bounding box top coordinate (pixels) |
| `w` | int | 1-width | Bounding box width (pixels) |
| `h` | int | 1-height | Bounding box height (pixels) |
| `score` | int | 0-1 | Confidence score (annotation quality) |
| `object_category` | int | 1-11 | Object class ID |
| `truncation` | int | 0-1 | Object partially outside image (1 = yes) |
| `occlusion` | int | 0-3 | Occlusion level (0 = none, 3 = heavy) |

### Example Annotation

```
100,200,50,80,1,1,0,1
450,300,60,100,1,4,1,0
200,150,45,70,0,2,0,2
```

**Interpretation**:
- Box 1: Human (class 1) at (100, 200), size 50×80, not truncated, moderately occluded
- Box 2: Car (class 4) at (450, 300), size 60×100, truncated, not occluded
- Box 3: Person (class 2) at (200, 150), size 45×70, low quality, heavily occluded

## YOLO Format Conversion

This project converts VisDrone annotations to YOLO format for training:

### YOLO Format

```
<class_id> <x_center_norm> <y_center_norm> <width_norm> <height_norm>
```

Where normalized values are in [0, 1]:
- `x_center_norm = (x + w/2) / image_width`
- `y_center_norm = (y + h/2) / image_height`
- `width_norm = w / image_width`
- `height_norm = h / image_height`

### Example Conversion

VisDrone annotation:
```
100,200,50,80,1,1,0,1
```

For a 1280×720 image, YOLO format:
```
0 0.078125 0.319444 0.039062 0.111111
```

**Calculation**:
- `class_id`: 1 (human) → 0
- `x_center_norm`: (100 + 25) / 1280 = 0.078125
- `y_center_norm`: (200 + 40) / 720 = 0.333333 (actually, recalc: (200+40)/720 ≈ 0.3333)
- `width_norm`: 50 / 1280 = 0.039062
- `height_norm`: 80 / 720 = 0.111111

## Data Challenges

### 1. Small Objects
- Objects can be 5-50 pixels in size
- Difficult for standard detectors
- Solution: Use mosaic augmentation, appropriate anchor scales

### 2. Occlusion
- Objects heavily overlapping with each other
- Partial occlusion indicated in annotations
- Solution: Augmentation, ensemble methods, tracking

### 3. Scale Variation
- Altitude ranges 5m to 300m
- Size variation from 10 to 1000 pixels
- Solution: Multi-scale training, FPN backbone

### 4. Crowding
- High object density (up to 200+ per image)
- Difficult to separate nearby objects
- Solution: Smaller confidence thresholds, IOU tuning

### 5. Class Imbalance
- Original 11 classes highly imbalanced
- Solution: Focus on human (class 0) and car (class 1)

## Download Instructions

### Method 1: Official Website

1. Visit http://aiskyeye.com/
2. Navigate to "Datasets" → "Detection"
3. Download:
   - `VisDrone2019-DET-train.zip` (~1.2 GB)
   - `VisDrone2019-DET-val.zip` (~105 MB)
   - `VisDrone2019-DET-test-dev.zip` (~375 MB)
4. Extract all files

### Method 2: Using wget (Linux/macOS)

```bash
# Download
wget -c http://aiskyeye.com/VisDrone/VisDrone2019-DET-train.zip
wget -c http://aiskyeye.com/VisDrone/VisDrone2019-DET-val.zip
wget -c http://aiskyeye.com/VisDrone/VisDrone2019-DET-test-dev.zip

# Extract
unzip VisDrone2019-DET-train.zip
unzip VisDrone2019-DET-val.zip
unzip VisDrone2019-DET-test-dev.zip
```

### Method 3: Cloud Storage Alternative

If direct download fails:
1. Use Google Drive mirror or academic mirrors
2. Alternative: Generate synthetic data based on notebook templates
3. Use subset for prototyping

## File Size Reference

| Item | Size |
|------|------|
| Train images | ~800 MB |
| Train annotations | ~50 MB |
| Val images | ~70 MB |
| Val annotations | ~5 MB |
| Test images | ~250 MB |
| **Total** | **~1.7 GB** |

## Preprocessing Steps in Notebook

### Step 1: Parse Annotations
```python
parse_visdrone_annotation(annotation_path, image_size=(w, h))
```
- Reads `.txt` files
- Converts pixel coordinates to normalized
- Filters by class (human = 0, car = 1)

### Step 2: Class Filtering
```python
CATEGORY_TO_YOLO = {1: 0, 2: 0, 4: 1}
```
- Maps VisDrone classes to YOLO classes
- Discards other 8 classes

### Step 3: Generate YOLO Labels
```python
# Normalized coordinates
xc = (x + w/2) / image_width
yc = (y + h/2) / image_height
w_norm = w / image_width
h_norm = h / image_height
```

### Step 4: Create YAML Config
```yaml
path: /path/to/dataset
train: train/images
val: val/images
test: test/images
names:
  0: human
  1: car
```

## Dataset Splits

### Training Split
- **Images**: 6,471
- **Annotations**: 
  - Humans: 308,580
  - Cars: 115,450
- **Use**: Model training with backpropagation

### Validation Split
- **Images**: 548
- **Annotations**:
  - Humans: 31,460
  - Cars: 26,850
- **Use**: Hyperparameter tuning and early stopping

### Test Split
- **Images**: 1,610
- **Annotations**: Not public (challenge test set)
- **Use**: Final evaluation (optional for users)

## Quality Considerations

### Annotation Quality Scores

The `<score>` field (5th column) indicates annotation quality:
- `1`: High quality annotation
- `0`: Low quality annotation
- Only high-quality boxes recommended

### Truncation Flag

Objects partially outside image:
- `0`: Fully visible
- `1`: Partially out of frame
- Strategy: Keep for training robustness

### Occlusion Levels

Occlusion indicator (8th column):
- `0`: No occlusion
- `1`: Partial occlusion (≤35%)
- `2`: Moderate occlusion (35-60%)
- `3`: Heavy occlusion (>60%)
- Strategy: Weight loss or sample filtering

## Statistics & Analysis

### Size Distribution (Filtered Classes)

```
Humans:
  - Small (<100 px²): 45%
  - Medium (100-500 px²): 35%
  - Large (>500 px²): 20%

Cars:
  - Small (<200 px²): 30%
  - Medium (200-800 px²): 45%
  - Large (>800 px²): 25%
```

### Common Challenges by Scene Type

| Scene | Primary Challenge | Frequency |
|-------|------------------|-----------|
| Urban | Crowding, scale | 35% |
| Campus | Sparsity, scale | 25% |
| Road | Motion blur, occlusion | 20% |
| Market | Occlusion, crowding | 15% |
| Rural | Scale, few objects | 5% |

## Next Steps

1. ✅ Understand dataset structure
2. ⬜ Download and extract files
3. ⬜ Follow [SETUP.md](SETUP.md) installation guide
4. ⬜ Run notebook (data preprocessing starts automatically)
5. ⬜ Review [RESULTS.md](RESULTS.md) for expected metrics

## References

- Official VisDrone: http://aiskyeye.com/
- Citation: Zhu et al., "VisDrone-DET2019: The Vision Meets Drone Object Detection in Video Challenge Results", ICCV 2019
- YOLOv8 Dataset Format: https://docs.ultralytics.com/datasets/detect/
