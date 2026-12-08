import { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const API = (process.env.REACT_APP_API_URL || "http://localhost:8000").replace(/\/$/, "");

  const handleFileSubmit = async () => {
    if (!file || loading) return;

    setLoading(true);
    setResult(null);
    setError(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(`${API}/analyze`, formData);
      setResult(response.data);
    } catch (err) {
      setError(
        err?.response?.data?.detail ||
        "Upload failed. Check that the DeepShield backend is running and its trained model files are installed."
      );
    } finally {
      setLoading(false);
    }
  };

  const isReal = result?.final_verdict === "REAL";

  return (
    <div>
      <header className="header">
        <div className="header-icon">D</div>
        <div>
          <div style={{ fontWeight: 700, fontSize: 22 }}>DeepShield</div>
          <div style={{ fontSize: 12, color: "#94a3b8" }}>
            Multimodal Deepfake Detection
          </div>
        </div>
      </header>

      <main className="main">
        <h2 className="page-title">Is this video real?</h2>
        <p className="page-sub">
          Upload a video for visual and audio deepfake analysis.
        </p>

        <div className="ai-badges">
          <span>🎥 Visual AI</span>
          <span>🎙 Audio AI</span>
          <span>🧠 Fusion Engine</span>
        </div>

        <div className="upload-box">
          <input
            id="file-input"
            type="file"
            accept="video/mp4,video/quicktime,video/x-msvideo,video/x-matroska,video/webm"
            onChange={(event) => {
              setFile(event.target.files?.[0] || null);
              setResult(null);
              setError(null);
            }}
          />
          <p>{file ? file.name : "Choose a video file (MP4, MOV, AVI, MKV, WEBM)"}</p>
          <button
            className="btn-analyze"
            onClick={handleFileSubmit}
            disabled={!file || loading}
          >
            {loading ? "Analyzing..." : "Analyze Video"}
          </button>
        </div>

        {loading && (
          <div className="spinner-wrap">
            <div className="spinner" />
            <h4>DeepShield AI analysis running...</h4>
          </div>
        )}

        {error && (
          <div role="alert" style={{
            background: "#fee2e2",
            color: "#991b1b",
            padding: 15,
            borderRadius: 12,
            marginTop: 20
          }}>
            {error}
          </div>
        )}

        {result && (
          <div className={isReal ? "result-real" : "result-fake"}>
            <div style={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center"
            }}>
              <div>
                <div className={isReal ? "verdict-real" : "verdict-fake"}>
                  {result.final_verdict}
                </div>
                <div className={isReal ? "confidence-real" : "confidence-fake"}>
                  {result.final_confidence}% confidence
                </div>
              </div>
              <div style={{ fontSize: 50 }}>{isReal ? "✅" : "⚠️"}</div>
            </div>

            <div className="scores">
              {[
                ["🎥 Visual AI", result.visual],
                ["🎙 Audio AI", result.audio]
              ].map(([label, model]) => (
                <div className="score-card" key={label}>
                  <div className="score-label">{label}</div>
                  <div className="score-value">{model?.confidence ?? 0}%</div>
                  <div className="score-bar-bg">
                    <div
                      className="score-bar-visual"
                      style={{ width: `${model?.confidence ?? 0}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>

            <p style={{ marginTop: 20 }}>
              File: {result.filename} · Processing time: {result.processing_time_sec}s
            </p>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
