# 🏗️ System Architecture

## Overview Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     SURAKSHA DRISHTI                        │
│                  AI Safety System                           │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────┐         ┌─────────────────────────────┐
│                     │         │                             │
│   USER INTERFACE    │         │      DEMONSTRATION          │
│   (Frontend)        │ ◄─────► │      (Your Guide)           │
│                     │         │                             │
│  - Modern Website   │         │  - Upload Test Image        │
│  - Responsive       │         │  - See AI Analysis          │
│  - Interactive      │         │  - View Results             │
│                     │         │                             │
└──────────┬──────────┘         └─────────────────────────────┘
           │
           │ HTTP Requests
           │ (POST /api/analyze)
           ▼
┌─────────────────────────────────────────────────────────────┐
│                                                               │
│                     REST API SERVER                           │
│                     (Flask - Python)                          │
│                     Port: 5000                                │
│                                                               │
│  Endpoints:                                                   │
│  ✓ GET  /                    - API info                      │
│  ✓ GET  /api/health          - Health check                  │
│  ✓ POST /api/analyze         - Image analysis                │
│  ✓ POST /api/video-analyze   - Video analysis                │
│  ✓ POST /api/batch-analyze   - Batch processing              │
│                                                               │
└──────────────────────┬────────────────────────────────────────┘
                       │
                       │ Loads & Uses
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                                                               │
│                     AI MODEL                                  │
│                     (TensorFlow)                              │
│                                                               │
│  Architecture: MobileNetV2                                    │
│  ├─ Base Model (Pre-trained on ImageNet)                     │
│  ├─ GlobalAveragePooling2D                                   │
│  ├─ Dense(256) + ReLU + Dropout(0.5)                         │
│  ├─ Dense(128) + ReLU + Dropout(0.3)                         │
│  └─ Dense(3) + Softmax                                        │
│                                                               │
│  Input:  224x224x3 RGB Image                                 │
│  Output: [Safe, Suspicious, Dangerous] probabilities         │
│                                                               │
│  Features:                                                    │
│  ✓ Transfer Learning                                         │
│  ✓ Lightweight (14MB)                                        │
│  ✓ Fast Inference (~2-3s)                                    │
│  ✓ Object Detection                                          │
│                                                               │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                                                               │
│                  FUTURE DEPLOYMENT                            │
│                  (Raspberry Pi)                               │
│                                                               │
│  ┌─────────────┐      ┌──────────────┐      ┌────────────┐ │
│  │             │      │              │      │            │ │
│  │   Camera    │─────►│  TFLite      │─────►│   Alert    │ │
│  │   Module    │      │  Model       │      │   System   │ │
│  │             │      │  (3.5MB)     │      │            │ │
│  └─────────────┘      └──────────────┘      └────────────┘ │
│                                                               │
│  Real-time threat detection                                  │
│  Edge computing (no internet needed)                         │
│  Low power consumption                                       │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## Data Flow

### Image Analysis Flow:

```
User Action (Upload Image)
        │
        ▼
    Website
    (JavaScript)
        │
        │ FormData with image file
        │ POST request
        ▼
    Flask API
    (api.py)
        │
        │ Reads & validates file
        │ Converts to numpy array
        ▼
    AI Model
    (model.py)
        │
        │ Preprocesses (resize, normalize)
        │ Runs inference
        │ Generates predictions
        ▼
    API Response
    (JSON)
        │
        │ threat_level: "Safe"
        │ confidence: "92.3%"
        │ detected_objects: "Person (2)"
        │ recommendation: "..."
        ▼
    Website Display
    (Results Section)
```

---

## Component Details

### 1. Frontend (Front-end/)

```
┌────────────────────────┐
│   index.html           │  Main structure
│   styles.css           │  Modern styling
│   script.js            │  API integration
└────────────────────────┘
         │
         ├─ Responsive Design
         ├─ Smooth Animations
         ├─ File Upload (drag & drop)
         ├─ Image Preview
         └─ Results Display
```

### 2. Backend API (Ai/api.py)

```
┌────────────────────────┐
│   Flask Server         │
│   Port: 5000           │
└────────────────────────┘
         │
         ├─ CORS Enabled
         ├─ File Upload Handling
         ├─ Error Management
         ├─ Model Integration
         └─ JSON Responses
```

### 3. AI Model (Ai/model.py)

```
┌────────────────────────┐
│   ThreatDetectionModel │
└────────────────────────┘
         │
         ├─ build_model()
         ├─ preprocess_image()
         ├─ predict()
         ├─ detect_objects()
         ├─ save_model()
         └─ export_for_raspberry_pi()
```

### 4. Training Pipeline (Ai/train.py)

```
┌────────────────────────┐
│   Training Script      │
└────────────────────────┘
         │
         ├─ load_custom_dataset()
         ├─ train_model()
         ├─ fine_tune_model()
         └─ Model Callbacks:
              ├─ EarlyStopping
              ├─ ReduceLROnPlateau
              └─ ModelCheckpoint
```

---

## Technology Stack

