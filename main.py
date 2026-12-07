
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from youtube_transcript_api import YouTubeTranscriptApi
from fastapi.middleware.cors import CORSMiddleware
import re

app = FastAPI(title="YT2Transcript Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    video_id: str

@app.get("/")
def home():
    return {"status": "online", "service": "YT2Transcript"}

@app.post("/transcript")
def get_transcript(data: VideoRequest):
    video_id = data.video_id.strip()

    if not re.fullmatch(r"[a-zA-Z0-9_-]{11}", video_id):
        raise HTTPException(status_code=400, detail="Invalid YouTube Video ID")

    try:
        transcript = YouTubeTranscriptApi().fetch(video_id)
        text = "\n".join(item.text for item in transcript)
        return {"success": True, "transcript": text}

    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
      
