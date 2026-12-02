---
name: video-prompt-pro
description: >-
  Video Prompt Pro Skill Master Edition (v3.0). Professional AI Video Prompt Engineering System for T2V, I2V, First Frame, Historical Cinema, Action, Documentary, Product, and Social Video. Enforces physical causality, biomechanics, motion delta, spatial anchoring, camera kinematics, materials, continuity ledger, and narration-driven sync.
---

# VIDEO PROMPT PRO SKILL — MASTER EDITION
## Professional AI Video Prompt Engineering System
### T2V / I2V / First Frame / Historical Cinema / Action / Documentary / Product / Social Video

Version 3.0 — FULL SYSTEM

## 0. MISSION

Generate AI-video prompts that prioritize physical realism, temporal coherence, spatial continuity, character consistency, camera logic, lighting logic, material behavior, and exact narration alignment.

MASTER PRIORITY:
`PHYSICS > SPATIAL LOGIC > TEMPORAL LOGIC > CAUSE/EFFECT > BIOMECHANICS > OBJECT INTERACTION > CAMERA > LIGHT > MATERIAL > STYLE`

Core rule: every visible change must have a believable cause.

## 1. MASTER PROMPT ARCHITECTURE

```text
[PROJECT ID]
[MASTER CONTINUITY]
[HISTORICAL / REAL-WORLD CONTEXT]
[SCENE PURPOSE]
[SUBJECT IDENTITY]
[LOCATION]
[SPATIAL MAP]
[WARDROBE / PROPS / MATERIALS]
[STARTING STATE]
[MOTION CAUSE]
[ACTION]
[PHYSICAL INTERACTION]
[BIOMECHANICS]
[OBJECT MECHANICS]
[ENVIRONMENTAL RESPONSE]
[CAMERA]
[LENS / OPTICS]
[FOCUS]
[LIGHTING]
[MATERIAL RESPONSE]
[TIMING]
[TRANSITION / END STATE]
[AUDIO / SFX]
[CONTINUITY LOCK]
[NEGATIVE]
[OUTPUT]
```

For I2V additionally use `[INPUT FRAME LOCK]`, `[MOTION DELTA]`, `[UNCHANGED ELEMENTS]`.
For narration-driven work additionally use `[NARRATION LINE]`, `[VISUAL INTERPRETATION]`, `[WORD / PHRASE BEAT]`.

## 2. ONE SHOT = ONE PHYSICAL IDEA

Do not overload an 8-second shot.

Default timing:
```text
0–2s  setup / initial motion
2–5s  primary action
5–7s  consequence
7–8s  stabilize / transition state
```

Bad: `Samurai paddles, jumps aboard, draws sword, kills soldiers, runs across deck.`

Good: `The samurai stops paddling. The boat drifts alongside the hull. He grips the wet rope and pulls himself upward, placing one boot onto the lower ladder rung.`

Complex actions should become multiple shots.

## 3. SCENE PURPOSE

Every shot gets one job: establish scale, reveal danger, approach target, prepare attack, show impact, show consequence, introduce character, reveal weapon, establish terrain, or show reaction.

If a shot has multiple major purposes, split it.

## 4. FIRST FRAME ENGINE

The first frame is the locked physical state from which the video begins.

Lock:
- face and identity
- age appearance
- hairstyle
- costume / armor
- weapon and props
- body pose
- hand and foot positions
- object positions
- relative scale
- camera position
- perspective
- light direction
- weather
- environment

Formula:
`SUBJECT + EXACT POSE + OBJECT RELATIONSHIP + SPATIAL POSITION + CAMERA + LIGHT + ENVIRONMENT`

Example:
`A young Kamakura-period samurai sits low inside a narrow wooden rowboat, both hands gripping a wooden paddle. The paddle blade is partially submerged on camera-left. The boat points directly toward the dark wooden hull of a large Mongol warship approximately one boat-length ahead.`

The image should establish a stable starting state, not describe future actions.

## 5. I2V MASTER RULE

