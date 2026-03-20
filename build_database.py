import requests
from bs4 import BeautifulSoup
import json
import re

commands = []

def add(tool, category, command, description):

    commands.append({
        "tool": tool,
        "category": category,
        "command": command,
        "description": description
    })


def download(url):

    print("Downloading:", url)

    r = requests.get(url)

    if r.status_code != 200:
        print("Failed:", url)
        return None

    return BeautifulSoup(r.text, "lxml")


# --------------------------------
# FFmpeg documentation pages
# --------------------------------

ffmpeg_pages = {

    "General": "https://ffmpeg.org/ffmpeg.html",
    "Filters": "https://ffmpeg.org/ffmpeg-filters.html",
    "Codecs": "https://ffmpeg.org/ffmpeg-codecs.html",
    "Formats": "https://ffmpeg.org/ffmpeg-formats.html",
    "Devices": "https://ffmpeg.org/ffmpeg-devices.html",
    "Utils": "https://ffmpeg.org/ffmpeg-utils.html",
    "Resampler": "https://ffmpeg.org/ffmpeg-resampler.html",
    "Scaler": "https://ffmpeg.org/ffmpeg-scaler.html",
    "Bitstream": "https://ffmpeg.org/ffmpeg-bitstream-filters.html"
}

for category, url in ffmpeg_pages.items():

    soup = download(url)

    if not soup:
        continue

    codes = soup.find_all("code")

    for c in codes:

        text = c.text.strip()

        if len(text) < 2:
            continue

        if text.startswith("-"):

            cmd = f"ffmpeg {text}"

            add(
                "FFmpeg",
                category,
                cmd,
                f"FFmpeg option from {category} documentation"
            )


# example commands

ffmpeg_examples = [

("ffmpeg -i input.mp4 output.mkv", "Convert container format"),
("ffmpeg -i input.mp4 -vn output.mp3", "Extract audio"),
("ffmpeg -i input.mp4 -vf scale=1280:720 output.mp4", "Resize video"),
("ffmpeg -i input.mp4 -crf 23 output.mp4", "Compress video"),
("ffmpeg -i input.mp4 -ss 00:00:10 -to 00:00:20 clip.mp4", "Cut clip"),
("ffmpeg -i input.mp4 -vf fps=1 frame_%04d.png", "Extract frames"),
("ffmpeg -framerate 30 -i frame_%04d.png video.mp4", "Create video from images"),
("ffmpeg -i input.mp4 output.gif", "Convert video to GIF"),
("ffmpeg -i input.mp4 -an silent.mp4", "Remove audio"),
("ffmpeg -i input.mp4 -vf crop=640:480 output.mp4", "Crop video")
]

for cmd, desc in ffmpeg_examples:

    add("FFmpeg", "Example", cmd, desc)


# --------------------------------
# ImageMagick documentation
# --------------------------------

imagemagick_pages = [

"https://imagemagick.org/script/command-line-options.php",
"https://imagemagick.org/script/command-line-processing.php",
"https://imagemagick.org/script/mogrify.php"
]

for url in imagemagick_pages:

    soup = download(url)

    if not soup:
        continue

    headers = soup.find_all(["h2","h3"])

    for h in headers:

        text = h.text.strip()

        if text.startswith("-"):

            option = text.split()[0]

            cmd = f"magick input.jpg {option} output.jpg"

            add(
                "ImageMagick",
                "Option",
                cmd,
                "ImageMagick command line option"
            )


# example commands

imagemagick_examples = [

("magick input.jpg -resize 800x600 output.jpg", "Resize image"),
("magick input.jpg -blur 0x8 output.jpg", "Blur image"),
("magick input.jpg -rotate 90 output.jpg", "Rotate image"),
("magick input.jpg -quality 85 output.jpg", "Compress JPEG"),
("magick input.png output.webp", "Convert PNG to WebP"),
("magick *.jpg +append combined.jpg", "Combine horizontally"),
("magick *.jpg -append combined.jpg", "Combine vertically"),
("magick input.jpg -flip output.jpg", "Flip vertically"),
("magick input.jpg -flop output.jpg", "Flip horizontally")
]

for cmd, desc in imagemagick_examples:

    add("ImageMagick", "Example", cmd, desc)


# --------------------------------
# remove duplicates
# --------------------------------

unique = []

seen = set()

for c in commands:

    key = c["command"]

    if key not in seen:

        unique.append(c)

        seen.add(key)


# --------------------------------
# write json
# --------------------------------

with open("commands.json", "w", encoding="utf8") as f:

    json.dump(unique, f, indent=2)

print()
print("Finished.")
print("Commands collected:", len(unique))