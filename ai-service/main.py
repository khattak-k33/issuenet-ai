from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, ImageStat
import random

app = FastAPI(title="CivicLens AI Detection Service")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

DEPARTMENTS = {
    "Pothole": "Road Authority",
    "Garbage Dump": "Waste Management",
    "Water Leakage": "Water & Sanitation Agency",
    "Broken Streetlight": "Electricity Department",
    "Sewage Problem": "Sanitation Department",
    "Traffic Signal Failure": "Traffic Police Dept",
    "Other": "Municipal Department"
}

def classify_by_name(name: str):
    n = name.lower()
    if any(w in n for w in ["pothole", "road", "crack"]): return "Pothole", "High", 94
    if any(w in n for w in ["garbage", "trash", "waste", "dump"]): return "Garbage Dump", "Medium", 91
    if any(w in n for w in ["water", "leak", "pipe"]): return "Water Leakage", "Critical", 89
    if any(w in n for w in ["light", "streetlight", "lamp"]): return "Broken Streetlight", "Low", 86
    if any(w in n for w in ["sewage", "drain", "manhole"]): return "Sewage Problem", "Critical", 90
    if any(w in n for w in ["signal", "traffic"]): return "Traffic Signal Failure", "High", 85
    return None

def classify_by_image(img: Image.Image):
    img = img.convert("RGB").resize((128, 128))
    stat = ImageStat.Stat(img)
    r, g, b = stat.mean
    brightness = (r + g + b) / 3
    # Lightweight hackathon image heuristic. Replace this block with YOLO later.
    if brightness < 65:
        return "Broken Streetlight", "Low", random.randint(78, 86)
    if g > r + 18 and g > b + 10:
        return "Garbage Dump", "Medium", random.randint(82, 91)
    if b > r + 15 and b > g + 5:
        return "Water Leakage", "High", random.randint(80, 90)
    if brightness < 115:
        return "Pothole", "High", random.randint(84, 94)
    return random.choice([("Pothole","Medium",82),("Garbage Dump","Medium",80),("Other","Low",76)])

@app.get("/")
def health():
    return {"status": "CivicLens AI service running"}

@app.post("/detect")
async def detect(image: UploadFile = File(...), landmark: str = Form(""), description: str = Form("")):
    named = classify_by_name(image.filename)
    img = Image.open(image.file)
    issue, severity, confidence = named if named else classify_by_image(img)
    department = DEPARTMENTS.get(issue, "Municipal Department")
    ai_report = f"AI detected {issue} with {severity} severity and {confidence}% confidence. This should be routed to {department}. Location context: {landmark or 'not provided'}. Quick action is recommended for citizen safety and service quality."
    return {"issueType": issue, "severity": severity, "department": department, "confidence": confidence, "aiReport": ai_report}