```
┌─────────────────────────────────────────┐
│           FRONTEND STACK                │
├─────────────────────────────────────────┤
│ HTML5          │ Structure              │
│ CSS3           │ Styling & Animation    │
│ JavaScript     │ Interactivity          │
│ Font Awesome   │ Icons                  │
│ Google Fonts   │ Typography             │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│           BACKEND STACK                 │
├─────────────────────────────────────────┤
│ Python 3.8+    │ Programming Language   │
│ Flask 3.0      │ Web Framework          │
│ Flask-CORS     │ Cross-Origin Requests  │
│ Werkzeug       │ WSGI Utilities         │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│           AI/ML STACK                   │
├─────────────────────────────────────────┤
│ TensorFlow 2.15│ Deep Learning          │
│ Keras          │ High-level API         │
│ MobileNetV2    │ CNN Architecture       │
│ NumPy          │ Numerical Computing    │
│ OpenCV         │ Computer Vision        │
│ Pillow         │ Image Processing       │
│ scikit-learn   │ ML Utilities           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│       DEPLOYMENT (FUTURE)               │
├─────────────────────────────────────────┤
│ Raspberry Pi   │ Edge Device            │
│ TensorFlow Lite│ Optimized Inference    │
│ Camera Module  │ Real-time Capture      │
│ systemd        │ Auto-start Service     │
└─────────────────────────────────────────┘
```

---

## Security & Performance

### Security Measures:
```
✓ CORS Configuration
✓ File Type Validation
✓ File Size Limits (16MB)
✓ Secure Filename Handling
✓ Input Sanitization
✓ Error Handling
```

### Performance Optimizations:
```
✓ MobileNetV2 (lightweight)
✓ Model Caching (loaded once)
✓ TFLite Export (Raspberry Pi)
✓ Batch Processing Support
✓ Efficient Image Processing
✓ Frame Sampling (videos)
```

---

## Deployment Architecture

### Current (Development):
```
┌──────────────────────────────────┐
│      Local Machine               │
│                                  │
│  ┌────────────┐  ┌────────────┐ │
│  │  Frontend  │  │   Backend  │ │
│  │  :8000     │  │   :5000    │ │
│  └────────────┘  └────────────┘ │
│                                  │
└──────────────────────────────────┘
```

### Future (Production):
```
┌─────────────────────────────────────┐
│         Cloud Server                │
│  ┌──────────────────────────────┐  │
│  │  Frontend (nginx)            │  │
│  │  Static Files                │  │
│  └──────────────────────────────┘  │
│             │                       │
│             ▼                       │
│  ┌──────────────────────────────┐  │
│  │  Backend API (gunicorn)      │  │
│  │  Load Balanced               │  │
│  └──────────────────────────────┘  │
└─────────────────────────────────────┘
            │
            ▼
┌─────────────────────────────────────┐
│      Raspberry Pi (Edge)            │
│  ┌──────────────────────────────┐  │
│  │  TFLite Model + Camera       │  │
│  │  Local Processing            │  │
│  └──────────────────────────────┘  │
└─────────────────────────────────────┘
```

---

## Model Training Architecture

```
Dataset Collection
       │
       ▼
┌─────────────────┐
│  Raw Images     │
│  - safe/        │
│  - suspicious/  │
│  - dangerous/   │
└────────┬────────┘
         │
         ▼
┌──────────────────┐
│  Preprocessing   │
│  - Resize        │
│  - Normalize     │
│  - Augment       │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Training        │
│  - MobileNetV2   │
│  - Fine-tuning   │
│  - Validation    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Evaluation      │
│  - Accuracy      │
│  - Loss          │
│  - Confusion     │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Export          │
│  - .h5 (full)    │
│  - .tflite (Pi)  │
└──────────────────┘
```

---

## Real-time Detection Flow (Future)

```
┌─────────────────────────────────────────┐
│          Raspberry Pi                   │
│                                         │
│  Camera Module                          │
│       │                                 │
│       ▼                                 │
│  Frame Capture (30 FPS)                 │
│       │                                 │
│       ▼                                 │
│  Sample Every Nth Frame (2 FPS)        │
│       │                                 │
│       ▼                                 │
│  TFLite Model Inference                │
│       │                                 │
│       ▼                                 │
│  Threat Detection                       │
│       │                                 │
│       ├─► Safe → Continue Monitoring   │
│       ├─► Suspicious → Alert User      │
│       └─► Dangerous → Emergency Alert  │
│                                         │
└─────────────────────────────────────────┘
```

---

## System Metrics

```
┌──────────────────────────────────────┐
│         Performance Metrics          │
├──────────────────────────────────────┤
│ Model Load Time    │ 2-3 seconds     │
│ First Prediction   │ 10-15 seconds   │
│ Subsequent Predict │ 2-3 seconds     │
│ API Response Time  │ < 100ms         │
│ Website Load Time  │ < 1 second      │
├──────────────────────────────────────┤
│ Model Size (Full)  │ ~14 MB          │
│ Model Size (TFLite)│ ~3.5 MB         │
│ Parameters         │ ~3.5M           │
│ Memory Usage       │ ~500 MB         │
└──────────────────────────────────────┘
```

---

This architecture is designed for:
✓ Scalability
✓ Performance
✓ Edge Computing
✓ Real-time Processing
✓ Cost-effectiveness
✓ Reliability
