from fastapi import FastAPI, HTTPException, status
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, StrictInt
from starlette.requests import Request

from backend import generate_report, load_chat_session, send_chat_message


app = FastAPI(title="INTERVIEWACE API")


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
def chat(request: ChatRequest | None = None):
    """Send a chat message through the existing backend."""
    if request is None or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message must contain text.")

    try:
        return send_chat_message(
            request.message,
            session_id=request.session_id,
            mode=request.mode,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.post("/reports", status_code=status.HTTP_201_CREATED)
def create_report(request: ReportRequest | None = None):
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
def get_session(session_id: int):
    """Return one session and its messages through the existing backend."""
    try:
        return load_chat_session(session_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail="Session not found") from error
