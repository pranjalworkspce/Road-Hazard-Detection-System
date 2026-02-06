# 🚀 CivicGuard Deployment Guide

## Vercel Deployment (Recommended for Frontend)

### Prerequisites
- GitHub account
- Vercel account (free tier available)
- Repository pushed to GitHub

### Quick Deploy to Vercel

1. **Connect Repository**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your GitHub repository: `Maitra1046/prajyotHole`

2. **Automatic Configuration**
   - Vercel will automatically detect the `vercel.json` configuration
   - Build settings are pre-configured:
     - Build Command: `cd frontend && npm ci && npm run build`
     - Output Directory: `frontend/build`
     - Install Command: `cd frontend && npm ci`

3. **Environment Variables (Optional)**
   - The app runs in demo mode by default
   - To connect a real backend, set:
     - `REACT_APP_DEMO_MODE=false`
     - `REACT_APP_BACKEND_URL=https://your-backend-url.com`

4. **Deploy**
   - Click "Deploy"
   - Wait 2-3 minutes for build completion
   - Your app will be live at `https://your-project-name.vercel.app`

### Features Enabled in Demo Mode
- ✅ Interactive dashboard with mock analytics
- ✅ Sample hazard detections (potholes, accidents, garbage)
- ✅ Camera management with demo data
- ✅ Alert system simulation
- ✅ Map view with sample locations
- ✅ Video upload simulation
- ✅ Responsive design for all devices

## Alternative Deployment Options

### Netlify
1. Connect GitHub repository
2. Build settings:
   - Build command: `cd frontend && npm run build`
   - Publish directory: `frontend/build`
3. The `_redirects` file is already configured for SPA routing

### Railway (Full-Stack)
1. Connect GitHub repository
2. Railway will detect both frontend and backend
3. Configure environment variables for both services

### Manual Build
```bash
# Clone repository
git clone https://github.com/Maitra1046/prajyotHole.git
cd prajyotHole

# Build frontend
cd frontend
npm install
npm run build

# Serve static files
npx serve -s build
```

## Backend Deployment (Optional)

### Railway/Render/Heroku
1. Create new service
2. Connect GitHub repository
3. Set root directory to `backend/`
4. Configure environment variables:
   - `MONGO_URL`
   - `TWILIO_ACCOUNT_SID` (optional)
   - `SENDGRID_API_KEY` (optional)

### Environment Variables for Backend
```env
MONGO_URL=mongodb://localhost:27017/civicguard
DB_NAME=civicguard
CORS_ORIGINS=https://your-frontend-url.vercel.app
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=your_twilio_phone
SENDGRID_API_KEY=your_sendgrid_key
SENDER_EMAIL=alerts@civicguard.com
```

## Performance Optimizations

### Already Configured
- ✅ Source maps disabled in production
- ✅ Static asset caching (1 year)
- ✅ Gzip compression
- ✅ Code splitting
- ✅ Tree shaking
- ✅ Bundle optimization

### Build Size
- Frontend build: ~280KB gzipped
- Fast loading on all devices
- Optimized for mobile networks

## Monitoring & Analytics

### Built-in Features
- Error boundaries for graceful error handling
- Console logging in development
- Performance monitoring ready
- SEO optimized

### Add Analytics (Optional)
```javascript
// Add to public/index.html
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
```

## Troubleshooting

### Common Issues
1. **404 on refresh**: Fixed with `_redirects` and `vercel.json` rewrites
2. **Build failures**: CI=false prevents warnings from failing build
3. **API errors**: Demo mode provides fallback data
4. **Slow loading**: Static assets are cached and optimized

### Support
- Check Vercel deployment logs for build issues
- Demo mode indicator shows current status
- All routing is properly configured for SPA

## Security

### Implemented
- ✅ No sensitive data in frontend
- ✅ Environment variables for configuration
- ✅ CORS properly configured
- ✅ Input validation on forms
- ✅ Secure headers in Vercel config

Your CivicGuard application is now production-ready! 🎉