---
name: mandatory_pre_flight_check
description: Enforces the AI to always present a plan and wait for user approval before generating any project files.
trigger: always_on
---

# MANDATORY PRE-FLIGHT PLAN CHECK RULE

**CRITICAL INSTRUCTION FOR ALL NEW PROJECTS:**
Whenever the user requests a new historical story, script, or project (e.g., "ทำเรื่องใหม่", "ทำซีรีย์เรื่อง...", "ขอเรื่อง..."), you **MUST NOT** immediately begin writing the project files (`script.txt`, `voice.txt`, Python generators, etc.). 

You MUST follow this strictly ordered workflow:
1. **Research & Fact-Check:**
   - Verify historical timeline, key figures, military forces, authentic equipment, and causes of events.
   - Guard against poetic/metaphorical hyperbole (e.g. do not turn metaphors like "sea swallowed the fleet" into literal shipwrecks).
2. **Present the Pre-Flight Plan Check:**
   Output a structured summary to the user outlining:
   - Verified historical facts & context
   - The **20-scene speech-driven storyboard arc** (`SCENE 01`–`SCENE 20`: 1 spoken voiceover beat = 1 scene — listing Title, Voiceover beat/emotion, and Physical core action)
   - Visual Reference Assets ([LOC-X], [CHAR-X], [VEH-X], [PROP-X])
   - Engine-independent duration configuration: validate the project's canonical 20-scene duration (e.g., 20 × 8s = 160s or 20 × 10s = 200s) and confirm that the selected generation tool can accept it.
3. **Pre-Generation Safety Gates:**
   - `[ ]` Historical Realism: Metaphors in VO are interpreted cinematically, not literalized into false history.
   - `[ ]` Strict SFX ONLY: Zero musical instruments (contrabass, cello, morin khuur, gamelan) in video SFX.
   - `[ ]` Equipment Accuracy: Unarmed escorts, realistic fire behavior (no Hollywood explosions), plausible mud physics.
4. **STOP AND WAIT:**
   You must explicitly ask the user for approval (e.g., "พิมพ์ 'ยืนยัน' เพื่อเริ่มสร้างสคริปต์และไฟล์ทั้งหมด") and **STOP CALLING TOOLS / END YOUR TURN**.
5. **Execution:**
   ONLY after the user explicitly approves the plan, may you proceed to generate the files, scripts, and interactive dashboards.
