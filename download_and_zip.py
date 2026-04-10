import os
import subprocess
import zipfile

playlist_url = input("Paste Spotify playlist URL: ")
output_folder = "downloads"
zip_name = "playlist.zip"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print("Downloading songs...")
subprocess.run([
    "spotdl",
    playlist_url,
    "--output",
    f"{output_folder}/{{artist}} - {{title}}.mp3"
])

print("Creating ZIP...")
with zipfile.ZipFile(zip_name, 'w') as zipf:
    for root, _, files in os.walk(output_folder):
        for file in files:
            filepath = os.path.join(root, file)
            zipf.write(filepath, os.path.relpath(filepath, output_folder))

print("Done! ZIP created:", zip_name)
