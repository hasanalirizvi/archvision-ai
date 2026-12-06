import base64
import os
from io import BytesIO
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image
import anthropic
from dotenv import load_dotenv

from analyzer import build_architectural_prompt, parse_analysis_response

load_dotenv()

app = FastAPI(
    title="ArchVision AI",
    description="Open-source architectural render & spatial audit tool powered by Claude Vision.",
    version="1.0.0",
)

if os.path.isdir("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


def encode_image_to_base64(file_bytes: bytes) -> tuple[str, str]:
    img = Image.open(BytesIO(file_bytes))
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.thumbnail((1600, 1600))
    buffer = BytesIO()
    img.save(buffer, format="JPEG", quality=88)
    encoded = base64.standard_b64encode(buffer.getvalue()).decode("utf-8")
    return encoded, "image/jpeg"


@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    index_path = os.path.join("static", "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>ArchVision AI API Running</h1><p>Visit /docs for Swagger UI.</p>"


@app.post("/api/analyze")
async def analyze_render(
    image: UploadFile = File(...),
    mode: str = Form("boq"),
    area_sqft: float | None = Form(None),
    api_key: str | None = Form(None),
):
    resolved_key = api_key or os.getenv("ANTHROPIC_API_KEY")
    if not resolved_key:
        raise HTTPException(status_code=400, detail="Anthropic API key is required.")

    raw_bytes = await image.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Empty image uploaded.")

    b64_data, media_type = encode_image_to_base64(raw_bytes)
    prompt_text = build_architectural_prompt(analysis_mode=mode, room_area_sqft=area_sqft)
    model_name = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")

    client = anthropic.Anthropic(api_key=resolved_key)
    message = client.messages.create(
        model=model_name,
        max_tokens=int(os.getenv("MAX_TOKENS", "4096")),
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": b64_data,
                        },
                    },
                    {"type": "text", "text": prompt_text},
                ],
            }
        ],
    )

    response_text = message.content[0].text
    structured = parse_analysis_response(response_text)
    return {
        "model": model_name,
        "mode": mode,
        "result": structured,
    }
  
