from fastapi import FastAPI, UploadFile, File, HTTPException
from app.video_processor import process_video
import os

app = FastAPI()


@app.get("/")
def home():
    return {"msg": "Video Analyzer API Running ✅"}


@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    # Ensure videos directory exists
    os.makedirs("videos", exist_ok=True)
    
    # Validate file type (optional but recommended)
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")
    
    # Save uploaded file
    video_path = f"videos/{file.filename}"

    try:
        with open(video_path, "wb") as buffer:
            content = await file.read()
            if not content:
                raise HTTPException(status_code=400, detail="Uploaded file is empty")
            buffer.write(content)

        result = process_video(video_path)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing video: {str(e)}")
