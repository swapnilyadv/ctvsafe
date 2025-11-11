"""
Suraksha Drishti - Simplified Demo Version (No TensorFlow Required)
This version uses mock predictions for demonstration purposes
"""

import numpy as np
import cv2
from PIL import Image
import os
import random

class ThreatDetectionModel:
    def __init__(self, model_path=None):
        """
        Initialize the threat detection model (Demo version)
        """
        self.img_size = (224, 224)
        self.model = "DEMO_MODE"
        self.class_names = ['Safe', 'Suspicious', 'Dangerous']
        print("✓ Model initialized in DEMO mode (TensorFlow not required)")
    
    def preprocess_image(self, image_input):
        """
        Preprocess image for model input
        """
        # Handle different input types
        if isinstance(image_input, str):
            image = cv2.imread(image_input)
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        elif isinstance(image_input, Image.Image):
            image = np.array(image_input)
        else:
            image = image_input
        
        # Resize to model input size
        image = cv2.resize(image, self.img_size)
        image = image.astype('float32') / 255.0
        
        return image
    
    def predict(self, image_input):
        """
        Generate demo predictions based on image analysis
        """
        # Preprocess image
        processed_image = self.preprocess_image(image_input)
        
        # Analyze image brightness and complexity for more realistic predictions
        brightness = np.mean(processed_image)
        complexity = np.std(processed_image)
        
        # Generate realistic-looking predictions based on image characteristics
        if brightness > 0.6 and complexity < 0.3:
            # Bright, simple image - likely safe
            probabilities = [0.85, 0.12, 0.03]
        elif brightness < 0.3:
            # Dark image - potentially suspicious
            probabilities = [0.25, 0.60, 0.15]
        elif complexity > 0.4:
            # Complex image - medium threat
            probabilities = [0.40, 0.45, 0.15]
        else:
            # Normal image
            probabilities = [0.70, 0.25, 0.05]
        
        # Add small random variation
        probabilities = [p + random.uniform(-0.05, 0.05) for p in probabilities]
        # Normalize
        total = sum(probabilities)
        probabilities = [p/total for p in probabilities]
        
        # Get results
        class_idx = np.argmax(probabilities)
        confidence = float(probabilities[class_idx]) * 100
        threat_level = self.class_names[class_idx]
        
        # Generate recommendation
        recommendations = {
            'Safe': 'Environment appears safe. Continue monitoring.',
            'Suspicious': 'Moderate activity detected. Stay alert and avoid isolated areas.',
            'Dangerous': 'High risk detected! Seek immediate assistance and move to a safe location.'
        }
        
        return {
            'threat_level': threat_level,
            'confidence': f"{confidence:.1f}%",
            'all_predictions': {
                self.class_names[i]: f"{float(probabilities[i]) * 100:.1f}%"
                for i in range(len(self.class_names))
            },
            'recommendation': recommendations[threat_level]
        }
    
    def analyze_video_frame(self, frame):
        """Analyze a single video frame"""
        return self.predict(frame)
    
    def detect_objects(self, image_input):
        """
        Detect objects using OpenCV (no TensorFlow needed)
        """
        # Load image
        if isinstance(image_input, str):
            image = cv2.imread(image_input)
        else:
            image = image_input
        
        detected_objects = []
        
        try:
            # Detect people using HOG descriptor
            hog = cv2.HOGDescriptor()
            hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
            boxes, weights = hog.detectMultiScale(image, winStride=(8, 8))
            if len(boxes) > 0:
                detected_objects.append(f"Person ({len(boxes)})")
        except:
            pass
        
        try:
            # Face detection
            face_cascade = cv2.CascadeClassifier(
                cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            )
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            if len(faces) > 0:
                detected_objects.append(f"Face ({len(faces)})")
        except:
            pass
        
        if not detected_objects:
            detected_objects.append("Scene analyzed - no specific objects detected")
        
        return ', '.join(detected_objects)
    
    def save_model(self, path='models/threat_detection_model_demo.pkl'):
        """Save demo model info"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            f.write("Demo model - No TensorFlow required")
        print(f"✓ Demo model info saved to {path}")
    
    def load_model(self, path):
        """Load demo model"""
        print(f"✓ Demo model loaded from {path}")
    
    def export_for_raspberry_pi(self, output_path='models/threat_model_demo.txt'):
        """Export demo model info"""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, 'w') as f:
            f.write("Demo model for Raspberry Pi deployment\n")
            f.write("Full TensorFlow model will be deployed in production\n")
        print(f"✓ Demo model info exported to {output_path}")
        print(f"✓ Model size: {os.path.getsize(output_path) / 1024:.2f} KB")


def test_model():
    """Test the demo model"""
    print("\n🤖 Testing Threat Detection Model (Demo Mode)...\n")
    print("⚠️  NOTE: Using demo predictions (TensorFlow not installed)")
    print("    Install TensorFlow later for real AI predictions\n")
    
    # Initialize model
    model = ThreatDetectionModel()
    
    # Create a dummy image for testing
    dummy_image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    # Make prediction
    result = model.predict(dummy_image)
    
    print("="*50)
    print("Test Prediction Results:")
    print("="*50)
    print(f"Threat Level: {result['threat_level']}")
    print(f"Confidence: {result['confidence']}")
    print(f"All Predictions: {result['all_predictions']}")
    print(f"Recommendation: {result['recommendation']}")
    print("="*50)
    
    # Save model
    model.save_model('models/threat_detection_model_demo.pkl')
    
    # Export for Raspberry Pi
    model.export_for_raspberry_pi('models/threat_model_demo.txt')
    
    print("\n✓ Demo model test completed successfully!")
    print("\n📝 To use real TensorFlow model later:")
    print("   1. Downgrade Python to 3.11: brew install python@3.11")
    print("   2. Or wait for TensorFlow to support Python 3.14")
    print("   3. Replace model_demo.py with model.py")
    
    return model


if __name__ == "__main__":
    # Test the model
    model = test_model()
