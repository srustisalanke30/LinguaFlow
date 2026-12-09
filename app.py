import os, tempfile, threading
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)
url = os.getenv('DATABASE_URL', 'sqlite:///transcripts.db')
if url.startswith('postgres://'): url = url.replace('postgres://', 'postgresql://', 1)
app.config.update(SQLALCHEMY_DATABASE_URI=url, MAX_CONTENT_LENGTH=10*1024*1024)
db = SQLAlchemy(app)
class Transcript(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    text = db.Column(db.Text, nullable=False)
    created = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    def serialize(self):
        return dict(id=self.id,title=self.title,text=self.text,created=self.created.isoformat())
with app.app_context(): db.create_all()
model = None
lock = threading.Lock()
@app.get('/')
def home(): return render_template('index.html')

@app.post('/api/transcribe')
def transcribe():
    global model
    from io import BytesIO

    audio = request.files.get('audio')

    if not audio:
        return jsonify(error='Audio is required'), 400

    try:
        audio_buffer = BytesIO(audio.read())

        with lock:
            if model is None:
                from faster_whisper import WhisperModel

                model = WhisperModel(
                    os.getenv('WHISPER_MODEL', 'tiny'),
                    device='cpu',
                    compute_type='int8'
                )

            segments, info = model.transcribe(
                audio_buffer,
                beam_size=1,
                vad_filter=True
            )

            result = ' '.join(
                s.text.strip() for s in segments
            )

        return jsonify(
            text=result,
            language=info.language
        )

    except Exception:
        app.logger.exception('Transcription failed')
        return jsonify(error='Transcription failed. Check server logs.'), 500
@app.route('/api/history', methods=['GET','POST'])
def history():
    if request.method=='GET': return jsonify([r.serialize() for r in Transcript.query.order_by(Transcript.id.desc()).all()])
    data=request.get_json(silent=True) or {}
    text=str(data.get('text','')).strip()
    if not text: return jsonify(error='Transcript cannot be empty'),400
    row=Transcript(title=str(data.get('title') or 'Untitled')[:120],text=text)
    db.session.add(row); db.session.commit(); return jsonify(row.serialize()),201
@app.route('/api/history/<int:id>',methods=['PUT','DELETE'])
def change(id):
    row=db.get_or_404(Transcript,id)
    if request.method=='DELETE': db.session.delete(row); db.session.commit(); return '',204
    data=request.get_json(silent=True) or {}
    text=str(data.get('text','')).strip()
    if not text: return jsonify(error='Transcript cannot be empty'),400
    row.title=str(data.get('title') or 'Untitled')[:120]; row.text=text
    db.session.commit(); return jsonify(row.serialize())
if __name__=='__main__': app.run(port=5000)
