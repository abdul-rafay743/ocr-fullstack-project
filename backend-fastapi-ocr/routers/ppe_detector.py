from fastapi import APIRouter, UploadFile, File, HTTPException
from ultralytics import YOLO
import easyocr
import cv2
import numpy as np
import os
import requests

router = APIRouter(prefix="/api/ppe", tags=["PPE Safety Auditor"])

yolo_model = None
ocr_reader = None

# Using a robust open-source PPE weights file optimized for hardhats and vests
MODEL_PATH = "yolov8n_ppe_custom.pt"
MODEL_URL = "https://github.com/keremberke/yolov8n-protective-equipment-detection/raw/main/weights/best.pt"

def download_model():
    if not os.path.exists(MODEL_PATH):
        print("Downloading dedicated PPE detection model weights...")
        try:
            response = requests.get(MODEL_URL, stream=True)
            if response.status_code == 200:
                with open(MODEL_PATH, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print("PPE Model Download Complete!")
            else:
                raise Exception("Failed to download model URL")
        except Exception:
            # Fallback if download blocks
            pass

def get_models():
    global yolo_model, ocr_reader
    if yolo_model is None:
        if not os.path.exists(MODEL_PATH):
            download_model()
        
        # Load custom model if available, otherwise fallback safely to standard yolov8n
        if os.path.exists(MODEL_PATH):
            yolo_model = YOLO(MODEL_PATH)
        else:
            yolo_model = YOLO("yolov8n.pt")
            
    if ocr_reader is None:
        ocr_reader = easyocr.Reader(['en'], gpu=False)
        
    return yolo_model, ocr_reader

def analyze_frame(image_bytes: bytes):
    model, reader = get_models()
    
    nparr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if frame is None:
        raise ValueError("Invalid image file")

    orig_h, orig_w = frame.shape[:2]
    results = model(frame, conf=0.25)[0]
    detections = []

    has_hardhat = False
    has_vest = False

    for box in results.boxes:
        cls_id = int(box.cls[0])
        label = model.names[cls_id].lower()
        confidence = float(box.conf[0])
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

        # Map labels from custom model
        if "helmet" in label or "hardhat" in label:
            has_hardhat = True
            label = "hardhat"
        elif "vest" in label:
            has_vest = True
            label = "safety_vest"
        elif "person" in label:
            label = "person"

        detections.append({
            "detected_item": label,
            "confidence": round(confidence, 2),
            "bbox": [x1, y1, x2, y2],
            "compliance_status": "COMPLIANT" if label in ["hardhat", "safety_vest"] else "NEUTRAL"
        })

    # Summary compliance logic
    overall_compliant = has_hardhat and has_vest

    return {
        "total_detections": len(detections),
        "safety_audit": detections,
        "overall_compliance": "COMPLIANT" if overall_compliant else "NON_COMPLIANT",
        "frame_dimensions": {"height": orig_h, "width": orig_w}
    }

@router.post("/process-frame")
async def process_frame(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        analysis = analyze_frame(contents)
        return {"status": "success", "data": analysis}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))