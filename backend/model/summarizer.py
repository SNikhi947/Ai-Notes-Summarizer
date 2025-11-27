from transformers import pipeline
import torch
# CHANGED: Removed the ".." before utils
from utils.chunker import chunk_text
import whisper

# Detect Device
device = 0 if torch.cuda.is_available() else -1
device_name = "GPU" if device == 0 else "CPU"

print(f"Loading Models on {device_name}...")

# Initialize Model (DistilBART)
summarizer_pipeline = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6",
    device=device
)

# Initialize Whisper (Audio)
try:
    whisper_model = whisper.load_model("base")
except:
    print("Warning: Whisper model not loaded. Install FFmpeg to use audio.")
    whisper_model = None

def summarize_text(text: str, length_mode: str = "medium", format_type: str = "paragraph"):
    # Constraints
    if length_mode == "short":
        max_len, min_len = 100, 30
    elif length_mode == "long":
        max_len, min_len = 400, 150
    else: 
        max_len, min_len = 250, 80

    # Chunking
    chunks = chunk_text(text, max_tokens=1024)
    chunk_summaries = []

    for chunk in chunks:
        summary = summarizer_pipeline(
            chunk, 
            max_length=max_len, 
            min_length=min_len, 
            do_sample=False
        )
        chunk_summaries.append(summary[0]['summary_text'])

    combined_summary = " ".join(chunk_summaries)

    # Bullet point formatting
    if format_type == "bullets":
        sentences = combined_summary.split('. ')
        bullet_text = ""
        for s in sentences:
            if len(s.strip()) > 10:
                bullet_text += f"• {s.strip()}.\n"
        return bullet_text

    return combined_summary

def transcribe_audio(file_path: str):
    if not whisper_model:
        return "Audio transcription unavailable (FFmpeg missing)."
    result = whisper_model.transcribe(file_path)
    return result["text"]