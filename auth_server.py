"""Legacy entry point kept for compatibility."""

from app.main import app


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=5000, log_level="debug", reload=True)
