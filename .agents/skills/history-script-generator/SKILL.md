---
name: history-script-generator
description: >-
  Use this skill whenever the user asks to write, generate, or create a historical documentary script,
  a story script, or mentions history topics (e.g. "เขียนเรื่อง พระเอกาทศรถ", "ทำสารคดีประวัติศาสตร์",
  "มองโกลบุกเวียดนาม", "มองโกลบุกยุโรป", "มองโกลบุกแบกแดด", "มองโกลบุกล้านนา", "AI_History_...").
---

# History Script Generator Skill (Master Production Standard — Rev. 2026.12)

> **Production-Control Model:** `historical verification → canonical continuity → visual prompt engineering → audio separation → subtitle alignment → final QC`
> Cinematic intensity is a presentation layer; it must **never** override historical evidence.

> **Mandatory First Step:** Before writing any episode files for a new historical topic, execute the Pre-Flight Plan Check in [pre_flight_check.md](../../rules/pre_flight_check.md) (fact-check timeline, forces, equipment, and metaphors, confirm canonical scene duration, and wait for explicit user approval).

---

## 1. The Official 4-Step History Production Pipeline

```text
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
[STEP 3: 2x2 Grid Scene Storyboard Sheets (SCENE 01–10)]
- 4 chronological panels per scene in a 2x2 grid with thin black borders
- In-frame top-left timestamps matching [TIMED SHOT CUT & SFX] exactly
- Verbatim direct-prompt block (never summarized) -> SAVE AS: SCENE_XX_STORYBOARD_[Title].png
         ↓
[STEP 4: Storyboard-to-Video (S2V) Prompts]
- Master collection: storyboard_to_video.txt
- Individual per-scene files: storyboard_to_video/SCENE_XX_S2V_[Title].txt
- Timed S2V audio uses 100% physical Foley by default (SFX ONLY — zero music/melody);
  music is handled separately in ambient_sound_prompt.txt when MUSIC MODE is selected.
```

---

## 2. The 16 Invariant Core Rules (กฎเหล็ก 16 ข้อ)

1. **16-Tag Modular Format with Timed Shot Cut & SFX (`script.txt`):**
   ทุกฉากใน `script.txt` ต้องใช้โครงสร้างโมดูลาร์ 16 แท็กเต็มรูปแบบตาม [history_prompt_override.md](../../rules/history_prompt_override.md):
   - ส่วนหัวฉาก: `SCENE XX — [ชื่อฉากภาษาไทย]`, `REF: [LOC-X] [VEH-X] [CHAR-X] [PROP-X]`, `VOICE: [emotion] [บทพากย์อ้างอิงประจำฉาก]`
   - `IMAGE PROMPT`: ครบทั้ง 16 แท็ก (`[MASTER CONTINUITY]`, `[HISTORICAL CONTEXT]`, `[CHARACTER]`, `[LOCATION]`, `[WARDROBE / EQUIPMENT]`, `[SUBJECT]`, `[ACTION]`, `[CAMERA]`, `[LIGHTING]`, `[ENVIRONMENT]`, `[DIALOGUE]`, `[AUDIO]`, `[TIMING]`, `[CONTINUITY]`, `[NEGATIVE]`, `[OUTPUT]`)
   - `I2V PROMPT + SHOT CUT + SFX`: ครบทั้ง 16 แท็ก พร้อม `[STORYBOARD INPUT]` และ `[TIMED SHOT CUT & SFX]` ที่จับคู่ `[SHOT]` กับ `[SFX]` ทีละช่วงเวลา

2. **Full 4-Step Pipeline Header (`Header_History.txt`):**
   ต้องเริ่มด้วย Asset Generation & Naming Checklist ที่มี `SAVE AS:` ครบทุกรายการ และไล่เรียงครบทั้ง 4 ขั้นตอน (`STEP 1` Visual Assets -> `STEP 2` Thumbnail -> `STEP 3` 2x2 Storyboard Sheets พร้อมคำสั่ง `DO NOT SUMMARIZE` -> `STEP 4` S2V Prompts)

3. **Clean Separation of Narration vs Execution Prompts:**
   - บทพากย์ต้นฉบับฉบับเต็ม (สำหรับ TTS) ต้องอยู่ใน `voice.txt` เท่านั้น
   - ใน `script.txt` อนุญาตเฉพาะบรรทัดอ้างอิง `VOICE: [emotion] ...` ใต้หัวฉากเพื่อให้จับคู่ภาพกับเสียงได้ 1:1
   - ห้ามใส่บล็อก `[VOICEOVER]` หรือบทพากย์ลงใน `Header_History.txt` หรือไฟล์ `storyboard_to_video/SCENE_*.txt` เด็ดขาด (ไฟล์ S2V ต้องขึ้นต้นตรงๆ ด้วย `SCENE XX -- [Title]` และ `REF: ...`)

4. **Voiceover Duration Target:**
   บทพากย์ใน `voice.txt` ให้กำหนดจาก **เป้าหมายระยะเวลาของเสียงจริง** ไม่ใช่จำนวนคำตายตัว โดยใช้ **180–230 คำภาษาไทย** เป็นช่วงวางแผนสำหรับคลิป ~80 วินาที และตรวจระยะเวลาจริงจากไฟล์ TTS ก่อนล็อก Timecode

