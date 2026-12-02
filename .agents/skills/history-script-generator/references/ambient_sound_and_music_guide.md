# 🎧 AMBIENT SOUND & CINEMATIC MUSIC GUIDE (MASTER PRODUCTION MANUAL)

คู่มือสถาปัตยกรรมการออกแบบเสียงบรรยากาศและดนตรีประกอบ (Soundtrack & Atmosphere Design) สำหรับสารคดีประวัติศาสตร์ระดับภาพยนตร์ **20 ฉาก ตามคำพูด** ความยาว 160–200 วินาที

---

## 🏗️ 1. สถาปัตยกรรม 4 เลเยอร์เสียง (The 4-Track Audio Hierarchy)

ในการผลิตวิดีโอประวัติศาสตร์คุณภาพระดับภาพยนตร์ เสียงจะต้องไม่ชนกัน โดยจัดสรรเป็น 4 เลเยอร์ตามลำดับความสำคัญ:

```text
[ Track 1: Voiceover (เสียงพากย์) ]
- แหล่งที่มา: voice.txt (TTS / ElevenLabs / Studio Voice)
- ระดับเสียง: -3dB ถึง -6dB (ดังสุด ชัดสุด หน้าสุด)
- การตั้งค่า: Master Sidechain Ducking ควบคุมแทร็กดนตรีเบื้องหลัง
         ⬇
[ Track 2: Timed Foley SFX (เสียงเอฟเฟกต์ตามภาพ) ]
- แหล่งที่มา: I2V / S2V Timed Shot Cut & SFX
- ระดับเสียง: -6dB ถึง -10dB (เสียงสับดาบ, ธนูตก, เกวียนหัก, ม้าควบ, ไฟลาม)
- การตั้งค่า: ล็อกตำแหน่งตรงเสี้ยววินาทีตามภาพ (Frame-Accurate)
         ⬇
[ Track 3: Ambient Sound / Music (ดนตรีบรรเลง & บรรยากาศแวดล้อม) ]  <-- โฟกัสของคู่มือนี้
- แหล่งที่มา: ambient_sound_prompt.txt (AI Music / AI Ambient / Cinematic OST)
- ระดับเสียง: -18dB ถึง -24dB (ตอนมีเสียงพากย์) / บูสต์ขึ้นเป็น -12dB ถึง -14dB (ช่วงหยุดพักหายใจหรือเปลี่ยนฉาก)
- การตั้งค่า: Fade-in / Fade-out นุ่มนวล ไม่สะดุด
         ⬇
[ Track 4: Room Tone / Sub-Bass Floor (ความเงียบและลมธรรมชาติ) ]
- แหล่งที่มา: Environmental Drone / Low-pass Wind
- ระดับเสียง: -28dB ถึง -32dB (ป้องกันคลิปเสียงแห้งหรือ Dead Air ที่กระด้างเกินไป)
```

---

## 📐 2. โครงสร้างมาตรฐานแบบ Timecode คู่ฉาก (Paired-Scene Architecture)

ไฟล์ `ambient_sound_prompt.txt` **ห้ามเขียนเป็นประโยคเดียวสั้นๆ** แต่ต้องแบ่งเป็น **10 บล็อกคู่ฉาก (ครอบคลุมครบ 20 ฉาก)** โดยใช้ช่วงเวลาละ 20 วินาที (สำหรับคลิป 200 วิ / ฉากละ 10 วิ) หรือ 16 วินาที (สำหรับคลิป 160 วิ / ฉากละ 8 วิ) เพื่อให้ท่วงทำนองเติบโตตามเนื้อเรื่อง:

