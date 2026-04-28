import os
import sys
import shutil
import yt_dlp
from pydub import AudioSegment

DOWNLOAD_FOLDER = "downloads"

def download_videos(singer_name: str, num_videos: int) -> None:
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

    search_query = f"ytsearch{num_videos}:{singer_name}"

    ydl_options = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(id)s.%(ext)s"),
        "quiet": True,
        "noplaylist": True
    }

    with yt_dlp.YoutubeDL(ydl_options) as ydl:
        ydl.download([search_query])

def process_audio(duration: int, output_filename: str) -> None:
    final_audio = AudioSegment.empty()

    for file in os.listdir(DOWNLOAD_FOLDER):
        file_path = os.path.join(DOWNLOAD_FOLDER, file)

        try:
            audio = AudioSegment.from_file(file_path)
            trimmed = audio[: duration * 1000]
            final_audio += trimmed
        except Exception:
            continue

    final_audio.export(output_filename, format="mp3")

def validate_inputs():
    if len(sys.argv) != 5:
        print("Usage: python script.py <singer> <num_videos> <duration_sec> <output_file>")
        sys.exit(1)

    singer = sys.argv[1]

    try:
        num_videos = int(sys.argv[2])
        duration = int(sys.argv[3])
    except ValueError:
        print("Number of videos and duration must be integers.")
        sys.exit(1)

    if num_videos <= 10:
        print("Number of videos must be greater than 10.")
        sys.exit(1)

    if duration <= 20:
        print("Duration must be greater than 20 seconds.")
        sys.exit(1)

    output_file = sys.argv[4]

    return singer, num_videos, duration, output_file

def main():
    singer, num_videos, duration, output_file = validate_inputs()

    try:
        download_videos(singer, num_videos)
        process_audio(duration, output_file)
        print("Process completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        shutil.rmtree(DOWNLOAD_FOLDER, ignore_errors=True)

if __name__ == "__main__":
    main()