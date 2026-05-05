# Smart Phishing Website Detector

A real-time phishing detection system that identifies suspicious websites using URL analysis and browser-level monitoring. This project combines a Flask backend with a Chrome Extension to provide instant security insights to users.

---

## Features

*  Real-time URL phishing detection
*  Chrome Extension integration
*  Fast backend processing using Flask
*  Detects suspicious and malicious websites
*  Provides security insights and alerts
*  Easy-to-use interface

---

## Project Architecture

```
smart-phishing-detector/
│
├── backend/              # Flask backend
│   └── app.py
│
├── extension/            # Chrome Extension
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How It Works

1. User visits a website
2. Chrome extension captures the URL
3. Sends request to Flask backend
4. Backend analyzes URL using phishing detection logic
5. Returns result (Safe / Suspicious / Malicious)
6. Extension displays alert to user

---

## Technologies Used

* Python 🐍
* Flask 🌐
* JavaScript
* HTML / CSS
* Chrome Extension APIs

---

## Installation & Setup

### 🔹 1. Clone Repository

```bash
git clone https://github.com/gnaneshwar-boddapally/smart-phishing-detector.git
cd smart-phishing-detector
```

---

### 🔹 2. Setup Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

---

### 🔹 3. Load Chrome Extension

1. Open Chrome
2. Go to: `chrome://extensions/`
3. Enable **Developer Mode**
4. Click **Load unpacked**
5. Select the `extension` folder

---

## 📸 Screenshots (Add your images here)

* Extension popup
* Detection result
* Backend running

---

## Future Enhancements

* AI-based phishing detection
* Visual similarity detection (logo matching)
* Database of known phishing sites
* Advanced analytics dashboard

---

## Author

Gnaneshwar B
Cybersecurity Enthusiast | SOC Analyst Aspirant

🔗 GitHub: https://github.com/gnaneshwar-boddapally
🔗 LinkedIn: https://www.linkedin.com/in/b-gnaneshwar-a84175320

---

## Support

If you like this project, give it a star on GitHub!