```text
[INSTRUMENTAL ONLY, NO VOCALS, NO CHOIR, NO CHANTING, NO HUMAN VOICES]

[00:00–00:20] Scenes 01–02 ([ชื่อฉาก 1] / [ชื่อฉาก 2]):
[ธีมเปิดเรื่อง / ฮุกชวนติดตาม / บรรยากาศยุคสมัยและสถานที่]

[00:20–00:40] Scenes 03–04 ([ชื่อฉาก 3] / [ชื่อฉาก 4]):
[ปูพื้นความขัดแย้ง / แรงกดดันก่อตัว / จังหวะกลองต่ำเริ่มเดิน]

[00:40–01:00] Scenes 05–06 ([ชื่อฉาก 5] / [ชื่อฉาก 6]):
[การเคลื่อนทัพหรือการเตรียมแผน / เครื่องสายเพิ่มความตึงเครียด]

[01:00–01:20] Scenes 07–08 ([ชื่อฉาก 7] / [ชื่อฉาก 8]):
[จุดเผชิญหน้าแรก / ความเงียบก่อนพายุหรือการเปิดฉากปะทะ]

[01:20–01:40] Scenes 09–10 ([ชื่อฉาก 9] / [ชื่อฉาก 10]):
[การรุกคืบและแรงปะทะหลักช่วงต้น / จังหวะหนักแน่นเร้าอารมณ์]

[01:40–02:00] Scenes 11–12 ([ชื่อฉาก 11] / [ชื่อฉาก 12]):
[จุดพลิกผันของเหตุการณ์ / กลอุบายหรือวิกฤตที่คาดไม่ถึง]

[02:00–02:20] Scenes 13–14 ([ชื่อฉาก 13] / [ชื่อฉาก 14]):
[การโหมบุกหรือการต่อสู้อันดุเดือด / เครื่องทองเหลืองและกลองศึกเข้มข้น]

[02:20–02:40] Scenes 15–16 ([ชื่อฉาก 15] / [ชื่อฉาก 16]):
[จุดไคลแมกซ์สูงสุดของตอน / จุดชี้ชะตาชัยชนะหรือหายนะ]

[02:40–03:00] Scenes 17–18 ([ชื่อฉาก 17] / [ชื่อฉาก 18]):
[ผลพวงหลังสมรภูมิ / ความสูญเสียหรือการเปลี่ยนแปลงประวัติศาสตร์]

[03:00–03:20] Scenes 19–20 ([ชื่อฉาก 19] / [ชื่อฉาก 20]):
[บทสรุปสะเทือนอารมณ์ / ท่วงทำนองทิ้งน้ำหนักรับคำถามปลายเปิด (Dilemma CTA)]

[03:20–03:30] Outro Fade:
[ลมพัดผ่านสมรภูมิรกร้าง / คอร์ดเครื่องสายโน้ตสุดท้ายค่อยๆ เลือนหายสู่ความเงียบสงัด]
```

---

## 🎭 3. สองแนวทางในการใช้งาน (Dual Application Modes)

### แบบที่ A: Cinematic Instrumental Music (ดนตรีประกอบภาพยนตร์)
- **วัตถุประสงค์:** ขับเน้นอารมณ์ดราม่า ความฮึกเหิม หรือความสะเทือนใจ
- **วิธีใช้:** ป้อน Prompt ลงใน AI Music Generators เช่น Suno v4, Udio, Stable Audio, ElevenLabs Music หรือค้นหาใน Music Libraries (Epidemic Sound, Artlist)
- **กฎเหล็ก:** บังคับโหมด Instrumental 100% ห้ามมีเสียงมนุษย์

### แบบที่ B: Pure Environmental Soundscape (เสียงบรรยากาศธรรมชาติไร้ดนตรี)
- **วัตถุประสงค์:** สารคดีสมจริงแบบดิบ (Hyper-Realistic Bed) ไม่มีดนตรี เน้นเสียงลม น้ำไหล ฝนตก ป่าชื้น
- **วิธีใช้:** ใช้สร้าง Room Tone เบื้องหลัง เพื่อรองรับใต้เสียงเอฟเฟกต์กายภาพเฉพาะจุด

---

## 🌟 4. เจาะลึก 8 สไตล์ Ambient ยอดเยี่ยมระดับภาพยนตร์ (The 8 Master Styles)

---

