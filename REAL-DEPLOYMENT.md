# 🤖 Deploy CivicGuard with Real AI Detection

## Current Issue
Your website is in **demo mode** - it shows mock data instead of real AI detection. To get actual hazard detection, you need to deploy the backend with the YOLO model.

## Quick Solution Options

### Option 1: Railway Deployment (Easiest)

1. **Go to [railway.app](https://railway.app)**
2. **Connect your GitHub repo**
3. **Create new project from GitHub**
4. **Railway will auto-detect the backend**
5. **Add environment variables:**
   ```
   MONGO_URL=mongodb+srv://your-connection-string
   DB_NAME=civicguard
   CORS_ORIGINS=https://your-vercel-url.vercel.app
   ```
6. **Deploy** - Railway will build and run the Python backend
7. **Copy the Railway URL** (e.g., `https://civicguard-backend.railway.app`)

### Option 2: Render Deployment

1. **Go to [render.com](https://render.com)**
2. **Create new Web Service**
3. **Connect GitHub repo**
4. **Configure:**
   - Build Command: `cd backend && pip install -r requirements.txt`
   - Start Command: `cd backend && python -m uvicorn server:app --host 0.0.0.0 --port $PORT`
5. **Add environment variables** (same as Railway)
6. **Deploy**

### Option 3: Test Locally First

Run the backend locally to test real AI detection:

```bash
# Make the script executable and run it
chmod +x test-backend-locally.sh
./test-backend-locally.sh
```

Then update your Vercel environment variables:
- `REACT_APP_DEMO_MODE=false`
- `REACT_APP_BACKEND_URL=http://localhost:8000`

## Connect Frontend to Real Backend

Once your backend is deployed:

1. **Go to Vercel Dashboard**
2. **Open your project settings**
3. **Add/Update environment variables:**
   ```
   REACT_APP_DEMO_MODE=false
   REACT_APP_BACKEND_URL=https://your-backend-url.railway.app
   ```
4. **Redeploy** your frontend

## What You'll Get with Real Backend

### ✅ Actual AI Detection:
- **Real YOLO model** detecting objects in videos/images
- **Accurate confidence scores** (not random numbers)
- **Proper bounding boxes** around detected hazards
- **Real-time processing** of uploaded content

### 🎯 Detected Hazards:
- **Potholes** - Road surface damage
- **Manholes** - Utility access covers
- **Accidents** - Vehicle incidents (cars, trucks, motorcycles)
- **Garbage** - Litter and debris (bottles, cups, food items)

### 📊 Real Analytics:
- **Actual detection counts** from processed videos
- **Geographic mapping** of real hazard locations
- **Time-based analytics** of detection patterns
- **Camera performance** metrics

## Database Setup (Optional but Recommended)

For persistent data storage:

1. **MongoDB Atlas** (Free tier available):
   - Go to [mongodb.com/atlas](https://mongodb.com/atlas)
   - Create free cluster
   - Get connection string
   - Add to backend environment variables

2. **Without Database:**
   - Backend will work but won't store detection history
   - Each detection is processed but not saved

## Testing Real Detection

Upload test videos with:
- **Road footage** with visible potholes
- **Street scenes** with manholes
- **Traffic footage** with vehicles
- **Urban areas** with litter/garbage

The YOLO model will detect and classify these hazards automatically!

## Troubleshooting

### Backend Issues:
- Check Railway/Render logs for errors
- Ensure all dependencies are installed
- Verify YOLO model downloads correctly

### Frontend Issues:
- Confirm environment variables are set
- Check browser console for API errors
- Verify CORS settings allow your frontend domain

### Model Performance:
- YOLO works best with clear, well-lit footage
- Higher resolution videos give better detection
- Model confidence threshold is set to 25%

## Cost Considerations

- **Railway**: Free tier with 500 hours/month
- **Render**: Free tier with 750 hours/month  
- **MongoDB Atlas**: Free tier with 512MB storage
- **Vercel**: Free tier for frontend hosting

Your real AI-powered hazard detection system will be live! 🚀