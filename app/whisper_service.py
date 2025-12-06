import whisper
import logging
import os

# Load model once at startup
print("tk -- Loading Whisper model 'small'...")
try:
    model = whisper.load_model("small")
    print("tk -- Whisper model loaded successfully")
except RuntimeError as e:
    if "SHA256 checksum" in str(e):
        print("tk -- Corrupted model file detected, attempting to remove and re-download...")
        # Remove corrupted model file
        model_path = os.path.expanduser("~/.cache/whisper/small.pt")
        if os.path.exists(model_path):
            os.remove(model_path)
            print(f"tk -- Removed corrupted model file: {model_path}")
        # Retry loading
        print("tk -- Retrying model load...")
        model = whisper.load_model("small")
        print("tk -- Whisper model loaded successfully after retry")
    else:
        raise
except Exception as e:
    print(f"tk -- Error loading Whisper model: {str(e)}")
    raise

def transcribe_audio(path: str) -> str:
    """
    Transcribe audio file using Whisper model.
    
    Args:
        path: Path to the audio file
        
    Returns:
        Cleaned transcript text
    """
    try:
        print(f"tk -- Starting transcription for file: {path}")
        result = model.transcribe(path)
        transcript = result["text"].strip()
        print(f"tk -- Transcription completed. Length: {len(transcript)} characters")
        return transcript
    except Exception as e:
        print(f"tk -- Transcription error: {str(e)}")
        raise Exception(f"transcription_error: {str(e)}")