5. **Single English Emotion Tags (`voice.txt`):**
   ทุกย่อหน้า/จังหวะใน `voice.txt` ต้องขึ้นต้นด้วย Emotion Tag ภาษาอังกฤษในวงเล็บเหลี่ยม เช่น `[somber]`, `[tense]`, `[epic]`, `[melancholic]`, `[desperate]`, `[mysterious]`, `[authoritative]`, `[calm]`, `[dramatic]`, `[serious]`

6. **Punchy Dilemma Question CTA:**
   ประโยคสุดท้ายของ `voice.txt` ต้องปิดด้วยคำถามปลายเปิดชวนคิดเพียงอย่างเดียว **ห้ามใส่** คำขอให้กดไลก์/กดติดตาม/คอมเมนต์เด็ดขาด

7. **Subtitles 5–7 Words per Line (`subtitles.srt`):**
   แบ่งซับไตเติลบรรทัดละ **5–7 คำภาษาไทย** ห้ามตัดคำขาดกลางพยางค์หรือฉีกชื่อเฉพาะทางประวัติศาสตร์

8. **1-to-1 Visual-to-Voice Synchronization:**
   `IMAGE PROMPT` และ `I2V PROMPT` ของทุกฉากต้องเล่าเหตุการณ์ ตัวละคร และวัตถุตรงกับประโยคพากย์ของฉากนั้นแบบ 1 ต่อ 1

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
    ทุกตอนต้องส่งมอบไฟล์ครบทั้ง 11 รายการ (ดูโครงสร้างในหัวข้อ 4)

16. **Verbatim Direct-Prompt Storyboard Format (Anti-Summarization):**
    ทุกฉากใน `storyboard_sheets.txt` และ Step 3 ของ `Header_History.txt` ต้องเขียนเป็นบล็อกคำสั่งที่คัดลอกไปรันได้ทันที 100% โดยไม่ใช้หัวข้อเทียมที่กระตุ้นให้ AI ย่อความ และต้องปฏิบัติตามกฎ 4-Panel Timing Lock ใน [Storyboard_Format.md](./Storyboard_Format.md)

---

## 3. Engine-Independent Production Standard

- Workflow **ไม่ผูกกับชื่อหรือโฟลเดอร์ของโมเดลวิดีโอใดโดยเฉพาะ** (`Veo 3.1`, `Omni Flash`, `Seedance 2.0`, `Kling`, `Sora` เป็นเพียงตัวเลือกปลายทางตอน Render)
- กำหนด **Canonical Scene Duration** (เช่น 8 วินาที 4 × 2.0s หรือ 10 วินาที 4 × 2.5s) ตาม Project Brief และข้อจำกัดของเครื่องมือที่เลือกใช้
- `script.txt`, `storyboard_sheets.txt`, `storyboard_to_video.txt` และไฟล์ S2V รายฉากต้องใช้ชุดเวลาเดียวกันเป็น **Single Source of Truth**
- `build_dashboard.py` และ `sync_subs.py` เป็น Project-level utilities — ห้ามคัดลอกแยกซ้ำลงโฟลเดอร์ย่อยตามชื่อโมเดล

---

## 4. Standard 11-File Episode Directory Structure

Output base directory defaults to `./outputs/history_prompts/` (override via `HISTORY_OUTPUT_DIR`):

```text
[Series_Folder]/[Episode_Folder]/
├── Header_History.txt             # Master Flow Header (4-step pipeline + SAVE AS checklist)
├── script.txt                     # 16-Tag Modular Script Format (all scenes)
├── voice.txt                      # Planned 180–230 Thai words + [emotion] tags + Dilemma CTA
├── storyboard_sheets.txt          # Verbatim 2x2 Grid Storyboard prompts + timecodes
├── storyboard_to_video.txt        # Master clean S2V prompt collection
├── storyboard_to_video/           # Individual 1-click S2V files
│   ├── SCENE_01_S2V_[Title].txt
│   ├── SCENE_02_S2V_[Title].txt
│   └── ...
├── subtitles.srt                  # 5–7 words/line, verbatim Thai, dead-air trimmed
├── ambient_sound_prompt.txt       # Paired-scene 20s audio plan (MUSIC MODE or PURE ENVIRONMENT MODE)
├── build_dashboard.py             # Dark-mode glassmorphic dashboard generator (9 Tabs)
├── sync_subs.py                   # Whisper audio-aligned subtitle synchronizer
└── dashboard.html                 # Generated interactive production dashboard
```

---

## 5. Built-in Production Scripts

- **[scripts/build_dashboard.py](./scripts/build_dashboard.py)** — Builds `dashboard.html` with 9 interactive tabs (`Thumbnail`, `References`, `Scenes`, `Storyboard Sheets`, `Voice`, `Ambient`, `Subtitles`, `Header`, `S2V`) and 1-click copy buttons.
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
- **[references/ambient_sound_and_music_guide.md](./references/ambient_sound_and_music_guide.md)** — 4-track audio hierarchy, MUSIC MODE vs PURE ENVIRONMENT MODE, and 8 historical music styles.
- **[references/timed_shot_cut_and_sfx_guide.md](./references/timed_shot_cut_and_sfx_guide.md)** — 4-beat temporal architecture and 100% pure physical Foley SFX rules.
- **[../video-prompt-pro/SKILL.md](../video-prompt-pro/SKILL.md)** — Video Prompt Pro 3.0 full physical prompting manual.
