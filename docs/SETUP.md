# Setup Guide

Complete installation and configuration instructions.

## Table of Contents
- [Local Machine Setup](#local-machine-setup)
- [Google Colab Setup](#google-colab-setup)
- [Docker Setup (Optional)](#docker-setup-optional)
- [Environment Variables](#environment-variables)
- [Troubleshooting](#troubleshooting)

## Local Machine Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/visdrone-drone-human-counting.git
cd visdrone-drone-human-counting
```

### Step 2: Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
python -c "import torch; print(f'PyTorch version: {torch.__version__}')"
python -c "import cv2; print(f'OpenCV version: {cv2.__version__}')"
python -c "from ultralytics import YOLO; print('Ultralytics YOLOv8 installed successfully')"
```

Check GPU availability:
```bash
python -c "import torch; print(f'GPU Available: {torch.cuda.is_available()}')"
```

### Step 5: Download Dataset

1. Visit [VisDrone Official Website](http://aiskyeye.com/)
2. Download the detection dataset:
   - `VisDrone2019-DET-train.zip`
   - `VisDrone2019-DET-val.zip`
   - `VisDrone2019-DET-test-dev.zip`

3. Extract files and organize:
   ```
   visdrone_human_car/
   ├── VisDrone2019-DET-train/
   │   ├── images/
   │   └── annotations/
   ├── VisDrone2019-DET-val/
   │   ├── images/
   │   └── annotations/
   └── VisDrone2019-DET-test-dev/
       ├── images/
       └── annotations/
   ```

### Step 6: Run the Notebook

Launch Jupyter:
```bash
jupyter notebook notebooks/visdrone_human_counting.ipynb
```

## Google Colab Setup

### Step 1: Open in Colab

1. Go to [Google Colab](https://colab.research.google.com/)
2. Click "File" → "Open notebook" → "GitHub"
3. Enter your repository URL
4. Select `notebooks/visdrone_human_counting.ipynb`

### Step 2: Set Runtime to GPU

1. Click "Runtime" menu
2. Select "Change runtime type"
3. Choose "GPU" from hardware accelerator dropdown
4. Click "Save"

### Step 3: Mount Google Drive

First cell of the notebook includes:
```python
from google.colab import drive
drive.mount("/content/drive")
```

### Step 4: Prepare Dataset on Drive

1. Upload VisDrone folders to Google Drive:
   - Path: `My Drive/visdrone_human_car/`
   - Ensure it contains all three split folders

2. Notebook automatically detects this path

### Step 5: Run Sequentially

Execute cells from top to bottom. Each section depends on previous outputs.

## Docker Setup (Optional)

For reproducible environments:

```dockerfile
FROM pytorch/pytorch:2.3.1-cuda12.1-runtime-ubuntu22.04

WORKDIR /workspace

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--allow-root"]
```

Build and run:
```bash
docker build -t visdrone-detection .
docker run --gpus all -p 8888:8888 -v $(pwd):/workspace visdrone-detection
```

## Environment Variables

Create a `.env` file (optional):

```env
# Data paths
VISDRONE_DATA_PATH=/path/to/visdrone_human_car
WEIGHTS_PATH=./outputs/artifacts/best.pt

# Model settings
MODEL_NAME=yolov8n
IMAGE_SIZE=640
BATCH_SIZE=16
EPOCHS=25

# GPU settings
CUDA_DEVICE=0
MIXED_PRECISION=True
```

Load in Python:
```python
from dotenv import load_dotenv
import os

load_dotenv()
data_path = os.getenv('VISDRONE_DATA_PATH')
```

## Troubleshooting

### Issue: CUDA/GPU Not Available

**Solution:**
1. Verify NVIDIA drivers: `nvidia-smi`
2. Install correct CUDA-compatible PyTorch:
   ```bash
   pip uninstall torch torchvision torchaudio
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

### Issue: Out of Memory (OOM)

**Solutions:**
- Reduce `BATCH_SIZE` from 16 to 8 or 4
- Reduce `IMG_SIZE` from 640 to 448 or 320
- Use smaller model: `yolov8n` instead of `yolov8m`

### Issue: Dataset Files Not Found

**Solutions:**
1. Check file paths in notebook
2. Verify folder structure matches expected layout
3. Ensure `annotations/` folder exists (not `labels/`)
4. Check file permissions

### Issue: Notebook Won't Load

**Solutions:**
1. Clear cache: `jupyter notebook --no-browser --NotebookApp.token='' --NotebookApp.password=''`
2. Restart kernel and clear outputs
3. Reinstall Jupyter: `pip install --force-reinstall jupyter`

### Issue: Slow Training

**Solutions:**
- Enable CUDA: Check `torch.cuda.is_available()` returns `True`
- Reduce data augmentation in notebook
- Use `cache=False` if running out of memory
- Switch to smaller model if GPU limited

### Issue: Poor Detection Performance

**Debugging steps:**
1. Verify class mapping is correct:
   ```python
   print(CATEGORY_TO_YOLO)
   print(YOLO_CLASS_NAMES)
   ```
2. Check annotation parsing:
   ```python
   annotations = parse_visdrone_annotation(ann_path, image_size=(w, h))
   print(annotations[:3])
   ```
3. Inspect training logs in `runs/` folder
4. Compare with baseline metrics

### Issue: Colab Session Timeout

**Solutions:**
- Add checkpoint loading in training cell
- Save intermediate weights every N epochs
- Split training into multiple cells
- Use Colab's background task feature

## Performance Benchmarks

On NVIDIA T4 GPU (Colab):
- **Training**: ~30-45 min for 25 epochs
- **Inference**: 15-20 FPS on 640x640 images
- **Memory**: ~4-5GB GPU memory required

On CPU (not recommended):
- **Training**: 6-10 hours for 25 epochs
- **Inference**: 0.5-1 FPS
- **Memory**: ~8GB RAM required

## Next Steps

1. ✅ Environment set up
2. ⬜ Download dataset (see [DATASET.md](DATASET.md))
3. ⬜ Run notebook cells
4. ⬜ Review results (see [RESULTS.md](RESULTS.md))
5. ⬜ Export and deploy model

## Support

- Check [README.md](../README.md) for project overview
- Open an issue on GitHub for bugs
- See [DATASET.md](DATASET.md) for dataset details
- Review [RESULTS.md](RESULTS.md) for expected metrics
