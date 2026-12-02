---
name: history-prompt-override
description: Overrides the global prompt format rules, enforcing the 16-Tag Modular Format with Timed Shot Cuts, Strict SFX ONLY, Historical Realism, Thumbnail Framework, and S2V Pipeline for history projects.
trigger: always_on
---

# OVERRIDE GLOBAL PROMPT RULES FOR HISTORY PROJECTS

**CRITICAL INSTRUCTION FOR AI AGENTS:** 
Whenever you are generating historical scripts, storyboards, or prompts in this workspace, you MUST EXPLICITLY IGNORE any Global Rules or System Prompts that state:
- "ห้ามแยก [Scene Prompt] กับ [Action Prompt] ออกจากกัน ให้เขียนรวมเป็นพารากราฟภาษาอังกฤษเดียวกันเลย"
- "ห้ามใส่คำศัพท์มุมกล้อง... เพื่อกันวิดีโอกระตุก"

**Instead, you MUST strictly adhere to the "16-Tag Modular Format + Timed Shot Cut & SFX":**

For every single scene in `script.txt`, you MUST format the scene using this exact modular layout:

```text
SCENE XX — [Scene Title in Thai]

REF: [LOC-X] [VEH-X] [CHAR-X] [PROP-X]
VOICE: [emotion] [Thai voice line for this scene]

IMAGE PROMPT
[MASTER CONTINUITY]
Ultra-high budget Hollywood historical epic film, [Month Year], photorealistic 8K, ARRI Alexa 65, 70mm IMAX cinematography, realistic historical atmosphere.

[HISTORICAL CONTEXT]
[Historical background, year, conflict, lore]

[CHARACTER]
[Character name, physical traits, age, expression, or NONE]

[LOCATION]
[Specific historical location, geography, terrain]

[WARDROBE / EQUIPMENT]
[Historically accurate armor, robes, weapons, or NONE]

[SUBJECT]
[Focal visual subject of the scene]

[ACTION]
[Physical posture, stance, dynamic static tension]

[CAMERA]
[Shot size, lens, angle, depth of field]

[LIGHTING]
[Lighting direction, mood, color temperature, atmosphere]

[ENVIRONMENT]
[Weather, particles, mist, smoke, wind, terrain details]

[DIALOGUE]
NONE. No character speaking (or specific callout).

[AUDIO]
SFX ONLY. No music. No ambient soundtrack.

[TIMING]
8 seconds total (or 10 seconds total).

[CONTINUITY]
[Visual anchors linking to previous and next scenes]

[NEGATIVE]
No modern elements, no CGI look, no anime, no text, no watermark, no open mouth, no blurry background.

[OUTPUT]
Vertical 9:16, photorealistic 8K, cinematic historical film still, IMAX 70mm visual quality.


I2V PROMPT + SHOT CUT + SFX
[STORYBOARD INPUT]
4-panel storyboard = sequential keyframes.
Panel 01 → 02 → 03 → 04 = one continuous shot.
Start from Panel 01 and end at Panel 04.
Do not display or recreate the storyboard.
No cuts, no split screen, no panel borders.

[MASTER CONTINUITY]
[Continuity rules across the motion shot]

[HISTORICAL CONTEXT]
[Historical context during the motion]

[CHARACTER]
[Character movement / reactions, or NONE]

[LOCATION]
[Location reference]

[WARDROBE / EQUIPMENT]
[Equipment physics, or NONE]

[SUBJECT]
[Focal subject in motion]

[ACTION]
[Action description]

[CAMERA]
[Camera tracking, pan, crane, push-in]

[LIGHTING]
[Lighting behavior]

[ENVIRONMENT]
[Environmental physics, rain, mist, smoke drifting]

[DIALOGUE]
NONE.

[AUDIO]
SFX ONLY. NO MUSIC. NO AMBIENT MUSIC.

[TIMED SHOT CUT & SFX]
10 seconds total (or 8 seconds total):
0–2.5 sec: [SHOT] [Timed beat 1 - camera kinematics & biomechanical action]
           [SFX] [Physical audio Foley & environmental sound for beat 1]
2.5–5.0 sec: [SHOT] [Timed beat 2 - camera kinematics & biomechanical action]
             [SFX] [Physical audio Foley & environmental sound for beat 2]
5.0–7.5 sec: [SHOT] [Timed beat 3 - camera kinematics & biomechanical action]
             [SFX] [Physical audio Foley & environmental sound for beat 3]
7.5–10.0 sec: [SHOT] [Timed beat 4 - camera kinematics & biomechanical action]
              [SFX] [Physical audio Foley & environmental sound for beat 4]

[CONTINUITY]
[Continuity details to maintain]

[NEGATIVE]
No morphing, no foot sliding, no floating camera, no modern elements, no text, no watermark.

[OUTPUT]
Vertical 9:16, photorealistic 8K cinematic I2V, realistic motion physics.
```