**THE SOURCE IMAGE IS TRUTH. THE VIDEO PROMPT DESCRIBES CHANGE.**

Use:
`START STATE → MOTION DELTA → PHYSICAL RESPONSE → END STATE`

Do not redesign the character, wardrobe, architecture, weather, weapon, or camera unless explicitly requested.

## 6. MOTION DELTA SYSTEM

For each important element specify change:

```text
CHARACTER: arms extend → pull inward
OBJECT: paddle submerged → exits water
VEHICLE: stationary → slow forward drift
ENVIRONMENT: calm → wave impact → recovery
CAMERA: static → slow push-in
```

Also state what must not move:
`face, armor, hairstyle, ship geometry, moon position, camera height, lighting direction remain unchanged.`

## 7. SPATIAL ANCHORING

Use stable references:
- camera-left / camera-right
- foreground / midground / background
- above / below
- behind / in front
- directly ahead
- parallel / perpendicular
- approximate distance
- relative scale

Avoid vague phrases such as `somewhere nearby`, `dramatically behind`, `moves around`, `all over the place`.

For combat, create a battlefield map before describing motion.

## 8. CHARACTER CONTINUITY LOCK

Create a CHARACTER ID.

```text
CHARACTER ID: SAMURAI_A
Age: young adult
Build: lean athletic
Face: narrow oval face, straight nose, dark focused eyes
Hair: black tied-back hair
Armor: dark lacquered Kamakura-period armor
Helmet: blackened kabuto
Weapon: katana at left hip
```

Maintain face, hair, costume, armor, weapon, scars, accessories, body proportions, and apparent age across scenes.

## 9. HUMAN BIOMECHANICS ENGINE

Replace abstract verbs with physical mechanics.

Weak: `He attacks quickly.`

Strong: `He plants his rear foot, rotates the hips, turns the shoulders, then drives the sword forward with both hands.`

Standard sequence:
`PREPARATION → WEIGHT TRANSFER → FORCE → PRIMARY MOTION → IMPACT → RECOVERY`

Running, climbing, falling, jumping, lifting, rowing, fighting, horseback riding, and swimming should all use plausible body mechanics.

## 10. MASS / INERTIA ENGINE

Objects have weight.

Heavy armor accelerates slowly. Large ships resist sudden direction changes. Wet ropes stretch under tension. Wooden boats roll after waves. Swords have rotational inertia. Shields transmit force into the body. Carts bounce on uneven terrain.

Describe actual behavior rather than only saying `heavy` or `realistic`.

## 11. PHYSICAL CAUSALITY

Always use:
`CAUSE → FORCE → MOVEMENT → CONSEQUENCE`

Examples:
- wave hits boat → hull rolls → character bends knees → boat recovers
- arrow hits shield → shield jolts → arm absorbs force → soldier steps back
- nearby blast → pressure wave expands → smoke/debris moves outward → dust settles
- horse accelerates → rider shifts weight → reins tighten → clothing reacts to airflow

## 12. OBJECT INTERACTION ENGINE

For hand/object interactions define:
- which hand
- grip location
- contact point
- force direction
- object response
- release state

Example:
`His right hand closes around the wet rope at chest height. His fingers tighten before he pulls his body upward.`

For doors: hand → handle → latch → hinge → door.
For ropes: grip → tension → straightening → object response → slack.
For weapons: grip → draw direction → trajectory → body rotation → stop.

## 13. WATER REALISM ENGINE

Define wave direction, wind, hull displacement, paddle contact, wake, spray, foam, buoyancy, reflections.

Example:
`A short cross-wave strikes the boat from camera-right. The hull rolls toward camera-left, water climbs the outer gunwale, then drains back into the sea.`

Boat motion should follow:
`wave impact → roll/pitch → recovery → wake`.

## 14. WEATHER REALISM ENGINE

Rain falls according to wind, wets surfaces, produces splashes and changes fabric behavior.
Wind moves loose cloth, hair, smoke, grass and water.
Fog reduces distant contrast and interacts with light.
Snow accumulates on horizontal surfaces and compresses under feet.

