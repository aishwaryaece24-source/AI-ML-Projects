# DeepShield

Multimodal deepfake detection using visual AI, audio AI, and a fusion engine.

## Features

- Visual video-frame analysis with EfficientNet
- Audio analysis with Wav2Vec2
- Visual/audio score fusion
- FastAPI backend
- React frontend dashboard
- Health endpoint that reports whether both trained models are ready

## Tech stack

- Frontend: React, Axios, CSS
- Backend: FastAPI, PyTorch, OpenCV, Transformers, librosa, FFmpeg
- Models: EfficientNet-B0 and Wav2Vec2

## Backend setup

From the repository root:

```bash
cd backend
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

The trained model files are not included in this repository. Place the files below in `Deep-Shield/models/`:

- `best_model.pth` — EfficientNet visual model weights
- `best_audio_model.pth` — Wav2Vec2 audio classifier weights

Alternatively, set `DEEPSHIELD_MODEL_DIR`, `DEEPSHIELD_VISUAL_MODEL`, and `DEEPSHIELD_AUDIO_MODEL` to the appropriate paths. The API starts in a degraded state when weights are missing; `GET /health` reports readiness and `POST /analyze` returns HTTP 503 until both models are available.

Start the API from the `backend` directory:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Frontend setup

In another terminal:

```bash
cd frontend/web-app
npm install
npm start
```

The frontend defaults to `http://localhost:8000` for the API. To use another backend URL, set `REACT_APP_API_URL` before starting/building the frontend.

## Important

This repository contains application code, not the trained model weights or a validated deepfake-detection dataset. Do not present predictions as proof that a video is authentic; model performance must be evaluated on representative, independently labelled data before real-world use.
