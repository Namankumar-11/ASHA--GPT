import os
os.environ['CURL_CA_BUNDLE'] = ''  # Forces Python to bypass the SSL certificate check

from fastapi import FastAPI, UploadFile, File, HTTPException
import whisper
from groq import Groq
import shutil
import uvicorn
import json
import httpx

print("🏁 Script started...")

app = FastAPI(title="ASHA-GPT AI Engine")

# --- SETUP ---
ffmpeg_dir = r"C:\Users\Naman\Desktop\web dev\anaconda\ffmpeg-8.1-full_build\bin"
os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ["PATH"]

# Initialize Groq with SSL Bypass
custom_client = httpx.Client(verify=False)
client = Groq(
    api_key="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",
    http_client=custom_client
)

print("📥 Loading Whisper Model (this takes a minute)...")
model = whisper.load_model("small") # Change "base" to "small"
print("✅ Whisper Loaded!")

@app.get("/")
def read_root():
    return {"message": "ASHA-GPT API is Live!"}

@app.post("/analyze-health")
async def analyze_health(file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Step 1: STT
        result = model.transcribe(temp_path, language="hi", task="translate")
        english_text = result["text"]

        # Step 2: LLM
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": f"Extract medical JSON: {english_text}"}],
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"}
        )

        os.remove(temp_path)
        return {"transcript": english_text, "analysis": json.loads(chat_completion.choices[0].message.content)}

    except Exception as e:
        if os.path.exists(temp_path): os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("🚀 Attempting to start Uvicorn server...")
    uvicorn.run(app, host="127.0.0.1", port=8000)