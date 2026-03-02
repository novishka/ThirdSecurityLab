import time
import hashlib
from typing import Tuple, Optional

USERS = {
    "admin": hashlib.sha256(b"passwor").hexdigest()
}

FAILED_ATTEMPTS: dict[str, Tuple[int, float]] = {}
MAX_ATTEMPTS = 3
BLOCK_SECONDS = 60


def is_blocked(key: str) -> bool:
    fails, until = FAILED_ATTEMPTS.get(key, (0, 0))
    return fails >= MAX_ATTEMPTS and time.time() < until


def register_fail(key: str) -> None:
    fails, _ = FAILED_ATTEMPTS.get(key, (0, 0))
    fails += 1
    if fails >= MAX_ATTEMPTS:
        until = time.time() + BLOCK_SECONDS
    else:
        until = 0
    FAILED_ATTEMPTS[key] = (fails, until)


def reset_fail(key: str) -> None:
    FAILED_ATTEMPTS.pop(key, None)


def verify_credentials(username: str, password: str) -> bool:
    stored_hash = USERS.get(username)
    pwd_hash = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return bool(stored_hash and stored_hash == pwd_hash)