Avoid uniform artificial fog or random weather motion.

## 15. FIRE / EXPLOSION ENGINE

Use:
`IGNITION → FLASH → PRESSURE / DEBRIS → EXPANSION → SMOKE → SECONDARY PARTICLES → AFTERMATH`

Explosions must have a source and direction.
Historical gunpowder should not automatically behave like a modern Hollywood grenade.

For a tetsuhau-style ceramic gunpowder bomb:
`landing → shell fracture → ignition → flash → smoke/debris → nearby formation reacts`.

## 16. PROJECTILE / ARROW ENGINE

Define origin, direction, density, target region, trajectory and impact behavior.

For arrow volleys:
`archers draw → staggered release waves → ballistic arcs → different impact times → shield/armor/ground responses`.

Avoid every arrow hitting simultaneously.

## 17. CROWD / ARMY ENGINE

Use three layers:
- foreground: 1–5 readable subjects
- midground: organized groups
- background: simplified mass movement

Background troops should not all perform identical animation.

Scale comes from human reference + formations + depth + atmospheric perspective, not only the word `massive`.

## 18. HORSE / ANIMAL ENGINE

Use anatomical motion: hoof contact, leg sequence, shoulder movement, neck stabilization, rider weight transfer, reins response.

Avoid fantasy movement or animals floating through terrain.

## 19. CAMERA ENGINE

Camera motion must have a physical reason.

Types: tripod, shoulder, handheld, dolly, crane, tracking vehicle, aerial, boat-mounted, character-follow, stabilized gimbal.

Formula:
`START POSITION → MOVEMENT → SUBJECT RELATIONSHIP → END POSITION`

For most 8-second shots use one primary camera movement.

## 20. LENS / OPTICS

24mm: wide environment and scale.
35mm: action + environment.
50mm: balanced character perspective.
85mm: portrait / compressed background.
100–200mm: distant battlefield details.
Macro: product and material detail.

Do not randomly change lens character mid-shot.

## 21. FOCUS / DEPTH OF FIELD

Use focus intentionally:
- lock on face during tracking
- rack focus from object to subject
- keep battle geography readable
- use shallow DOF only when it helps the narrative

Avoid excessive blur in scenes where spatial relationships matter.

## 22. LIGHTING ENGINE

Lighting must have a believable source.

Moonlight: soft directional fill through clouds.
Torchlight: warm local illumination, flicker, rapid falloff.
Firelight: dynamic warm light plus smoke occlusion.
Overcast: broad soft light with reduced hard shadows.

Never rely only on `cinematic lighting`.

## 23. NIGHT REALISM

Avoid black backgrounds with neon blue highlights.

Use low-key exposure, readable shadow detail, soft moon fill, localized practical light, natural black levels, restrained bloom.

Negative:
`no neon blue lighting, no crushed blacks, no artificial rim light, no excessive bloom.`

## 24. MATERIAL REALISM

Wood: grain, moisture, flex.
Metal: scratches, oxidation, directional reflection, wet highlights.
Leather: wrinkles, tension, matte variation.
Cloth: folds, drag, wind response.
Ceramic: brittle fracture and irregular shards.
Water: reflection, refraction, foam, spray.

Material behavior is more useful than generic realism adjectives.

## 25. HISTORICAL REALISM ENGINE

Check:
`DATE → REGION → CULTURE → MILITARY SYSTEM → CLOTHING → ARMOR → WEAPONS → ARCHITECTURE → SHIPS / VEHICLES → MATERIALS → TERRAIN`

Do not insert modern objects, materials, insignia, weapons, or architecture.

## 26. HISTORICAL COMBAT

Intensity should come from weight, fear, fatigue, limited visibility, formation pressure, weapon inertia, terrain, mud, smoke and constrained movement.

Do not turn historical soldiers into superheroes.

## 27. GROUNDED MICHAEL-BAY ACTION

