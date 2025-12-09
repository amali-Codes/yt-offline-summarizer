# YouTube Offline Summarizer

This project allows you to download a YouTube video, extract its audio, and generate a text transcription using OpenAI Whisper — completely offline.

---

## 🎯 Features

- Download YouTube videos using `yt-dlp`
- Extract audio automatically
- Convert speech to text using Whisper
- Save the transcription in `summary.txt`
- Works fully offline after setup

---

## 🛠️ Installation

1. Clone or download this project folder.

2. Create a virtual environment:

python -m venv venv

3. Activate the environment:



venv\Scripts\activate
4. Install dependencies:



pip install -r requirements.txt
## ▶️ Usage

Run the script:



python yt_summarizer.py


Paste a YouTube link when asked.
After completion, the transcription will be saved as:
summary.txt


📂 Project Structure
yt-offline-summarizer/
│── yt_summarizer.py
│── requirements.txt
│── README.md
│── summary.txt (generated after run)
│── venv/ (virtual environment) 



## 🧠 Requirements

- Python 3.12+
- Windows (tested)
- Internet required only to download the video


## 💡 Notes

- Whisper may take longer depending on system performance.
- CPU mode is used by default (no GPU required).

## ✔️ Status

This project is fully working and tested.

