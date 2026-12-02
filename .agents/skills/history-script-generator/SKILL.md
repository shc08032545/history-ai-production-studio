---
name: history-script-generator
description: >-
  Use this skill whenever the user asks to write, generate, or create a historical documentary script,
  a story script, or mentions history topics (e.g. "เขียนเรื่อง พระเอกาทศรถ", "ทำสารคดีประวัติศาสตร์",
  "มองโกลบุกเวียดนาม", "มองโกลบุกยุโรป", "มองโกลบุกแบกแดด", "มองโกลบุกล้านนา", "AI_History_...").
---

# History Script Generator Skill (Master Production Standard — 20-Scene Speech-Driven Edition, Rev. 2026.12)

> **Production-Control Model:** `historical verification → 20-beat speech script → canonical continuity → visual prompt engineering → audio separation → subtitle alignment → final QC`
> Cinematic intensity is a presentation layer; it must **never** override historical evidence.

> **Mandatory First Step:** Before writing any episode files for a new historical topic, execute the Pre-Flight Plan Check in [pre_flight_check.md](../../rules/pre_flight_check.md) (fact-check timeline, forces, equipment, and metaphors, outline the **20-scene speech-driven arc**, confirm canonical scene duration, and wait for explicit user approval).

---

## 1. The Official 4-Step History Production Pipeline (20 Scenes — Speech-Driven)

```text
[STEP 0: 20-Beat Speech Script (voice.txt)]
- Write 20 spoken narration beats (Beat 01–20), ~18–24 Thai words/beat (360–460 words total)
- Each spoken beat drives exactly ONE scene (1 spoken beat = 1 scene)
- Beat 20 ends with a punchy Dilemma Question CTA
         ↓
[STEP 1: Visual Asset Generation & Naming]
- Characters (3-angle turnaround sheets) -> SAVE AS: CHAR_X_[Name].png
- Locations (Master environment prompts) -> SAVE AS: LOC_X_[Name].png
- Vehicles & Siege Engines               -> SAVE AS: VEH_X_[Name].png
- Props & Weapons                        -> SAVE AS: PROP_X_[Name].png
         ↓
[STEP 2: Cinematic Thumbnail Generation (9:16)]
- Historical Cinematic Poster Framework (sharp contextual background, hero 40–50%)
- Multi-line Thai Text Overlay with blank lines between phrases
- Antique-gold engraved lettering -> SAVE AS: THUMBNAIL_[Title].png
         ↓
[STEP 3: 2x2 Grid Scene Storyboard Sheets (SCENE 01–20)]
- 4 chronological panels per scene in a 2x2 grid with thin black borders
- In-frame top-left timestamps matching [TIMED SHOT CUT & SFX] exactly
- Verbatim direct-prompt block (never summarized) -> SAVE AS: SCENE_01..20_STORYBOARD_[Title].png
         ↓
[STEP 4: Storyboard-to-Video (S2V) Prompts (SCENE 01–20)]
- Master collection: storyboard_to_video.txt
- Individual per-scene files: storyboard_to_video/SCENE_01..20_S2V_[Title].txt
- Timed S2V audio uses 100% physical Foley by default (SFX ONLY — zero music/melody);
  music is handled separately in ambient_sound_prompt.txt when MUSIC MODE is selected.
```

---

## 2. The 16 Invariant Core Rules (กฎเหล็ก 16 ข้อ — มาตรฐาน 20 ฉากตามคำพูด)

1. **16-Tag Modular Format with Timed Shot Cut & SFX (`script.txt`):**
   ทุกฉากตั้งแต่ **`SCENE 01` ถึง `SCENE 20`** ใน `script.txt` ต้องใช้โครงสร้างโมดูลาร์ 16 แท็กเต็มรูปแบบตาม [history_prompt_override.md](../../rules/history_prompt_override.md):
   - ส่วนหัวฉาก: `SCENE XX — [ชื่อฉากภาษาไทย]`, `REF: [LOC-X] [VEH-X] [CHAR-X] [PROP-X]`, `VOICE: [emotion] [บทพากย์ประจำฉากที่ XX]`
   - `IMAGE PROMPT`: ครบทั้ง 16 แท็ก (`[MASTER CONTINUITY]`, `[HISTORICAL CONTEXT]`, `[CHARACTER]`, `[LOCATION]`, `[WARDROBE / EQUIPMENT]`, `[SUBJECT]`, `[ACTION]`, `[CAMERA]`, `[LIGHTING]`, `[ENVIRONMENT]`, `[DIALOGUE]`, `[AUDIO]`, `[TIMING]`, `[CONTINUITY]`, `[NEGATIVE]`, `[OUTPUT]`)
   - `I2V PROMPT + SHOT CUT + SFX`: ครบทั้ง 16 แท็ก พร้อม `[STORYBOARD INPUT]` และ `[TIMED SHOT CUT & SFX]` ที่จับคู่ `[SHOT]` กับ `[SFX]` ทีละช่วงเวลา