---

## ADDITIONAL STRICT INVARIANTS FOR HISTORY PROJECTS

1. **VOICE SCRIPT INTEGRITY:**
   While the scene block in `script.txt` includes a reference line `VOICE: [emotion] ...`, the master narration voiceover script MUST also be saved in full into `voice.txt` for the TTS studio engine.

2. **SUBTITLES.SRT FORMAT (5-7 Words):**
   When generating or calculating `subtitles.srt`, you MUST ensure each line is exactly 5-7 words long. You MUST NEVER split Thai words in half (e.g., do not split "ประวัติศาสตร์" or proper nouns). Use logical phrases/spaces.

3. **AMBIENT SOUND PROMPT (20 SCENES / 10 PAIRED BLOCKS):**
   `ambient_sound_prompt.txt` MUST NOT be a single sentence. It MUST be structured with paired-scene timecodes across all **20 scenes** (10 paired blocks — e.g. 20-second gaps for 200s / 10s-per-scene videos, or 16-second gaps for 160s / 8s-per-scene videos):
   `[INSTRUMENTAL ONLY, NO VOCALS, NO CHOIR, NO CHANTING, NO HUMAN VOICES]`
   `[00:00–00:20] Scenes 01–02 (Theme): ...`
   `[00:20–00:40] Scenes 03–04 (Theme): ...`
   `[00:40–01:00] Scenes 05–06 (Theme): ...`
   `[01:00–01:20] Scenes 07–08 (Theme): ...`
   `[01:20–01:40] Scenes 09–10 (Theme): ...`
   `[01:40–02:00] Scenes 11–12 (Theme): ...`
   `[02:00–02:20] Scenes 13–14 (Theme): ...`
   `[02:20–02:40] Scenes 15–16 (Theme): ...`
   `[02:40–03:00] Scenes 17–18 (Theme): ...`
   `[03:00–03:20] Scenes 19–20 (Theme): ...`
   `[03:20–03:30] Outro Fade: ...`

4. **FULL GOOGLE FLOW HEADER:**
   `Header_History.txt` MUST always contain the full 4-step pipeline (Step 1: Visual Assets, Step 2: Thumbnail, Step 3: Storyboard Sheets `SCENE 01–20`, Step 4: S2V Prompts `SCENE 01–20`) with explicit `SAVE AS:` filenames.

5. **20-BEAT SPEECH-DRIVEN VOICEOVER LENGTH & CTA STRICTNESS:**
   A cinematic **20-scene** documentary (160–200 seconds) REQUIRES **exactly 20 spoken narration beats/paragraphs** in `voice.txt` (1 spoken beat = 1 scene, ~18–24 Thai words per beat, planning range **360–460 Thai words** governed by actual TTS audio duration).
   - Beat 20 (`SCENE 20`) MUST conclude with a punchy, thought-provoking Dilemma Question (CTA) — never ask viewers to like, subscribe, or comment.
   - If your generated voiceover has fewer than 20 beats or is under 300 Thai words, YOU HAVE FAILED.

