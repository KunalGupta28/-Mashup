import os
import yt_dlp
from pydub import AudioSegment

DOWNLOAD_FOLDER = "downloads"

def download_video(singer, number_of_videos):
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

    search_query = f"ytsearch{number_of_videos}:{singer}"

    options = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(id)s.%(ext)s"),
        "quiet": True,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([search_query])

def process_audio(duration, output_file):
    final_audio = AudioSegment.empty()

    for file in os.listdir(DOWNLOAD_FOLDER):
        file_path = os.path.join(DOWNLOAD_FOLDER, file)

        try:
            audio = AudioSegment.from_file(file_path)
            trimmed_audio = audio[: duration * 1000]
            final_audio += trimmed_audio
        except Exception:
            continue

    final_audio.export(output_file, format="mp3")