# Industrial Safety & OCR Full-Stack Pipeline

**Course:** Computer Vision — University of Central Punjab (BS AI, 6th Semester)

## Overview

A full-stack computer vision project combining a Python **FastAPI** backend (YOLOv8 + EasyOCR) with both an **ASP.NET Core MVC** web client (.NET 8) and a **Streamlit** frontend. It supports OCR text extraction with confidence filtering and PPE (hardhat / safety vest) compliance frame analysis.

## Features

- **OCR Extraction & Visualization:** Uses EasyOCR to extract text from uploaded images with configurable minimum confidence threshold and bounding-box visualization.
- **PPE Compliance Router:** FastAPI router (`/process-frame`) using Ultralytics YOLOv8 to detect hardhats and safety vests and evaluate overall compliance status.
- **Dual Frontends:** Includes an ASP.NET Core 8 MVC web client (`OcrWebClient`) and a lightweight Streamlit UI (`frontend.py`).
- **Sample Test Images:** Includes sample images in `TEST IMAGES FOR TEXT DETECT CV/` for quick testing.

## Tech Stack

- **Backend API:** Python, FastAPI, Uvicorn, Ultralytics YOLOv8, EasyOCR, OpenCV, PyTorch
- **Web Clients:** ASP.NET Core MVC (.NET 8), Bootstrap, Streamlit

## Project Structure

```text
ocr-fullstack-project/
├── backend-fastapi-ocr/
│   ├── main.py                           # FastAPI app entrypoint & CORS config
│   ├── frontend.py                       # Streamlit OCR demo client
│   ├── requirements.txt                  # Python dependencies
│   ├── yolov8n.pt                        # YOLOv8 nano fallback weights (~6.2 MB)
│   ├── routers/
│   │   └── ppe_detector.py               # YOLOv8 + EasyOCR /process-frame router
│   └── TEST IMAGES FOR TEXT DETECT CV/   # Sample test images
└── frontend-aspnet-mvc/
    ├── OcrWebClient.slnx
    └── OcrWebClient/
        ├── Program.cs                    # MVC & HttpClient registration
        ├── Controllers/                  # HomeController (OCR), PpeController
        ├── Models/                       # View models
        ├── Views/                        # Razor views (Home, Ppe, Shared)
        └── wwwroot/                      # Static CSS/JS assets
```

## Setup & How to Run

### 1. FastAPI Backend

**Prerequisites:** Python 3.10+

```bash
cd backend-fastapi-ocr
python -m venv venv
venv\Scripts\activate      # Windows (or source venv/bin/activate on macOS/Linux)
pip install -r requirements.txt
pip install ultralytics
uvicorn main:app --reload --port 8000
```

> Note: `routers/ppe_detector.py` exposes the PPE/OCR `/process-frame` endpoint. The Streamlit client (`frontend.py`) and MVC `HomeController.cs` call `/ocr/visualize`, `/ocr/json`, and `/ocr/process` on `http://127.0.0.1:8000`.

### 2. Streamlit Client (Optional)

```bash
cd backend-fastapi-ocr
streamlit run frontend.py
```

### 3. ASP.NET Core MVC Frontend

**Prerequisites:** .NET 8 SDK

```bash
cd frontend-aspnet-mvc/OcrWebClient
dotnet restore
dotnet run
```

## Dataset / Model Weights Notes

- `backend-fastapi-ocr/yolov8n.pt` (~6.2 MB) is included as a fallback YOLO model.
- `yolov8n_ppe_custom.pt` is downloaded automatically at runtime if missing (or falls back to `yolov8n.pt`) from `keremberke/yolov8n-protective-equipment-detection`.
- EasyOCR downloads its English recognition weights automatically on first run.

## Demo Video

Demo Video: coming soon.

## Author

**Abdul Rafay Imran** — BS Artificial Intelligence Student, University of Central Punjab