2. **Full 4-Step Pipeline Header (`Header_History.txt`):**
   ต้องเริ่มด้วย Asset Generation & Naming Checklist ที่มี `SAVE AS:` ครบทุกรายการตั้งแต่ `SCENE 01` ถึง `SCENE 20` และไล่เรียงครบทั้ง 4 ขั้นตอน (`STEP 1` Visual Assets -> `STEP 2` Thumbnail -> `STEP 3` 2x2 Storyboard Sheets `SCENE 01–20` พร้อมคำสั่ง `DO NOT SUMMARIZE` -> `STEP 4` S2V Prompts `SCENE 01–20`)

3. **Clean Separation of Narration vs Execution Prompts:**
   - บทพากย์ต้นฉบับฉบับเต็มทั้ง 20 จังหวะ (สำหรับ TTS) ต้องอยู่ใน `voice.txt` เท่านั้น
   - ใน `script.txt` อนุญาตเฉพาะบรรทัดอ้างอิง `VOICE: [emotion] ...` ใต้หัวฉากเพื่อให้จับคู่ภาพกับเสียงได้ 1:1
   - ห้ามใส่บล็อก `[VOICEOVER]` หรือบทพากย์ลงใน `Header_History.txt` หรือไฟล์ `storyboard_to_video/SCENE_*.txt` เด็ดขาด (ไฟล์ S2V ต้องขึ้นต้นตรงๆ ด้วย `SCENE XX -- [Title]` และ `REF: ...`)

4. **20-Beat Speech-Driven Voiceover Duration Target:**
   บทพากย์ใน `voice.txt` ต้องแบ่งเป็น **20 จังหวะคำพูด (20 Beats / 20 ย่อหน้า — 1 คำพูดต่อ 1 ฉาก)** โดยกำหนดจากเป้าหมายระยะเวลาของเสียงจริง ใช้ช่วง **360–460 คำภาษาไทย** (~18–24 คำต่อฉาก) เป็นช่วงวางแผนสำหรับคลิป 20 ฉาก (~160–200 วินาที) และตรวจระยะเวลาจริงจากไฟล์ TTS ก่อนล็อก Timecode (ห้ามต่ำกว่า 300 คำหรือน้อยกว่า 20 จังหวะ)

5. **Single English Emotion Tags (`voice.txt`):**
   ทุกย่อหน้า (ทั้ง 20 จังหวะ) ใน `voice.txt` ต้องขึ้นต้นด้วย Emotion Tag ภาษาอังกฤษในวงเล็บเหลี่ยม เช่น `[somber]`, `[tense]`, `[epic]`, `[melancholic]`, `[desperate]`, `[mysterious]`, `[authoritative]`, `[calm]`, `[dramatic]`, `[serious]`

6. **Punchy Dilemma Question CTA (Beat 20):**
   ประโยคสุดท้ายของบทพากย์ (จังหวะที่ 20 / `SCENE 20`) ต้องปิดด้วยคำถามปลายเปิดชวนคิดเพียงอย่างเดียว **ห้ามใส่** คำขอให้กดไลก์/กดติดตาม/คอมเมนต์เด็ดขาด

7. **Subtitles 5–7 Words per Line (`subtitles.srt`):**
   แบ่งซับไตเติลบรรทัดละ **5–7 คำภาษาไทย** ห้ามตัดคำขาดกลางพยางค์หรือฉีกชื่อเฉพาะทางประวัติศาสตร์

8. **1-to-1 Speech-Driven Visual Synchronization (20 คำพูด ↔ 20 ฉาก):**
   `voice.txt` เป็นต้นทางของทุกฉาก — `IMAGE PROMPT`, `2x2 Storyboard Sheet`, และ `I2V PROMPT` ของฉากที่ `XX` (`01`–`20`) ต้องเล่าเหตุการณ์ ตัวละคร และวัตถุตรงกับประโยคพากย์จังหวะที่ `XX` แบบ **1 ต่อ 1** เสมอ

