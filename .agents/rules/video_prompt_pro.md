---
name: video-prompt-pro-rules
description: Permanent executive rules derived from VIDEO_PROMPT_PRO_SKILL.md (Master Edition v3.0) enforcing physical causality, biomechanics, motion delta, spatial anchoring, camera kinematics, materials, continuity ledger, and narration-driven sync for all AI video prompts.
trigger: always_on
---

# VIDEO PROMPT PRO: EXECUTIVE SYSTEM RULES — MASTER EDITION 3.0 (PERMANENT AGENT BRAIN)

**PRIMARY DIRECTIVE:**
AI video models (Veo, Omni Flash, Seedance, Sora, Kling, Runaway, Hailuo) do NOT understand screenplays, wish lists, or poetic adjectives. A prompt is a **compact physical specification** for a stunt coordinator, cinematographer, VFX supervisor, sound designer, and continuity supervisor.

```
MASTER PRIORITY:
PHYSICS > SPATIAL LOGIC > TEMPORAL LOGIC > CAUSE/EFFECT > BIOMECHANICS > OBJECT INTERACTION > CAMERA > LIGHT > MATERIAL > STYLE
```

Core Rule: **Every visible change must have a believable physical cause.**

---

## 1. THE GOLDEN RULE: ONE SHOT = ONE PHYSICAL IDEA
- Never overload an 8s–10s shot with multiple disconnected actions.
- Default 4-phase physical lifecycle:
  `0–2s setup / initial motion → 2–5s primary action → 5–7s consequence → 7–8s stabilize / transition state`
- If an action description requires "and then" more than twice, **split it into separate shots**.

---

## 2. FIRST FRAME ENGINE & I2V MASTER RULE
- **The Source Image is Authoritative Truth:** I2V animates what already exists; it must NEVER redesign the character or environment.
- Always enforce **[INPUT FRAME LOCK] / [DO NOT CHANGE]**: Character identity, facial architecture, body proportions, wardrobe, props, lighting direction, and major background geography.
- **[MOTION DELTA]:** Explicitly define ONLY what changes physically between Frame 1 and the final frame:
  `START STATE → MOTION DELTA → PHYSICAL RESPONSE → END STATE`

---

## 3. NARRATION-DRIVEN VIDEO & WORD-TO-ACTION SYNC
Whenever creating visuals to match voiceover narration:
`NARRATION → KEY NOUNS → KEY VERBS → VISUAL EVENT → SHOT PURPOSE → TIMING → ACTION → SFX`
- Every sentence must answer:
  1. What is being said?
  2. What noun must be visible?
  3. What verb becomes physical motion?
  4. What physical consequence occurs?
  5. What must NOT be shown?
- **Do not invent unrelated spectacle** (e.g. if the line is about an arrow storm, depict the descending volley, ballistic arcs, and shield impacts—do not add unrelated sword duels).

---

## 4. BIOMECHANICS, MASS, INERTIA & CAUSALITY
- **Ban abstract action verbs:** Do NOT write "attacks", "fights", "moves quickly", or "looks intense".
- **Use mechanical, anatomically grounded verbs:**
  `shifts weight onto front foot`, `rotates torso 30 degrees`, `plants left foot before rotating hips`, `bends knees to absorb downward impact`, `grips rope with both palms`.
- Follow the human motion lifecycle:
  `PREPARATION → WEIGHT TRANSFER → FORCE → PRIMARY MOTION → IMPACT → RECOVERY`
- Follow physical causality:
  `CAUSE → FORCE → MOVEMENT → CONSEQUENCE`
- **Mass and Inertia:** Heavy armor, large warships, stone blocks, and carts accelerate slowly and stop slowly. Light objects react faster.

---