6. **EMOTION TAGS IN VOICEOVER (voice.txt):**
   Every one of the 20 spoken beats in `voice.txt` MUST start with a cinematic emotion tag in square brackets, e.g. `[melancholic]`, `[somber]`, `[dramatic]`, `[tense]`, `[desperate]`, `[mysterious]`, `[calm]`, `[serious]`, `[epic]`.

7. **1-to-1 STRICT SPEECH-DRIVEN 20-SCENE SYNCHRONIZATION:**
   `voice.txt` is split into **20 spoken beats (Beat 01–20)**, and each scene (`SCENE 01`–`SCENE 20`) in `script.txt`, `storyboard_sheets.txt`, and `storyboard_to_video/` MUST literally and directly depict the exact action, character, and event spoken in its corresponding voiceover beat (1 spoken beat = 1 scene).

8. **AUTO AUDIO-ALIGNED SUBTITLE SYNC WORKFLOW (sync_subs.py):**
   Whenever the audio voiceover file (e.g. `.mp3`, `.wav`, `.m4a`) is added or generated in the project folder, you MUST run `python sync_subs.py` to auto-align `subtitles.srt` timestamps with AI Whisper speech recognition.
   - **100% Verbatim Voice Text:** The script strictly derives subtitle lines from `voice.txt`, guaranteeing 100% verbatim fidelity without dropped, summarized, or hallucinated words.
   - **Strict 5-7 Words Per Line:** Every subtitle cue is partitioned into 5-7 Thai words, preserving grammatical compound phrases without breaking words mid-syllable.
   - **Sub-second Audio Lock:** Cues are dynamically locked to true word-level audio timestamps using faster-whisper (`base` model, `vad_filter=False`).
   - **Strict Dead-Air Silence Preservation:** Subtitles must appear ONLY while words are spoken. During silence, breath pauses, or dead-air gaps between clauses/scenes (gap >= 0.15s), subtitles must strictly exit the screen, keeping the video clean rather than lingering across dead air.
   - **Auto-Rebuild Dashboard:** The sync engine automatically invokes `python build_dashboard.py` upon completion, ensuring `dashboard.html` stays 100% synchronized and ready.
   - **Project-Level Utilities:** `sync_subs.py` and `build_dashboard.py` are project-level utilities and MUST NOT be duplicated into model-specific directories.

9. **GLOBAL HISTORICAL REALISM & NON-LITERAL METAPHOR RULE:**
   `VOICE` is the conceptual source of the video, but when poetic metaphors, dramatic idioms, or hyperbolic expressions are used (e.g. "ทะเลกลืนกินผู้รุกราน", "สายฟ้าสังหาร", "สถาปนามหาจักรวรรดิ", "สังหารทั้ง 200 จนสิ้นซาก"), the visual prompts MUST NEVER literalize them into historical falsehoods.
   - **Interpret Metaphors Cinematically while Preserving Historical Facts:**
     - "ทะเลกลืนกินผู้รุกราน" → กองเรือถอนทัพฝ่าคลื่นมรสุมเลือนหายไปในม่านหมอกฝน (ห้ามแสดงเรือทั้งกองเรือจมยกลำ)
     - "สายฟ้าสังหาร" → การซุ่มโจมตีอย่างรวดเร็วและเด็ดขาด
     - "สถาปนามหาจักรวรรดิ" → พระราชพิธีราชาภิเษกสถาปนาราชวงศ์และอาณาจักรในปี 1293 (ห้ามแสดงว่ากลายเป็นมหาอำนาจทางทะเลครองน่านน้ำทันทีในปีนั้น)
     - "สังหารทั้ง 200 จนสิ้นซาก" → หากหลักฐานระบุว่ามีผู้รอดชีวิต ให้แก้บทพากย์ และกำกับภาพเป็นการซุ่มโจมตีตัดขบวน ทหารหยวนเสียชีวิตจำนวนมาก และมีผู้รอดชีวิตแตกกระเจิงหนีกลับชายฝั่ง (ห้ามให้ภาพแสดงว่าตายหมดทุกคน)

