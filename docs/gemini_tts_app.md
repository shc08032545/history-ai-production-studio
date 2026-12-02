# GEMINI TTS: CINEMATIC VOICEOVER APP

## 🎯 APP PURPOSE
เอกสารนี้คือโครงสร้างสำหรับสร้าง Web Application เพื่อใช้พากย์เสียงสารคดีประวัติศาสตร์เชิงแอ็กชันโดยเฉพาะ (Historical Action Documentary) โดยแอปนี้จะทำงานผ่าน **Gemini TTS (Text-to-Speech)** เพื่อสร้างเสียงพากย์ภาษาไทยที่ดุดัน รวดเร็ว และเร้าอารมณ์ ทดแทนการใช้ ElevenLabs อย่างสมบูรณ์

---

## 💻 GOOGLE AI STUDIO PROMPT
*ให้ก๊อปปี้ข้อความ (Prompt) ภาษาอังกฤษในกล่องด้านล่างนี้ ไปวางในช่อง "Describe an app..." ใน Google AI Studio เพื่อให้ AI เขียนโค้ดและสร้างแอปขึ้นมาให้ทันที*

```text
Build a "Cinematic Voiceover Director" web application designed for a Historical Documentary project. 

1. UI/UX DESIGN (AESTHETICS)
- Theme: Dark Mode (Cinematic, Professional, High-Contrast).
- Colors: Deep gunmetal greys, accented with glowing fiery orange or gold (representing historical battles).
- Layout: Clean, dashboard-style interface with modern typography (e.g., Inter or Roboto).

2. CORE FEATURES & INPUTS
- API Key Authentication: A secure password-masked input field for the user's Gemini / Google Cloud API key.
- Voiceover Script Input: A large, resizable text area specifically designed for pasting long Thai voiceover scripts.
- Voice Profile Selector: A dropdown menu to select Google/Gemini TTS voice profiles. Include simulated options tailored for action documentaries (e.g., "Thai Male - Aggressive & Deep", "Thai Male - Fast & Epic").
- Action Button: A prominent "Generate Epic Voiceover" button with an active loading animation state (spinner or progress bar) while processing.

3. AUDIO PROCESSING (GEMINI TTS API)
- The app must connect to the Gemini / Google Cloud TTS API endpoint using the provided API key.
- The language support must be explicitly set to Thai (th-TH).

4. OUTPUT & EXPORT
- Once generation is successful, display a sleek, custom-styled audio player to preview the sound.
- Provide a prominent "Download Audio" button for the user to easily export the generated file (MP3/WAV) for video editing.

5. ERROR HANDLING
- Display clear, user-friendly error messages if the API key is missing/invalid, or if the text exceeds limits.
```

---

## ⚙️ INTEGRATION WITH HISTORY WORKFLOW (วิธีใช้งานร่วมกับระบบ)
1. **คัดลอกสคริปต์:** หลังจากรันระบบ 5 ขั้นตอนเสร็จ ให้คัดลอกเนื้อหาทั้งหมดใน `[STEP 5] VOICEOVER SCRIPT` จากไฟล์ `script.txt`
2. **นำไปเจนเสียง:** นำสคริปต์ไปวางในแอปที่สร้างจาก AI Studio เลือกเสียงแบบ "Aggressive & Deep"
3. **ตัดต่อ:** นำไฟล์เสียง MP3 ที่ได้ ไปตัดต่อประกอบเข้ากับภาพวิดีโอ 8 ฉาก และใส่ Sound FX แอฟเฟกต์สงครามให้กระหึ่ม
