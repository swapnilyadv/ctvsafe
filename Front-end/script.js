// ===== Navigation Toggle =====
const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('navMenu');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navMenu.classList.toggle('active');
    });

    // Close menu when clicking on a link
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', () => {
            navMenu.classList.remove('active');
        });
    });
}

// ===== Smooth Scrolling =====
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// ===== Navbar Background on Scroll =====
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(255, 255, 255, 0.98)';
        navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
    } else {
        navbar.style.background = 'rgba(255, 255, 255, 0.95)';
        navbar.style.boxShadow = '0 2px 10px rgba(0, 0, 0, 0.1)';
    }
});

// ===== CCTV Live Monitoring System =====
// Configuration
const FRAME_INTERVAL = 2000; // Analyze every 2 seconds

// Global State
let isMonitoring = false;
let videoElement = null;
let canvas = null;
let ctx = null;
let analysisInterval = null;
let frameCount = 0;

// Initialize canvas and controls
document.addEventListener('DOMContentLoaded', () => {
    canvas = document.getElementById('videoCanvas');
    if (canvas) {
        ctx = canvas.getContext('2d');
    }
    
    const startBtn = document.getElementById('startCCTV');
    const stopBtn = document.getElementById('stopCCTV');
    
    if (startBtn) startBtn.addEventListener('click', startMonitoring);
    if (stopBtn) stopBtn.addEventListener('click', stopMonitoring);
});

// Start CCTV Monitoring
async function startMonitoring() {
    const cameraUrl = document.getElementById('cameraUrl').value.trim();
    
    if (!cameraUrl) {
        updateStatus('Please enter a camera URL', 'error');
        return;
    }
    
    updateStatus('Connecting to camera...', 'connecting');
    
    try {
        // For demo, use webcam. In production, connect to RTSP stream
        if (cameraUrl.includes('webcam') || cameraUrl.includes('demo') || cameraUrl.includes('192.168')) {
            await startWebcam();
        } else {
            await connectToRTSP(cameraUrl);
        }
    } catch (error) {
        console.error('Error starting monitoring:', error);
        updateStatus('Failed to connect to camera', 'error');
    }
}

// Start Webcam for Demo
async function startWebcam() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ 
            video: { width: 640, height: 480 } 
        });
        
        videoElement = document.createElement('video');
        videoElement.srcObject = stream;
        videoElement.autoplay = true;
        videoElement.playsInline = true;
        
        videoElement.onloadedmetadata = () => {
            canvas.width = videoElement.videoWidth;
            canvas.height = videoElement.videoHeight;
            
            isMonitoring = true;
            updateUI(true);
            updateStatus('Connected - Live Monitoring Active', 'connected');
            
            // Hide no-feed message
            const noFeed = document.getElementById('noFeed');
            if (noFeed) noFeed.style.display = 'none';
            
            // Start drawing video frames
            drawVideoFrame();
            
            // Start analyzing frames
            startFrameAnalysis();
        };
        
    } catch (error) {
        console.error('Webcam error:', error);
        updateStatus('Camera access denied. Please allow camera permissions.', 'error');
    }
}

// Connect to RTSP Stream (requires backend)
async function connectToRTSP(rtspUrl) {
    updateStatus('Connecting to RTSP stream...', 'connecting');
    
    try {
        const response = await fetch('http://localhost:5001/api/connect-stream', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ stream_url: rtspUrl })
        });
        
        if (response.ok) {
            updateStatus('Connected to CCTV Camera', 'connected');
            isMonitoring = true;
            updateUI(true);
        } else {
            throw new Error('Failed to connect to stream');
        }
    } catch (error) {
        console.error('RTSP connection error:', error);
        updateStatus('Could not connect to RTSP. Using webcam for demo.', 'error');
        setTimeout(() => startWebcam(), 2000);
    }
}

// Draw Video Frame on Canvas
function drawVideoFrame() {
    if (!isMonitoring || !videoElement) return;
    ctx.drawImage(videoElement, 0, 0, canvas.width, canvas.height);
    requestAnimationFrame(drawVideoFrame);
}

// Start Frame Analysis
function startFrameAnalysis() {
    analysisInterval = setInterval(async () => {
        if (!isMonitoring) return;
        
        try {
            const frameData = canvas.toDataURL('image/jpeg', 0.8);
            await analyzeFrame(frameData);
            frameCount++;
            document.getElementById('frameCount').textContent = frameCount;
        } catch (error) {
            console.error('Frame analysis error:', error);
        }
    }, FRAME_INTERVAL);
}

// Analyze Frame with AI
async function analyzeFrame(frameData) {
    try {
        const blob = await (await fetch(frameData)).blob();
        const formData = new FormData();
        formData.append('file', blob, 'frame.jpg');
        
        const response = await fetch('http://localhost:5001/api/analyze', {
            method: 'POST',
            body: formData
        });
        
        if (response.ok) {
            const result = await response.json();
            if (result.success && result.data) {
                displayLiveResults(result.data);
            }
        }
    } catch (error) {
        console.error('Analysis error:', error);
    }
}

