import subprocess
import os
import shutil
import math
import wave
import struct

font_impact = "C\\:/Windows/Fonts/impact.ttf"
font_mono = "C\\:/Windows/Fonts/consolab.ttf"
output_file = "tokyo-street-food-guide-video.mp4"
tmp_dir = "video_tmp"

if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)
os.makedirs(tmp_dir, exist_ok=True)

clips = [
    {
        "part": "PART 1 // INTRO",
        "tag": "PROJECT SHOWCASE",
        "title": "TOKYO STREET FOOD GUIDE",
        "sub": "Built by Soham for late-night food explorers",
        "box1": "SECTOR: SHIBUYA & SHINJUKU ALLEYS",
        "box2": "EDITION: 2026 // RAW NEO-BRUTALIST",
        "desc": "> Discover hidden midnight yakitori & noodle bars\n> Pure high-contrast tactical night market map\n> Built from Stitch into a production web app",
        "accent": "0xff5449"
    },
    {
        "part": "PART 2 // WHAT WE BUILT",
        "tag": "LIVE APP INTERACTION",
        "title": "TACTICAL MAP & SPOTLIGHT",
        "sub": "Real-time vector radar sweep & stall dossiers",
        "box1": "#01 OG SMOKE YAKITORI (120M AWAY)",
        "box2": "TOP 10 CURATED MIDNIGHT STALLS",
        "desc": "> Radar distance sweep: 0.3K, 0.8K, 1.5K, MAX\n> Filter by: Open past 2 AM, Izakaya & Yatai\n> Direct 1-tap links into full skewer dossiers",
        "accent": "0xe5e2e1"
    },
    {
        "part": "PART 3 // EMBARKO EXPERIENCE",
        "tag": "ZERO FRICTION SETUP",
        "title": "NO DOCKER. NO SERVERS.",
        "sub": "Felt completely frictionless from first prompt",
        "box1": "[x] NO DOCKERFILE   [x] NO AWS NIGHTMARES",
        "box2": "[x] NO DNS HELL    [x] NO SIGN-UP WALL",
        "desc": "> Read https://embarko.ai/docs/quickstart.md\n> Nothing to install or configure\n> Just handed the prompt to my AI coding assistant",
        "accent": "0xff5449"
    },
    {
        "part": "PART 4 // HOW IT HOSTED",
        "tag": "INSTANT CLOUD SHIP",
        "title": "PROMPT TO PRODUCTION",
        "sub": "AI agent bundled, deployed & claimed in seconds",
        "box1": "$ ship.embarko.ai/apps -> STATUS: LIVE",
        "box2": "PERMANENT APP: CLAIMED WITH EMBARKO KEY",
        "desc": "> Auto-packaged .tar.gz and Vite build\n> Anonymous deploy -> instant live URL\n> Email confirmation locks in permanent status",
        "accent": "0x27c93f"
    },
    {
        "part": "PART 5 // THE WOW FACTOR",
        "tag": "THE WOW FEATURE",
        "title": "MULTI-STOP CRAWL ROUTE",
        "sub": "1-Click multi-stop Google Maps walking itinerary",
        "box1": "SAVED VAULT: 4 STALLS (1.8 KM CRAWL)",
        "box2": "AUTO-GENERATES ALLEYWAY WALKING PATH",
        "desc": "> Bookmarks sync in localStorage across all tabs\n> Live distance calculator for night expeditions\n> Launches multi-waypoint walking directions",
        "accent": "0xff5449"
    },
    {
        "part": "PART 6 // SHARE LINK",
        "tag": "LIVE ONLINE NOW",
        "title": "tokyo-street-food-guide",
        "sub": ".embarko.app",
        "box1": "VISIT & TRY IT ON YOUR MOBILE PHONE",
        "box2": "#DeployWithEmbarko",
        "desc": "> Live URL: tokyo-street-food-guide.embarko.app\n> High-contrast PWA with mobile-first controls\n> Go ship your idea today on Embarko!",
        "accent": "0x27c93f"
    }
]

