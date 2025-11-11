# Suraksha Drishti - AI Safety System

![Suraksha Drishti](https://img.shields.io/badge/Safety-AI%20Powered-blue)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

## 🛡️ Overview

**Suraksha Drishti** (Safety Vision) is an AI-powered safety system designed to protect women and children through intelligent threat detection and real-time emergency response. The system combines machine learning, computer vision, and IoT technology to provide comprehensive safety solutions.

## ✨ Features

- **🤖 AI Threat Detection**: Advanced machine learning algorithms for real-time threat identification
- **📍 Real-Time Location Tracking**: GPS-based tracking with emergency contact sharing
- **🚨 Emergency Alerts**: One-touch SOS button for instant notifications
- **🎥 Video Analysis**: Computer vision technology to analyze surroundings
- **📱 Mobile Integration**: Seamless smartphone and wearable device connectivity
- **📊 Safety Analytics**: Detailed reports on safe zones and high-risk areas

## 🚀 Getting Started

### Prerequisites

- Modern web browser (Chrome, Firefox, Safari, Edge)
- Python 3.8+ (for AI model integration)
- Node.js (optional, for advanced features)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/surakhsha-drishti.git
cd surakhsha-drishti/Front-end
```

2. Open `index.html` in your web browser:
```bash
# On macOS
open index.html

# On Linux
xdg-open index.html

# On Windows
start index.html
```

### Running with a Local Server (Recommended)

For better performance and to avoid CORS issues:

```bash
# Using Python
python -m http.server 8000

# Using Node.js
npx http-server -p 8000
```

Then visit `http://localhost:8000` in your browser.

## 🔧 AI Model Integration

### Connecting Your AI Model

The website is designed to integrate with your custom AI model. Follow these steps:

1. **Update the API endpoint** in `script.js`:

```javascript
async function analyzeWithAI() {
    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    
    const response = await fetch('YOUR_API_ENDPOINT/analyze', {
        method: 'POST',
        body: formData,
        headers: {
            'Authorization': 'Bearer YOUR_API_KEY'
        }
    });
    
    const data = await response.json();
    displayResults(data);
}
```

2. **Expected API Response Format**:

```json
{
    "threat_level": "Low|Medium|High",
    "confidence": "95.2%",
    "detected_objects": ["person", "vehicle"],
    "recommendation": "Environment appears safe"
}
```

3. **Test your integration**:
   - Upload an image or video through the AI Demo section
   - Verify the API is being called correctly
   - Check the browser console for any errors

## 📁 Project Structure

```
Front-end/
├── index.html          # Main HTML file
├── styles.css          # Styling and animations
├── script.js           # JavaScript functionality
└── README.md          # Documentation
```

## 🎨 Customization

### Colors

Edit the CSS variables in `styles.css`:

```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #ec4899;
    --accent-color: #8b5cf6;
    /* Add your custom colors */
}
```

### Content

- Update the hero section text in `index.html`
- Modify feature descriptions
- Add your contact information
- Update social media links

## 🔐 Security Considerations

- Never commit API keys or sensitive data to version control
- Use environment variables for sensitive configuration
- Implement proper authentication for the backend API
- Validate all user inputs on the server side
- Use HTTPS in production

## 🌐 Deployment

### GitHub Pages

1. Push your code to GitHub
2. Go to Settings > Pages
3. Select branch and folder
4. Your site will be live at `https://yourusername.github.io/surakhsha-drishti/`

### Netlify

1. Connect your GitHub repository to Netlify
2. Configure build settings (if needed)
3. Deploy automatically on push

### Vercel

```bash
npm i -g vercel
vercel
```

## 📱 Responsive Design

The website is fully responsive and optimized for:
- 📱 Mobile devices (320px and up)
- 📱 Tablets (768px and up)
- 💻 Desktops (1024px and up)
- 🖥️ Large screens (1440px and up)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Team

- **Your Name** - Project Lead
- Add your team members here

## 🙏 Acknowledgments

- Research papers and references in the `Research paper` folder
- Open-source libraries and frameworks used
- Community contributors

## 📧 Contact

- Email: contact@surakshadrishti.com
- Website: [https://surakshadrishti.com](https://surakshadrishti.com)
- GitHub: [@yourusername](https://github.com/yourusername)

## 🔮 Future Enhancements

- [ ] Mobile app development (React Native/Flutter)
- [ ] Real-time video streaming analysis
- [ ] Integration with wearable devices
- [ ] Multi-language support
- [ ] Voice-activated emergency alerts
- [ ] Blockchain-based secure data storage
- [ ] Community safety network

---

Made with ❤️ for a safer world
