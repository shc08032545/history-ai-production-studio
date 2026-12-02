# ⏱️ Master Guide: Professional Timed Shot Cut & SFX Beats Architecture

> **เป้าหมาย:** คู่มือมาตรฐานอุตสาหกรรมภาพยนตร์ฮอลลีวูดและการสั่งงานโมเดล AI Video Diffusion (Veo 3.1, Omni Flash, Runway Gen-3 Alpha, Kling, Sora, Seedance 2.0) ในการแบ่งจังหวะเวลาภาพเคลื่อนไหว (Shot Cuts) และการออกแบบสถาปัตยกรรมเสียงเอฟเฟกต์ (SFX Beats) แบบละเอียดระดับเสี้ยววินาที เพื่อป้องกันปัญหาภาพเบลอ ไหล เลื่อนหลุด (Temporal Morphing / Foot Sliding) และสร้างผลงานที่มีมิติการเล่าเรื่องระดับภาพยนตร์มหากาพย์

---

## 1. ปรัชญาการออกแบบเวลาใน AI Video (The Temporal Diffusion Principle)

โมเดล AI Video Diffusion ทำงานด้วยการคำนวณเวกเตอร์ความเคลื่อนไหวข้ามเฟรม (Temporal Latent Sampling):
- หากป้อนคำสั่งแบบ **ก้อนเดียวไร้เวลา** (เช่น *"A samurai walks and then swings his sword and an arrow hits him"*): AI จะเกิดอาการ **Temporal Entanglement** (การเคลื่อนไหวปนเปกัน, สวิงดาบก่อนเดิน, ลูกธนูโผล่ขึ้นมาเอง, ตัวละครลอยบนพื้น)
- **การใช้ [SHOT CUT] แบบแบ่งช่วงเวลา:** ทำหน้าที่เป็น **Temporal Anchor (สมอยึดเวลา)** บังคับให้ AI คำนวณฟิสิกส์ทีละบล็อกเวลา (Micro-Beats) อย่างเป็นลำดับขั้น
- **การใช้ [SFX] ควบคู่แบบ 1-to-1:** ช่วยให้ Sound Designer, Video Editor, หรือโมเดล Audio-Video Multimodal ล็อกจุดปะทะของเสียงและภาพ (Audio-Visual Synchronization) ได้ตรงเป๊ะระดับมิลลิวินาที

---

## 2. โครงสร้าง 4 จังหวะมาตรฐานสำหรับคลิป 8 วินาที (Veo 3.1 / Kling / Runway Gen-3)

ในระบบ **8 วินาที (192 เฟรม ที่ 24fps)** จังหวะเวลาจะถูกแบ่งออกเป็น **4 Micro-Beats (บล็อกละ 2.0 วินาที)** ตามหลักการเล่าเรื่องแบบ 4-Act Mini Arc:

```
[00:00 ─── 02:00] ➔ [02:00 ─── 04:00] ➔ [04:00 ─── 06:00] ➔ [06:00 ─── 08:00]
     BEAT 1                BEAT 2                BEAT 3                BEAT 4
  Grounding &          Kinetic Build &       Climax Apex &          Decay Tail &
Parallax Anchor         Acceleration          Impact Peak         Transition Lock
```

### 📍 รายละเอียดแต่ละ Beat (8 วินาที):

#### 🔹 BEAT 1 (0–2 วินาที): The Grounding & Parallax Anchor (เปิดฉาก ยึดแรงโน้มถ่วง สร้างมิติชัดลึก)
- **Camera:** กล้องเคลื่อนที่ช้ามาก (Slow Drift, Creeping Tracking หรือ Low Glide) ล็อกระนาบการเคลื่อนที่ 1 ทิศทาง
- **Action:** ห้ามมีการเคลื่อนไหวรวดเร็ว เน้น **Micro-Biomechanics** (การกระเพื่อมของหน้าอกตามจังหวะหายใจ, แววตากะพริบธรรมชาติ, เท้าจมในดิน/ทราย ไม่สไลด์)
- **Foreground:** มีวัตถุเบลอผ่านหน้าเลนส์ (Parallax Occlusion เช่น ควัน, ละอองน้ำ, สะเก็ดไฟ)
- **SFX Architecture:** **Atmospheric Bed** (เสียงบรรยากาศความถี่ต่ำ Sub-Bass Rumble + ลมหวีดหวิว + พื้นที่ความเงียบ)

