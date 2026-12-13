import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

app = FastAPI(title="MYS - ADMIN YOUSEF")
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

class ChatMsg(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "MYS - ADMIN YOUSEF خدام"}

@app.get("/test")
def test():
    return {"test": "OK"}

@app.post("/chat")
def chat(msg: ChatMsg):
    try:
        r = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are ADMIN YOUSEF, helpful AI. Reply in Moroccan Darija."},
                {"role": "user", "content": msg.message}
            ],
            temperature=0.5,
            max_completion_tokens=300
        )
        return {"reply": r.choices[0].message.content}
    except Exception as e:
        return {"reply": f"خطأ: {e}"}

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    return (BASE_DIR / "dashboard" / "index.html").read_text(encoding="utf-8")
from fastapi.responses import FileResponse

@app.get("/manifest.json")
def manifest():
    return FileResponse(BASE_DIR / "dashboard" / "manifest.json")

@app.get("/icon-192.png")
def icon192():
    return FileResponse(BASE_DIR / "icon-192.png")

@app.get("/icon-512.png")
def icon512():
    return FileResponse(BASE_DIR / "icon-512.png")