### 1. 🐎 Steppe War & Nomadic Threat (ภัยคุกคามมองโกล / สงครามทุ่งหญ้า)
- **อารมณ์:** เยือกเย็น น่าสะพรึงกลัว กองทัพม้ามฤตยูที่ไร้ความปรานี
- **เครื่องดนตรีหลัก:** Low Morin Khuur (ซอหัวม้า) / Cello Drone, Shamanic Frame Drum (กลองหนังสัตว์เคาะจังหวะม้าควบ), แตรเขาสัตว์ก้องหุบเขา, ลมพายุพัดทุ่งหญ้าแห้ง
- **ยุคสมัยที่เหมาะสม:** มองโกลบุกเอเชีย/ยุโรป, เจงกิสข่าน, ซงหนู, ฮันส์, เติร์ก
- **คีย์เวิร์ด Prompt:**
  `Low ominous horsehead-fiddle drone, steady galloping frame drum rhythm, distant bronze war horn, biting steppe wind howling across frozen grass, rising tension.`

---

### 2. 🏰 Dark Medieval Gothic & Requiem (ยุคมืด / ยุโรปยุคกลาง / บทเพลงส่งวิญญาณ)
- **อารมณ์:** ขรึม ขลัง ศักดิ์สิทธิ์ เผชิญหน้ากับความตายและชะตากรรม
- **เครื่องดนตรีหลัก:** ระฆังโบสถ์เหล็กหนาในสายหมอก (Heavy Church Bells), Viola da Gamba / Cello Tremolo, Hurdy-Gurdy Drone, เสียงฝนตกกระทบปราการหิน
- **ยุคสมัยที่เหมาะสม:** สงครามครูเสด, วันสิ้นโลกแห่งฮังการี 1241, กาฬโรคระบาด, อัศวินเทมพลาร์
- **คีย์เวิร์ด Prompt:**
  `Somber medieval bowed strings, distant heavy iron church bell tolling in fog, sorrowful solo cello lament, cold drizzling rain on stone fortress, slow dignified tragedy.`

---

### 3. 🐘 Sacred Bronze & Jungle Mist (อยุธยา / พม่า / ชวา / เอเชียตะวันออกเฉียงใต้)
- **อารมณ์:** ขลังด้วยมนต์ตรา ร้อนชื้น หนักแน่น สงครามเกียรติยศและศักดิ์ศรี
- **เครื่องดนตรีหลัก:** ฆ้องทองเหลืองก้องกังวานต่ำ (Deep Bronze Gong), กลองทัด/ตะโพนทึบหนัก (Earthen War Drums), ขลุ่ยผิวไม้ไผ่โหยหวน (Mournful Bamboo Flute), เสียงป่าดงดิบยามค่ำ
- **ยุคสมัยที่เหมาะสม:** สงครามอยุธยา-หงสาวดี, สมเด็จพระนเรศวร, มหาจักรวรรดิมัชปาหิต, อาณาจักรพุกาม, นครวัด
- **คีย์เวิร์ด Prompt:**
  `Deep resonant Southeast Asian bronze gong strikes, heavy earthen war drums echoing through humid jungle, mournful bamboo flute lament, damp mist, mystical ancient martial gravity.`

---

### 4. 🏜️ Desert Mirage & Ancient Caliphate (ตะวันออกกลาง / ทะเลทราย / อาหรับ)
- **อารมณ์:** ลึกลับ อ้างว้าง ร้อนระอุ การพังทลายของอารยธรรมพันปี
- **เครื่องดนตรีหลัก:** ขลุ่ยเนย์แหบโหยหวน (Haunting Ney Flute), ปี่ดูดุก (Duduk), เครื่องสายอูดท่วงทำนองสะเทือนใจ (Solo Oud Tremolo), กลองดัฟจังหวะกระชั้น (Tense Daf Drum), เสียงลมพัดเม็ดทราย
- **ยุคสมัยที่เหมาะสม:** การล้างเมืองแบกแดด 1258, สงครามมัมลูกกับมองโกล, ศอลาฮุดดีน, จักรวรรดิเปอร์เซีย
- **คีย์เวิร์ด Prompt:**
  `Haunting solitary Ney flute, deep sandstorm wind drone, sorrowful trembling Oud tremolo, distant Middle Eastern percussion, heat haze, ancient tragic lament.`

