import re
import tiktoken
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import logging
import os

def get_video_id(yt_url: str) -> str:
    if 'v=' in yt_url:
        return yt_url.split("v=")[1].split("&")[0]
    if 'youtu.be/' in yt_url:
        return yt_url.split('youtu.be/')[1].split("?")[0]
    raise ValueError("Invalid YouTube URL format")

def fetch_transcript(video_id: str):
    """
    Always returns list of dicts like:
    [{"text": ..., "start": ..., "duration": ...}, ...]
    """
    try:
        raw_transcript = YouTubeTranscriptApi().fetch(video_id)
        # Normalize if it's a FetchedTranscript object
        if hasattr(raw_transcript, "snippets"):
            return [
                {"text": s.text, "start": s.start, "duration": s.duration}
                for s in raw_transcript.snippets
            ]
        return raw_transcript  # already a list of dicts
    except TranscriptsDisabled:
        raise Exception("Transcripts are disabled for this video")
    except NoTranscriptFound:
        raise Exception("No transcript found for this video")
    except Exception as e:
        raise Exception(f"Error fetching transcript: {str(e)}")


def process_transcript(transcript_data, url):
    """
    Process raw transcript data to extract text, duration, and token count
    """
    if not transcript_data:
        raise ValueError("No transcript data provided")
    
    # Extract full text
    full_text = " ".join([entry['text'] for entry in transcript_data])
    
    # Calculate total duration
    if transcript_data:
        last_entry = transcript_data[-1]
        total_duration = last_entry['start'] + last_entry.get('duration', 0)
    else:
        total_duration = 0
    
    # Count tokens using tiktoken (OpenAI's tokenizer)
    token_count = count_tokens(full_text)
    
    return {
        'full_text': full_text,
        'duration_seconds': total_duration,
        'token_count': token_count,
        'transcript_entries': len(transcript_data),
        "url": url
    }

def count_tokens(text: str) -> int:
    """
    Count tokens in text using OpenAI's tiktoken library
    Uses cl100k_base encoding (used by GPT-3.5 and GPT-4)
    """
    try:
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))
    except Exception as e:
        logging.error(f"Error counting tokens: {e}")
        # Fallback: rough estimation (1 token ≈ 4 characters)
        return len(text) // 4

def validate_youtube_url(url: str) -> bool:
    """
    Validate if the provided URL is a valid YouTube URL
    """
    youtube_patterns = [
        r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=[\w-]+',
        r'(?:https?://)?(?:www\.)?youtu\.be/[\w-]+',
        r'(?:https?://)?(?:m\.)?youtube\.com/watch\?v=[\w-]+'
    ]
    
    return any(re.match(pattern, url) for pattern in youtube_patterns)

def save_transcript_to_txt(transcript, output_dir="transcripts", title="transcript"):
    """
    Save transcript to a text file
    Returns tuple of (full_text, filepath)
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Clean title for filename
    clean_title = re.sub(r'[^\w\s-]', '', title).strip()
    clean_title = re.sub(r'[-\s]+', '-', clean_title)
    
    filepath = os.path.join(output_dir, f"{clean_title}.txt")
    
    # Based on reference: full_text = f"{title}\n\n" + " ".join([snippet.text for snippet in transcript.snippets])
    # But transcript from fetch() is already a list of dict entries
    full_text = f"{title}\n\n" + " ".join([entry['text'] for entry in transcript])
    
    # Save to file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(full_text)
    
    return full_text, filepath