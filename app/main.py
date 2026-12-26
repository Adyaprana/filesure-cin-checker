"""Serve the UI and API from the same FastAPI application."""
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.constants.limits import MAX_BODY_BYTES, MAX_IDENTIFIERS, MAX_IDENTIFIER_LENGTH
from app.routers.validation import router

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


class BodyLimitMiddleware:
    """Bound actual incoming bytes before FastAPI parses JSON.

    Content-Length is an early optimization, not the security boundary.
    Replays the bounded body exactly once downstream.
    """
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "POST" or scope["path"].rstrip("/") != "/api/v1/validate":
            await self.app(scope, receive, send)
            return
        async def reject():
            response = JSONResponse(status_code=413, content={"detail": "Request exceeds the 512 KiB body limit."})
            await response(scope, receive, send)
        for key, value in scope.get("headers", []):
            if key.lower() == b"content-length":
                try:
                    if int(value) > MAX_BODY_BYTES:
                        await reject()
                        return
                except ValueError:
                    pass
        body = bytearray()
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            if len(body) + len(chunk) > MAX_BODY_BYTES:
                await reject()
                return
            body.extend(chunk)
            if not message.get("more_body", False):
                break
        sent = False

        async def replay():
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": bytes(body), "more_body": False}
            return await receive()

        await self.app(scope, replay, send)


app = FastAPI(
    title="CIN & LLPIN Checker",
    version="1.0.0",
    description="Offline format and field validation for Indian company and LLP identifiers. "
                "Does not verify registration with MCA.",
)
app.add_middleware(BodyLimitMiddleware)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.include_router(router)


@app.exception_handler(RequestValidationError)
async def request_error(_request: Request, _exc: RequestValidationError):
    # Do not echo raw payload, excerpts, or Pydantic inputs into errors.
    return JSONResponse(status_code=422, content={
        "detail": f"Provide a JSON object with an identifiers array containing 1–{MAX_IDENTIFIERS} strings, "
                  f"at least one nonblank entry, and at most {MAX_IDENTIFIER_LENGTH} characters per entry."
    })


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health", tags=["Service"])
def health():
    return {"status": "ok"}


@app.middleware("http")
async def response_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    if request.url.path.rstrip("/") == "/api/v1/validate":
        response.headers["Cache-Control"] = "no-store"
    if request.url.path == "/" or request.url.path.startswith("/static/"):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; "
            "img-src 'self' data:; connect-src 'self'; base-uri 'none'; "
            "frame-ancestors 'none'; form-action 'self'"
        )
    return response
