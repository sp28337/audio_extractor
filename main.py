from moviepy import VideoFileClip
from pathlib import Path


video_file = Path("my_video.mp4")
video = VideoFileClip(f"{video_file}")

audio = video.audio
audio.write_audiofile(f"{video_file.stem}.mp3")