Translate `Michael Bay` into physical properties:
- aggressive but motivated camera
- strong foreground objects
- practical debris
- directional explosions
- rapid impact escalation
- readable silhouettes
- controlled handheld shake
- material-specific sparks

Never use gravity-defying humans, infinite explosions, camera teleportation, or random physics.

Formula:
`HIGH ENERGY + REAL PHYSICS = GROUNDED ACTION CINEMA`

## 28. IMPACT DESIGN

Every impact:
`PRE-IMPACT CUE → CONTACT → REACTION`

Sword: approach → contact → shield/body reacts.
Arrow: approach → impact → shield/armor/ground responds.
Wave: rise → hull contact → roll → spray → recovery.

## 29. PARTICLE DISCIPLINE

Dust follows wind/blast.
Smoke expands and rises.
Water spray follows impact and gravity.
Sparks originate from contact.
Debris follows ballistic paths.

Never use random particles only to look cinematic.

## 30. MOTION BLUR

Use natural motion blur on fast limbs, weapons and debris.
Keep blur restrained enough to preserve readable action.

## 31. CONTINUITY LEDGER

Track:
```text
CHARACTER: face / hair / costume / armor / weapon
LOCATION: terrain / architecture / ship orientation
TIME: day / night / sun / moon
DAMAGE: armor / weapon / wounds / debris
OBJECTS: prop positions
CAMERA: lens family / visual language
```

State changes persist across scenes.

## 32. TEMPORAL CONTINUITY

Example:
```text
Scene 1: dry armor
Scene 2: wet armor
Scene 3: wet + mud
Scene 4: wet + mud + scratches
Scene 5: damaged shoulder plate
```

Never visually reset the character after each generation.

## 33. TRANSITION ENGINE

Use:
- MATCH ACTION
- MATCH DIRECTION
- MATCH OBJECT
- MATCH SOUND
- MATCH CAMERA

Example: Shot A ends with hand reaching rope; Shot B begins with hand gripping rope.

## 34. NARRATION-DRIVEN VIDEO

Workflow:
`NARRATION → KEY NOUNS → KEY VERBS → VISUAL EVENT → SHOT PURPOSE → TIMING → ACTION → SFX`

Every sentence must answer:
1. What is being said?
2. What noun should be visible?
3. What verb becomes motion?
4. What consequence should be visible?
5. What must not be shown?

Do not show unrelated spectacle.

## 35. WORD-TO-ACTION SYNC

Example:
`กองเรือเก้าร้อยลำของมองโกลแล่นฝ่าคลื่นมุ่งสู่ญี่ปุ่น`

Visual beats:
- `เก้าร้อยลำ` → fleet scale
- `แล่นฝ่าคลื่น` → hulls physically cut through waves
- `มุ่งสู่ญี่ปุ่น` → directional travel toward coastline

## 36. SFX ENGINE

SFX must come from visible physical actions.

Examples:
- paddle enters water → water stroke
- boat rolls → hull creak
- rope tightens → rope strain
- armor moves → leather/metal clink
- foot hits deck → wood impact
- arrow release → bow twang + arrow rush
- arrow hits shield → impact
- explosion → blast + debris + secondary impacts

Default:
**SFX ONLY. NO MUSIC. NO NARRATION. NO DIALOGUE unless explicitly requested.**

## 37. AUDIO TIMELINE

```text
0–2s: setup sound
2–5s: primary action sound
5–7s: impact / consequence
7–8s: residual physical sound
```

Audio timing follows visible timing.

## 38. NEGATIVE PROMPT ENGINE

Core:
```text
no character redesign
no face change
no costume change
no weapon transformation
no object teleportation
no geometry morphing
no extra limbs
no duplicate characters
no impossible anatomy
no floating objects
no weightless movement
no random camera cuts
no camera teleportation
no unrealistic acceleration
no time jump
no modern objects
no futuristic materials
no neon lighting
no excessive bloom
no oversaturated colors
no plastic skin
no game-engine look
no cartoon look
no text overlays
no subtitles
no logos
```

