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

// ===== AI Demo Functionality =====
const fileInput = document.getElementById('fileInput');
const uploadArea = document.getElementById('uploadArea');
const demoPreview = document.getElementById('demoPreview');
const previewContent = document.getElementById('previewContent');
const analyzeBtn = document.getElementById('analyzeBtn');
const demoResults = document.getElementById('demoResults');
const resultsContent = document.getElementById('resultsContent');
const loadingSpinner = document.getElementById('loadingSpinner');

// Drag and drop functionality
if (uploadArea) {
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#8b5cf6';
        uploadArea.style.background = 'rgba(99, 102, 241, 0.05)';
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = '#6366f1';
        uploadArea.style.background = 'transparent';
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#6366f1';
        uploadArea.style.background = 'transparent';

        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileUpload(files[0]);
        }
    });
}

// File input change
if (fileInput) {
    fileInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            handleFileUpload(file);
        }
    });
}

// Handle file upload and preview
function handleFileUpload(file) {
    const validImageTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/webp'];
    const validVideoTypes = ['video/mp4', 'video/webm', 'video/ogg'];

    if (!validImageTypes.includes(file.type) && !validVideoTypes.includes(file.type)) {
        alert('Please upload a valid image or video file');
        return;
    }

    const reader = new FileReader();

    reader.onload = (e) => {
        previewContent.innerHTML = '';

        if (validImageTypes.includes(file.type)) {
            const img = document.createElement('img');
            img.src = e.target.result;
            img.alt = 'Preview';
            previewContent.appendChild(img);
        } else if (validVideoTypes.includes(file.type)) {
            const video = document.createElement('video');
            video.src = e.target.result;
            video.controls = true;
            previewContent.appendChild(video);
        }

        uploadArea.style.display = 'none';
        demoPreview.style.display = 'block';
        demoResults.style.display = 'none';
    };

    reader.readAsDataURL(file);
}

// Reset demo
function resetDemo() {
    uploadArea.style.display = 'block';
    demoPreview.style.display = 'none';
    demoResults.style.display = 'none';
    fileInput.value = '';
    previewContent.innerHTML = '';
}

// Analyze with AI
if (analyzeBtn) {
    analyzeBtn.addEventListener('click', async () => {
        demoResults.style.display = 'block';
        loadingSpinner.style.display = 'block';
        resultsContent.style.display = 'none';

        // Simulate API call to AI model
        // REPLACE THIS WITH YOUR ACTUAL AI MODEL API CALL
        await analyzeWithAI();
    });
}

// AI Analysis Function - CONNECTED TO LOCAL AI MODEL
async function analyzeWithAI() {
    try {
        // Check if file is selected
        if (!fileInput.files || fileInput.files.length === 0) {
            alert('Please select a file first.');
            loadingSpinner.style.display = 'none';
            return;
        }

        // Create form data with the uploaded file
        const formData = new FormData();
        formData.append('file', fileInput.files[0]);

        // API endpoint - Update this if your API runs on different port/host
        const API_URL = 'http://localhost:5001/api/analyze';  // Changed to 5001

        console.log('🔄 Sending request to AI API...');

        // Call the actual AI API
        const response = await fetch(API_URL, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.message || 'API request failed');
        }

        const data = await response.json();
        console.log('✅ Received response from AI:', data);

        if (data.success && data.data) {
            // Map API response to display format
            const results = {
                threatLevel: data.data.threat_level,
                confidence: data.data.confidence,
                detectedObjects: data.data.detected_objects || 'Analysis complete',
                recommendation: data.data.recommendation
            };

            displayResults(results);
        } else {
            throw new Error('Invalid response from API');
        }

    } catch (error) {
        console.error('❌ Error analyzing image:', error);

        // Check if it's a connection error
        if (error.message.includes('Failed to fetch')) {
            alert('⚠️ Cannot connect to AI server.\n\nMake sure the API is running:\n1. Open terminal\n2. cd to Ai folder\n3. Run: python api.py');
        } else {
            alert('Error analyzing the file: ' + error.message);
        }

        loadingSpinner.style.display = 'none';
    }
}

// Display analysis results
function displayResults(results) {
    loadingSpinner.style.display = 'none';
    resultsContent.style.display = 'block';

    const threatLevelElement = document.getElementById('threatLevel');
    const confidenceElement = document.getElementById('confidence');
    const detectedObjectsElement = document.getElementById('detectedObjects');
    const recommendationElement = document.getElementById('recommendation');

    // Set threat level with color coding
    threatLevelElement.textContent = results.threatLevel;
    if (results.threatLevel === 'Low') {
        threatLevelElement.style.color = '#10b981';
    } else if (results.threatLevel === 'Medium') {
        threatLevelElement.style.color = '#f59e0b';
    } else {
        threatLevelElement.style.color = '#ef4444';
    }

    confidenceElement.textContent = results.confidence;
    detectedObjectsElement.textContent = results.detectedObjects;
    recommendationElement.textContent = results.recommendation;
}

// Helper functions for mock data
function getRandomThreatLevel() {
    const levels = ['Low', 'Medium', 'High'];
    return levels[Math.floor(Math.random() * levels.length)];
}

function getRandomObjects() {
    const objectSets = [
        'Person (2), Vehicle (1)',
        'Person (3), Building (1), Street',
        'Person (1), Indoor Environment',
        'Multiple Persons (4), Public Space',
        'Person (1), Residential Area'
    ];
    return objectSets[Math.floor(Math.random() * objectSets.length)];
}

function getRandomRecommendation() {
    const recommendations = [
        'Environment appears safe. Continue monitoring.',
        'Moderate activity detected. Stay alert.',
        'High risk area identified. Consider alternative route.',
        'Safe zone detected. Normal precautions apply.',
        'Crowded area. Maintain awareness of surroundings.'
    ];
    return recommendations[Math.floor(Math.random() * recommendations.length)];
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
