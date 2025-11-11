# Suraksha Drishti - AI Model

🤖 **AI-Powered Threat Detection System**

This folder contains the complete AI model implementation for the Suraksha Drishti safety system.

---

## 📋 Project Structure

```
Ai/
├── model.py              # Core AI model (MobileNetV2 based)
├── api.py                # Flask REST API server
├── train.py              # Model training script
├── requirements.txt      # Python dependencies
├── models/              # Saved models directory
│   ├── threat_detection_model.h5    # Full Keras model
│   └── threat_model.tflite          # TensorFlow Lite for Raspberry Pi
├── uploads/             # Temporary file uploads
└── README.md            # This file
```

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Navigate to the Ai folder
cd Ai

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows

# Install required packages
pip install -r requirements.txt
```

### 2. Initialize and Test the Model

```bash
# Test the model (creates initial model files)
python model.py
```

This will:
- ✓ Build the threat detection model
- ✓ Save the model as `models/threat_detection_model.h5`
- ✓ Export TFLite version for Raspberry Pi
- ✓ Run a test prediction

### 3. Start the API Server

```bash
python api.py
```

The API will be available at:
- **Local:** `http://localhost:5000`
- **Network:** `http://YOUR_IP:5000` (accessible from other devices)

### 4. Test the API

Open your browser and visit: `http://localhost:5000`

You should see:
```json
{
  "name": "Suraksha Drishti AI API",
  "status": "running",
  "endpoints": { ... }
}
```

---

## 🎯 Training Your Own Model

### Option 1: Using Sample Data (For Demo)

```bash
python train.py --epochs 10
```

This creates a basic model using synthetic data for demonstration.

### Option 2: Using Your Own Dataset

1. **Organize your dataset:**

```
dataset/
├── safe/              # Images of safe environments
│   ├── img1.jpg
│   ├── img2.jpg
│   └── ...
├── suspicious/        # Images of suspicious situations
│   ├── img1.jpg
│   └── ...
└── dangerous/         # Images of dangerous scenarios
    ├── img1.jpg
    └── ...
```

2. **Train the model:**

```bash
python train.py --data-dir dataset/ --epochs 20 --batch-size 32
```

3. **Fine-tune an existing model:**

```bash
python train.py --fine-tune models/threat_detection_model.h5 --data-dir new_dataset/ --epochs 10
```

---

## 🔌 API Endpoints

### 1. Health Check
```bash
GET http://localhost:5000/api/health
```

### 2. Analyze Image
```bash
POST http://localhost:5000/api/analyze
Content-Type: multipart/form-data
Body: file=<image_file>
```

**Example using curl:**
```bash
curl -X POST -F "file=@test_image.jpg" http://localhost:5000/api/analyze
```

**Response:**
```json
{
  "success": true,
  "data": {
    "threat_level": "Safe",
    "confidence": "92.3%",
    "detected_objects": "Person (2), Building (1)",
    "recommendation": "Environment appears safe. Continue monitoring.",
    "all_predictions": {
      "Safe": "92.3%",
      "Suspicious": "6.1%",
      "Dangerous": "1.6%"
    }
  }
}
```

### 3. Analyze Video
```bash
POST http://localhost:5000/api/video-analyze
Content-Type: multipart/form-data
Body: file=<video_file>
```

### 4. Batch Analysis
```bash
POST http://localhost:5000/api/batch-analyze
Content-Type: multipart/form-data
Body: files=<multiple_images>
```

---

## 🥧 Raspberry Pi Deployment

### Prerequisites
- Raspberry Pi 3B+ or 4 (2GB+ RAM recommended)
- Raspbian OS (or Raspberry Pi OS)
- Python 3.7+
- Camera module (optional, for real-time detection)

### Setup on Raspberry Pi

1. **Install system dependencies:**

```bash
sudo apt-get update
sudo apt-get install -y python3-pip python3-dev
sudo apt-get install -y libatlas-base-dev libhdf5-dev
sudo apt-get install -y libjpeg-dev libtiff-dev libpng-dev
sudo apt-get install -y libavcodec-dev libavformat-dev libswscale-dev libv4l-dev
```

2. **Install Python packages (lightweight versions):**

```bash
# Use TensorFlow Lite instead of full TensorFlow
pip3 install tflite-runtime
pip3 install flask flask-cors opencv-python-headless pillow numpy
```

3. **Copy your project to Raspberry Pi:**