// Display Live Analysis Results
function displayLiveResults(data) {
    const threatLevel = document.getElementById('threatLevel');
    const confidence = document.getElementById('confidence');
    const detectedObjects = document.getElementById('detectedObjects');
    const recommendation = document.getElementById('recommendation');
    const lastUpdate = document.getElementById('lastUpdate');
    const alertBox = document.getElementById('alertBox');
    const alertMessage = document.getElementById('alertMessage');
    
    // Update threat level with color
    threatLevel.textContent = data.prediction || data.threat_level;
    threatLevel.style.color = getThreatColor(data.prediction || data.threat_level);
    
    // Update confidence
    const confidencePercent = (data.confidence * 100).toFixed(1);
    confidence.textContent = `${confidencePercent}%`;
    
    // Update detected objects
    detectedObjects.textContent = data.detected_objects || 'Analyzing...';
    
    // Update recommendation
    recommendation.textContent = data.recommendation;
    
    // Update timestamp
    const now = new Date();
    lastUpdate.textContent = now.toLocaleTimeString();
    
    // Show alert if dangerous
    if (data.prediction === 'Dangerous') {
        alertBox.style.display = 'block';
        alertMessage.textContent = `⚠️ ${data.recommendation}`;
    } else {
        alertBox.style.display = 'none';
    }
}

// Get Threat Color
function getThreatColor(threat) {
    switch(threat) {
        case 'Safe': return '#10b981';
        case 'Suspicious': return '#f59e0b';
        case 'Dangerous': return '#ef4444';
        default: return '#64748b';
    }
}

// Stop Monitoring
function stopMonitoring() {
    isMonitoring = false;
    
    if (videoElement && videoElement.srcObject) {
        videoElement.srcObject.getTracks().forEach(track => track.stop());
    }
    
    if (analysisInterval) {
        clearInterval(analysisInterval);
    }
    
    if (ctx && canvas) {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
    
    const noFeed = document.getElementById('noFeed');
    if (noFeed) noFeed.style.display = 'block';
    
    updateUI(false);
    updateStatus('Monitoring stopped', 'error');
    
    frameCount = 0;
    document.getElementById('frameCount').textContent = '0';
}

// Update UI State
function updateUI(isActive) {
    const startBtn = document.getElementById('startCCTV');
    const stopBtn = document.getElementById('stopCCTV');
    const recordingIndicator = document.getElementById('recordingIndicator');
    
    if (isActive) {
        startBtn.style.display = 'none';
        stopBtn.style.display = 'inline-block';
        recordingIndicator.style.display = 'flex';
    } else {
        startBtn.style.display = 'inline-block';
        stopBtn.style.display = 'none';
        recordingIndicator.style.display = 'none';
    }
}

// Update Status Indicator
function updateStatus(message, type) {
    const statusIndicator = document.getElementById('statusIndicator');
    const statusText = document.getElementById('statusText');
    
    if (statusText) statusText.textContent = message;
    
    if (statusIndicator) {
        statusIndicator.classList.remove('connected', 'error', 'connecting');
        if (type) statusIndicator.classList.add(type);
    }
}

// ===== Contact Form =====
const contactForm = document.getElementById('contactForm');

if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const formData = new FormData(contactForm);
        const submitBtn = contactForm.querySelector('button[type="submit"]');
        const originalText = submitBtn.innerHTML;

        // Show loading state
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
        submitBtn.disabled = true;

        // Simulate form submission
        await new Promise(resolve => setTimeout(resolve, 1500));

        // TODO: Replace with actual form submission to your backend
        // Example:
        // const response = await fetch('YOUR_FORM_ENDPOINT', {
        //     method: 'POST',
        //     body: formData
        // });

        // Show success message
        submitBtn.innerHTML = '<i class="fas fa-check"></i> Message Sent!';
        submitBtn.style.background = '#10b981';

        // Reset form
        contactForm.reset();

        // Reset button after 3 seconds
        setTimeout(() => {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
            submitBtn.style.background = '';
        }, 3000);
    });
}

// ===== Intersection Observer for Animations =====
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe elements for scroll animations
document.querySelectorAll('.feature-card, .stat-item').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
});

// ===== API Integration Status =====
/*
✅ AI MODEL CONNECTED!

The website is now connected to your local AI model API.

API Endpoint: http://localhost:5000/api/analyze

To start the AI server:
1. Open terminal
2. cd to the Ai folder
3. Run: python api.py

The API will automatically:
- Load the TensorFlow model
- Process uploaded images
- Detect threats using AI
- Return real predictions

For production deployment:
- Deploy the API to a cloud server (AWS, Google Cloud, Heroku)
- Update API_URL in the analyzeWithAI() function
- Add authentication if needed
- Use HTTPS for secure communication

For Raspberry Pi deployment:
- See Ai/README.md for instructions
- Use the TFLite model for better performance
- Configure network access
*/

// ===== Console Welcome Message =====
console.log('%c🛡️ Suraksha Drishti - AI Safety System', 'color: #6366f1; font-size: 20px; font-weight: bold;');
console.log('%cWebsite loaded successfully!', 'color: #10b981; font-size: 14px;');
console.log('%cTo integrate your AI model, see the API Integration Guide in script.js', 'color: #64748b; font-size: 12px;');
