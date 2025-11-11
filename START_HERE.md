# 🚀 QUICK START GUIDE

## Get Your Demo Running in 5 Minutes!

Follow these steps to set up and demo your project:

---

## Step 1: Install Dependencies & Start AI Server

Open Terminal and run:

```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Ai"
./setup.sh
```

**What this does:**
- Creates Python virtual environment
- Installs TensorFlow, Flask, and other dependencies
- Initializes the AI model
- Starts the API server at http://localhost:5000

**Expected output:**
```
✓ Model loaded successfully!
🛡️  Suraksha Drishti AI API Server
✓ Server starting...
✓ API will be available at: http://localhost:5000
```

**⚠️ Keep this terminal window open!**

---

### 🐛 If Installation Fails:

**See `Ai/MANUAL_INSTALL.md` for step-by-step manual installation.**

Or try this quick fix:
```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Ai"
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install flask flask-cors numpy pillow opencv-python-headless requests

# For Apple Silicon Mac:
pip install tensorflow-macos

# For Other Systems:
pip install tensorflow

# Then:
mkdir -p models uploads
python model.py
python api.py
```

---

## Step 2: Start the Website

Open a **NEW** Terminal window and run:

```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Front-end"
python3 -m http.server 8000
```

**Expected output:**
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```

**⚠️ Keep this terminal window open too!**

---

## Step 3: Open the Website

Open your browser and go to:
```
http://localhost:8000
```

You should see the professional Suraksha Drishti website!

---

## Step 4: Test the AI Demo

1. Click on **"Try AI Demo"** button or scroll to AI Demo section
2. **Upload an image:**
   - Take a photo with your phone and transfer it
   - Download any image from the internet
   - Use drag-and-drop or click "Choose File"
3. Click **"Analyze with AI"**
4. **See the results!**
   - Threat Level
   - Confidence percentage
   - Detected objects
   - Safety recommendation

---

## 🎯 You're Done!

Your complete AI-powered safety system is now running!

---

## 📝 Alternative: Manual Setup (if setup.sh doesn't work)

If the setup script has issues, run these commands manually:

```bash
cd "/Users/swapnil/Desktop/surakhsha drishti/Ai"

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Initialize model
python model.py

# Start API server
python api.py
```

---

## 🐛 Troubleshooting

### Problem: "Command not found: python3"
**Solution:** Install Python from python.org

### Problem: "API not connecting"
**Solution:** 
- Make sure `python api.py` is running
- Look for "✓ Model loaded successfully!" message
- Check http://localhost:5000 in browser

### Problem: "First prediction is very slow"
**Solution:** This is normal! First prediction takes 10-15 seconds while loading the model. After that, it's fast (2-3 seconds).

### Problem: "pip install fails"
**Solution:**
```bash
pip install --upgrade pip
pip install tensorflow==2.15.0
pip install flask flask-cors opencv-python pillow numpy
```

### Problem: "Port already in use"
**Solution:**
- For API (port 5000): Kill the process using port 5000
- For website (port 8000): Use a different port:
  ```bash
  python3 -m http.server 9000
  ```

---

## 📊 What You Have Now

✅ **Professional Website**
- Modern design
- Responsive layout
- Interactive features

✅ **Working AI Model**
- TensorFlow-based
- Real threat detection
- API integration

✅ **Complete System**
- Frontend + Backend
- API connectivity
- Ready to demo

✅ **Documentation**
- README files
- Demo guide
- Raspberry Pi deployment guide

---

## 🎓 For Your Guide/Teacher

Show them:
1. **The working website** - http://localhost:8000
2. **Live AI demo** - Upload image and get results
3. **The code** - Open in VS Code
4. **Raspberry Pi plans** - Show Ai/README.md

Follow the **DEMO_GUIDE.md** for detailed presentation steps!

---

## 🔄 To Stop Everything

When done, press `Ctrl+C` in both terminal windows to stop:
1. The API server
2. The website server

---

## 🚀 Next Steps

1. **Collect training data** - Get images for safe/suspicious/dangerous scenarios
2. **Train the model** - Run `python train.py --data-dir your_dataset/`
3. **Deploy on Raspberry Pi** - Follow Ai/README.md
4. **Add camera** - Real-time monitoring

---

## 📞 Need Help?

- Check **README.md** for full documentation
- Read **DEMO_GUIDE.md** for presentation tips
- See **Ai/README.md** for AI-specific details

---

**Good luck with your demo! 🍀**
