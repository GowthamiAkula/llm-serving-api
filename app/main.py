from fastapi import FastAPI, Header, HTTPException
from fastapi.concurrency import run_in_threadpool
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os
from app.model import generate_text

# Load environment variables
load_dotenv()

app = FastAPI(title="LLM Serving API", version="1.0.0")

# Load API key
API_KEY = os.getenv("API_KEY")


# -----------------------
# Health Endpoint (Public)
# -----------------------
@app.get("/health")
async def health():
    return {"status": "ok"}


# -----------------------
# Request Schema
# -----------------------
class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=1000)
    max_new_tokens: int = Field(50, ge=1, le=200)
    temperature: float = Field(1.0, ge=0.1, le=2.0)


# -----------------------
# API Key Verification
# -----------------------
def verify_api_key(x_api_key: str):
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key not configured on server"
        )

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )


# -----------------------
# Protected Generate Endpoint
# -----------------------
@app.post("/generate")
async def generate(
    request: GenerateRequest,
    x_api_key: str = Header(...)
):
    # Validate API key
    verify_api_key(x_api_key)

    try:
        # Run blocking ML task in threadpool
        output = await run_in_threadpool(
            generate_text,
            request.prompt,
            request.max_new_tokens,
            request.temperature
        )

        return {
            "prompt": request.prompt,
            "generated_text": output,
            "max_new_tokens": request.max_new_tokens,
            "temperature": request.temperature,
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Inference error: {str(e)}"
        )