10. **STRICT SFX ONLY IN I2V PROMPTS (ZERO MUSIC / ZERO MELODY INVARIANT):**
    When `SFX ONLY. NO MUSIC. NO AMBIENT MUSIC.` is specified in I2V motion prompts and `[TIMED SHOT CUT & SFX]`:
    - **ABSOLUTE BAN ON MUSICAL INSTRUMENTS & MELODIES:** Do NOT include disguised musical terms such as `contrabass drone`, `cello chord`, `cello melody`, `morin khuur`, `gamelan orchestra`, `suling bamboo flute`, `musical crescendo`, `synth pad`, or `strings`.
    - **100% PURE PHYSICAL FOLEY AUDIO:** Every sound effect must correspond directly to a visible, physical, tactile event:
      - Examples: `Subtle charcoal crackle`, `cloth movement`, `bronze cup placed on wooden table`, `wooden table creaking`, `controlled breathing`, `heavy squelching of boots in wet mud`, `creaking of pack harnesses`, `howling sea wind`, `crashing surf`, `heavy ax thud on wet hemp rope`, `sail snapping in gale`, `rain falling onto timber deck`.

11. **PRACTICAL HISTORICAL PHYSICS & TACTICAL REALISM:**
    - **Historical Equipment Accuracy:** If troops are historical escorts or traveling without heavy weapons, do NOT add `composite bows`, `visible weapons`, `cavalry line`, or `weapons clinking`.
    - **No Hollywood Explosions:** Ban `oil jars detonate`, `exploding supply wagons`, and `exploding fireballs`. Use historically grounded fire behavior (flaming arrows igniting dry thatch, felt tents, wooden palisades, and riverside supply stores).
    - **Realistic Terrain & Biomechanics:** Heavy cavalry and armored men struggle with realistic inertia and mass in `deep waterlogged tropical mud` (ban impossible `waist-deep suction mud` or submerged cavalry).

12. **STANDARDIZED S2V PIPELINE & CLEAN PROMPT SPECIFICATION:**
    Every historical episode must generate:
    - `storyboard_sheets.txt`: 2x2 chronological panel prompt sheets with clean thin borders and in-frame timestamp overlays.
    - `storyboard_to_video.txt`: Master collection linking each scene's storyboard reference to its I2V motion prompt.
    - `storyboard_to_video/SCENE_*.txt`: Individual prompt files for rapid execution (`SCENE_01_S2V_...txt` to `SCENE_20_S2V_...txt`).
    - **MANDATORY CLEAN S2V PROMPT FORMAT:**
      Both in `storyboard_to_video.txt` and in individual `storyboard_to_video/SCENE_*.txt` files, each scene MUST strictly begin directly with:
      ```text
      SCENE XX -- [Scene Title in Thai]
      REF: [LOC-X] [CHAR-X] [PROP-X]

      I2V PROMPT + SHOT CUT + SFX
      [STORYBOARD INPUT]
      ...
      ```
      - NO decorative markdown borders (`--------------------------------------------------------------------------------` or `===`) inside individual files.
      - NO pseudo-headers such as `# INSTRUCTIONS:`, `# Engine Target:`, `INPUT STORYBOARD:`, or `VOICE:`.
      - Pure clean executable block starting with `SCENE XX -- [Title]` and `REF: ...`, immediately followed by `I2V PROMPT + SHOT CUT + SFX` and the 16-tag modular motion prompt.
    - `dashboard.html`: Dark-mode interactive dashboard containing dedicated tabs for Thumbnail, Visual References, Storyboard Sheets, S2V Prompts, Voice Script, Ambient Sound, Subtitles, and Master Header. The "Copy Scene XX S2V" buttons and "Copy All S2V Prompts" MUST copy this exact clean format.