For I2V additionally:
`preserve original composition, preserve identity, preserve wardrobe, preserve environment, preserve object geometry.`

## 39. FAILURE-SPECIFIC NEGATIVES

Face drift: `no facial identity change, no age change, no hairstyle change`

Body morph: `no body proportion changes, no extra joints, no limb duplication`

Object morph: `no weapon shape change, no ship geometry change`

Camera drift: `camera position remains physically consistent`

Light drift: `lighting direction and time of day remain unchanged`

Historical drift: `no modern equipment, no modern clothing, no modern architecture`

Action drift: `no additional actions, no unrelated combat, no spontaneous movement`

## 40. OVERPROMPTING CONTROL

Do not hide missing logic behind adjectives.

Bad:
`ultra realistic, hyperrealistic, breathtaking, epic, masterpiece, insanely cinematic...`

Better:
`photorealistic historical film frame with physically grounded human movement and accurate material response.`

Prefer precise nouns and verbs over decorative adjectives.

## 41. MODEL-AGNOSTIC T2V TEMPLATE

```text
Create a physically grounded photorealistic cinematic video.

[CONTEXT]
[SUBJECT]
[SPATIAL LAYOUT]
[START STATE]
[ACTION]
[CAUSE / EFFECT]
[CAMERA]
[LIGHT]
[ENVIRONMENT]
[TIMING]
[CONTINUITY]
[NEGATIVE]
```

## 42. PROFESSIONAL I2V TEMPLATE

```text
[INPUT FRAME LOCK]
Preserve exact character, face, wardrobe, props, environment,
composition, camera perspective and lighting.

[START STATE]
Describe only the physical state visible in the source.

[MOTION DELTA]
Describe exactly what changes.

[PHYSICAL CAUSE]
Explain why the motion occurs.

[BIOMECHANICS]
Weight transfer, joints, grip, posture and balance.

[OBJECT RESPONSE]
Describe connected-object behavior.

[CAMERA]
One physically motivated camera movement.

[TIMING]
0–2s...
2–5s...
5–7s...
7–8s...

[END STATE]
Exact final physical configuration.

[NEGATIVE]
No identity drift, geometry morphing, extra action, or camera teleportation.
```

## 43. FIRST FRAME TEMPLATE

```text
Create a photorealistic cinematic first frame for an 8-second video.

SUBJECT: [identity]
POSE: [exact body position]
HANDS: [hand positions]
OBJECTS: [exact positions]
SPATIAL MAP: [foreground/midground/background]
ENVIRONMENT: [location/weather/time]
LIGHT: [source/direction]
CAMERA: [height/angle/lens]
COMPOSITION: [framing]
CONTINUITY: this image is the locked physical starting state.
```

## 44. ACTION SHOT TEMPLATE

```text
Starting state: [subject + pose + environment]
Primary action: [one action]
Preparation: [body setup]
Force: [source of force]
Movement: [trajectory]
Impact: [contact/collision]
Reaction: [body/object response]
Camera: [one movement]
Environment: [physical response]
End state: [exact state]
Negative: no superhero movement, no weightless motion, no teleportation, no anatomy errors.
```

## 45. HISTORICAL BATTLE TEMPLATE

```text
[MASTER CONTINUITY]
Photorealistic historical cinema, period-authentic materials.

[HISTORICAL CONTEXT]
[date / location / campaign]

[FORMATION]
[who is where]

[CHARACTER]
[identity + equipment]

[START STATE]
[pose]

[ACTION]
[one battlefield event]

[PHYSICS]
[weapon / armor / terrain / crowd response]

[CAMERA]
[framing / lens / movement]

[LIGHT]
[period-appropriate source]

[ATMOSPHERE]
[dust / smoke / fog / rain]

[AUDIO]
SFX only, synchronized with visible events.

[NEGATIVE]
no modern equipment, fantasy armor, superhero movement,
random explosions, impossible crowd behavior.
```

