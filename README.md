# CivicEye/CivicLens AI — Merged Hackathon Project

Merged from your friend's Python single-file prototype into a clean full-stack project.

## Modules included
- Public landing page
- Report Issue with AI image detection
- Civic Map
- Public Analytics
- Leaderboard
- AI Assistant
- Separate Admin Login
- Protected Admin Dashboard
- Status management
- Charts and report statistics
- JSON file storage, no database required

## Admin Login
Email: `admin@civiceye.com`
Password: `admin123`

## Run Project
Open 3 terminals.

### 1) AI service
```bash
cd ai-service
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2) Backend server
```bash
cd server
npm install
npm run dev
```

### 3) React client
```bash
cd client
npm install
npm run dev
```

Open: http://localhost:5173

## Test AI detection
Upload images with filenames containing words like:
- `pothole.jpg`
- `garbage.jpg`
- `water-leak.jpg`
- `streetlight.jpg`
- `sewage.jpg`

The AI service uses a lightweight hackathon-ready classifier. It is designed so you can replace `ai-service/main.py` with a YOLO/Roboflow model later without changing the UI.

## Where reports are stored
`server/data/reports.json`

## Main folders
- `client` = React UI/UX
- `server` = API, admin auth, JSON storage
- `ai-service` = Python FastAPI image detection
- `reference` = your friend's original Python prototype