#### 🔹 BEAT 2 (2–4 วินาที): Kinetic Tension & Acceleration (เร่งความเร็ว สะสมพลังงานความตึงเครียด)
- **Camera:** กล้องเร่งความเร็วอย่างนุ่มนวล (Accelerated Push-In, Crane Down หรือ Lateral Pan)
- **Action:** การขยับร่างกายเตรียมปะทะ (ง้างคันธนู, ก้าวเท้าถ่ายเทน้ำหนัก, นิ้วมือเกร็งบนด้ามดาบ, หันศีรษะตอบสนอง)
- **Physics:** ผ้า/ริบบิ้น/ผมสะบัดตามแรงลม แต่ชุดเกราะและวัตถุหนักยังคงรูปมั่นคง (Asymmetric Physics)
- **SFX Architecture:** **Rising Foley & Tension** (เสียงสายธนูดึงตึง, เสียงดาบครูดกับฝักไม้, เสียงเกราะเหล็กเสียดสี, เสียงฝีเท้ากระทบทราย)

#### 🔹 BEAT 3 (4–6 วินาที): The Climax Apex & Kinetic Impact (จุดปะทะสูงสุด การกระทำหลักของฉาก)
- **Camera:** กล้องตรึงมุมรับแรงปะทะ หรือเคลื่อนติดตามแรงเหวี่ยง (180° Shutter Motion Blur)
- **Action:** เหตุการณ์หลักเกิดขึ้น (ปล่อยลูกธนูพุ่งแหวกอากาศ, ดาบฟาดฟันปะทะ, ลูกระเบิดแตกกระจาย, กำแพงโล่กระแทก)
- **Physics:** การกระจายตัวของอนุภาค (Particle Ejection เช่น สะเก็ดไฟระเบิด, ละอองคลื่นซัด, เศษดินกระเด็น)
- **SFX Architecture:** **Primary Transient Impact Spike** (เสียงระเบิดตูมตาม, เสียงเหล็กกระทบเหล็กเปรี้ยง, เสียงแหวกอากาศหวีดแหลม) มีพลัง Dynamic Range สูงสุด

#### 🔹 BEAT 4 (6–8 วินาที): Resonant Decay & Transition Settle (คลี่คลาย แรงเฉื่อยสะท้อน ส่งต่อฉากถัดไป)
- **Camera:** กล้องชะลอความเร็วลงสู่จุดนิ่ง (Decelerating Settle หรือ Creeping Lock)
- **Action:** ตัวละครหรือวัตถุรับผลกระทบ (ควันค่อยๆ ลอยจาง, เถ้าถ่านร่วงหล่น, สายตาจ้องเขม็งไปยังความพ่ายแพ้) ห้ามหยุดกะทันหัน
- **Anti-Artifact Lock:** ปิดท้ายด้วยกฎเหล็กกันเพี้ยนเพื่อส่งเฟรมสุดท้ายเข้าสู่ฉากถัดไปอย่างเนียนตา
- **SFX Architecture:** **Acoustic Reverb Tail** (เสียงสะท้อนความถี่ต่ำก้องกังวาน, เสียงไฟมอดประทุเบาๆ, เสียงหวูดสงครามไกลๆ จางหายไปในความเงียบ)

---

## 3. โครงสร้าง 4 จังหวะมาตรฐานสำหรับคลิป 10 วินาที (Omni Flash / Sora)

ในระบบ **10 วินาที (240 เฟรม)** ขยายช่วงเวลาเป็น **บล็อกละ 2.5 วินาที**:

