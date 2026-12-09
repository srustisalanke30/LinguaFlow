
# LinguaFlow – Multilingual Speech-to-Text Application

LinguaFlow is an AI-powered web application that converts spoken language into editable text using Faster Whisper. It supports English, Hindi and mixed-language speech through near-real-time audio transcription.

## Live Demo

https://linguaflow-1mxx.onrender.com

## GitHub Repository

https://github.com/srustisalanke30/LinguaFlow

## Key Features

- Near-real-time multilingual speech transcription
- Automatic language detection
- Browser-based microphone recording
- Editable transcripts
- Save, retrieve, update and delete transcripts
- Search transcription history
- Download transcripts as UTF-8 TXT files
- Live word and character counters
- Network connectivity monitoring
- Automated backend and API tests
- Cloud deployment using Render

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| AI Model | Faster Whisper (Tiny) |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| API | REST API |
| Audio Recording | MediaRecorder API |
| Testing | Python unittest |
| Version Control | Git and GitHub |
| Production Server | Gunicorn |
| Cloud Hosting | Render |

## System Architecture

```mermaid
flowchart TD
    A[User Microphone] --> B[Browser MediaRecorder API]
    B --> C[Audio Chunks]
    C --> D[Flask REST API]
    D --> E[Faster Whisper Model]
    E --> F[Transcribed Text]
    F --> G[Frontend Dashboard]
    G --> H[SQLAlchemy ORM]
    H --> I[SQLite Database]
    G --> J[TXT Download]
```

## How It Works

1. The user grants microphone access and starts recording.
2. The browser captures speech in short audio chunks.
3. Audio chunks are sent sequentially to the Flask backend.
4. Faster Whisper processes the audio and detects the spoken language.
5. The generated text is returned to the frontend.
6. Users can edit, save, search or download their transcripts.

## Installation and Local Execution

### Clone the Repository

```bash
git clone https://github.com/srustisalanke30/LinguaFlow.git
cd LinguaFlow
```

### Create a Virtual Environment

```powershell
python -m venv .venv
```

### Install Dependencies

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Run the Application

```powershell
.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application homepage |
| POST | /api/transcribe | Convert audio into text |
| GET | /api/history | Retrieve saved transcripts |
| POST | /api/history | Save a transcript |
| PUT | /api/history/{id} | Update a transcript |
| DELETE | /api/history/{id} | Delete a transcript |

## Automated Testing

The project includes automated backend tests using Python's unittest framework and Flask's test client.

Test coverage includes:

- Homepage availability
- Missing audio validation
- Empty transcript validation
- Transcript retrieval
- Database CRUD operations

Run tests using:

```powershell
.venv\Scripts\python.exe -m unittest discover -v
```

## GitHub Development Workflow

The project uses feature branches, commits and pull requests to manage incremental development.

| Pull Request | Contribution |
|---|---|
| PR #1 | Transcript download functionality |
| PR #2 | Live word and character counters |
| PR #3 | Recording error handling |
| PR #4 | Automated API and CRUD tests |
| PR #5 | Render cloud deployment configuration |

## Cloud Deployment

The application is deployed on Render using Gunicorn.

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
gunicorn app:app --workers 1 --timeout 180 --bind 0.0.0.0:$PORT
```

Environment variables:

- PYTHON_VERSION=3.11.11
- WHISPER_MODEL=tiny

PostgreSQL can be configured through the DATABASE_URL environment variable for persistent database storage.

## Challenges Addressed

- Windows temporary audio file permission errors
- Audio processing and transcription failures
- Multilingual speech recognition
- Asynchronous audio processing
- Network interruption handling
- Cloud deployment configuration
- Database integration

## Known Limitations

- The application uses short audio batches rather than continuous streaming.
- Mixed-language transcription accuracy may vary.
- Words at audio chunk boundaries may be lost.
- Initial model loading may increase response time.
- Free cloud hosting has limited CPU and memory.
- SQLite data may be lost after cloud restarts or redeployment.
- The current demo does not include user authentication.
- Public users may access shared transcript history. Do not store sensitive information.

## Future Enhancements

- User authentication and authorization
- Persistent PostgreSQL database
- Continuous streaming transcription
- Speaker identification
- AI-powered transcript summarization
- PDF and DOCX export
- Improved multilingual recognition

## Developer

Srusti Salanke

GitHub: https://github.com/srustisalanke30

Developed as an AI-assisted full-stack project using Python, Flask, Faster Whisper and modern web technologies.
