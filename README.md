# CivicGuard - Road Hazard Detection System

A full-stack application for detecting road hazards using AI-powered computer vision.

## 🚀 Quick Start

### Local Development
```bash
# Run both frontend and backend
./run-local.sh

# Or run separately:
# Backend: cd backend && source venv/bin/activate && python -m uvicorn server:app --reload
# Frontend: cd frontend && npm start
```

### Deployment

#### Frontend (Vercel/Netlify)
- The frontend is configured for easy deployment to Vercel or Netlify
- Demo mode is enabled by default for frontend-only deployments
- All routing is handled properly with SPA configuration

#### Full-Stack (Railway/Render)
- Deploy backend separately to Railway/Render/Heroku
- Set `REACT_APP_BACKEND_URL` environment variable in frontend deployment
- Set `REACT_APP_DEMO_MODE=false` to connect to real backend

## 🛠 Tech Stack

- **Frontend**: React, Tailwind CSS, Radix UI
- **Backend**: FastAPI, YOLO, MongoDB
- **AI**: YOLOv8 for object detection
- **Deployment**: Vercel (frontend), Railway (backend)

## 📱 Features

- Real-time hazard detection (potholes, accidents, garbage)
- Interactive dashboard with analytics
- Camera management system
- Alert notifications (SMS/Email)
- Geographic mapping of hazards
- Video upload and processing