```text
[SHOT CUT]
0–2.5 sec:   [Phase 1: Establishing Tension & Parallax] กล้องร่อนมุมต่ำเหนือผิวน้ำ/พื้นดิน ละอองหมอกเบลอผ่านหน้าเลนส์ ตัวละครยืนหยัดมั่นคง
2.5–5.0 sec: [Phase 2: Momentum Escalation & Stance Shift] กล้องเคลื่อนประชิดขึ้น กองทหารเริ่มขยับตั้งแนวรบ ดึงสายธนูขึงตึง
5.0–7.5 sec: [Phase 3: Climax Kinetic Collision & Blast] ลูกธนูพุ่งออกจากคันพร้อมกันทั้งแนว / ระเบิดแตกตัว ปะทะเกราะและโล่อย่างรุนแรง
7.5–10.0 sec:[Phase 4: Shockwave Dispersion & Scene Hand-off] สะเก็ดควันและฝุ่นทรายค่อยๆ ปลิวกระจาย กล้องตรึงมุมรับภาพสุดท้ายสู่ความพินาศ

[SFX]
0–2.5 sec:   Deep ocean surf crashing on rocks, cold coastal gale howling, wet timber hull groaning.
2.5–5.0 sec: Creaking wood, hundreds of bowstrings pulled taut simultaneously, heavy boots shifting in gravel.
5.0–7.5 sec: Deafening kinetic impact, splintering wood, metallic shield clatter, sharp arrow whooshes.
7.5–10.0 sec: Reverberating echo of the volley, settling sand, distant shouts carried by the sea wind.
```

---

## 4. สถาปัตยกรรมเสียง 3 เลเยอร์ (The 3-Tier Layered SFX Formula)

การเขียน `[SFX]` แบบมืออาชีพ **ห้ามเขียนเสียงเดียวโดดๆ** แต่ต้องผสมผสาน 3 เลเยอร์ความถี่เสมอ:

```
┌────────────────────────────────────────────────────────────────────────┐
│ Layer A: Sub-Bass & Atmosphere (30Hz–200Hz) — ลม, คลื่น, แรงสั่นสะเทือน │
├────────────────────────────────────────────────────────────────────────┤
│ Layer B: Tactile Foley & Movement (200Hz–4kHz) — เกราะ, ฝีเท้า, อาวุธ  │
├────────────────────────────────────────────────────────────────────────┤
│ Layer C: Sharp Transient & Accents (4kHz–16kHz) — เสียงแหลม, ประกายไฟ, สะเก็ด │
└────────────────────────────────────────────────────────────────────────┘
```

1. **Layer A (Sub-Bass / Room Tone / Drone):** เสียงมวลอากาศและน้ำหนัก เช่น *Low resonant thunder rumble, deep ocean swell, ominous wind drone*
2. **Layer B (Tactile Foley / Physics):** เสียงการสัมผัสของวัสดุจริง เช่น *Clanking iron scales, wet leather friction, gravel crunch under boots*
3. **Layer C (High-Frequency Transient):** เสียงคมชัดที่บ่งบอกการกระทำ เช่น *Whetstone sword scrape, ceramic pot fracturing, burning fuse hiss*

---

## 5. แม่แบบ 4 สไตล์ยอดนิยมระดับโปรดักชั่น (4 Production Archetypes)

### 🎯 แบบที่ 1: THE STANDOFF & DUEL (ฉากประจันหน้า / ท้าดวลเดี่ยว)
*ใช้สำหรับ: ซามูไรชักดาบ, แม่ทัพยืนคุมเชิง, การเผชิญหน้าก่อนปะทะ*

```text
[SHOT CUT]
0–2 sec: Low-angle camera creeps slowly forward along wet beach sand; out-of-focus seafoam bubbles drift past the lower lens edge. The veteran warrior stands rooted like granite.
2–4 sec: Camera tilts smoothly up to chest-height; his calloused thumb pushes the tsuba guard upward with a mechanical click, blade edge gleaming in grey overcast daylight.
4–6 sec: In one lightning-fast fluid arc, he draws the Katana horizontally; the blade slices through falling rain droplets with razor-sharp precision, spray scattering off the steel.
6–8 sec: Blade locks in a two-handed mid-guard posture; breathing visibly steams from his nostrils in the freezing sea air. Camera locks in intense focus. Single continuous shot, no morphing, no text.

[SFX]
0–2 sec: Heavy surf breaking on rocks, whistling offshore wind, subtle rhythmic breathing.
2–4 sec: Deep metallic click of the sword guard unseating, wet leather friction of armor cord.
4–6 sec: High-pitched whistling scrape of steel sliding from wooden scabbard, wet rain splash.
6–8 sec: Low resonant hum of vibrating tempered steel, deep guttural exhale, distant war horns.
```

