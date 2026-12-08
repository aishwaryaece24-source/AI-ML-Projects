"""DeepShield FastAPI server for multimodal deepfake analysis."""

import os
import shutil
import tempfile
import time
import uuid
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

try:
    from .visual_analyzer import VisualAnalyzer
    from .audio_analyzer import AudioAnalyzer
    from .fusion import fuse_results
except ImportError:
    from visual_analyzer import VisualAnalyzer
    from audio_analyzer import AudioAnalyzer
    from fusion import fuse_results


PROJECT_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(os.getenv("DEEPSHIELD_MODEL_DIR", PROJECT_DIR / "models"))
VISUAL_MODEL_PATH = Path(os.getenv("DEEPSHIELD_VISUAL_MODEL", MODEL_DIR / "best_model.pth"))
AUDIO_MODEL_PATH = Path(os.getenv("DEEPSHIELD_AUDIO_MODEL", MODEL_DIR / "best_audio_model.pth"))
TEMP_DIR = Path(os.getenv("DEEPSHIELD_TEMP_DIR", PROJECT_DIR / "temp"))
TEMP_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="DeepShield API",
    description="Deepfake detection using visual and audio models",
    version="1.0.1",
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv("DEEPSHIELD_ALLOWED_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

visual = None
audio = None
model_load_error = None


@app.on_event("startup")
async def startup():
    """Load trained weights when present; keep API available for health diagnostics."""
    global visual, audio, model_load_error

    missing = [
        str(path)
        for path in (VISUAL_MODEL_PATH, AUDIO_MODEL_PATH)
        if not path.is_file()
    ]
    if missing:
        model_load_error = "Missing trained model file(s): " + ", ".join(missing)
        print(f"DeepShield is not inference-ready: {model_load_error}")
        return

    try:
        visual = VisualAnalyzer(str(VISUAL_MODEL_PATH))
        audio = AudioAnalyzer(str(AUDIO_MODEL_PATH))
        model_load_error = None
        print("DeepShield models loaded successfully.")
    except Exception as exc:
        visual = None
        audio = None
        model_load_error = f"Model loading failed: {exc}"
        print(model_load_error)


@app.get("/")
def root():
    ready = visual is not None and audio is not None
    return {
        "message": "DeepShield API",
        "status": "ready" if ready else "degraded",
        "models_loaded": {"visual": visual is not None, "audio": audio is not None},
    }


@app.get("/health")
def health():
    ready = visual is not None and audio is not None
    return {
        "status": "healthy" if ready else "degraded",
        "ready": ready,
        "models_loaded": {"visual": visual is not None, "audio": audio is not None},
        "error": model_load_error,
    }


@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    if visual is None or audio is None:
        raise HTTPException(
            status_code=503,
            detail=model_load_error or "Trained visual and audio models are not loaded.",
        )

    original_filename = Path(file.filename or "upload.mp4").name
    allowed_extensions = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
    suffix = Path(original_filename).suffix.lower()
    if suffix not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(sorted(allowed_extensions))}",
        )

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", suffix=suffix, prefix=f"{uuid.uuid4().hex}_",
            dir=TEMP_DIR, delete=False
        ) as temp_file:
            temp_path = Path(temp_file.name)
            shutil.copyfileobj(file.file, temp_file)

        start = time.time()
        visual_result = visual.analyze(str(temp_path))
        audio_result = audio.analyze(str(temp_path))
        final = fuse_results(visual_result, audio_result)
        final["processing_time_sec"] = round(time.time() - start, 2)
        final["filename"] = original_filename
        return JSONResponse(final)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {exc}") from exc
    finally:
        await file.close()
        if temp_path and temp_path.exists():
            temp_path.unlink(missing_ok=True)
