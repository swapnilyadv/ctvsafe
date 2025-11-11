# 🔧 Manual Installation Guide

If the automatic setup script doesn't work, follow these manual steps:

---

## Step 1: Create Virtual Environment

```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Ai"
python3 -m venv venv
source venv/bin/activate
```

---

## Step 2: Upgrade pip

```bash
pip install --upgrade pip
```

---

## Step 3: Install Core Dependencies

```bash
pip install flask flask-cors numpy pillow opencv-python-headless requests scikit-learn
```

---

## Step 4: Install TensorFlow (Choose Your System)

### For Apple Silicon Mac (M1/M2/M3):
```bash
pip install tensorflow-macos
```

### For Intel Mac or Other Systems:
```bash
pip install tensorflow
```

### If TensorFlow installation fails:
Try these alternatives:
```bash
# Option 1: Specific version
pip install tensorflow==2.14.0

# Option 2: Latest stable
pip install tensorflow

# Option 3: Older stable version
pip install tensorflow==2.13.0
```

---

## Step 5: Create Required Directories

```bash
mkdir -p models
mkdir -p uploads
```

---

## Step 6: Test the Model

```bash
python model.py
```

**Expected output:**
- "✓ Model built successfully!"
- "✓ Model saved to models/threat_detection_model.h5"
- "✓ TFLite model saved..."

---

## Step 7: Start the API Server

```bash
python api.py
```

**Expected output:**
- "🛡️ Suraksha Drishti AI API Server"
- "✓ Model loaded successfully!"
- "Running on http://0.0.0.0:5000"

**Keep this terminal open!**

---

## Step 8: Start the Website (New Terminal)

```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Front-end"
python3 -m http.server 8000
```

Then visit: **http://localhost:8000**

---

## 🐛 Troubleshooting

### Error: "tensorflow not available"

**Solution 1: Check Python version**
```bash
python3 --version  # Should be 3.8 or higher
```

**Solution 2: Try alternative installation**
```bash
# For Apple Silicon
pip install tensorflow-metal  # Optional: GPU acceleration

# For older Macs
pip install tensorflow==2.13.0
```

**Solution 3: Use minimal TensorFlow**
```bash
pip install tensorflow-cpu  # CPU-only version, smaller download
```

---

### Error: "No module named 'cv2'"

**Solution:**
```bash
pip uninstall opencv-python opencv-python-headless
pip install opencv-python-headless
```

---

### Error: "numpy version conflict"

**Solution:**
```bash
pip install --upgrade numpy==1.24.3
```

---

### Error: "port already in use"

**Solution:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill

# Or use different port
# Edit api.py, change: app.run(port=5001)
```

---

## 🎯 Minimal Working Setup (If All Else Fails)

If TensorFlow won't install, you can still demo the website with mock data:

1. **Skip TensorFlow installation**
2. **Comment out TensorFlow imports in model.py**
3. **Use the mock prediction function**
4. **Website will still work, just with fake predictions**

Edit `api.py` line 15:
```python
# Comment this out:
# from model import ThreatDetectionModel

# Add this instead:
model = None  # Will use mock predictions
```

---

## ✅ Verify Installation

Run this to check what's installed:

```bash
pip list | grep -E "tensorflow|flask|opencv|numpy"
```

Should show:
- flask (3.0.0)
- tensorflow or tensorflow-macos (2.13.0+)
- opencv-python-headless (4.8.1+)
- numpy (1.24.3)

---

## 📞 Still Having Issues?

1. **Check Python version:** `python3 --version` (need 3.8+)
2. **Check pip version:** `pip --version` (need 20.0+)
3. **Check system:** `uname -m` (arm64 = Apple Silicon)
4. **Try older TensorFlow:** `pip install tensorflow==2.13.0`

---

## 🚀 Quick Test After Installation

```bash
python3 -c "import tensorflow as tf; print('TensorFlow version:', tf.__version__)"
python3 -c "import flask; print('Flask OK')"
python3 -c "import cv2; print('OpenCV OK')"
python3 -c "import numpy; print('NumPy OK')"
```

All should print without errors!

---

**Once everything is installed, run:**
1. Terminal 1: `python api.py`
2. Terminal 2: `python3 -m http.server 8000` (in Front-end folder)
3. Browser: `http://localhost:8000`