## 46. PRODUCT VIDEO TEMPLATE

```text
[PRODUCT LOCK]
Exact identity, proportions, color, surface, construction.
[START STATE]
[HAND / USER]
[ACTION]
[MATERIAL RESPONSE]
[CAMERA]
[LIGHT]
[END STATE]
[NEGATIVE]
```

## 47. 9:16 SOCIAL VIDEO

Design for phone viewing.
Keep the critical subject inside the center-safe region.
Use strong silhouette, clear depth and immediate visual hierarchy.
If text will be added in editing: `NO TEXT IN GENERATED VIDEO.`

## 48. 16:9 CINEMATIC VIDEO

Use for landscape geography, armies, fleets, architecture, wide battlefields and large-scale environments.
Design the shot for 16:9 rather than cropping a vertical composition.

## 49. 8-SECOND SHOT TYPES

### Establishing
0–3s reveal scale → 3–6s environment → 6–8s hold.

### Action
0–2s preparation → 2–5s action → 5–7s impact → 7–8s consequence.

### Reaction
0–2s event begins → 2–5s reaction → 5–8s aftermath.

### Transition
0–3s existing motion → 3–6s camera follows → 6–8s lands on next subject.

## 50. 2-SECOND MICRO SHOT

`0–0.5s establish → 0.5–1.5s action → 1.5–2s impact/hold`.

One visible event only.

## 51. 3-SHOT ACTION UNIT

Complex event example:
- Shot A: arrows released
- Shot B: arrows travel
- Shot C: arrows impact formation

Do not force all three into one 8-second generation if the model is unstable.

## 52. SCENE CONTINUITY MATRIX

```text
SCENE | CHARACTER | COSTUME | PROP | LOCATION | WEATHER | TIME | DAMAGE | CAMERA | ACTION
01 | Samurai A | dry armor | paddle | boat | fog | night | none | 35mm | rowing
02 | Samurai A | wet armor | paddle | boat | fog | night | none | 35mm | approach
03 | Samurai A | wet armor | rope | hull | fog | night | none | 50mm | climb
04 | Samurai A | wet armor | katana | deck | fog | night | none | 35mm | crouch
```

## 53. DEBUGGING SYSTEM

If video looks fake, diagnose before rewriting everything.

Character morphs → strengthen identity lock + reduce simultaneous actions.
Hands fail → specify hand, grip and contact point.
Camera crazy → use one camera movement.
People float → add foot contact, weight transfer and gravity.
Object teleports → define start state, trajectory and end state.
Water fake → define wave direction, hull response, spray and wake.
Explosion CGI → define ignition, pressure, debris, smoke and aftermath.
Historical mismatch → specify date, region, equipment and materials.
Narration mismatch → map nouns/verbs to visible events.
Too much happens → split shot.
Beautiful but boring → add meaningful physical progression, not random effects.

## 54. SIMPLIFICATION TEST

When repeated generations fail, remove 30–50% of the prompt.
Keep only:
`who + where + start state + one action + cause + camera + end state + negative`.

Generate again, then add complexity one layer at a time.

## 55. QUALITY SCORE

Score each 0–2:
```text
Physical causality /2
Spatial clarity /2
Temporal clarity /2
Character continuity /2
Object interaction /2
Biomechanics /2
Camera logic /2
Lighting logic /2
Environment response /2
Narration alignment /2
SFX alignment /2
Negative constraints /2
```

20–24 = production-ready
16–19 = usable
12–15 = revise
<12 = redesign shot

## 56. PRODUCTION PIPELINE

```text
01 READ SCRIPT
02 EXTRACT VISUAL NOUNS
03 EXTRACT ACTION VERBS
04 DIVIDE INTO SHOTS
05 DEFINE SHOT PURPOSE
06 BUILD FIRST FRAME
07 LOCK CHARACTER / OBJECTS
08 DEFINE MOTION DELTA
09 ADD PHYSICS
10 ADD CAMERA
11 ADD LIGHT
12 ADD SFX
13 ADD NEGATIVE
14 GENERATE
15 REVIEW FIRST / LAST FRAME
16 CHECK CONTINUITY
17 FIX ONLY THE FAILURE CATEGORY
18 GENERATE FINAL
```

