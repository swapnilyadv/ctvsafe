"""
Training Script for Suraksha Drishti Threat Detection Model
This script demonstrates how to train/fine-tune the model with your own dataset
"""

import tensorflow as tf
from tensorflow import keras
import numpy as np
import os
from model import ThreatDetectionModel
from sklearn.model_selection import train_test_split
import cv2

def create_sample_dataset():
    """
    Create a sample dataset for demonstration
    In production, replace this with your actual dataset
    """
    print("\n📦 Creating sample dataset...")
    
    # For demo purposes, we'll create synthetic data
    # In real scenario, you would load actual images
    num_samples = 300  # 100 per class
    X = []
    y = []
    
    for class_idx in range(3):  # 3 classes: Safe, Suspicious, Dangerous
        for _ in range(num_samples // 3):
            # Generate random image (replace with actual image loading)
            img = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
            X.append(img / 255.0)  # Normalize
            y.append(class_idx)
    
    X = np.array(X)
    y = keras.utils.to_categorical(y, 3)
    
    print(f"✓ Dataset created: {X.shape[0]} samples")
    return X, y


def load_custom_dataset(data_dir):
    """
    Load your custom dataset from directory structure:
    data_dir/
        safe/
            image1.jpg
            image2.jpg
            ...
        suspicious/
            image1.jpg
            ...
        dangerous/
            image1.jpg
            ...
    """
    print(f"\n📂 Loading dataset from {data_dir}...")
    
    class_names = ['safe', 'suspicious', 'dangerous']
    X = []
    y = []
    
    for class_idx, class_name in enumerate(class_names):
        class_path = os.path.join(data_dir, class_name)
        if not os.path.exists(class_path):
            print(f"⚠️  Warning: Directory {class_path} not found")
            continue
        
        images = [f for f in os.listdir(class_path) 
                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        for img_name in images:
            img_path = os.path.join(class_path, img_name)
            try:
                img = cv2.imread(img_path)
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                img = cv2.resize(img, (224, 224))
                img = img.astype('float32') / 255.0
                X.append(img)
                y.append(class_idx)
            except Exception as e:
                print(f"⚠️  Error loading {img_path}: {e}")
        
        print(f"✓ Loaded {len(images)} images from {class_name}")
    
    if len(X) == 0:
        print("❌ No images loaded. Using sample dataset instead.")
        return create_sample_dataset()
    
    X = np.array(X)
    y = keras.utils.to_categorical(y, 3)
    
    print(f"✓ Total dataset: {X.shape[0]} samples")
    return X, y


def train_model(data_dir=None, epochs=10, batch_size=32):
    """
    Train the threat detection model
    
    Args:
        data_dir: Path to dataset directory (if None, uses sample data)
        epochs: Number of training epochs
        batch_size: Batch size for training
    """
    print("\n" + "="*60)
    print("🚀 Suraksha Drishti - Model Training")
    print("="*60)
    
    # Load or create dataset
    if data_dir and os.path.exists(data_dir):
        X, y = load_custom_dataset(data_dir)
    else:
        print("⚠️  No dataset directory provided. Using sample data for demo.")
        X, y = create_sample_dataset()
    
    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"\n📊 Dataset split:")
    print(f"   Training samples: {len(X_train)}")
    print(f"   Testing samples: {len(X_test)}")
    
    # Initialize model
    print("\n🤖 Building model...")
    model = ThreatDetectionModel()
    
    # Callbacks
    callbacks = [
        keras.callbacks.EarlyStopping(
            monitor='val_loss',
            patience=5,
            restore_best_weights=True
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            min_lr=1e-7
        ),
        keras.callbacks.ModelCheckpoint(
            'models/best_model.h5',
            monitor='val_accuracy',
            save_best_only=True
        )
    ]
    
    # Train model
    print(f"\n🎯 Training for {epochs} epochs...")
    print("-"*60)
    
    history = model.model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        epochs=epochs,
        batch_size=batch_size,
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluate model
    print("\n📈 Evaluating model...")
    test_loss, test_accuracy = model.model.evaluate(X_test, y_test, verbose=0)
    
    print("\n" + "="*60)
    print("✓ Training completed!")
    print(f"✓ Test Accuracy: {test_accuracy*100:.2f}%")
    print(f"✓ Test Loss: {test_loss:.4f}")
    print("="*60)
    
    # Save model
    print("\n💾 Saving models...")
    model.save_model('models/threat_detection_model.h5')
    model.export_for_raspberry_pi('models/threat_model.tflite')
    
    print("\n✅ All done! Your model is ready to use.")
    print("\n📝 Next steps:")
    print("   1. Test your model: python test_model.py")
    print("   2. Start API server: python api.py")
    print("   3. Connect website to API")
    
    return model, history


def fine_tune_model(model_path, data_dir, epochs=10):
    """
    Fine-tune an existing model with new data
    
    Args:
        model_path: Path to saved model
        data_dir: Path to new dataset
        epochs: Number of fine-tuning epochs
    """
    print("\n🔧 Fine-tuning existing model...")
    
    # Load existing model
    model = ThreatDetectionModel(model_path)
    
    # Unfreeze last few layers for fine-tuning
    for layer in model.model.layers[-10:]:
        layer.trainable = True
    
    # Recompile with lower learning rate
    model.model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.0001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Load new dataset
    X, y = load_custom_dataset(data_dir)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    
    # Fine-tune
    history = model.model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        epochs=epochs,
        batch_size=32,
        verbose=1
    )
    
    # Save fine-tuned model
    model.save_model('models/threat_detection_finetuned.h5')
    
    return model, history


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Train Suraksha Drishti AI Model')
    parser.add_argument('--data-dir', type=str, help='Path to dataset directory')
    parser.add_argument('--epochs', type=int, default=10, help='Number of epochs')
    parser.add_argument('--batch-size', type=int, default=32, help='Batch size')
    parser.add_argument('--fine-tune', type=str, help='Path to model for fine-tuning')
    
    args = parser.parse_args()
    
    if args.fine_tune:
        fine_tune_model(args.fine_tune, args.data_dir, args.epochs)
    else:
        train_model(args.data_dir, args.epochs, args.batch_size)