13. **HISTORICAL CINEMATIC THUMBNAIL FRAMEWORK & MULTI-LINE THAI TEXT OVERLAY:**
    Every thumbnail prompt MUST strictly comply with `.agents/skills/history-script-generator/references/thumbnail_prompt_framework.md`.
    - **Visual Style:** Ultra realistic historical cinematic poster, photorealistic 8K, extreme high contrast, cinematic depth of field, deep shadows, realistic textures, volumetric lighting, natural filmic contrast.
    - **Main Subject:** Hero character prominent in foreground (~40-50% frame share), direct gaze or intense expressive emotion, hyper-detailed authentic armor/garments.
    - **Environment & Action:** Depicts the climactic historical event and battle environment beneath stormy/atmospheric skies.
    - **Multi-Line Thai Text Overlay Structure (เว้นบรรทัดระหว่างวลี):**
      In prompt, Thai text overlay must be formatted using separate quotes and blank lines (เว้นบรรทัด) between each line to enforce clean visual line breaks:
      ```text
      Thai Text Overlay:
      "[Series Name]"

      "[EP.X]"

      "[Main Headline in Thai]"
      ```
      (Example:
      ```text
      Thai Text Overlay:
      "มองโกลบุกยุโรป"

      "EP.2"

      "วันสิ้นโลกแห่งแม่น้ำซาโย ปราการเกวียนมรณะ"
      ```)
    - **Typography Integration:**
      Arranged in two neatly stacked lines in the upper third portion over dark smoke/clouds:
      - Upper line: `"[Series Name] [EP.X]"` in elegant embossed metallic platinum-gold lettering.
      - Lower headline: `"[Main Headline in Thai]"` in massive, bold weathered antique-gold lettering with subtle dark bronze texture, sharp geometric details, slightly distressed edges, atmospheric dust haze around the typography, physically grounded inside the scene lighting with deep directional shadow.
      - Never obscure character faces or primary storytelling action.
    - **File Naming:** Explicitly label `SAVE AS: THUMBNAIL_[Episode Title].png`.

14. **ASSET CHECKLIST & SAVE-AS NAMING CONVENTION:**
    `Header_History.txt` MUST always begin with the comprehensive 4-step pipeline checklist and explicit `SAVE AS:` target filenames for every single asset:
    - Characters (PART A): `[CHAR-X] ... -> SAVE AS: CHAR_X_...png`
    - Locations (PART B): `[LOC-X] ... -> SAVE AS: LOC_X_...png`
    - Vehicles (PART C): `[VEH-X] ... -> SAVE AS: VEH_X_...png`
    - Props (PART D): `[PROP-X] ... -> SAVE AS: PROP_X_...png`
    - Thumbnail: `Main Thumbnail (9:16) -> SAVE AS: THUMBNAIL_...png`
    - Scene Storyboards (2x2 Grid): `Scene XX Storyboard -> SAVE AS: SCENE_XX_STORYBOARD_...png`
    - Storyboard-to-Video (S2V) Prompts: `storyboard_to_video/SCENE_XX_S2V_...txt`