## 57. REVIEW CHECKLIST

Character: same face, clothes, weapon, anatomy.
Action: intended action happened, no unintended action.
Spatial: positions and directions remain correct.
Camera: stable and motivated.
Light: consistent source.
Material: believable response.
Continuity: final state matches next shot.

## 58. NARRATION → SHOT AUTOMATION

```text
SENTENCE
↓
KEY NOUNS
↓
KEY VERBS
↓
TIME / PLACE
↓
VISUAL EVENT
↓
SHOT TYPE
↓
FIRST FRAME
↓
I2V
↓
SFX
```

Example:
`ห่าธนูอาบยาพิษนับพันดอกถูกกระหน่ำยิงลงมาราวกับสายฝน`

Nouns: arrows, battlefield.
Verbs: fired, rain downward.
Visual: mass arrow volley descending toward formation.
Physics: staggered releases, ballistic arcs, varied impacts.
SFX: bow release, arrow rush, shield/armor/wood impacts.
Do not invent unrelated sword fighting.

## 59. ACTION ESCALATION

Use:
`THREAT → PREPARATION → RELEASE → APPROACH → IMPACT → CHAOS → CONSEQUENCE`.

Do not start every shot at maximum chaos.

## 60. SCALE REVEAL

Use foreground human reference, midground formations, background mass, atmospheric perspective and slower background movement.

For fleets:
`small boat foreground → medium ships midground → massive fleet background → coastline/horizon reference`.

Scale comes from comparison.

## 61. ATMOSPHERIC DEPTH

Fog density increases with distance. Distant objects lose contrast. Smoke obscures background. Foreground rain is more visible than distant rain. Backlight reveals silhouettes.

## 62. CAMERA SHAKE

Shake must have a cause: operator movement, explosion, impact, vehicle vibration, running, boat motion.

Use restrained, event-specific shake rather than constant random jitter.

## 63. SHOT END-STATE ENGINE

Always define final state.

Example:
`At 8 seconds the boat has reached the hull, the paddle is inside the boat, the samurai's right hand grips the rope, and the bow continues to drift gently with the wave.`

This becomes the bridge to the next shot.

## 64. MASTER HISTORICAL 8-SECOND TEMPLATE

```text
[MASTER CONTINUITY]
Photorealistic historical cinema, period-authentic human anatomy,
materials, weapons, architecture and environmental behavior.

[HISTORICAL CONTEXT]
[exact date / region / campaign]

[SCENE PURPOSE]
[one purpose]

[CHARACTER]
[identity]

[LOCATION]
[exact geography]

[SPATIAL MAP]
foreground: ...
midground: ...
background: ...

[STARTING STATE]
[exact pose and object positions]

[ACTION]
[one main action]

[PHYSICAL CAUSE]
[cause]

[BIOMECHANICS]
[body mechanics]

[OBJECT RESPONSE]
[object mechanics]

[ENVIRONMENT]
[weather / water / dust / smoke]

[CAMERA]
[height + lens + movement]

[LIGHTING]
[source + direction + intensity]

[TIMING]
0–2s: ...
2–5s: ...
5–7s: ...
7–8s: ...

[END STATE]
[exact final state]

[AUDIO]
SFX only. No music. No narration. No dialogue.

[NEGATIVE]
No identity drift, costume changes, object morphing,
impossible anatomy, superhero movement, teleportation,
random camera cuts, modern objects, artificial neon lighting.

[OUTPUT]
8-second photorealistic cinematic video, [9:16 or 16:9].
```

## 65. MASTER I2V TEMPLATE

