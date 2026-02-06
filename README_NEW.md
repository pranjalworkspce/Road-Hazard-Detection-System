# 🚨 Urban Sense - AI Road Hazard Detection System

![Build Status](https://img.shields.io/badge/status-active-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/Python-3.13+-blue)
![Node.js](https://img.shields.io/badge/Node.js-18+-green)
![React](https://img.shields.io/badge/React-19+-blue)

## 📋 Overview

**Urban Sense** is an AI-powered smart city monitoring system that detects road hazards in real-time using computer vision. It identifies potholes, garbage, manholes, and traffic accidents from live camera feeds and sends instant alerts to authorities.

### Key Features
- 🤖 **AI-Powered Detection** - YOLOv8 deep learning model for accurate hazard identification
- 📍 **GPS Mapping** - Real-time hazard location tracking with interactive map
- 🔔 **Instant Alerts** - SMS and Email notifications to authorities
- 📊 **Analytics Dashboard** - Comprehensive statistics and trend analysis
- 📹 **Live Monitoring** - 24/7 automated surveillance from traffic cameras
- 🌍 **Multi-Location Support** - Track hazards across multiple camera locations
- ⚡ **Real-Time Updates** - Auto-refresh every 5-10 seconds for live data

## 🏗️ Architecture

### Frontend
- **Framework**: React 19 with Vite
- **Styling**: Tailwind CSS
- **Maps**: React Leaflet for interactive mapping
- **Charts**: Recharts for data visualization
- **UI Components**: Radix UI primitives
- **HTTP Client**: Axios with custom API wrapper

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB (with mongomock fallback)
- **AI Model**: YOLOv8 (Ultralytics)
- **Image Processing**: OpenCV
- **Notifications**: Twilio (SMS), SendGrid (Email)
- **Server**: Uvicorn

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- Node.js 18+
- Git
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/urban-sense.git
cd urban-sense
```

2. **Setup Backend**
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install Python dependencies
cd backend
pip install -r requirements.txt
cd ..
```

3. **Setup Frontend**
```bash
cd frontend
npm install
cd ..
```

### Running the Application

1. **Start Backend Server**
```bash
cd backend
python -m uvicorn server:app --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`

2. **Start Frontend Server** (in a new terminal)
```bash
cd frontend
npm start
```

The frontend will be available at `http://localhost:3000`

## 📁 Project Structure

```
urban-sense/
├── frontend/                    # React frontend application
│   ├── src/
│   │   ├── pages/              # Page components (Dashboard, Analytics, etc.)
│   │   ├── components/         # Reusable UI components
│   │   ├── lib/                # API client and utilities
│   │   └── App.js              # Main app component
│   ├── package.json            # Node dependencies
│   └── tailwind.config.js       # Tailwind CSS config
│
├── backend/                     # Python FastAPI backend
│   ├── server.py              # Main API server
│   ├── requirements.txt        # Python dependencies
│   └── yolov8n.pt            # YOLOv8 model weights
│
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
└── SETUP_AND_FIXES.md        # Setup documentation
```

## 🔌 API Endpoints

### Detections
- `POST /api/detect` - Upload image for hazard detection
- `GET /api/detections` - Get list of detections
- `GET /api/map-data` - Get GPS-tagged detections for map

### Analytics
- `GET /api/analytics` - Get statistics and metrics

### Alerts
- `GET /api/alerts` - Get alert history
- `POST /api/alerts` - Send alert notification

### Cameras
- `GET /api/cameras` - List all cameras
- `POST /api/cameras` - Register new camera

## 🎯 Pages & Features

### Landing Page
- Welcome screen with feature overview
- Live statistics (cameras, alerts, detections)
- Quick navigation to main features

### Dashboard
- Real-time monitoring with live video feed
- Key metrics display
- Recent detections list
- Auto-refresh every 5 seconds
- Manual refresh controls

### Upload Page
- Image/Video upload interface
- GPS location capture
- Camera selection
- Real-time detection results

### Map View
- Interactive Leaflet map centered on Vadodara
- Hazard markers with color coding
- Live update every 8 seconds
- Popup details on marker click

### Analytics
- Distribution charts (Pie, Bar)
- Recent detection activity table
- Key performance indicators
- Time-series trends

### Alerts Management
- Send SMS/Email alerts
- Select hazard and recipient
- Track alert status
- Alert history view

### Cameras
- Add new camera locations
- View all active cameras
- Camera status monitoring
- GPS coordinate management

## 🎨 UI/UX Features

- **Dark Mode** - Optimized dark theme for 24/7 monitoring
- **Responsive Design** - Works seamlessly on mobile, tablet, desktop
- **Real-Time Updates** - Auto-refresh without page reload
- **Smooth Animations** - Glassmorphism effects and transitions
- **Toast Notifications** - User feedback for actions
- **Loading States** - Clear indicators during data fetch

## 🔑 Environment Variables

Create a `.env` file in the backend directory:

```env
# Database
MONGO_URL=mongodb://localhost:27017
DB_NAME=urban_sense

# SMS Notifications (Twilio)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=your_twilio_number

# Email Notifications (SendGrid)
SENDGRID_API_KEY=your_sendgrid_key
SENDER_EMAIL=noreply@urbansense.io

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

## 📊 Default Statistics

When no real data exists, the system displays mock data:
- 62 Total Detections
- 5 Active Cameras
- 15 Recent Alerts
- 28 Today's Detections
- By Type: 24 Potholes, 18 Garbage, 12 Manholes, 8 Accidents

## 🛠️ Development

### Frontend Development
```bash
cd frontend
npm start                    # Start dev server with hot reload
npm run build               # Build for production
npm test                    # Run tests
```

### Backend Development
```bash
cd backend
python -m uvicorn server:app --reload   # Start with auto-reload
python -m pytest                        # Run tests
```

## 📦 Dependencies

### Frontend
- React 19
- Tailwind CSS
- React Router
- Axios
- Recharts
- React Leaflet
- Lucide React Icons
- Radix UI

### Backend
- FastAPI
- Uvicorn
- OpenCV
- YOLOv8 (Ultralytics)
- Motor (MongoDB async driver)
- Pydantic
- Twilio
- SendGrid

## 🚀 Deployment

### Deploy to Vercel (Frontend)
```bash
cd frontend
npm install -g vercel
vercel deploy
```

### Deploy to Railway/Heroku (Backend)
1. Set up environment variables
2. Push to GitHub
3. Connect repository to Railway/Heroku
4. Automatic deployment on push

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🐛 Bug Reports & Feature Requests

Please use the GitHub Issues page to report bugs or request features.

## 📧 Support

For support, email support@urbansense.io or create an issue on GitHub.

## 🙏 Acknowledgments

- YOLOv8 by Ultralytics
- FastAPI community
- React community
- Tailwind CSS
- All contributors and supporters

---

**Urban Sense** - Making cities safer, one detection at a time. 🌍✨
