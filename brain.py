import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
MODEL = "openai/gpt-oss-120b"

def main():
    print("=" * 40)
    print("       MYS - ADMIN YOUSEF")
    print("          AI BRAIN V1")
    print("=" * 40)
    if not ENV_FILE.is_file():
        print("[ERROR] ملف .env غير موجود!")
        return
    load_dotenv(dotenv_path=ENV_FILE)
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key or len(groq_key.strip()) < 10:
        print("[ERROR] GROQ_API_KEY غير موجود أو غير صالح!")
        return
    print("[OK] ملف .env موجود")
    print("[OK] Groq API Key موجود")
    print("[INFO] Model:", MODEL)
    print("[INFO] Connecting to Groq...")
    try:
        client = Groq(api_key=groq_key, timeout=30.0, max_retries=1)
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are ADMIN YOUSEF, a helpful AI assistant. Reply in Moroccan Darija."},
                {"role": "user", "content": "قول السلام عليكم بالدارجة المغربية."}
            ],
            temperature=0.5,
            max_completion_tokens=300
        )
        answer = response.choices[0].message.content
        print("\n[SUCCESS] Groq connected!")
        print("[AI RESPONSE]")
        print(answer)
    except Exception as error:
        print("\n[ERROR] Groq connection failed!")
        print("Error type:", type(error).__name__)
        print("Details:", str(error))

if __name__ == "__main__":
    main()