segment_files = []

for idx, c in enumerate(clips):
    seg_name = os.path.join(tmp_dir, f"seg_{idx}.mp4")
    segment_files.append(seg_name)
    
    # Save texts to files
    def wtxt(name, text):
        path = os.path.join(tmp_dir, f"{name}_{idx}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path.replace("\\", "/")

    f_part = wtxt("part", c["part"])
    f_tag = wtxt("tag", c["tag"])
    f_title = wtxt("title", c["title"])
    f_sub = wtxt("sub", c["sub"])
    f_box1 = wtxt("box1", c["box1"])
    f_box2 = wtxt("box2", c["box2"])
    f_desc = wtxt("desc", c["desc"])
    f_intel = wtxt("intel", "SYSTEM INTEL // VERIFIED 2026")
    f_status = wtxt("status", "STATUS: 100 PERCENT ONLINE & CLAIMED PERMANENT")
    f_hud = wtxt("hud", "EMBARKO // DISPATCH")
    
    p_start = int((idx / len(clips)) * 960)
    p_end = int(((idx + 1) / len(clips)) * 960)
    
    filters = [
        "drawgrid=w=60:h=60:t=1:c=0x181818",
        # Top HUD
        "drawbox=x=60:y=60:w=960:h=90:c=0x171717@1:t=fill",
        "drawbox=x=60:y=60:w=960:h=90:c=0xe5e2e1@1:t=3",
        f"drawbox=x=80:y=85:w=40:h=40:c={c['accent']}@1:t=fill",
        f"drawtext=fontfile='{font_mono}':textfile='{f_hud}':fontcolor=white:fontsize=28:x=140:y=92",
        "drawbox=x=660:y=75:w=340:h=60:c=0xe5e2e1@1:t=fill",
        f"drawtext=fontfile='{font_impact}':textfile='{f_part}':fontcolor=black:fontsize=26:x=680:y=92",
        
        # Center Box
        "drawbox=x=60:y=380:w=960:h=1180:c=0x131313@1:t=fill",
        "drawbox=x=60:y=380:w=960:h=1180:c=0xe5e2e1@1:t=5",
        "drawbox=x=70:y=390:w=960:h=1180:c=0x000000@0.6:t=5",
        
        # Tag
        f"drawbox=x=110:y=430:w=430:h=65:c={c['accent']}@1:t=fill",
        f"drawtext=fontfile='{font_impact}':textfile='{f_tag}':fontcolor=black:fontsize=32:x=130:y=448",
        
        # Title & Sub
        f"drawtext=fontfile='{font_impact}':textfile='{f_title}':fontcolor=white:fontsize=64:x=110:y=540",
        f"drawtext=fontfile='{font_mono}':textfile='{f_sub}':fontcolor=0xbbbbbb:fontsize=28:x=110:y=640",
        
        # Box 1
        "drawbox=x=110:y=730:w=860:h=140:c=0x1c1b1b@1:t=fill",
        "drawbox=x=110:y=730:w=860:h=140:c=0x4c4546@1:t=2",
        f"drawbox=x=110:y=730:w=12:h=140:c={c['accent']}@1:t=fill",
        f"drawtext=fontfile='{font_mono}':textfile='{f_box1}':fontcolor=white:fontsize=28:x=140:y=785",
        
        # Box 2
        "drawbox=x=110:y=910:w=860:h=140:c=0x1c1b1b@1:t=fill",
        "drawbox=x=110:y=910:w=860:h=140:c=0x4c4546@1:t=2",
        "drawbox=x=110:y=910:w=12:h=140:c=0xe5e2e1@1:t=fill",
        f"drawtext=fontfile='{font_mono}':textfile='{f_box2}':fontcolor=white:fontsize=28:x=140:y=965",
        
        # Description Area
        "drawbox=x=110:y=1100:w=860:h=400:c=0x0a0a0a@1:t=fill",
        "drawbox=x=110:y=1100:w=860:h=400:c=0xe5e2e1@1:t=2",
        f"drawtext=fontfile='{font_impact}':textfile='{f_intel}':fontcolor=0xff5449:fontsize=36:x=140:y=1135",
        f"drawtext=fontfile='{font_mono}':textfile='{f_desc}':fontcolor=0xdddddd:fontsize=26:line_spacing=24:x=140:y=1210",
        "drawbox=x=140:y=1430:w=800:h=45:c=0x1a1a1a@1:t=fill",
        f"drawtext=fontfile='{font_mono}':textfile='{f_status}':fontcolor=0x27c93f:fontsize=22:x=160:y=1442",
        
        # Bottom Progress Bar
        "drawbox=x=60:y=1800:w=960:h=16:c=0x202020@1:t=fill",
        "drawbox=x=60:y=1800:w=960:h=16:c=0xe5e2e1@1:t=2",
        f"drawbox=x=60:y=1800:w='{p_start} + (t/7.5)*({p_end - p_start})':h=16:c=0xff5449@1:t=fill"
    ]
    
    vf = ",".join(filters)
    
    cmd = [
        "ffmpeg.exe", "-y",
        "-f", "lavfi", "-i", "color=c=0x0e0e0e:s=1080x1920:d=7.5:r=30",
        "-vf", vf,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        seg_name
    ]
    print(f"Rendering {seg_name} ({c['part']})...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("Error on segment:", res.stderr)
        exit(1)

# Concat
concat_txt = os.path.join(tmp_dir, "concat.txt")
with open(concat_txt, "w") as f:
    for s in segment_files:
        f.write(f"file '{os.path.abspath(s).replace(chr(92), '/')}'\n")

# Generate atmospheric audio track using Python's standard wave module
audio_wav = os.path.join(tmp_dir, "ambient.wav")
print("Generating ambient audio track...")
sample_rate = 44100
duration = 45.0
num_samples = int(sample_rate * duration)

with wave.open(audio_wav, "w") as wav_file:
    wav_file.setnchannels(2)  # stereo
    wav_file.setsampwidth(2)  # 16-bit
    wav_file.setframerate(sample_rate)
    
    frames = bytearray()
    for i in range(num_samples):
        t = i / sample_rate
        # Ambient lofi chord: Root 130.81Hz (C3), Major 3rd 164.81Hz (E3), 5th 196.00Hz (G3)
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 0.25 * t)
        s1 = 0.20 * math.sin(2 * math.pi * 130.81 * t)
        s2 = 0.15 * math.sin(2 * math.pi * 164.81 * t)
        s3 = 0.12 * math.sin(2 * math.pi * 196.00 * t)
        # Soft beat tap every 0.5s
        beat_t = t % 0.5
        beat = (0.15 * math.exp(-beat_t * 20) * math.sin(2 * math.pi * 65 * beat_t)) if beat_t < 0.2 else 0.0
        
        sample_val = (s1 + s2 + s3) * pulse + beat
        # Clamp
        val = int(max(-1.0, min(1.0, sample_val)) * 32767)
        frames.extend(struct.pack("<hh", val, val))
        
    wav_file.writeframes(frames)

print("Merging segments into final video with audio track...")
final_cmd = [
    "ffmpeg.exe", "-y",
    "-f", "concat", "-safe", "0", "-i", concat_txt,
    "-i", audio_wav,
    "-c:v", "copy",
    "-c:a", "aac", "-b:a", "192k",
    "-shortest",
    output_file
]
subprocess.run(final_cmd, check=True)

# Clean up temporary folder
shutil.rmtree(tmp_dir, ignore_errors=True)

print(f"COMPLETE! Video rendered: {output_file} ({os.path.getsize(output_file)} bytes)")