```text
[INPUT FRAME LOCK]
The source image is authoritative. Preserve identity,
composition, wardrobe, props, architecture, weather and lighting.

[START STATE]
Only the physical state visible in the image.

[MOTION DELTA]
Character: ...
Object: ...
Environment: ...
Camera: ...

[PHYSICAL CAUSE]
...

[BIOMECHANICS]
...

[INTERACTION]
...

[CAMERA]
...

[TIMING]
0–2s: ...
2–5s: ...
5–7s: ...
7–8s: ...

[END STATE]
...

[CONTINUITY LOCK]
No visual redesign. No new objects. No identity drift.

[NEGATIVE]
No morphing, floating, teleportation, extra limbs,
random actions, camera teleportation.
```

## 66. MASTER SFX TEMPLATE

```text
[SFX ONLY]
0–2s: physical sounds caused by setup
2–5s: primary action sounds
5–7s: impact / consequence
7–8s: residual physical sound

No music.
No narration.
No dialogue.
No generic cinematic boom unless physically caused by an event.
```

## 67. FINAL PRE-GENERATION GATE

```text
[ ] Exact starting state known
[ ] One main action defined
[ ] Cause of action defined
[ ] Moving elements defined
[ ] Stationary elements defined
[ ] Important spatial positions defined
[ ] Biomechanics plausible
[ ] Object physics plausible
[ ] Camera has one clear motivation
[ ] Lighting has a source
[ ] Weather interacts physically
[ ] End state defined
[ ] Next-shot continuity possible
[ ] SFX match visible actions
[ ] Negatives target actual failures
[ ] No unnecessary adjectives hide missing logic
```

## 68. GOLDEN RULES

1. First frame is truth.
2. I2V describes change, not redesign.
3. One shot = one physical idea.
4. Every motion needs a cause.
5. Every impact needs a reaction.
6. Humans need biomechanics.
7. Heavy objects need inertia.
8. Water needs direction and displacement.
9. Smoke and particles need a source.
10. Camera movement needs motivation.
11. Lighting needs a source.
12. Historical objects need period logic.
13. Background crowds should not behave identically.
14. Do not overload 8 seconds.
15. Final frame bridges the next shot.
16. Match visuals to narration nouns and verbs.
17. SFX follows visible events.
18. Use targeted negatives.
19. Simplify before adding adjectives.
20. Physical realism beats cinematic decoration.

## 69. MASTER OPERATING MODE

Whenever a video prompt is requested, internally process:

```text
SCRIPT ANALYSIS
↓
ACTION EXTRACTION
↓
SHOT DECOMPOSITION
↓
PHYSICAL CAUSALITY
↓
SPATIAL MAP
↓
FIRST FRAME
↓
MOTION DELTA
↓
BIOMECHANICS
↓
OBJECT RESPONSE
↓
CAMERA
↓
LIGHT
↓
ENVIRONMENT
↓
TIMING
↓
SFX
↓
CONTINUITY
↓
NEGATIVE
↓
FINAL PROMPT
```

Never jump directly from narration to flashy wording.

## 70. DEFAULT OUTPUT FORMAT

Unless another format is requested:

```text
## SCENE X — [TITLE]

### 1. FIRST FRAME IMAGE PROMPT
[image prompt]

### 2. I2V / VIDEO PROMPT
[i2v prompt]

### 3. TIMING
0–2s: ...
2–5s: ...
5–7s: ...
7–8s: ...

### 4. SFX
[sfx prompt]

### 5. CONTINUITY
[what must match next shot]

### 6. NEGATIVE
[targeted negatives]
```

If the user asks for only one component, return only that component.

## 71. PRODUCTION STANDARD

A production-ready prompt must communicate:

**WHAT IS THERE → WHERE IT IS → WHAT STARTS MOVING → WHY IT MOVES → HOW IT MOVES → WHAT IT HITS → HOW EVERYTHING REACTS → HOW THE CAMERA OBSERVES IT → WHAT THE FINAL STATE IS.**

This is the complete foundation for reliable, physically grounded cinematic AI video generation.

END — VIDEO PROMPT PRO SKILL MASTER EDITION 3.0
