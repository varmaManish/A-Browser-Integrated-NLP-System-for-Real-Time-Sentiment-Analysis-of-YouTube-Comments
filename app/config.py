import os
from dotenv import load_dotenv

load_dotenv()

# ── Flask ──────────────────────────────────────────────
FLASK_HOST = os.getenv("FLASK_HOST", "127.0.0.1")
FLASK_PORT = int(os.getenv("FLASK_PORT", 5005))
FLASK_DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"

# ── ML Model Paths ─────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ML_DIR     = os.path.join(BASE_DIR, "ml")
MODEL_PATH      = os.path.join(ML_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(ML_DIR, "vectorizer.pkl")

# ── YouTube API ────────────────────────────────────────
# Set this in your .env file — never hardcode the key!
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")

# ── Analysis Settings ──────────────────────────────────
MAX_COMMENTS_TO_FETCH  = int(os.getenv("MAX_COMMENTS_TO_FETCH", 500))
TOP_COMMENTS_TO_SHOW   = int(os.getenv("TOP_COMMENTS_TO_SHOW", 25))
WORDCLOUD_MAX_WORDS    = int(os.getenv("WORDCLOUD_MAX_WORDS", 150))
CONFIDENCE_THRESHOLD   = float(os.getenv("CONFIDENCE_THRESHOLD", 0.0))  # filter low-confidence preds if needed

# ── CORS ───────────────────────────────────────────────
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost,http://127.0.0.1").split(",")