---

### 5. ⚔️ Imperial Tension & Honor (ซามูไรญี่ปุ่น / ราชวงศ์จีน / สามก๊ก)
- **อารมณ์:** คมกริบ นิ่งสงบก่อนพายุโหมกระหน่ำ มีเกียรติยศและเด็ดขาด
- **เครื่องดนตรีหลัก:** กลองไทโกะใบยักษ์คำราม (Taiko Drums), กู่เจิง/โกโตะกรีดสายช้าๆ (Tense Koto Plucks), ขลุ่ยชากุฮาจิเสียงลมหายใจ (Shakuhachi), ระฆังสำริดในวัดโบราณ
- **ยุคสมัยที่เหมาะสม:** ยุคเซ็นโกคุ, ซามูไรสู้มองโกล, ศึกผาแดง, ราชวงศ์ต้าชิง
- **คีย์เวิร์ด Prompt:**
  `Spiritual Shakuhachi flute with breathy overtones, restrained heavy Taiko drum strikes, sparse resonant Guzheng plucks, deep bronze temple bell, calm yet deadly martial tension.`

---

### 6. ❄️ Nordic Cold & Berserker Tide (ไวกิ้ง / แดนเหนือ / ทะเลเยือกแข็ง)
- **อารมณ์:** ดิบ เถื่อน ฮึกเหิม ทรงพลัง คลื่นลมทะเลบ้าคลั่ง
- **เครื่องดนตรีหลัก:** ซอทาเกลฮาร์ปาสายหางม้า (Bowed Tagelharpa), ไม้พลองกระทบพื้นเป็นจังหวะเดินทัพ (Heavy Wooden Staff Stomps), คลื่นทะเลมหาสมุทรซัดหน้าผาน้ำแข็ง, แตรศึกเขาวัว (Lur Horn)
- **ยุคสมัยที่เหมาะสม:** ไวกิ้งบุกอังกฤษ, กองเรือนอร์ส, กองทัพเคียฟรุส
- **คีย์เวิร์ด Prompt:**
  `Primal Nordic bowed tagelharpa drone, thunderous rhythmic wooden foot stomps, howling Arctic gale over rough ocean waves, raw ancestral warrior adrenaline.`

---

### 7. 🔥 Tragic Ash & Fallen Kingdom (เมืองที่ถูกเผา / ซากปรักหักพัง / ความสูญสิ้น)
- **อารมณ์:** ว่างเปล่า สูญเสีย สะเทือนอารมณ์ ร้องไห้ไม่ออก
- **เครื่องดนตรีหลัก:** Sub-Bass Rumble ต่ำลึก, โซโล่เชลโล่โน้ตเดียวสั่นเครือ, เสียงถ่านไฟคุกรุ่นแตกเปรี๊ยะเบาๆ, ลมพัดผ่านซากปรักหักพัง (ไม่มีจังหวะกลองเลย ปล่อยให้เคว้งคว้าง)
- **เหมาะสำหรับ:** ฉากสรุป 2 ฉากสุดท้าย (ฉาก 19–20), ผลลัพธ์หลังสงคราม, เมืองกลายเป็นเถ้าถ่าน, ชัยชนะที่แลกด้วยหยาดเลือด
- **คีย์เวิร์ด Prompt:**
  `Subterranean bass drone, weeping solo cello with trembling bow, crackling embers in burnt ruins, eerie wind whistling through empty palace gates, zero percussion, absolute devastation.`

---