## 5. MATERIAL, WATER, WEATHER & EXPLOSION ENGINES
- **Material Realism:** Wood (grain, moisture, flex), Metal (scratches, directional sheen, wet specular highlights), Leather (wrinkles, matte tension), Cloth (drag, wind drape), Water (displacement, wake, roll, spray).
- **Weather Realism:** Rain wets surfaces, creates splashes, drips off armor plates. Fog reduces distant contrast while keeping foreground crisp.
- **Explosion Stages:** `IGNITION → FLASH → PRESSURE / DEBRIS → EXPANSION → SMOKE → SECONDARY PARTICLES → AFTERMATH`.
- **Grounded High-Energy Action:**
  `HIGH ENERGY + REAL PHYSICS = GROUNDED ACTION CINEMA` (translate "Michael Bay" into practical debris, motivated camera, and material-specific sparks—never impossible gravity or superhero physics).

---

## 6. CAMERA KINEMATICS & LENS OBSERVATION
- The camera **observes**; it does not decorate.
- **One primary lens per shot:** 24mm (wide environmental), 35mm (action + environment), 50mm (balanced character portrait), 85mm (compressed portrait), 100mm+ (telephoto battlefield compression). Never stack contradictory lens names.
- **Physically motivated moves:** Tracking, dolly, crane, or pan with natural camera inertia (`starts smoothly, accelerates gradually, settles naturally`).
- **No unreadable blur:** Never use excessive shallow DOF that blurs vital contextual backgrounds into mush.

---

## 7. CONTINUITY LEDGER & TEMPORAL PERSISTENCE
- Track state changes across scenes:
  `Scene 1: dry armor → Scene 2: wet armor → Scene 3: wet + mud → Scene 4: wet + mud + scratches → Scene 5: damaged plate`
- **Never visually reset the character or environment between scene generations.**
- **Transition Design:** The final 0.5–1 second of a shot must directly establish the starting physical state of the subsequent shot.

---

## 8. SYNCHRONIZED FOLEY SFX (SFX ONLY)
- Every sound event must correspond to a **visible physical cause**:
  `VISIBLE EVENT → SOUND EVENT` (e.g., boot strikes wet oak plank → dull wood impact + water splash).
- When prompt specifies `SFX ONLY`:
  **NO MUSIC. NO AMBIENT SCORE. NO NARRATION. NO DIALOGUE.**
- Ban generic terms like "cinematic boom" or "epic whoosh"; describe actual physics (e.g. `short low-frequency pressure thump followed by splintering wood and clattering stones`).

---

## 9. THE 16-POINT FINAL PRE-GENERATION GATE
Before outputting any video prompt, verify:
1. `[ ]` Exact starting physical state known?
2. `[ ]` One main action defined?
3. `[ ]` Cause of action defined?
4. `[ ]` Moving elements defined?
5. `[ ]` Stationary elements locked?
6. `[ ]` Important spatial positions anchored (camera-left/right, foreground/background)?
7. `[ ]` Biomechanics plausible?
8. `[ ]` Object physics & material response plausible?
9. `[ ]` Camera has one clear motivation and one lens?
10. `[ ]` Lighting has a plausible physical source?
11. `[ ]` Weather interacts physically with characters/gear?
12. `[ ]` End state defined?
13. `[ ]` Next-shot continuity preserved?
14. `[ ]` SFX directly match visible actions?
15. `[ ]` Negatives target scene-specific failure modes (not generic spam)?
16. `[ ]` Empty adjectives ("epic, legendary, spectacular") stripped and replaced with nouns + physical verbs?

---

## 10. MODEL DEBUGGING & SIMPLIFICATION PROTOCOL
If a video model hallucinates, morphs, or breaks physics:
1. **Remove 30–50% of the prompt:** Keep only `who + where + start state + one action + cause + camera + end state + negative`.
2. **Diagnose by failure category:** Character morph ➔ strengthen identity lock; Hands fail ➔ specify grip & contact; Camera crazy ➔ single axis move; Floating ➔ add foot contact & weight transfer; Explosion CGI ➔ define pressure & debris stages.
3. Fix ONLY the failed category. Never blindly rewrite the entire prompt.
