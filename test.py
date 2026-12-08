from dotenv import load_dotenv
load_dotenv()
from utils.audio_processor import process_input
from core.transcriber import transcribe_all
import os


print("Key loaded:",os.getenv("SARVAM_API_KEY"))
print("CWD:",os.getcwd())
source="https://youtu.be/tplWXd_T7YQ?si=dcQ7dv7FZcjvLVt8"
language="hinglish"

chunks=process_input(source)
transcript=transcribe_all(chunks,language=language)

print("\n=== TRANSCRIPT ===\n")
print(transcript)

