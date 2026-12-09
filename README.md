# LinguaFlow
A Flask speech-to-text workspace using multilingual Whisper and SQLAlchemy. The browser records independent five-second audio clips and sends them sequentially to the server. This is near-real-time batch recognition, not continuous streaming. Mixed-language accuracy varies, and words at chunk boundaries may be lost.

## Run locally (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```
Open http://localhost:5000 and allow microphone access. The first transcription downloads the Whisper tiny model. SQLite is used by default; set DATABASE_URL to a PostgreSQL connection string to use PostgreSQL.

## Deploy
Use a Python host with HTTPS, persistent PostgreSQL and sufficient CPU/RAM for Whisper. Build: `pip install -r requirements.txt`. Start: `gunicorn --workers 1 --threads 4 --timeout 180 app:app`. Set DATABASE_URL in host environment settings. Do not commit credentials. Free hosting may not have sufficient resources. The demo has no authentication; do not store sensitive speech or expose it as a production service.

## Manual verification
Record English, Hindi and mixed speech; check latency and accuracy. Save, search, edit, refresh and delete a transcript. Check microphone denial and network failures. These checks must be performed before claiming successful deployment.
