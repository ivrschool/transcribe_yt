# YouTube Transcript Service

A FastAPI-based microservice for extracting transcripts from YouTube videos with token counting and duration analysis. This service can be run independently or integrated with other applications.

## Features

- 🎥 **YouTube Transcript Extraction**: Extract transcripts from any YouTube video
- 📊 **Token Counting**: Automatic token counting using OpenAI's tiktoken library
- ⏱️ **Duration Analysis**: Calculate video duration and transcript statistics
- 🚀 **FastAPI**: High-performance async API with automatic documentation
- 🐳 **Docker Support**: Easy deployment with Docker containers
- 🌐 **ngrok Integration**: Public access via ngrok tunneling

## Quick Start

### Prerequisites

- Python 3.12+
- pip or uv package manager
- Docker (optional)

### Local Development

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the service**
   ```bash
   uvicorn app:app --host 0.0.0.0 --port 8000 --reload
   ```

3. **Test the service**
   ```bash
   curl "http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"
   ```

### Docker Deployment

1. **Build the image**
   ```bash
   docker build -t youtube-transcriber .
   ```

2. **Run the container**
   ```bash
   docker run -p 8000:8000 youtube-transcriber
   ```

3. **Test the service**
   ```bash
   curl "http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"
   ```

## API Documentation

### Endpoints

#### Health Check
```http
GET /
```

**Response:**
```json
{
  "message": "YouTube Transcription API is running"
}
```

#### Extract Transcript
```http
GET /transcribe?url={youtube_url}
```

**Parameters:**
- `url` (required): Full YouTube video URL

**Supported URL formats:**
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`

**Response:**
```json
{
  "full_text": "Complete transcript text...",
  "duration_seconds": 300.5,
  "token_count": 1250,
  "transcript_entries": 45
}
```

**Error Responses:**
- `400 Bad Request`: Invalid YouTube URL format
- `500 Internal Server Error`: Transcript extraction failed

### Interactive API Documentation

Once the service is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Setting up ngrok for Public Access

To make the service accessible from the internet:

### 1. Install ngrok

**macOS (using Homebrew):**
```bash
brew install ngrok
```

**Other platforms:**
Download from [https://ngrok.com/download](https://ngrok.com/download)

### 2. Create ngrok Account

1. Go to [https://ngrok.com](https://ngrok.com)
2. Sign up for a free account
3. Get your authtoken from the dashboard

### 3. Configure ngrok

```bash
ngrok config add-authtoken YOUR_AUTHTOKEN
```

### 4. Start the Service and ngrok

**Terminal 1 - Start the transcript service:**
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Start ngrok tunnel:**
```bash
ngrok http 8000
```

### 5. Access Your Public URL

ngrok will provide a public URL like: `https://abc123.ngrok.io`

**Test the public endpoint:**
```bash
curl "https://abc123.ngrok.io/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## Integration Examples

### Python Integration

```python
import requests

# Local service
response = requests.get("http://localhost:8000/transcribe", 
                       params={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"})
data = response.json()

print(f"Transcript: {data['full_text']}")
print(f"Duration: {data['duration_seconds']} seconds")
print(f"Tokens: {data['token_count']}")
```

### JavaScript Integration

```javascript
const response = await fetch('http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ');
const data = await response.json();

console.log('Transcript:', data.full_text);
console.log('Duration:', data.duration_seconds, 'seconds');
console.log('Tokens:', data.token_count);
```

### cURL Examples

```bash
# Basic transcript extraction
curl "http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# With pretty printing
curl "http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ" | jq

# Using ngrok URL
curl "https://your-ngrok-url.ngrok.io/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## Configuration

### Environment Variables

The service can be configured using environment variables:

```bash
# Optional: Custom port
export PORT=8001

# Optional: Log level
export LOG_LEVEL=INFO
```

### Custom Port

To run on a different port:

```bash
uvicorn app:app --host 0.0.0.0 --port 8001
```

## Troubleshooting

### Common Issues

1. **"ModuleNotFoundError: No module named 'transcription'"**
   - Ensure you're running from the correct directory
   - Install dependencies: `pip install -r requirements.txt`

2. **YouTube API Rate Limiting**
   - YouTube may block requests from certain IPs
   - Try different videos or implement request throttling
   - Consider using a proxy service

3. **ngrok Connection Issues**
   - Verify ngrok authentication: `ngrok config check`
   - Check if port 8000 is available: `lsof -i:8000`
   - Try a different port: `ngrok http 8001`

4. **Docker Build Issues**
   - Ensure Docker is running: `docker --version`
   - Check you're in the correct directory
   - Try rebuilding: `docker build --no-cache -t youtube-transcriber .`

5. **Transcript Not Available**
   - Some videos have transcripts disabled
   - Try videos with confirmed transcript availability
   - Check if the video is publicly accessible

### Port Conflicts

If you encounter port conflicts:

- **Port 8000**: Default transcript service port
- **Port 8001**: Alternative port option
- **Port 3000**: ContentAgent main application
- **Port 5432**: PostgreSQL database
- **Port 5050**: pgAdmin

### Logs and Debugging

Enable debug logging:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --log-level debug
```

View Docker logs:

```bash
docker logs youtube-transcriber
```

## Development

### Project Structure

```
transcribe_yt/
├── app.py              # FastAPI application
├── transcription.py    # Core transcript logic
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── pyproject.toml     # Project metadata
├── uv.lock           # Dependency lock file
└── README.md         # This file
```

### Adding Features

1. **New API endpoints**: Add routes in `app.py`
2. **Transcript processing**: Modify functions in `transcription.py`
3. **Dependencies**: Update `requirements.txt`

### Testing

Test the service locally:

```bash
# Health check
curl http://localhost:8000/

# Transcript extraction
curl "http://localhost:8000/transcribe?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## License

This project is licensed under IVRSCHOOL for private usage. For commercial usage, you msut take permission or approval from the owner via email at ivrschool.ai@gmail.com. 

## Support

For issues and questions:
- Check the troubleshooting section above
- Review the API documentation at `/docs`
- Check YouTube video accessibility and transcript availability
