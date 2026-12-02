# History AI Production Studio

**Revision 2026.12 — 20-Scene Speech-Driven Edition**

> **Production-Control Model:** `historical verification → 20-beat speech script → canonical continuity → visual prompt engineering → audio separation → subtitle alignment → final QC`
> Cinematic intensity is a presentation layer; it must **never** override historical evidence.

ระบบผลิตสารคดีประวัติศาสตร์แนวตั้ง (`9:16`, **20 ฉาก ตามจังหวะคำพูด**, 160–200 วินาที) แบบ **Engine-Independent** (รองรับ Veo 3.1, Omni Flash, Seedance 2.0, Kling, Sora) — ออกแบบมาเพื่อสร้างชุดไฟล์โปรดักชันมาตรฐาน **11 ไฟล์ต่อตอน** ตั้งแต่ด่าน Pre-Flight Fact-Check, บทพากย์ 20 จังหวะ (`1 คำพูด = 1 ฉาก`), แผ่น Asset Reference, ปก 9:16, แผ่น Storyboard 2x2 ทั้ง 20 ฉาก, คำสั่ง Storyboard-to-Video (S2V) ที่ใช้เสียง Physical Foley 100%, ซับไตเติลภาษาไทยซิงค์เสียงด้วย Whisper แบบตัด Dead Air, ไปจนถึง Interactive Dark-Mode Dashboard 9 แท็บ

---

## Production Pipeline Architecture

```mermaid
flowchart TD
    Topic["0. Pre-Flight Plan Check<br/>Fact-Check + 20-Scene Speech Arc + Safety Gates"] --> Rules[".agents/rules/<br/>pre_flight_check + history_prompt_override + video_prompt_pro"]
    Rules --> Skills[".agents/skills/<br/>history-script-generator + video-prompt-pro"]
    Skills --> Audio["STEP 0: voice.txt (20 Spoken Beats, 360–460 Thai Words)<br/>+ ambient_sound_prompt.txt (10 Paired Blocks, Instrumental)"]
    Audio --> Step1["STEP 1: Visual Assets<br/>CHAR / LOC / VEH / PROP"]
    Audio --> Step2["STEP 2: 9:16 Cinematic Thumbnail<br/>Stacked Antique-Gold Thai Overlay"]
    Audio --> Step3["STEP 3: Verbatim 2x2 Storyboard Sheets<br/>SCENE_01..20_STORYBOARD_*.png"]
    Audio --> Step4["STEP 4: Clean S2V Motion + Pure Physical Foley SFX<br/>storyboard_to_video/SCENE_01..20_S2V_*.txt"]
    Audio --> TTS["scripts/elevenlabs_tts.py or Studio TTS"]
    TTS --> Sync["mcp_sub_server (MCP) / sync_subs.py<br/>Whisper Sub-Second + Dead-Air Trim -> subtitles.srt"]
    Step1 & Step2 & Step3 & Step4 & Sync --> Dash["build_dashboard.py -> dashboard.html (9 Tabs)"]
```

---

## Repository Structure

