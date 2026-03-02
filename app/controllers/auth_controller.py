from fastapi import APIRouter, Request, Query, HTTPException
from fastapi.responses import PlainTextResponse
from app.services import auth_service
import asyncio

router = APIRouter()


@router.get("/vulnerabilities/brute/", response_class=PlainTextResponse)
async def login(
    request: Request,
    Login: str | None = Query(None),
    username: str = Query(""),
    password: str = Query(""),
) -> str:
    if Login != "Login":
        raise HTTPException(status_code=400, detail="Bad request.")

    client_ip = request.client.host if request.client else ""
    key = f"{client_ip}:{username}"

    # emulate delay
    await asyncio.sleep(5)

    if auth_service.is_blocked(key):
        return "\nUsername and/or password incorrect."

    if auth_service.verify_credentials(username, password):
        auth_service.reset_fail(key)
        return f"Welcome to the protected area {username}"
    else:
        auth_service.register_fail(key)
        return "\nUsername and/or password incorrect."
