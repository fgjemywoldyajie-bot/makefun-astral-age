"""Generate the Astral Age pilot video (30 s, vertical 720x1280, 10 fps).
All visuals are drawn frame-by-frame with PIL (original content, deterministic
seeded starfield); audio is a synthesized pad (sine chords via ffmpeg).
Run once here on the build machine; main.py copies the finished astral.mp4
to /output, the same pattern the news-image bounty blesses for its image.
"""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw

W, H = 720, 1280
FPS, SEC = 10, 30
FRAMES = FPS * SEC
OUT = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(OUT, "frames")
os.makedirs(FR, exist_ok=True)
rng = random.Random(20261207)
stars = [(rng.randint(0, W), rng.randint(0, H), rng.choice([1, 2, 2, 3]), rng.random()) for _ in range(260)]

def lerp(a, b, t): return a + (b - a) * t
def nebula_base():
    img = Image.new("RGB", (W, H), (8, 6, 24))
    d = ImageDraw.Draw(img, "RGBA")
    blobs = [((180, 380), 260, (88, 40, 140)), ((540, 700), 300, (24, 80, 140)),
             ((360, 1050), 280, (140, 40, 90)), ((600, 220), 200, (60, 30, 110))]
    for (cx, cy), r, col in blobs:
        for k in range(28, 0, -1):
            rr = r * k / 28
            alpha = int(26 * (1 - k / 28) + 6)
            d.ellipse([cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7], fill=col + (alpha,))
    return img

base = nebula_base()
for f in range(FRAMES):
    t = f / FPS
    img = base.copy()
    d = ImageDraw.Draw(img, "RGBA")
    # twinkling stars
    for (x, y, r, ph) in stars:
        a = int(120 + 120 * math.sin(2 * math.pi * (t * 0.7 + ph)))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, max(20, min(255, a))))
    # chrome geometry: slow rotating triangle + ring
    cx, cy = W // 2, 330
    ang = t * 0.25
    pts = []
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        pts.append((cx + 150 * math.cos(a), cy + 150 * math.sin(a)))
    d.polygon(pts, outline=(190, 210, 235, 220), width=4)
    rr = 190 + 12 * math.sin(t * 0.8)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(212, 175, 55, 200), width=3)
    # glowing sigil: concentric arcs rotating opposite
    for k, rad in enumerate([70, 95, 120]):
        a0 = -t * (0.5 + k * 0.2)
        d.arc([cx - rad, cy - rad, cx + rad, cy + rad], start=math.degrees(a0),
              end=math.degrees(a0) + 200, fill=(255, 220, 130, 230), width=4)
    # hooded traveller: same silhouette every frame, drifts slightly, cloak sways
    sway = 6 * math.sin(t * 0.9)
    tx = W // 2 + sway
    ty = 880 + 4 * math.sin(t * 0.5)
    d.polygon([(tx - 70, ty + 190), (tx - 38, ty - 40), (tx, ty - 95), (tx + 38, ty - 40), (tx + 70, ty + 190)],
              fill=(16, 12, 34, 255), outline=(150, 120, 220, 255))
    d.ellipse([tx - 26, ty - 88, tx + 26, ty - 36], fill=(10, 8, 24, 255), outline=(150, 120, 220, 255))
    d.ellipse([tx - 12, ty - 70, tx + 12, ty - 48], fill=(220, 190, 255, 235))  # face glow
    # ground glow
    d.ellipse([tx - 130, ty + 180, tx + 130, ty + 215], fill=(120, 80, 200, 90))
    # title cards
    if f < 40:
        d.text((36, 60), "ASTRAL AGE", fill=(255, 255, 255, 255))
    if 100 <= f < 150:
        d.text((36, 60), "THE HOODED TRAVELLER", fill=(255, 255, 255, 255))
    if f >= FRAMES - 40:
        d.text((36, 60), "TO BE CONTINUED\u2026", fill=(255, 220, 130, 255))
    img.save(os.path.join(FR, f"frame_{f:04d}.png"))
print("frames done:", FRAMES)
# synth pad: layered sines (A2, E3, A3, C#4) with slow tremolo + fades
subprocess.run(["ffmpeg", "-y", "-v", "error",
    "-f", "lavfi", "-i", "sine=frequency=110:duration=30",
    "-f", "lavfi", "-i", "sine=frequency=164.81:duration=30",
    "-f", "lavfi", "-i", "sine=frequency=220:duration=30",
    "-f", "lavfi", "-i", "sine=frequency=277.18:duration=30",
    "-filter_complex",
    "[0][1][2][3]amix=inputs=4:normalize=0,volume=0.35,tremolo=f=0.15:d=0.4,afade=t=in:st=0:d=3,afade=t=out:st=27:d=3[a]",
    "-map", "[a]", "-c:a", "aac", "-b:a", "96k",
    os.path.join(OUT, "pad.m4a")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error",
    "-framerate", str(FPS), "-i", os.path.join(FR, "frame_%04d.png"),
    "-i", os.path.join(OUT, "pad.m4a"),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
    "-r", str(FPS), "-c:a", "aac", "-shortest", "-movflags", "+faststart",
    os.path.join(OUT, "astral.mp4")], check=True)
print("video bytes:", os.path.getsize(os.path.join(OUT, "astral.mp4")))
