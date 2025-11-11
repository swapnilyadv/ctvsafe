"""
Suraksha Drishti - AI Threat Detection Model
Uses MobileNetV2 for efficient inference on Raspberry Pi
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
import numpy as np
import cv2
from PIL import Image
import os

class ThreatDetectionModel:
    def __init__(self, model_path=None):
        """
        Initialize the threat detection model
        Args:
            model_path: Path to saved model weights (optional)
        """
        self.img_size = (224, 224)
        self.model = None
        self.class_names = ['Safe', 'Suspicious', 'Dangerous']
        
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
        else:
            self.build_model()
    
    def build_model(self):
        """
        Build the threat detection model using MobileNetV2 as base
        MobileNetV2 is lightweight and perfect for Raspberry Pi
        """
        # Load pre-trained MobileNetV2 without top layers
        base_model = MobileNetV2(
            input_shape=(224, 224, 3),
            include_top=False,
            weights='imagenet'
        )
        
        # Freeze base model layers
        base_model.trainable = False
        
        # Add custom classification layers
        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(256, activation='relu')(x)
        x = Dropout(0.5)(x)
        x = Dense(128, activation='relu')(x)
        x = Dropout(0.3)(x)
        outputs = Dense(3, activation='softmax')(x)  # 3 classes: Safe, Suspicious, Dangerous
        
        # Create the final model
        self.model = Model(inputs=base_model.input, outputs=outputs)
        
        # Compile the model
        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("✓ Model built successfully!")
        print(f"✓ Total parameters: {self.model.count_params():,}")
    
    def preprocess_image(self, image_input):
        """
        Preprocess image for model input
        Args:
            image_input: Can be file path, PIL Image, or numpy array
        Returns:
            Preprocessed image array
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
        
        # Normalize pixel values
        image = image.astype('float32') / 255.0
        
        return image
    
    def predict(self, image_input):
        """
        Predict threat level from image
        Args:
            image_input: Image file path, PIL Image, or numpy array
        Returns:
            Dictionary with prediction results
        """
        if self.model is None:
            raise ValueError("Model not initialized. Build or load a model first.")
        
        # Preprocess image
        processed_image = self.preprocess_image(image_input)
        
        # Add batch dimension
        input_array = np.expand_dims(processed_image, axis=0)
        
        # Make prediction
        predictions = self.model.predict(input_array, verbose=0)
        
        # Get results
        class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][class_idx]) * 100
        threat_level = self.class_names[class_idx]
        
        # Generate recommendation based on threat level
        recommendations = {
            'Safe': 'Environment appears safe. Continue monitoring.',
            'Suspicious': 'Moderate activity detected. Stay alert and avoid isolated areas.',
            'Dangerous': 'High risk detected! Seek immediate assistance and move to a safe location.'
        }
        
        return {
            'threat_level': threat_level,
            'confidence': f"{confidence:.1f}%",
            'all_predictions': {
                self.class_names[i]: f"{float(predictions[0][i]) * 100:.1f}%"
                for i in range(len(self.class_names))
            },
            'recommendation': recommendations[threat_level]
        }
    
    def analyze_video_frame(self, frame):
        """
        Analyze a single video frame
        Args:
            frame: Video frame (numpy array)
        Returns:
            Prediction results
        """
        return self.predict(frame)
    
    def detect_objects(self, image_input):
        """
        Detect objects in the image using OpenCV
        Args:
            image_input: Image file path or array
        Returns:
            List of detected objects
        """
        # Load image
        if isinstance(image_input, str):
            image = cv2.imread(image_input)
        else:
            image = image_input
        
        # Use Haar Cascades for basic detection (lightweight for Raspberry Pi)
        # This is a simple implementation - can be enhanced with YOLO or other models
        detected_objects = []
        
        # Detect people using HOG descriptor
        hog = cv2.HOGDescriptor()
        hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
        
        try:
            boxes, weights = hog.detectMultiScale(image, winStride=(8, 8))
            detected_objects.append(f"Person ({len(boxes)})")
        except:
            pass
        
        # Face detection
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        if len(faces) > 0:
            detected_objects.append(f"Face ({len(faces)})")
        
        if not detected_objects:
            detected_objects.append("No specific threats detected")
        
        return ', '.join(detected_objects)
    
    def save_model(self, path='models/threat_detection_model.h5'):
        """
        Save the trained model
        Args:
            path: Path to save the model
        """
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.model.save(path)
        print(f"✓ Model saved to {path}")
    
    def load_model(self, path):
        """
        Load a saved model
        Args:
            path: Path to the saved model
        """
        self.model = keras.models.load_model(path)
        print(f"✓ Model loaded from {path}")
    
    def export_for_raspberry_pi(self, output_path='models/threat_model.tflite'):
        """
        Export model to TensorFlow Lite for Raspberry Pi
        Args:
            output_path: Path to save the TFLite model
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Convert to TensorFlow Lite
        converter = tf.lite.TFLiteConverter.from_keras_model(self.model)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        tflite_model = converter.convert()
        
        # Save the model
        with open(output_path, 'wb') as f:
            f.write(tflite_model)
        
        print(f"✓ TFLite model saved to {output_path}")
        print(f"✓ Model size: {os.path.getsize(output_path) / 1024:.2f} KB")


def test_model():
    """
    Test the model with a sample prediction
    """
    print("\n🤖 Testing Threat Detection Model...\n")
    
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
    model.save_model('models/threat_detection_model.h5')
    
    # Export for Raspberry Pi
    model.export_for_raspberry_pi('models/threat_model.tflite')
    
    print("\n✓ Model test completed successfully!")
    return model


if __name__ == "__main__":
    # Test the model
    model = test_model()