### 8. 🕵️‍♂️ Tactical Infiltration & Silent Ambush (การซุ่มโจมตี / จารชน / วางแผนหักเหลี่ยม)
- **อารมณ์:** หัวใจเต้นรัว ลุ้นระทึก อึดอัด กลั้นหายใจก่อนการปะทะ
- **เครื่องดนตรีหลัก:** เสียงเคาะไม้จังหวะนาฬิกา (Ticking Wooden Percussion), Sub-Pulse คล้ายจังหวะหัวใจเต้น, เครื่องสายเสียงสูงเสียดแหลม (High-Tension String Harmonics), ความเงียบงันเป็นช่วงๆ
- **เหมาะสำหรับ:** ฉากวางแผนก่อนรบ, การลอบข้ามแม่น้ำตอนกลางคืน, การเปิดประตูลวงข้าศึก
- **คีย์เวิร์ด Prompt:**
  `Subtle heartbeat pulse, quiet clockwork wooden ticking, sustained piercing string harmonics, humid night ambiance, restrained breath, suffocating suspense before the trap springs.`

---

## 🛠️ 5. ขั้นตอนการนำไปใช้งานจริง (Production Step-by-Step)

```text
[ขั้นตอนที่ 1] สร้างไฟล์ ambient_sound_prompt.txt ให้สอดรับกับทั้ง 20 ฉากใน script.txt (10 บล็อกคู่ฉาก)
      ⬇
[ขั้นตอนที่ 2] เจนเสียงดนตรีหรือค้นหาแทร็ก
   - วิธี AI Music (Suno / Udio / ElevenLabs): ป้อน Prompt โดยตั้งค่า Instrumental Only 100%
   - วิธี Library (Epidemic / Artlist): ใช้คีย์เวิร์ดเครื่องดนตรีและอารมณ์ไปค้นหาแทร็ก BGM
      ⬇
[ขั้นตอนที่ 3] จัดวางบนไทม์ไลน์โปรแกรมตัดต่อ (CapCut / Premiere Pro / DaVinci)
   - วางแทร็ก Ambient Sound ใต้เสียงพากย์และเสียง SFX ตลอดแนวคลิป 160–200 วิ
   - จัดจุดเปลี่ยนผ่าน (Crossfade / Volume Automation) ให้ตรงกับรอยต่อระหว่างฉาก
      ⬇
[ขั้นตอนที่ 4] ปรับสมดุลเสียง (Audio Ducking & Mixing)
   - ขณะมีเสียงพากย์ (voice.txt): กดเสียง Ambient ให้อยู่ระดับ -18dB ถึง -22dB
   - ขณะถึงช่วงเงียบระหว่างประโยค (Dead Air): บูสต์เสียงดนตรีขึ้นมาเสริมอารมณ์ที่ -12dB ถึง -14dB
```

---

## ⛔ 6. กฎเหล็กข้อห้ามระดับมาสเตอร์ (Critical Rules)

1. **ห้ามมีเสียงมนุษย์เด็ดขาด (Zero Human Vocals Invariant):**
   - ❌ **ห้าม:** `vocals`, `singing`, `choir`, `chanting`, `female humming`, `monks chanting`, `whispers`
   - **เหตุผล:** เสียงร้องจะแย่งความสนใจและตีกับเสียงพากย์ภาษาไทยใน `voice.txt`
2. **ห้ามใส่ SFX กายภาพระยะหน้าลงในดนตรี (No Foreground Event SFX):**
   - ใน Ambient ไม่ควรใส่เสียงดาบฟัน เสียงเกราะ หรือเสียงระเบิดดังชัดเจน เพราะเสียงเหล่านั้นถูกคุมอย่างแม่นยำใน **S2V Timed SFX** อยู่แล้ว (หากใส่ซ้อนจะเกิดการตีกันของเสียง)
3. **โครงสร้างต้องเป็น Timecode คู่ฉากเสมอ:**
   - ต้องเขียนกำกับเป็นช่วงเวลาครบ 10 บล็อกคู่ฉาก (`[00:00–00:20]` ถึง `[03:00–03:20]` + Outro) เพื่อให้อารมณ์ดนตรีเติบโตไปพร้อมกับเนื้อเรื่องทั้ง 20 ฉาก