15. **11-FILE MASTER PROJECT DIRECTORY STANDARD:**
    Every generated historical episode MUST produce all 11 core production files:
    1. `Header_History.txt`: Master Flow Header with the full 4-step pipeline, asset naming checklist, character turnaround sheets, thumbnail prompt, 2x2 storyboard sheet prompts, and S2V prompts.
    2. `script.txt`: The master 16-tag modular scene breakdown.
    3. `voice.txt`: 20 spoken narration beats (planning range 360–460 Thai words for ~160–200s, 1 beat = 1 scene) with cinematic emotion tags and a punchy dilemma question CTA on Beat 20.
    4. `storyboard_sheets.txt`: 2x2 chronological panel prompt sheets (`SCENE 01–20`) with clean thin dividing borders, attached asset references, and in-frame timestamp overlays (`0.0–2.5`, `2.5–5.0`, `5.0–7.5`, `7.5–10.0 sec` or `0.0–2.0`, `2.0–4.0`, `4.0–6.0`, `6.0–8.0 sec`).
    5. `storyboard_to_video.txt`: Master S2V prompt collection (`SCENE 01–20`) linking each scene's storyboard reference to its I2V motion prompt.
    6. `storyboard_to_video/`: Dedicated directory containing individual scene files (`SCENE_01_S2V_...txt` through `SCENE_20_S2V_...txt`) for rapid 1-click execution.
    7. `subtitles.srt`: 5–7 words per line, synchronized without word-breaking.
    8. `ambient_sound_prompt.txt`: Paired-scene timecodes across all 20 scenes (10 paired blocks + Outro Fade), pure instrumental, zero vocals/choir/chants.
    9. `build_dashboard.py`: Master dashboard generator supporting S2V cards, Storyboard sheets, Thumbnail fallback, and 1-click copying.
    10. `sync_subs.py`: Smart AI Whisper subtitle synchronizer with dead-air silence trimming (gap >= 0.15s) and automatic dashboard rebuilding.
    11. `dashboard.html`: Dark-mode glassmorphic interactive web dashboard.

16. **VERBATIM DIRECT-PROMPT STORYBOARD FORMAT (ANTI-SUMMARIZATION INVARIANT):**
    When generating `storyboard_sheets.txt` and Step 3 of `Header_History.txt`, every scene MUST be formatted as a single, direct, self-contained executable prompt block without redundant pseudo-specification headers (`TASK:`, `ASSETS & CONTINUITY REFERENCE:`, `TIMING & SHOT CUT (SOURCE OF TRUTH):`, etc.) that cause AI agents to summarize.
    Format MUST strictly follow this layout:
    ```text
    --------------------------------------------------------------------------------
    SCENE XX STORYBOARD PROMPT (COPY & EXECUTE 100% VERBATIM — DO NOT SUMMARIZE)
    SAVE AS: SCENE_XX_STORYBOARD_[Scene Title in Thai].png
    ATTACHED ASSETS: [LOC-X] [CHAR-X] [PROP-X]
    --------------------------------------------------------------------------------
    Generate ONE vertical 9:16 storyboard sheet containing exactly 4 chronological panels in a 2x2 grid layout for SCENE XX ([Scene Title in Thai]). 

    LAYOUT: ONE single storyboard sheet, clean 2x2 grid layout, distinct thin black dividing borders.
    PANEL 1 (Top-Left) [0.0–2.5 sec]: [Detailed action]. White "0.0–2.5 sec" in top-left corner.
    PANEL 2 (Top-Right) [2.5–5.0 sec]: [Detailed action]. White "2.5–5.0 sec" in top-left corner.
    PANEL 3 (Bottom-Left) [5.0–7.5 sec]: [Detailed action]. White "5.0–7.5 sec" in top-left corner.
    PANEL 4 (Bottom-Right) [7.5–10.0 sec]: [Detailed action]. White "7.5–10.0 sec" in top-left corner.

    CONTINUITY: Strictly match [LOC-X] [PROP-X] reference images. 
    ATMOSPHERE: [Lighting direction, weather physics, dust particles, wind].
    STYLE: Ultra-high-budget Hollywood historical epic film, photorealistic 8K, ARRI Alexa 65, cinematic color grade.
    SAVE AS: SCENE_XX_STORYBOARD_[Scene Title in Thai].png
    ```
    - **CRITICAL ANTI-SUMMARIZATION DIRECTIVE:**
      In `Header_History.txt`, Step 3 MUST be explicitly flagged:
      `⚠️ CRITICAL INSTRUCTION FOR GOOGLE FLOW AGENT: DO NOT summarize or compress into a single paragraph. Pass the exact text block under each scene 100% VERBATIM directly to the image generation tool.`