---

### 🎯 แบบที่ 2: THE AMBUSH & EXPLOSION (ฉากลอบจู่โจม / ระเบิดเท็ตสึเฮา)
*ใช้สำหรับ: วัตถุลึกลับตกลงมา, ระเบิดแตกตัว, ซุ่มโจมตีฉับพลัน*

```text
[SHOT CUT]
0–2 sec: Tracking shot follows a smoking black ceramic sphere tumbling in slow motion through misty air, burning spark trail glowing intensely against grey sky.
2–4 sec: The sphere impacts the damp sandy earth, bouncing once with displaced sand granules; camera rapidly decelerates into a low-angle locked perspective.
4–6 sec: Violent detonation ruptures the casing into a blinding flash of orange fire and black gunpowder smoke; jagged iron shrapnel tears outward in a visible spherical pressure wave.
6–8 sec: Thick billows of charcoal smoke roll directly towards the lens; dirt clods and hot smoking embers rain down onto surrounding wooden shields. Camera holds steady in the haze.

[SFX]
0–2 sec: Hissing chemical burn of the black powder fuse, low aerodynamic whistling through air.
2–4 sec: Muffled hollow thud of ceramic hitting hard wet sand, sizzling spark dying in moisture.
4–6 sec: Ear-splitting concussive blast, sharp metallic shrapnel shredding, shockwave air displacement.
6–8 sec: Deep sub-bass acoustic rumble echoing off cliffs, patter of falling sand and hot iron fragments.
```

---

### 🎯 แบบที่ 3: THE VOLLEY & SIEGE CHARGE (ฉากห่าธนู / กองทัพบุก)
*ใช้สำหรับ: ห่าธนูอาบยาพิษ, กองทัพมองโกลเคลื่อนพล, คลื่นทหารรุกคืบ*

```text
[SHOT CUT]
0–2 sec: Camera tracks laterally along a dark wall of iron-studded wicker shields; archers' eyes remain locked above shield rims in dead silence.
2–4 sec: On a silent signal, composite recurve bows are raised and drawn simultaneously; sinew strings creak under immense tension as iron-tipped arrows aim upward.
4–6 sec: Fingers release in unison; a dense black cloud of hundreds of arrows launches skyward, momentarily blotting out the overcast sky as they arc over the beach.
6–8 sec: Camera tilts smoothly downward following the deadly descent; arrows plunge like black rain into the earth and wooden palisades with heavy kinetic force.

[SFX]
0–2 sec: Low ominous rumble of thousands of marching boots, distant thunder over the bay.
2–4 sec: Straining horn and sinew creaking, leather bracers tightening, sharp synchronized inhale.
4–6 sec: Thunderous snap of hundreds of bowstrings releasing together, high-frequency massed whistling roar.
6–8 sec: Vicious thumping impacts into wood and sand, vibrating shafts, distant iron shield clatter.
```

---

### 🎯 แบบที่ 4: THE TRAGIC AFTERMATH (ฉากซากปรักหักพัง / ความสูญเสีย)
*ใช้สำหรับ: หลังการสู้รบ, สึชิมะเหลือเพียงเถ้าถ่าน, คำถามกระตุกความคิด*

