"""
Test script to verify the AI model and API are working correctly
"""

import requests
import os
import sys

def test_api_health():
    """Test if API is running"""
    print("\n🔍 Testing API Health...")
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API is running")
            print(f"   Model loaded: {data.get('model_loaded', False)}")
            return True
        else:
            print(f"❌ API returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Is it running?")
        print("   Run: python api.py")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_model_import():
    """Test if model can be imported"""
    print("\n🔍 Testing Model Import...")
    try:
        from model import ThreatDetectionModel
        print("✅ Model imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Cannot import model: {e}")
        print("   Install dependencies: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_model_prediction():
    """Test model prediction"""
    print("\n🔍 Testing Model Prediction...")
    try:
        from model import ThreatDetectionModel
        import numpy as np
        
        # Create test model
        model = ThreatDetectionModel()
        
        # Create dummy image
        dummy_image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
        
        # Make prediction
        result = model.predict(dummy_image)
        
        # Verify result structure
        required_keys = ['threat_level', 'confidence', 'recommendation']
        if all(key in result for key in required_keys):
            print("✅ Model prediction working")
            print(f"   Threat Level: {result['threat_level']}")
            print(f"   Confidence: {result['confidence']}")
            return True
        else:
            print("❌ Prediction result missing required keys")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_file_structure():
    """Test if all required files exist"""
    print("\n🔍 Testing File Structure...")
    
    required_files = [
        'model.py',
        'api.py',
        'train.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} not found")
            all_exist = False
    
    return all_exist


def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("🛡️  Suraksha Drishti - System Test")
    print("="*50)
    
    results = {
        'File Structure': test_file_structure(),
        'Model Import': test_model_import(),
        'Model Prediction': test_model_prediction(),
        'API Health': test_api_health()
    }
    
    print("\n" + "="*50)
    print("📊 Test Results Summary")
    print("="*50)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*50)
    if all_passed:
        print("✅ All tests passed! System is ready.")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
    print("="*50 + "\n")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