9. **Video Prompt Pro 3.0 Physical Realism Standard:**
   ทุก `I2V PROMPT` ต้องปฏิบัติตามกฎฟิสิกส์ ชีวกลศาสตร์ และเลนส์กล้องใน [video-prompt-pro/SKILL.md](../video-prompt-pro/SKILL.md) (Master Priority: `PHYSICS > SPATIAL LOGIC > TEMPORAL LOGIC > CAUSE/EFFECT > BIOMECHANICS > OBJECT INTERACTION > CAMERA > LIGHT > MATERIAL > STYLE`)

10. **Auto Audio-Aligned Subtitle Sync (`sync_subs.py` / MCP):**
    เมื่อมีไฟล์เสียงพากย์ (`.mp3`, `.wav`, `.m4a`) ในโฟลเดอร์ตอน ให้รัน `python sync_subs.py` (หรือเรียก MCP tool `generate_thai_subtitles`) เพื่อล็อก Timecode ตรงเสียงพูดจริงด้วย speech-to-text alignment (`faster-whisper` หรือผู้ให้บริการที่รองรับภาษาไทย), คงข้อความ Verbatim 100% จาก `voice.txt`, ตัดซับช่วง Dead Air (`>= 0.15s`), และสั่ง Rebuild `dashboard.html` อัตโนมัติ

11. **Historical Realism & Non-Literal Metaphor Rule:**
    ห้ามแปลอุปมาหรือสำนวนในบทพากย์เป็นภาพที่ผิดข้อเท็จจริงทางประวัติศาสตร์ (เช่น "ทะเลกลืนกินผู้รุกราน" = กองเรือถอยทัพฝ่ามรสุมเลือนหายไปในหมอกฝน ไม่ใช่เรือจมหมดทุกลำ)

12. **Strict SFX ONLY in I2V Prompts (Zero Music / Zero Melody):**
    ห้ามใส่เครื่องดนตรีหรือทำนองแอบแฝง (`contrabass drone`, `cello`, `morin khuur`, `gamelan`, `flute`, `synth pad`, `strings`, `bass note`) ใน `[AUDIO]` และ `[TIMED SHOT CUT & SFX]` เด็ดขาด — ต้องเป็น Physical Foley Audio กายภาพที่เกิดจากวัตถุในเฟรม 100%

13. **Practical Historical Physics & Tactical Realism:**
    - คุมความถูกต้องของอาวุธและเครื่องแบบ (หน่วยคุ้มกันไร้อาวุธห้ามใส่ธนู/เกราะหนัก)
    - ห้ามระเบิดแบบฮอลลีวูด (`oil jars detonate`, `exploding supply wagons`) ให้ใช้การติดไฟและควันตามฟิสิกส์จริง
    - การเคลื่อนที่ในโคลน/น้ำต้องคำนึงถึงมวลและแรงเฉื่อยจริง

14. **Historical Cinematic Thumbnail Framework:**
    ภาพปกทุกตอนต้องทำตาม [references/thumbnail_prompt_framework.md](./references/thumbnail_prompt_framework.md) — พระเอกเด่น 40–50% ของเฟรม ฉากหลังคมชัดไม่เบลอ พร้อม Multi-Line Thai Text Overlay แบบเว้นบรรทัดระหว่างกลุ่มคำ

15. **11-File Master Project Directory Standard:**
    ทุกตอนต้องส่งมอบไฟล์ครบทั้ง 11 รายการ ครอบคลุมครบทั้ง **20 ฉาก** (ดูโครงสร้างในหัวข้อ 4)

16. **Verbatim Direct-Prompt Storyboard Format (Anti-Summarization):**
    ทุกฉาก (`SCENE 01`–`SCENE 20`) ใน `storyboard_sheets.txt` และ Step 3 ของ `Header_History.txt` ต้องเขียนเป็นบล็อกคำสั่งที่คัดลอกไปรันได้ทันที 100% โดยไม่ใช้หัวข้อเทียมที่กระตุ้นให้ AI ย่อความ และต้องปฏิบัติตามกฎ 4-Panel Timing Lock ใน [Storyboard_Format.md](./Storyboard_Format.md)

---

## 3. Engine-Independent 20-Scene Duration Standard

