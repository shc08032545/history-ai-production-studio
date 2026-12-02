#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
elevenlabs_tts.py
Automated ElevenLabs voice generation + precision subtitle generator.

Reads ELEVENLABS_API_KEY from environment variables (or local .env file).
Usage:
    python scripts/elevenlabs_tts.py <path/to/voice.txt> [output_dir]
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from generate_srt import generate_srt_from_voice

DEFAULT_VOICE_ID = os.environ.get("ELEVENLABS_VOICE_ID", "nPczCjzI2devNBz1zQrb")  # Brian
MODEL_ID = "eleven_multilingual_v2"
OUTPUT_FORMAT = "mp3_44100_128"


def load_api_key() -> str:
    """Load ELEVENLABS_API_KEY from environment or nearest .env file."""
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if key:
        return key

    env_candidates = [
        os.path.join(os.getcwd(), ".env"),
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"),
    ]
    for env_path in env_candidates:
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    if k.strip() == "ELEVENLABS_API_KEY":
                        return v.strip().strip('"').strip("'")
    return ""


def enhance_text_for_documentary(text: str) -> str:
    """Strip [emotion] tags and format Thai narration with clean pauses for TTS."""
    lines = [
        l.strip()
        for l in text.splitlines()
        if l.strip() and not l.strip().startswith("#") and not l.strip().startswith("---")
    ]
    enhanced_lines = []
    for line in lines:
        cleaned = re.sub(r"\[[^\]]+\]\s*", "", line)
        cleaned = cleaned.replace("...", "... ").replace("?", "? ")
        cleaned = re.sub(r"[ ]{2,}", " ", cleaned).strip()
        if cleaned:
            enhanced_lines.append(cleaned)
    return "\n\n".join(enhanced_lines)


def get_mp3_duration_rough(file_path: str) -> float:
    """Estimate MP3 duration from file size at 128 kbps bitrate."""
    if not os.path.exists(file_path):
        return 75.0
    size_bytes = os.path.getsize(file_path)
    return max(size_bytes / 16000.0, 10.0)


def generate_voice_file(voice_txt_path: str, output_dir: str) -> bool:
    """Read voice.txt, call ElevenLabs API, and save voice.mp3 & subtitles.srt."""
    api_key = load_api_key()
    if not api_key or api_key == "your_elevenlabs_api_key_here":
        print("Error: ELEVENLABS_API_KEY is not set. Copy .env.example to .env and add your key.")
        return False

    if not os.path.exists(voice_txt_path):
        print(f"Error: File not found: {voice_txt_path}")
        return False

    with open(voice_txt_path, "r", encoding="utf-8-sig") as f:
        content = f.read()

    raw_spoken = content.split("---", 1)[1].strip() if "---" in content else content.strip()
    enhanced_spoken = enhance_text_for_documentary(raw_spoken)
    if not enhanced_spoken:
        print("Error: No spoken text found in voice.txt.")
        return False

    voices_to_try = [
        ("Primary Narrator", DEFAULT_VOICE_ID),
        ("Connery Fallback", "vLZJLcQMJCqxjrHGEVDO"),
    ]

    audio_bytes = None
    for vname, vid in voices_to_try:
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format={OUTPUT_FORMAT}"
        headers = {
            "xi-api-key": api_key,
            "Content-Type": "application/json",
        }
        payload = {
            "text": enhanced_spoken,
            "model_id": MODEL_ID,
            "voice_settings": {
                "stability": 0.50,
                "similarity_boost": 0.75,
                "style": 0.0,
                "use_speaker_boost": True,
            },
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            print(f"Generating voice via ElevenLabs [{vname}]...")
            with urllib.request.urlopen(req, timeout=120) as resp:
                audio_bytes = resp.read()
                print(f"Success with {vname} ({len(audio_bytes) / 1024:.1f} KB)")
                break
        except urllib.error.HTTPError as e:
            print(f"Warning: Voice {vname} failed (HTTP {e.code}). Trying fallback...")
        except Exception as e:
            print(f"Warning: Voice {vname} error: {e}")

    if not audio_bytes:
        print("Error: All voices failed to generate.")
        return False

    os.makedirs(output_dir, exist_ok=True)
    audio_out_path = os.path.join(output_dir, "voice.mp3")
    with open(audio_out_path, "wb") as af:
        af.write(audio_bytes)

    actual_duration = get_mp3_duration_rough(audio_out_path)
    print(f"Saved: {audio_out_path} (~{actual_duration:.1f}s)")

    srt_out_path = os.path.join(output_dir, "subtitles.srt")
    generate_srt_from_voice(voice_txt_path, srt_out_path, actual_duration)
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/elevenlabs_tts.py <path/to/voice.txt> [output_dir]")
        sys.exit(1)

    v_path = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) >= 3 else os.path.dirname(os.path.abspath(v_path))
    ok = generate_voice_file(v_path, out_dir)
    sys.exit(0 if ok else 1)
