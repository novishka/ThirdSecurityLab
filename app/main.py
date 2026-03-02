from fastapi import FastAPI
from app.controllers import auth_router
import uvicorn


def create_app() -> FastAPI:
    app = FastAPI(title="Auth Server")
    app.include_router(auth_router)
    return app


app = create_app()


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=5000, log_level="debug", reload=True)
