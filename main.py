"""make.fun entry: Astral Age Sprint — One Minute of Star Magic (30 s pilot).
Copies the stills sheet (keyframes.jpg, made from video.mp4) to
/output/entry.png and prints its path. The video itself lives in the
repository as video.mp4 (30 s, 720x1280, H.264 + AAC, all original:
PIL-drawn frames + synthesized sine-pad audio from gen_video.py).
No network, standard library only.
# Sheet: 8 stills at equal spacing from video.mp4, tiled 4x2, scaled to fit the 1024x1024 gate.
"""
import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "keyframes.jpg")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(SRC, dst)
print(dst)
print("wrote entry.png (%d bytes)" % os.path.getsize(dst))
