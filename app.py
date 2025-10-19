from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from transcription import (
    validate_youtube_url,
    get_video_id,
    fetch_transcript,
    process_transcript,
)
import logging

app = FastAPI(
    title="YouTube Transcription API",
    description="Fetches transcript text, duration, and token counts for a YouTube video.",
    version="1.0.0",
)


# ---------- Models ----------
class TranscriptResponse(BaseModel):
    full_text: str
    duration_seconds: float
    token_count: int
    transcript_entries: int


# ---------- Routes ----------
@app.get("/transcribe", response_model=TranscriptResponse)
def transcribe_youtube_video(url: str = Query(..., description="Full YouTube video URL")):
    """
    Fetch transcript from a YouTube video and return stats.
    """
    if not validate_youtube_url(url):
        raise HTTPException(status_code=400, detail="Invalid YouTube URL format.")

    try:
        video_id = get_video_id(url)
        transcript_data = fetch_transcript(video_id)
        processed = process_transcript(transcript_data, url)
        return processed
    except Exception as e:
        logging.exception("Error in /transcribe endpoint")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def root():
    return {"message": "YouTube Transcription API is running"}