```text
[SHOT CUT]
0–2 sec: High-angle slow downward jib crane over a smoking, deserted battlefield; torn battle banners flap weakly in the dying coastal wind.
2–4 sec: Camera passes over a shattered samurai helmet half-buried in black soot; tiny orange embers flicker softly inside the charred woodwork.
4–6 sec: Slow creeping push forward reveals the vast, empty grey ocean where dark invasion ships vanish back into rolling sea mist.
6–8 sec: Camera settles into an expansive, desolate wide shot; solitary smoke plumes rise vertically into cold slate-grey sky. Complete atmospheric stillness.

[SFX]
0–2 sec: Mournful howling coastal wind, faint fluttering of torn silk flags in the breeze.
2–4 sec: Gentle crackling of dying embers, soft hiss of seafoam licking over charred wood.
4–6 sec: Hollow wind whistling through shattered timber, deep distant wave rolling onto empty pebbles.
6–8 sec: Heavy coastal stillness descending over the landscape, distant wave wash slowly fading into wind.
```

---

## 6. กฎเหล็กด้านความปลอดภัย (Prompt Safety & Glitch Prevention)

1. **No Rapid Whip Pan / Snap Zoom:** ห้ามสั่งกล้องสะบัดเร็วกว่า 45 องศาต่อ 2 วินาที เพราะโมเดล Diffusion จะสูญเสีย Texture ความคมชัดและสร้างภาพเบลอหลุดโลก
2. **Audio-Video Pre-Lap (J-Cut Effect):** ในการสร้างเสียง Foley ควรระบุให้เสียงเริ่มก่อนภาพปะทะเล็กน้อย (Pre-contact sound เช่น เสียงสายธนูดึงตึงที่ 2–4s ก่อนลูกธนูปล่อยที่ 4–6s) เพื่อให้สมองของผู้ชมรู้สึกว่าภาพและเสียงเป็นธรรมชาติที่สุด
3. **Decay Tail Protection:** วินาทีที่ 6–8 ต้องเป็นจังหวะ **Decay / Settle** เสมอ ห้ามใส่การระเบิดหรือแอ็กชันใหม่ในช่วง 2 วินาทีสุดท้าย เพราะจะทำให้คลิปจบแบบสะดุดและเชื่อมต่อกับฉากถัดไปไม่ได้

---

## 7. กฎเหล็ก SFX ONLY: ห้ามมีดนตรีหรือเครื่องดนตรีแฝง (Zero Music & Disguised Instruments Invariant)

ในระบบ **Video Prompt Pro (I2V Motion + SFX)**:
- **ห้ามใส่เครื่องดนตรีใดๆ ลงใน SFX เด็ดขาด:**
  - ❌ ห้าม: `contrabass drone`, `cello chord`, `cello melody`, `morin khuur`, `gamelan orchestra`, `suling flute`, `violins`, `synthesizer pad`, `musical crescendo`
- **ใช้เฉพาะ Physical Foley Audio แท้ 100%:** ทุกเสียงต้องมีที่มาจากวัตถุกายภาพที่มองเห็นได้ในเฟรม
  - **ภายในห้อง/กระโจม:**
    - `Subtle charcoal crackle, cloth movement, bronze cup placed on wooden table, controlled breathing.`
    - `Subtle wooden table creak, cloth movement, breathing, fingers touching the palm-leaf document.`
  - **ในป่า/การเดินทัพ:**
    - `Humid jungle ambiance, dripping water on broad leaves, faint buzz of forest insects.`
    - `Heavy squelching of boots and pack animal hooves in thick mud, rhythmic creaking of pack harnesses.`
  - **การซุ่มโจมตี/ปะทะ:**
    - `Violent snapping of cordage, loud splintering crack of heavy log trap striking trees and earth.`
    - `Whistling of flying bamboo pikes, explosive synchronized war cries of charging warriors.`
    - `Ringing metallic clash of kris parrying curved saber, wet visceral impacts.`
  - **ชายหาด/การถอนทัพ/คลื่นลม:**
    - `Howling sea wind, crashing surf, heavy footsteps in wet sand.`
    - `Heavy ax thud on wet hemp rope, wooden hull creaking, loud twang of snapping cable.`
    - `Sail snapping in fierce wind gusts, rushing rain pattering on timber deck, swirling wake water.`
    - `Howling sea wind, crashing surf, wooden hull creaking, rain falling onto ocean waves.`
