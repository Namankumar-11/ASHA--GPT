import whisper
import os
from groq import Groq
import json
import sys

# ==========================================================
# 1. SETUP - SYSTEM PATHS & API
# ==========================================================
# Tell Python exactly where FFmpeg is located
ffmpeg_dir = r"C:\Users\Naman\Desktop\web dev\anaconda\ffmpeg-8.1-full_build\bin"
os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ["PATH"]

# Initialize the AI Brain (Groq)
# Replace with your key if this one expires
client = Groq(api_key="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")

# The exact path to your medical audio file
AUDIO_PATH = r"C:\Users\Naman\Desktop\web dev\anaconda\patient_test1.wav"

def run_asha_system(audio_file):
    # --- PHASE 1: THE EAR (Whisper STT) ---
    print(f"👂 Phase 1: Listening to {os.path.basename(audio_file)}...")
    
    if not os.path.exists(audio_file):
        print(f"❌ ERROR: File not found at {audio_file}")
        return None

    # Load the model (Base is best for CPU speed)
    model = whisper.load_model("base")
    
    # We force Hindi (hi) and Translation (English output)
    # This prevents the "Cricket" or "Romanian" hallucinations
    result = model.transcribe(audio_file, language="hi", task="translate")
    english_text = result["text"]
    
    print(f"📝 Whisper heard: {english_text}")

    # --- PHASE 2: THE BRAIN (Groq LLM) ---
    print("\n🧠 Phase 2: Extracting Medical Insights...")
    
    medical_prompt = f"""
    You are a medical data extractor for ASHA workers. 
    Analyze the following text. If it mentions illness (fever, pain, etc.), extract the details.
    If it is unrelated to health (like sports or games), mark it as 'Non-medical'.

    Text: {english_text}
    
    Return ONLY a valid JSON object:
    {{
      "patient_concern": "Main issue",
      "symptoms": ["list", "of", "symptoms"],
      "urgency_level": "Low/Medium/High",
      "suggested_action": "What should the ASHA worker do next?"
    }}
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": medical_prompt}],
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"} 
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"❌ Brain Error: {str(e)}"

# ==========================================================
# 2. EXECUTION
# ==========================================================
if __name__ == "__main__":
    print("🚀 ASHA-GPT System Starting...")
    
    final_output = run_asha_system(AUDIO_PATH)
    
    if final_output:
        print("\n✅ FINAL MEDICAL RECORD (JSON):")
        print(final_output)
    else:
        print("\n❌ System failed to produce a record.")