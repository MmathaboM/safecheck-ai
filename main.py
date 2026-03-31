"""
SafeCheck AI - Main Application Entry Point
==========================================
Run with: uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.routes import analysis, health, feedback
from app.config import settings
import uvicorn

# ── App Setup ────────────────────────────────────────────────────────────────

app = FastAPI(
    title="SafeCheck AI",
    description="""
    🛡️ SafeCheck AI - Scam & Phishing Detection API
    
    Detects:
    - Scam messages (SMS, email, chat)
    - Phishing links
    - Fake job / interview offers
    - Human trafficking recruitment patterns
    - Social engineering attacks
    
    Built for South Africa 🇿🇦
    """,
    version="1.0.0",
    contact={
        "name": "SafeCheck AI",
        "email": "support@safecheck.ai"
    }
)

# ── CORS (allows frontend / apps to call this API) ───────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # In production: lock to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────────────

app.include_router(health.router,    tags=["Health"])
app.include_router(analysis.router,  prefix="/api/v1", tags=["Analysis"])
app.include_router(feedback.router,  prefix="/api/v1", tags=["Feedback"])

# ── Root ──────────────────────────────────────────────────────────────────────

@app.get("/", include_in_schema=False)
def root():
    return {
        "name": "SafeCheck AI",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "health": "/health"
    }

# ── Run directly ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
