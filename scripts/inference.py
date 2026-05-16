"""
Inference script for VisDrone human and car detection model.

Usage:
    python scripts/inference.py --model outputs/artifacts/best.pt --source path/to/image.jpg
    python scripts/inference.py --model best.pt --source path/to/folder/ --save
"""

import argparse
import cv2
import numpy as np
from pathlib import Path
from ultralytics import YOLO
import time


def load_model(model_path):
    """Load trained YOLO model."""
    try:
        model = YOLO(str(model_path))
        print(f"✓ Model loaded: {model_path}")
        return model
    except Exception as e:
        print(f"✗ Failed to load model: {e}")
        return None


def annotate_image(image_bgr, results, class_names=None):
    """Draw bounding boxes and labels on image."""
    if class_names is None:
        class_names = {0: "human", 1: "car"}
    
    annotated = image_bgr.copy()
    colors = {0: (0, 220, 0), 1: (0, 140, 255)}  # Green for human, Orange for car
    
    result = results[0]
    if result.boxes is not None and len(result.boxes) > 0:
        boxes = result.boxes
        for i in range(len(boxes)):
            # Get box coordinates
            box = boxes.xyxy[i].cpu().numpy().astype(int)
            x1, y1, x2, y2 = box
            
            # Get class and confidence
            cls_id = int(boxes.cls[i].cpu().numpy())
            conf = float(boxes.conf[i].cpu().numpy())
            
            # Draw rectangle
            color = colors.get(cls_id, (255, 255, 255))
            cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
            
            # Draw label
            label = f"{class_names.get(cls_id, 'unknown')} {conf:.2f}"
            label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(annotated, (x1, y1 - 25), (x1 + label_size[0], y1), color, -1)
            cv2.putText(annotated, label, (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, 
                       (255, 255, 255), 2, cv2.LINE_AA)
    
    return annotated


def count_detections(results):
    """Count humans and cars in detections."""
    result = results[0]
    humans = 0
    cars = 0
    
    if result.boxes is not None and len(result.boxes) > 0:
        classes = result.boxes.cls.cpu().numpy().astype(int)
        humans = np.sum(classes == 0)
        cars = np.sum(classes == 1)
    
    return int(humans), int(cars)


def run_inference(model, source, conf=0.25, iou=0.5, imgsz=640, save=False, output_dir=None):
    """Run inference on images or video."""
    if output_dir is None:
        output_dir = Path("outputs/inference")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    source_path = Path(source)
    image_files = []
    
    if source_path.is_dir():
        # Process all images in directory
        image_files = sorted([
            p for p in source_path.rglob("*")
            if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp"}
        ])
    elif source_path.is_file() and source_path.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp"}:
        image_files = [source_path]
    else:
        print(f"✗ Invalid source: {source}")
        return
    
    print(f"Processing {len(image_files)} image(s)...")
    
    total_humans = 0
    total_cars = 0
    times = []
    
    for idx, img_path in enumerate(image_files, 1):
        # Read image
        image_bgr = cv2.imread(str(img_path))
        if image_bgr is None:
            print(f"  [{idx}] ✗ Failed to read: {img_path.name}")
            continue
        
        # Run inference
        start_time = time.time()
        results = model.predict(
            source=str(img_path),
            conf=conf,
            iou=iou,
            imgsz=imgsz,
            verbose=False,
            save=False
        )
        inference_time = time.time() - start_time
        times.append(inference_time)
        
        # Count detections
        humans, cars = count_detections(results)
        total_humans += humans
        total_cars += cars
        
        print(f"  [{idx}] {img_path.name}: humans={humans}, cars={cars}, time={inference_time:.3f}s")
        
        # Save annotated image
        if save:
            annotated = annotate_image(image_bgr, results)
            output_path = output_dir / f"pred_{img_path.stem}.jpg"
            cv2.imwrite(str(output_path), annotated)
            print(f"       → Saved: {output_path.name}")
    
    # Summary
    print("\n" + "="*60)
    print("INFERENCE SUMMARY")
    print("="*60)
    print(f"Total images: {len(image_files)}")
    print(f"Total humans detected: {total_humans}")
    print(f"Total cars detected: {total_cars}")
    if times:
        print(f"Avg inference time: {np.mean(times):.3f}s ({1/np.mean(times):.1f} FPS)")
        print(f"Min/Max time: {np.min(times):.3f}s / {np.max(times):.3f}s")
    if save:
        print(f"Results saved to: {output_dir}")
    print("="*60)


def main():
    parser = argparse.ArgumentParser(
        description="Run inference with YOLOv8 on VisDrone images"
    )
    parser.add_argument("--model", type=str, required=True,
                       help="Path to trained model weights (*.pt)")
    parser.add_argument("--source", type=str, required=True,
                       help="Path to image or folder of images")
    parser.add_argument("--conf", type=float, default=0.25,
                       help="Confidence threshold (0-1)")
    parser.add_argument("--iou", type=float, default=0.5,
                       help="IOU threshold for NMS (0-1)")
    parser.add_argument("--imgsz", type=int, default=640,
                       help="Inference image size")
    parser.add_argument("--save", action="store_true",
                       help="Save annotated results")
    parser.add_argument("--output", type=str, default="outputs/inference",
                       help="Output directory for results")
    
    args = parser.parse_args()
    
    # Load model
    model = load_model(args.model)
    if model is None:
        return
    
    # Run inference
    run_inference(
        model,
        source=args.source,
        conf=args.conf,
        iou=args.iou,
        imgsz=args.imgsz,
        save=args.save,
        output_dir=args.output
    )


if __name__ == "__main__":
    main()
