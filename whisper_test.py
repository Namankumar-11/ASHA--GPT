import whisper
import os

# 1. SETUP FFmpeg
ffmpeg_dir = r"C:\Users\Naman\Desktop\web dev\anaconda\ffmpeg-8.1-full_build\bin"
os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ["PATH"]

# 2. LOAD A STRONGER MODEL
print("📥 Loading 'Small' model... (Better for Hindi accents)")
model = whisper.load_model("small")

# 3. TRANSCRIBE WITH STRICT SETTINGS
print("👂 Transcribing... Please wait, 'Small' takes longer than 'Base'.")

result = model.transcribe(
    "patient_test1.wav", 
    language="hi", 
    task="translate", 
    temperature=0,
    fp16=False,
    # This helps ignore background noise/hiss
    no_speech_threshold=0.6 
)

print("\n--- TRANSLATION RESULT ---")
print(result["text"].strip())