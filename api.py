import hashlib
import hmac
import secrets

from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, StrictInt
from starlette.requests import Request

from backend import (
    generate_report,
    load_chat_session,
    send_chat_message,
    start_chat_session,
)
from db import get_api_session_token_hash, save_api_session_token_hash


app = FastAPI(title="INTERVIEWACE API")
session_bearer = HTTPBearer(auto_error=False)


class ChatRequest(BaseModel):
    message: str = ""
    session_id: int | None = None
    mode: str = "Technical"


class ReportRequest(BaseModel):
    session_id: StrictInt | None = None
    overall_score: StrictInt | None = None
    feedback: str = ""
    strengths: str = ""
    improvements: str = ""


def _hash_session_token(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def _issue_session_token(session_id):
    token = secrets.token_urlsafe(32)
    save_api_session_token_hash(session_id, _hash_session_token(token))
    return token


def _read_optional_bearer_token(authorization):
    if authorization is None:
        return None

    scheme, separator, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not separator or not token.strip():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A valid bearer token is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token.strip()


def _require_session_access(session_id, token):
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A bearer token is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        stored_token_hash = get_api_session_token_hash(session_id)
    except ValueError:
        stored_token_hash = None

    provided_token_hash = _hash_session_token(token)
    if stored_token_hash is None or not hmac.compare_digest(
        stored_token_hash,
        provided_token_hash,
    ):
        raise HTTPException(status_code=404, detail="Session not found")


@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(
    request: Request,
    error: RequestValidationError,
):
    if request.url.path == "/reports":
        return JSONResponse(
            status_code=400,
            content={"detail": "Invalid report data"},
        )
    return await request_validation_exception_handler(request, error)


@app.get("/health")
def health():
    """Return a simple service health response."""
    return {"status": "ok"}


@app.post("/chat")
def chat(
    request: ChatRequest | None = None,
    authorization: str | None = Header(
        default=None,
        description=(
            "Optional for a new session. Required as 'Bearer <token>' "
            "when session_id is provided."
        ),
    ),
):
    """Send a chat message through the existing backend."""
    if request is None or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message must contain text.")

    try:
        token = _read_optional_bearer_token(authorization)
        if request.session_id is None:
            session_id = start_chat_session(request.mode)
            response = send_chat_message(
                request.message,
                session_id=session_id,
                mode=request.mode,
            )
            response["access_token"] = _issue_session_token(session_id)
            return response

        _require_session_access(request.session_id, token)
        return send_chat_message(
            request.message,
            session_id=request.session_id,
            mode=request.mode,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/reports", status_code=status.HTTP_201_CREATED)
def create_report(
    request: ReportRequest | None = None,
    credentials: HTTPAuthorizationCredentials | None = Depends(session_bearer),
):
    """Create a report through the existing backend."""
    if (
        request is None
        or type(request.session_id) is not int
        or request.session_id < 1
        or type(request.overall_score) is not int
        or not 1 <= request.overall_score <= 10
        or not request.feedback.strip()
        or not request.strengths.strip()
        or not request.improvements.strip()
    ):
        raise HTTPException(status_code=400, detail="Invalid report data")

    try:
        _require_session_access(
            request.session_id,
            credentials.credentials if credentials is not None else None,
        )
        report_id = generate_report(
            request.session_id,
            request.overall_score,
            request.strengths,
            request.improvements,
            request.feedback,
        )
    except ValueError as error:
        if str(error) == "Interview session was not found.":
            raise HTTPException(status_code=404, detail="Session not found") from error
        raise HTTPException(status_code=400, detail="Invalid report data") from error

    return {"success": True, "report_id": report_id}


@app.get("/sessions/{session_id}")
def get_session(
    session_id: int,
    credentials: HTTPAuthorizationCredentials | None = Depends(session_bearer),
):
    """Return one session and its messages through the existing backend."""
    _require_session_access(
        session_id,
        credentials.credentials if credentials is not None else None,
    )
    try:
        return load_chat_session(session_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail="Session not found") from error
