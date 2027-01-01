# regen_manifest.py
import json, glob, os

files = sorted(glob.glob("video_parts/chunk-stream1-*.m4s"))
with open("video_parts/manifest.json", "w", encoding="utf-8") as f:
    json.dump({
        "init": "init.mp4",
        "parts": [os.path.basename(p) for p in files]
    }, f, indent=2)
print(f"{len(files)} segments + init.mp4")