```text
history-ai-production-studio/
├── .agents/
│   ├── mcp_config.json                        # Portable MCP config (thai-sub-aligner)
│   ├── rules/
│   │   ├── pre_flight_check.md                # Mandatory historical fact-check & approval gate
│   │   ├── history_prompt_override.md         # 16-Tag modular format & 16 production invariants
│   │   └── video_prompt_pro.md                # Video Prompt Pro 3.0 physical & camera rules
│   └── skills/
│       ├── history-script-generator/          # 4-Step pipeline, 16 core rules, dashboard & sync
│       │   ├── SKILL.md
│       │   ├── Storyboard_Format.md
│       │   ├── references/
│       │   │   ├── ambient_sound_and_music_guide.md
│       │   │   ├── thumbnail_prompt_framework.md
│       │   │   └── timed_shot_cut_and_sfx_guide.md
│       │   └── scripts/
│       │       ├── build_dashboard.py
│       │       └── sync_subs.py
│       └── video-prompt-pro/
│           └── SKILL.md                       # Full 3.0 AI video physics & biomechanics manual
├── mcp_sub_server/                            # Stdio MCP server for Thai dead-air subtitle sync
│   ├── __init__.py
│   ├── server.py
│   ├── dead_air_aligner.py
│   ├── direct_aligner.py
│   └── aligner.py
├── scripts/                                   # Reusable production CLI utilities
│   ├── elevenlabs_tts.py                      # Env-based ElevenLabs TTS + SRT generator
│   ├── generate_srt.py                        # FFmpeg silence-aware SRT generator
│   └── split_s2v.py                           # Split storyboard_to_video.txt into per-scene files
├── script-bot/                                # Interactive CLI launcher for Antigravity (agy)
│   ├── package.json
│   └── index.js
├── docs/                                      # Historical prompt frameworks & design references
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## 11-File Episode Output Standard

ทุกตอนที่ผลิตโดยระบบนี้จะสร้างโครงสร้างมาตรฐาน 11 ไฟล์:

```text
[Series_Folder]/[Episode_Folder]/
├── Header_History.txt               # Google Flow 4-Step Master Header + SAVE AS checklist (SCENE 01–20)
├── script.txt                       # 16-Tag Modular Scene Breakdown (20 Scenes: IMAGE + I2V + SFX)
├── voice.txt                        # 20 spoken beats (360–460 Thai words) + [emotion] tags + Dilemma CTA
├── storyboard_sheets.txt            # 2x2 Grid Verbatim Storyboard Prompts (SCENE 01–20)
├── storyboard_to_video.txt          # Master S2V Motion Prompts (SCENE 01–20)
├── storyboard_to_video/             # Individual 1-click S2V files (SCENE_01..20_S2V_*.txt)
├── subtitles.srt                    # 5–7 words/line, verbatim Thai, dead-air trimmed
├── ambient_sound_prompt.txt         # 10 paired-scene timecode blocks (Scenes 01–02 ... 19–20 + Outro)
├── build_dashboard.py               # Interactive dark-mode dashboard builder
├── sync_subs.py                     # Whisper audio-aligned subtitle synchronizer
└── dashboard.html                   # 6-Step Copy-Box Interactive Production Dashboard
```

---

## Quick Start

### 1. Python Environment (MCP Server, Whisper Sync, Dashboard)

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Environment Variables (Optional — for ElevenLabs TTS)

```bash
copy .env.example .env
# Edit .env and set ELEVENLABS_API_KEY=...
```

### 3. Run Production Utilities on Any Episode Folder

```bash
# Build interactive 9-tab dark-mode dashboard
python .agents/skills/history-script-generator/scripts/build_dashboard.py <path/to/episode_dir>

# Auto-sync subtitles.srt to voiceover audio (.mp3/.wav/.m4a) with dead-air removal
python .agents/skills/history-script-generator/scripts/sync_subs.py <path/to/episode_dir>

# Split master storyboard_to_video.txt into individual SCENE_XX_S2V_*.txt files
python scripts/split_s2v.py <path/to/episode_dir>

# Run the Thai Subtitle Aligner MCP Server directly
python -m mcp_sub_server.server
```

### 4. Interactive Script Bot (Node.js)

```bash
cd script-bot
npm install
npm start
```

---

## Uploading This Repo to GitHub

This folder is already initialized with Git on branch `main`. To push it to your GitHub account:

1. Create an empty repository on GitHub (e.g., `history-ai-production-studio`) **without** adding a README or `.gitignore`.
2. Run inside this folder:

```powershell
git config user.name "Your Name"
git config user.email "your-email@example.com"
git remote add origin https://github.com/<YOUR_USERNAME>/history-ai-production-studio.git
git push -u origin main
```
