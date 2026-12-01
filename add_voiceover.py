import os
import subprocess
import shutil
import math
import wave
import struct

tmp_dir = "voice_tmp"
if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)
os.makedirs(tmp_dir, exist_ok=True)

scripts = [
    (0, "Hey everyone! I'm Soham, and I built the Tokyo Street Food Guide for late night food lovers exploring hidden alleys."),
    (1, "It is a full interactive web app with GPS alley maps, dynamic stall dossiers, saved food routes, and field notes."),
    (2, "Hosting this with Embarko was unbelievable. Zero Dockerfiles, zero config, and an instant live URL in seconds."),
    (3, "I just pasted the prompt into my AI assistant, and Embarko deployed it immediately to a permanent domain."),
    (4, "The wow factor is the instant offline bookmarks, real-time filtering, and Japanese audio pronunciation guides."),
    (5, "Check it out live at tokyo-street-food-guide dot embarko dot app. Deploy your own project with hashtag Deploy With Embarko!")
]

print("Synthesizing voiceover lines...")
voice_padded_files = []

for idx, text in scripts:
    raw_wav = os.path.join(tmp_dir, f"voice_{idx}_raw.wav")
    padded_wav = os.path.join(tmp_dir, f"voice_{idx}_pad.wav")
    
    ps_script = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.SelectVoice("Microsoft David Desktop")
$synth.Rate = 1
$synth.SetOutputToWaveFile("{os.path.abspath(raw_wav).replace(chr(92), '/')}")
$synth.Speak("{text.replace('"', '`"')}")
$synth.Dispose()
"""
    ps_file = os.path.join(tmp_dir, f"synth_{idx}.ps1")
    with open(ps_file, "w") as f:
        f.write(ps_script)
        
    subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", ps_file], check=True)
    
    # Pad to exactly 7.5 seconds using ffmpeg
    pad_cmd = [
        "ffmpeg.exe", "-y",
        "-i", raw_wav,
        "-af", "apad=whole_dur=7.5,atrim=0:7.5",
        padded_wav
    ]
    subprocess.run(pad_cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    voice_padded_files.append(padded_wav)

# Concat padded voice clips
concat_voice_txt = os.path.join(tmp_dir, "concat_voice.txt")
with open(concat_voice_txt, "w") as f:
    for vf in voice_padded_files:
        f.write(f"file '{os.path.abspath(vf).replace(chr(92), '/')}'\n")

voice_full_wav = os.path.join(tmp_dir, "voice_full.wav")
subprocess.run([
    "ffmpeg.exe", "-y",
    "-f", "concat", "-safe", "0", "-i", concat_voice_txt,
    "-c", "copy",
    voice_full_wav
], check=True)

# Generate ambient background music track (45s)
ambient_wav = os.path.join(tmp_dir, "ambient.wav")
print("Generating ambient music bed...")
sample_rate = 44100
duration = 45.0
num_samples = int(sample_rate * duration)

with wave.open(ambient_wav, "w") as wav_file:
    wav_file.setnchannels(2)
    wav_file.setsampwidth(2)
    wav_file.setframerate(sample_rate)
    frames = bytearray()
    for i in range(num_samples):
        t = i / sample_rate
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * 0.25 * t)
        s1 = 0.20 * math.sin(2 * math.pi * 130.81 * t)
        s2 = 0.15 * math.sin(2 * math.pi * 164.81 * t)
        s3 = 0.12 * math.sin(2 * math.pi * 196.00 * t)
        beat_t = t % 0.5
        beat = (0.15 * math.exp(-beat_t * 20) * math.sin(2 * math.pi * 65 * beat_t)) if beat_t < 0.2 else 0.0
        val = int(max(-1.0, min(1.0, (s1 + s2 + s3) * pulse + beat)) * 32767)
        frames.extend(struct.pack("<hh", val, val))
    wav_file.writeframes(frames)

# Mix voiceover (prominent) + background music (ducked)
mixed_audio = os.path.join(tmp_dir, "mixed_audio.wav")
mix_cmd = [
    "ffmpeg.exe", "-y",
    "-i", voice_full_wav,
    "-i", ambient_wav,
    "-filter_complex", "[0:a]volume=1.3[v];[1:a]volume=0.18[bg];[v][bg]amix=inputs=2:duration=first:dropout_transition=2[outa]",
    "-map", "[outa]",
    "-c:a", "pcm_s16le",
    mixed_audio
]
subprocess.run(mix_cmd, check=True)

# Mux into final MP4 video
print("Muxing final video with voiceover and background music...")
output_video = "tokyo-street-food-guide-video.mp4"
final_video = "tokyo-street-food-guide-video-with-voice.mp4"

mux_cmd = [
    "ffmpeg.exe", "-y",
    "-i", output_video,
    "-i", mixed_audio,
    "-c:v", "copy",
    "-map", "0:v:0",
    "-map", "1:a:0",
    "-c:a", "aac", "-b:a", "192k",
    "-shortest",
    final_video
]
subprocess.run(mux_cmd, check=True)

# Replace target video
shutil.copyfile(final_video, output_video)
os.remove(final_video)
shutil.rmtree(tmp_dir, ignore_errors=True)
print(f"SUCCESS! Rendered final video with voiceover: {output_video} ({os.path.getsize(output_video)} bytes)")
