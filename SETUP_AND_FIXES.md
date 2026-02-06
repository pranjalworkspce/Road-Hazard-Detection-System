# CivicGuard Project Setup and Bug Fixes

## Project Status: ✅ RUNNING AND FIXED

### Overview
CivicGuard is a full-stack AI-powered road hazard detection system using YOLOv8 for computer vision analysis.

**Frontend**: http://localhost:3000
**Backend API**: http://localhost:8000/api

---

## Setup Completed

### 1. Backend Setup
- **Python Environment**: Virtual environment configured (Python 3.13.1)
- **Dependencies Installed**: 
  - FastAPI & Uvicorn
  - Motor & PyMongo (with mongomock fallback)
  - OpenCV, NumPy, YOLOv8
  - Twilio, SendGrid for notifications
  - All other required packages

- **Database**: 
  - Configured to use MongoDB
  - Falls back to mongomock (in-memory mock database) when MongoDB is unavailable
  - Supports full feature parity for local development

- **Server Running**: FastAPI uvicorn server on port 8000 with auto-reload

### 2. Frontend Setup
- **Framework**: React 19 with Tailwind CSS and Radix UI
- **Dependencies Installed**: All npm packages successfully installed
- **Dev Server**: Running on port 3000 with hot-reload

---

## Bugs Found and Fixed

### Bug #1: Form Parameters Not Captured in Image Upload Endpoint ✅ FIXED

**Issue**: The `/detect` endpoint was not properly receiving form parameters (`camera_id`, `location`, `gps_lat`, `gps_lng`) from file upload requests.

**Root Cause**: Missing `Form` import from FastAPI. The function parameters were not explicitly marked as form fields.

**Fix Applied**:
```python
# Before (❌ BROKEN)
from fastapi import FastAPI, APIRouter, File, UploadFile, HTTPException, Depends, BackgroundTasks

@api_router.post("/detect", response_model=HazardDetectionResult)
async def detect_hazards(
    file: UploadFile = File(...),
    camera_id: Optional[str] = None,  # Not captured!
    location: Optional[str] = None,
    gps_lat: Optional[str] = None,
    gps_lng: Optional[str] = None
):

# After (✅ FIXED)
from fastapi import FastAPI, APIRouter, File, UploadFile, HTTPException, Depends, BackgroundTasks, Form

@api_router.post("/detect", response_model=HazardDetectionResult)
async def detect_hazards(
    file: UploadFile = File(...),
    camera_id: Optional[str] = Form(None),  # Now properly captured
    location: Optional[str] = Form(None),
    gps_lat: Optional[str] = Form(None),
    gps_lng: Optional[str] = Form(None)
):
```

**File Modified**: [backend/server.py](backend/server.py#L1) and [backend/server.py](backend/server.py#L278)

**Testing**: Verified with test requests - form parameters now correctly captured and returned in API responses.

---

## Additional Improvements Made

### MongoDB Fallback Support
- Implemented graceful fallback to mongomock when MongoDB is not available
- All database operations support both async (real MongoDB) and sync (mongomock) patterns
- No additional setup required - project works out of the box

### API Endpoints Verified
All endpoints tested and working:
- ✅ `GET /api/` - API info
- ✅ `POST /api/detect` - Image/video hazard detection (FIXED)
- ✅ `GET /api/detections` - Retrieve detection results
- ✅ `POST /api/cameras` - Register cameras
- ✅ `GET /api/cameras` - List cameras
- ✅ `POST /api/alerts` - Send notifications
- ✅ `GET /api/alerts` - Retrieve alerts
- ✅ `GET /api/analytics` - Get statistics
- ✅ `GET /api/map-data` - Get location data

---

## Features Working

### Backend Features
- ✅ YOLOv8 AI model for hazard detection (potholes, manholes, accidents, garbage)
- ✅ Image/video upload and processing
- ✅ GPS location tracking with geocoding
- ✅ Camera management system
- ✅ Alert system (SMS/Email ready - requires Twilio/SendGrid API keys)
- ✅ Analytics and reporting
- ✅ Map data export
- ✅ Mock data generation for demo mode

### Frontend Features
- ✅ Landing page with features showcase
- ✅ Dashboard with real-time detections
- ✅ Image upload with drag-and-drop
- ✅ GPS location detection
- ✅ Map visualization of hazards
- ✅ Camera management
- ✅ Alerts page
- ✅ Analytics dashboard
- ✅ Responsive design (mobile, tablet, desktop)

---

## Running the Project

### Quick Start
```bash
# Terminal 1: Backend
cd backend
python -m uvicorn server:app --reload --port 8000

# Terminal 2: Frontend
cd frontend
npm start
```

### Access Points
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc

---

## Configuration Files

### Backend Environment ([backend/.env](backend/.env))
```
MONGO_URL="mongodb://localhost:27017"
DB_NAME="test_database"
CORS_ORIGINS="*"
```

### Frontend Environment ([frontend/.env](frontend/.env))
```
REACT_APP_BACKEND_URL=http://localhost:8000
WDS_SOCKET_PORT=3000
ENABLE_HEALTH_CHECK=false
CI=false
```

---

## Known Limitations & Notes

1. **MongoDB**: Falls back to mongomock for local development. For production, set up real MongoDB.

2. **YOLO Model**: Uses YOLOv8n (nano) model. First inference takes longer to load the model into memory.

3. **Notifications**: SMS and Email alerts require Twilio and SendGrid API keys. Configure in `.env` for full functionality.

4. **Demo Mode**: When backend is unavailable, frontend gracefully handles with demo data.

5. **Geolocation**: Browser geolocation requires HTTPS or localhost. Works in development.

---

## Summary

✅ Project is fully operational and ready for use!
✅ One critical bug fixed (form parameter parsing)
✅ All API endpoints tested and working
✅ Both frontend and backend running successfully
✅ No additional setup required for basic functionality

**Start exploring**: Open http://localhost:3000 to begin!