```bash
# From your computer, using SCP
scp -r Ai/ pi@raspberrypi.local:~/surakhsha-drishti/
```

4. **Use TFLite model for better performance:**

Modify `model.py` to use TFLite interpreter:
```python
# Add TFLite inference support for Raspberry Pi
import tflite_runtime.interpreter as tflite

# Load TFLite model
interpreter = tflite.Interpreter(model_path="models/threat_model.tflite")
interpreter.allocate_tensors()
```

5. **Run the API server:**

```bash
cd ~/surakhsha-drishti/Ai
python3 api.py
```

6. **Access from other devices:**

Find your Pi's IP address:
```bash
hostname -I
```

Access the API at: `http://PI_IP_ADDRESS:5000`

### Auto-start on Boot

Create a systemd service:

```bash
sudo nano /etc/systemd/system/surakhsha-drishti.service
```

Add:
```ini
[Unit]
Description=Suraksha Drishti AI API
After=network.target

[Service]
User=pi
WorkingDirectory=/home/pi/surakhsha-drishti/Ai
ExecStart=/usr/bin/python3 /home/pi/surakhsha-drishti/Ai/api.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable surakhsha-drishti
sudo systemctl start surakhsha-drishti
sudo systemctl status surakhsha-drishti
```

---

## 🎥 Real-time Camera Integration (Raspberry Pi)

Add camera support to your Raspberry Pi:

```python
# camera_monitor.py
import cv2
from model import ThreatDetectionModel

model = ThreatDetectionModel('models/threat_detection_model.h5')
camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()
    if not ret:
        break
    
    # Analyze frame
    result = model.predict(frame)
    
    # Display threat level on frame
    cv2.putText(frame, f"Threat: {result['threat_level']}", 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    cv2.imshow('Suraksha Drishti', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
```

---

## 🔧 Model Architecture

**Base Model:** MobileNetV2 (ImageNet pre-trained)
- Optimized for mobile and edge devices
- Small size (~14MB)
- Fast inference time

**Custom Layers:**
- GlobalAveragePooling2D
- Dense(256) + ReLU + Dropout(0.5)
- Dense(128) + ReLU + Dropout(0.3)
- Dense(3) + Softmax (Safe, Suspicious, Dangerous)

**Input:** 224x224 RGB image
**Output:** 3-class probability distribution

---

## 📊 Performance Optimization

### For Raspberry Pi:
1. Use TFLite model instead of full model
2. Reduce input resolution if needed (e.g., 160x160)
3. Use INT8 quantization for faster inference
4. Process frames at lower FPS (e.g., 1-2 FPS instead of real-time)

### Quantization (Further optimization):
```python
# In model.py, modify export_for_raspberry_pi()
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.target_spec.supported_types = [tf.float16]
# or for INT8:
converter.representative_dataset = representative_dataset_gen
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
```

---

## 🐛 Troubleshooting

### Issue: "Import tensorflow could not be resolved"
**Solution:** Install dependencies first:
```bash
pip install -r requirements.txt
```

### Issue: "Model not loading"
**Solution:** Run `python model.py` first to create initial model files

### Issue: "API returns 500 error"
**Solution:** Check server logs, ensure model is loaded correctly

### Issue: "Out of memory on Raspberry Pi"
**Solution:** 
- Use TFLite model
- Reduce batch size
- Increase swap space:
```bash
sudo dphys-swapfile swapoff
sudo nano /etc/dphys-swapfile  # Set CONF_SWAPSIZE=2048
sudo dphys-swapfile setup
sudo dphys-swapfile swapon
```

---

## 📈 Future Enhancements

- [ ] Add YOLO for real-time object detection
- [ ] Implement continuous learning pipeline
- [ ] Add face recognition for trusted contacts
- [ ] Integrate with IoT sensors
- [ ] Add audio threat detection
- [ ] Multi-camera support
- [ ] Edge TPU acceleration
- [ ] Blockchain integration for secure data logging

---

## 🤝 Contributing

To improve the model:
1. Collect more training data
2. Fine-tune on domain-specific images
3. Experiment with different architectures
4. Add data augmentation
5. Implement ensemble methods

---

## 📄 License

MIT License - See main project README

---

## 🆘 Support

For issues or questions:
- Check the troubleshooting section above
- Review API logs: Check terminal output
- Test model independently: `python model.py`
- Verify dependencies: `pip list`

---

**Made with ❤️ for Suraksha Drishti**
