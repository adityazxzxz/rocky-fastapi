from fastapi import FastAPI
from fastapi.responses import JSONResponse

from .models import ChatRequest
from .openclaw import ask_openclaw

app = FastAPI(
    title="Rocky API",
    description="REST API untuk berkomunikasi dengan OpenClaw",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "service": "Rocky API",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/rocky/chat")
def chat(req: ChatRequest):
    result = ask_openclaw(req.message)

    if not result["success"]:
        return JSONResponse(
            status_code=500,
            content=result,
        )

    return result
