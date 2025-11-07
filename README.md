# Video Analyzer API

A FastAPI-based video analysis service that uses YOLOv8 (Ultralytics) for real-time object detection in uploaded videos. The API processes videos frame by frame, extracts object detections, and saves individual frames for further analysis.

## Features

- 📹 **Video Upload & Processing**: Accept video files via REST API
- 🤖 **Object Detection**: Powered by YOLOv8 (nano model) for fast and accurate object detection
- 🖼️ **Frame Extraction**: Automatically extracts and saves individual frames from processed videos
- 📊 **Detection Results**: Returns detailed detection data including:
  - Frame number
  - Object class/type
  - Confidence score
  - Bounding box coordinates (x1, y1, x2, y2)
- 🚀 **FastAPI Framework**: Modern, async-ready API with automatic documentation

## Technology Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **YOLOv8 (Ultralytics)**: State-of-the-art object detection model
- **OpenCV (cv2)**: Video processing and frame extraction
- **NumPy**: Numerical operations
- **Uvicorn**: ASGI server for FastAPI
- **LAP**: Linear assignment problem solver (for tracking)
- **Supervision**: Detection utilities

## Project Structure

```
video-analyzer-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application and endpoints
│   ├── video_processor.py   # Video processing logic with YOLOv8
│   └── utils.py             # Utility functions (placeholder)
├── output/
│   ├── frames/              # Extracted video frames
│   └── results/             # Analysis results
├── videos/                  # Uploaded video files
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd video-analyzer-api
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. The YOLOv8 model (`yolov8n.pt`) will be automatically downloaded on first run.

## API Endpoints

### GET `/`
Health check endpoint.

**Response:**
```json
{
  "msg": "Video Analyzer API Running ✅"
}
```

### POST `/analyze`
Upload and analyze a video file.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `file` (video file)

**Response:**
```json
{
  "frames_processed": 150,
  "detections_found": 450,
  "detections": [
    {
      "frame": 0,
      "class": "person",
      "confidence": 0.95,
      "bbox": [100.5, 200.3, 300.2, 500.1]
    },
    ...
  ]
}
```

**Note:** Only the first 20 detections are returned in the response. All frames are saved to `output/frames/`.


## Usage

### Running the API

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Example: Upload Video via cURL

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@path/to/your/video.mp4"
```

### Example: Upload Video via Python

```python
import requests

url = "http://localhost:8000/analyze"
files = {"file": open("path/to/video.mp4", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

### Example: Testing with Postman

1. **Start the API server** (if not already running):
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Open Postman** and create a new request:
   - **Method**: Select `POST` from the dropdown
   - **URL**: Enter `http://localhost:8000/analyze`

3. **Configure the request body**:
   - Go to the **Body** tab
   - Select **form-data** option
   - Add a new key:
     - **Key**: `file` (make sure the type dropdown next to the key says "File")
     - **Value**: Click "Select Files" and choose your video file (e.g., `.mp4`, `.avi`, `.mov`)

4. **Send the request**:
   - Click the **Send** button
   - Wait for the video to be processed (this may take a moment depending on video length)
   - View the JSON response containing detection results

**Note**: Make sure your API server is running before sending the request. Processing time depends on video length and may take several seconds to minutes.

#### Troubleshooting Postman Issues (422 Unprocessable Entity)

If you get a `422 Unprocessable Entity` error or `"Field required"` for the `file` field:

**Common Issues:**

1. **Empty or Wrong Key Name**: Make sure the key field in Postman is exactly `file` (not blank, not "file1", etc.)
   - In the Body tab → form-data section, the Key column must contain: `file`

2. **Wrong Type**: The type dropdown next to the key must say **"File"** (not "Text")
   - Click the dropdown and select "File" if it shows "Text"

3. **Wrong Body Type**: Must use **form-data** (not "raw" or "x-www-form-urlencoded")

4. **Content-Type Header**: Do NOT manually set the `Content-Type` header
   - Let Postman set it automatically
   - Remove any manually added `Content-Type` headers from the Headers tab

5. **File Not Selected**: Make sure you actually selected a file by clicking "Select Files"

**Quick Fix Checklist:**
- ✅ Key: `file` (exact spelling)
- ✅ Type: `File` (from dropdown)
- ✅ Body type: `form-data`
- ✅ File actually selected
- ✅ No manual `Content-Type` header

**Visual Guide for Postman:**
```
Body Tab → form-data:
┌─────────┬──────────┬──────────────────┐
│ Key     │ Type     │ Value            │
├─────────┼──────────┼──────────────────┤
│ file    │ File ▼   │ [Select Files]   │
└─────────┴──────────┴──────────────────┘
           ↑
    Must say "File" here!
```

**Alternative Testing Method**: The easiest way to test is using Swagger UI at `http://localhost:8000/docs` - it handles file uploads automatically and doesn't require manual configuration!

## Dependencies

- `fastapi`: Web framework
- `uvicorn`: ASGI server
- `ultralytics`: YOLOv8 model
- `opencv-python`: Video processing
- `numpy`: Numerical operations
- `lap`: Linear assignment problem solver
- `supervision`: Detection utilities
- `python-multipart`: File upload support

## Output

- **Frames**: Extracted frames are saved to `output/frames/frame_{frame_id}.jpg`
- **Detection Results**: JSON response with detection data for each frame

## Notes

- The current implementation uses YOLOv8 nano model (`yolov8n.pt`) for speed. You can switch to larger models (s, m, l, x) for better accuracy at the cost of processing speed.
- Videos are processed frame by frame, which may take time for longer videos.
- The `utils.py` file is currently a placeholder for future utility functions (frame extraction, tracking, etc.).

## Future Enhancements

- [ ] Object tracking across frames
- [ ] Support for multiple video formats
- [ ] Batch processing
- [ ] Streaming video support
- [ ] Custom model fine-tuning
- [ ] Detection filtering and analytics
- [ ] Video annotation export

## License

[Add your license here]

## Author

[Add your name/contact information here]

