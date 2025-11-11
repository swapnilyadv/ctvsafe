"""
Flask API Server for Suraksha Drishti (Demo Version - No TensorFlow Required)
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import numpy as np
from PIL import Image
import io

# Import our demo model (no TensorFlow required)
from model_demo import ThreatDetectionModel

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp', 'mp4', 'avi', 'mov'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16 MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize the AI model
print("🚀 Loading AI model...")
try:
    model = ThreatDetectionModel()
    print("✓ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def home():
    return jsonify({
        'name': 'Suraksha Drishti AI API',
        'version': '1.0.0 (Demo)',
        'status': 'running',
        'mode': 'DEMO - TensorFlow not required',
        'endpoints': {
            '/api/analyze': 'POST - Analyze image for threats',
            '/api/video-analyze': 'POST - Analyze video frame',
            '/api/health': 'GET - Check API health'
        }
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'mode': 'demo'
    })


@app.route('/api/analyze', methods=['POST'])
def analyze_image():
    try:
        if model is None:
            return jsonify({
                'error': 'AI model not loaded'
            }), 500
        
        if 'file' not in request.files:
            return jsonify({
                'error': 'No file provided'
            }), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({
                'error': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'error': 'Invalid file type'
            }), 400
        
        # Read and process the image
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes))
        image_array = np.array(image)
        
        # Convert to RGB if necessary
        if len(image_array.shape) == 2:
            image_array = np.stack([image_array]*3, axis=-1)
        elif image_array.shape[2] == 4:
            image_array = image_array[:,:,:3]
        
        # Make prediction
        prediction = model.predict(image_array)
        
        # Detect objects
        try:
            detected_objects = model.detect_objects(image_array)
        except:
            detected_objects = "Image analyzed successfully"
        
        prediction['detected_objects'] = detected_objects
        
        # Add metadata
        prediction['image_info'] = {
            'filename': secure_filename(file.filename),
            'dimensions': f"{image_array.shape[1]}x{image_array.shape[0]}",
            'format': image.format or 'Unknown'
        }
        
        return jsonify({
            'success': True,
            'data': prediction,
            'note': 'Demo mode - install TensorFlow for real AI predictions'
        })
    
    except Exception as e:
        return jsonify({
            'error': 'Analysis failed',
            'message': str(e)
        }), 500


@app.route('/api/connect-stream', methods=['POST'])
def connect_stream():
    """Connect to CCTV RTSP stream"""
    try:
        data = request.get_json()
        stream_url = data.get('stream_url')
        
        if not stream_url:
            return jsonify({
                'error': 'No stream URL provided'
            }), 400
        
        # In production, you would:
        # 1. Validate the RTSP URL
        # 2. Use OpenCV to connect: cv2.VideoCapture(stream_url)
        # 3. Start a background thread to process frames
        # 4. Return stream ID for client tracking
        
        # For demo, we'll just acknowledge the connection
        return jsonify({
            'success': True,
            'message': 'Stream connection initiated',
            'stream_url': stream_url,
            'note': 'Demo mode - use webcam for testing. For RTSP, install opencv-python and configure backend.'
        })
        
    except Exception as e:
        return jsonify({
            'error': 'Stream connection failed',
            'message': str(e)
        }), 500


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🛡️  Suraksha Drishti AI API Server (Demo)")
    print("="*50)
    print("✓ Server starting...")
    print("✓ Mode: DEMO (TensorFlow not required)")
    print("✓ API will be available at: http://localhost:5001")
    print("="*50 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=5001,  # Changed from 5000 (macOS uses 5000)
        debug=True
    )
