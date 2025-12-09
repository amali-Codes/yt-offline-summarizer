import yt_dlp
import whisper
from pydub import AudioSegment
import os

# Step 1: Ask for YouTube URL
url = input("Enter YouTube URL: ")

# Step 2: Download audio only using yt-dlp
ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': 'video.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    print("Downloading audio...")
    ydl.download([url])

# Step 3: Find downloaded audio file
audio_file = None
for file in os.listdir():
    if file.endswith(".mp3"):
        audio_file = file
        break

if not audio_file:
    raise Exception("Audio file not found!")

# Step 4: Load Whisper model and transcribe
print("Transcribing audio...")
model = whisper.load_model("base")  # can use tiny, small for faster runs
result = model.transcribe(audio_file)

# Step 5: Save transcription
summary_file = "summary.txt"
with open(summary_file, "w", encoding="utf-8") as f:
    f.write(result['text'])

print(f"Transcription completed! Saved as {summary_file}")