- Workflow **ไม่ผูกกับชื่อหรือโฟลเดอร์ของโมเดลวิดีโอใดโดยเฉพาะ** (`Veo 3.1`, `Omni Flash`, `Seedance 2.0`, `Kling`, `Sora` เป็นเพียงตัวเลือกปลายทางตอน Render)
- กำหนด **Canonical Scene Duration** ตาม Project Brief และข้อจำกัดของเครื่องมือที่เลือกใช้:
  - **โหมด 8 วินาที/ฉาก (4 × 2.0s beats):** `20 ฉาก × 8 วินาที = 160 วินาที (~2 นาที 40 วินาที)`
  - **โหมด 10 วินาที/ฉาก (4 × 2.5s beats):** `20 ฉาก × 10 วินาที = 200 วินาที (~3 นาที 20 วินาที)`
- `script.txt`, `storyboard_sheets.txt`, `storyboard_to_video.txt` และไฟล์ S2V รายฉากทั้ง 20 ฉากต้องใช้ชุดเวลาเดียวกันเป็น **Single Source of Truth**
- `build_dashboard.py` และ `sync_subs.py` เป็น Project-level utilities — ห้ามคัดลอกแยกซ้ำลงโฟลเดอร์ย่อยตามชื่อโมเดล

---

## 4. Standard 11-File Episode Directory Structure (20 Scenes)

Output base directory defaults to `./outputs/history_prompts/` (override via `HISTORY_OUTPUT_DIR`):

```text
[Series_Folder]/[Episode_Folder]/
├── Header_History.txt             # Master Flow Header (4-step pipeline + SAVE AS checklist SCENE 01–20)
├── script.txt                     # 16-Tag Modular Script Format (20 scenes, 1-to-1 with voice.txt)
├── voice.txt                      # 20 spoken beats (360–460 Thai words) + [emotion] tags + Dilemma CTA
├── storyboard_sheets.txt          # Verbatim 2x2 Grid Storyboard prompts (SCENE 01–20)
├── storyboard_to_video.txt        # Master clean S2V prompt collection (SCENE 01–20)
├── storyboard_to_video/           # Individual 1-click S2V files (20 files)
│   ├── SCENE_01_S2V_[Title].txt
│   ├── ...
│   └── SCENE_20_S2V_[Title].txt
├── subtitles.srt                  # 5–7 words/line, verbatim Thai, dead-air trimmed
├── ambient_sound_prompt.txt       # 10 paired-scene blocks (Scenes 01–02 ... 19–20 + Outro Fade)
├── build_dashboard.py             # Dark-mode glassmorphic dashboard generator (9 Tabs)
├── sync_subs.py                   # Whisper audio-aligned subtitle synchronizer
└── dashboard.html                 # Generated interactive production dashboard
```

---

## 5. Built-in Production Scripts

- **[scripts/build_dashboard.py](./scripts/build_dashboard.py)** — Builds a clean 6-step Copy-Box `dashboard.html` (`1. Assets` [Character/Location/Vehicle/Prop/Thumbnail], `2. คำพูด`, `3. Storyboard Sheets`, `4. Storyboard to Video`, `5. Subtitles`, `6. Ambient & Header`) with 1-click copy cards, quick-jump bar, and saved progress.
  ```bash
  python build_dashboard.py [episode_dir] [--serve 8080 | --open]
  ```
- **[scripts/sync_subs.py](./scripts/sync_subs.py)** — Aligns `subtitles.srt` to the episode's `.mp3`/`.wav`/`.m4a` voiceover via `faster-whisper`, preserves dead-air silence gaps, and rebuilds `dashboard.html`.
  ```bash
  python sync_subs.py [episode_dir]
  ```

---

## 6. Reference Manuals

- **[Storyboard_Format.md](./Storyboard_Format.md)** — Master 2x2 storyboard panel & timing lock specification.
- **[references/thumbnail_prompt_framework.md](./references/thumbnail_prompt_framework.md)** — 9:16 historical poster & multi-line Thai typography standard.
- **[references/ambient_sound_and_music_guide.md](./references/ambient_sound_and_music_guide.md)** — 4-track audio hierarchy, 10 paired-scene timecode blocks (20 scenes), MUSIC MODE vs PURE ENVIRONMENT MODE, and 8 historical music styles.
- **[references/timed_shot_cut_and_sfx_guide.md](./references/timed_shot_cut_and_sfx_guide.md)** — 4-beat temporal architecture and 100% pure physical Foley SFX rules.
- **[../video-prompt-pro/SKILL.md](../video-prompt-pro/SKILL.md)** — Video Prompt Pro 3.0 full physical prompting manual.
