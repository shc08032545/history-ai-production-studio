"""
================================================================================
🎬 AI History Studio — Professional Auto Subtitle Synchronizer (sync_subs.py)
================================================================================
คุณสมบัติระดับมืออาชีพ:
1. ค้นหาไฟล์เสียง (.mp3, .wav, .m4a) อัตโนมัติ (รองรับชื่อภาษาไทยและ Unicode)
2. ถอดเสียงและจับเวลาด้วย AI Speech-to-Text (Whisper int8 บน CPU รวดเร็ว ไม่กินเครื่อง)
3. ยึดข้อความบทพากย์จาก voice.txt หรือ subtitles.srt แบบ Verbatim 100% (ไม่มีหลอน/ไม่เปลี่ยนคำ)
4. คุมโครงสร้างซับไตเติลให้กระชับ 5–7 คำต่อบรรทัดตามมาตรฐานงานวิดีโอ
5. บันทึก subtitles.srt และรัน build_dashboard.py อัปเดตหน้า Dashboard ให้อัตโนมัติทันที
================================================================================
"""

import os
import sys
import re
import subprocess
import time

# Ensure UTF-8 output across environments
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

def print_banner():
    banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║         🎬  AI HISTORY STUDIO — PROFESSIONAL AUTO SUBTITLE SYNCHRONIZER       ║
╚══════════════════════════════════════════════════════════════════════════════╝"""
    print(banner)

def format_timestamp(seconds: float) -> str:
    """แปลงวินาทีเป็นรูปแบบไทม์แสตมป์ SRT: HH:MM:SS,mmm"""
    if seconds < 0:
        seconds = 0.0
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int(round((seconds - int(seconds)) * 1000))
    if ms >= 1000:
        s += 1
        ms = 0
    if s >= 60:
        m += 1
        s = 0
    if m >= 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def find_audio_file(folder: str) -> str:
    """ค้นหาไฟล์เสียงที่ดีที่สุดในโฟลเดอร์ (รองรับภาษาไทย)"""
    audio_exts = ('.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg')
    candidates = []
    
    for f in os.listdir(folder):
        if f.lower().endswith(audio_exts):
            full_path = os.path.join(folder, f)
            try:
                size = os.path.getsize(full_path)
                candidates.append((f, full_path, size))
            except Exception:
                continue
                
    if not candidates:
        return None
        
    # ให้ความสำคัญกับไฟล์ที่มีชื่อว่า voice หรือ ญี่ปุ่น หรือ audio ก่อน
    for pattern in ['voice', 'voiceover', 'เสียง', 'พากย์']:
        matched = [c for c in candidates if pattern in c[0].lower()]
        if matched:
            return matched[0][1]
            
    # ถ้าไม่มีคำเฉพาะ ให้เลือกไฟล์ที่มีขนาดใหญ่ที่สุด (ไฟล์เสียงหลัก)
    candidates.sort(key=lambda x: x[2], reverse=True)
    return candidates[0][1]

def read_voice_script(folder: str) -> list[str]:
    """อ่านบทพากย์จาก voice.txt และลบแท็กอารมณ์ [somber] ออก"""
    voice_path = os.path.join(folder, 'voice.txt')
    if not os.path.exists(voice_path):
        return []
        
    with open(voice_path, 'r', encoding='utf-8-sig') as f:
        content = f.read()
        
    cleaned = re.sub(r'\[[^\]]+\]\s*', '', content)
    paras = [p.strip() for p in re.split(r'\r?\n\r?\n', cleaned) if p.strip()]
    return paras

def read_existing_srt_lines(srt_path: str) -> list[str]:
    """อ่านข้อความซับไตเติลที่มีอยู่เดิมจาก subtitles.srt"""
    if not os.path.exists(srt_path):
        return []
        
    with open(srt_path, 'r', encoding='utf-8-sig') as f:
        content = f.read().strip()
        
    blocks = [b.strip() for b in re.split(r'\r?\n\r?\n', content) if b.strip()]
    lines = []
    for b in blocks:
        parts = b.splitlines()
        if len(parts) >= 3:
            # บรรทัดที่ 3 เป็นต้นไปคือข้อความซับ
            txt = " ".join(parts[2:]).strip()
            if txt:
                lines.append(txt)
    return lines

def segment_voice_to_5_7_words(paras: list[str]) -> list[str]:
    """
    แบ่งเนื้อหาจาก voice.txt ให้เป็นท่อนละ 5–7 คำอย่างเป็นธรรมชาติ
    โดยไม่ฉีกคำประวัติศาสตร์หรือชื่อเฉพาะ
    """
    PROTECTED = [
        "เกาะสึชิมะ", "สึชิมะ", "โซ สุเกะคุนิ", "สุเกะคุนิ",
        "โอโยโรอิ", "คาตานะ", "รีเคิร์ฟ", "เท็ตสึเฮา", "คามิกาเซะ"
    ]
    
    try:
        from pythainlp.tokenize import word_tokenize
        has_nlp = True
    except ImportError:
        has_nlp = False

    cues = []
    for p in paras:
        clauses = re.split(r'[\,\.\s]+', p)
        clauses = [c.strip() for c in clauses if c.strip()]
        
        current = []
        current_len = 0
        for clause in clauses:
            if has_nlp:
                c_masked = clause
                for idx, pr in enumerate(PROTECTED):
                    c_masked = c_masked.replace(pr, f"PROT{idx}")
                toks = [t for t in word_tokenize(c_masked, engine='newmm') if t.strip() and t not in '?!.,']
                w_cnt = len(toks)
            else:
                w_cnt = len(clause.split())
                
            if current_len + w_cnt <= 7 or not current:
                current.append(clause)
                current_len += w_cnt
            else:
                cues.append(" ".join(current))
                current = [clause]
                current_len = w_cnt
                
        if current:
            if cues and current_len < 4:
                cues[-1] = cues[-1] + " " + " ".join(current)
            else:
                cues.append(" ".join(current))
                
    return cues

def run_whisper_stt(audio_path: str):
    """รัน Whisper STT ดึงตำแหน่งคำพูดและไทม์แสตมป์ระดับมิลลิวินาที"""
    print(f"[1/3] 🤖 กำลังประมวลผลโมเดล AI Speech Alignment (Whisper)...")
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel('base', device='cpu', compute_type='int8')
        print(f"[2/3] 🎙️  กำลังวิเคราะห์คลื่นเสียง: {os.path.basename(audio_path)} ...")
        segments, info = model.transcribe(audio_path, language='th', vad_filter=False, word_timestamps=True)
        
        words_list = []
        for s in segments:
            if s.words:
                for w in s.words:
                    words_list.append({"word": w.word, "start": w.start, "end": w.end})
            else:
                words_list.append({"word": s.text, "start": s.start, "end": s.end})
        return words_list
    except ImportError:
        print("[INFO] ไม่พบ faster_whisper กำลังสลับไปใช้ openai-whisper...")
        import whisper
        model = whisper.load_model('base', device='cpu')
        res = model.transcribe(audio_path, language='th', word_timestamps=True)
        words_list = []
        for s in res.get('segments', []):
            for w in s.get('words', []):
                words_list.append({"word": w['word'], "start": w['start'], "end": w['end']})
        return words_list

def align_cues(cues: list[str], words: list[dict]) -> list[tuple[float, float, str]]:
    """จับคู่ข้อความซับแต่ละบรรทัดเข้ากับไทม์แสตมป์เสียงจริง พร้อมเว้นช่วง Dead Air อัตโนมัติ"""
    if not cues or not words:
        return []
        
    # 1. คำนวณช่วงเงียบ (Dead Air / Pause) ระหว่างคำ
    for i in range(len(words) - 1):
        words[i]['gap_after'] = round(words[i+1]['start'] - words[i]['end'], 3)
    words[-1]['gap_after'] = 0.0
    
    # 2. คำนวณความยาวตัวอักษรของคำพูดจริงจากเสียง
    words_clean = [re.sub(r'[\s\?\!\,\.\_]', '', w['word']) for w in words]
    word_cum_chars = []
    tot_w = 0
    for wc in words_clean:
        tot_w += max(1, len(wc))
        word_cum_chars.append(tot_w)
        
    # 3. คำนวณความยาวตัวอักษรของบทซับไตเติล
    cues_clean = [re.sub(r'[\s\?\!\,\.\_]', '', c) for c in cues]
    cue_cum_chars = [0]
    tot_c = 0
    for cc in cues_clean:
        tot_c += max(1, len(cc))
        cue_cum_chars.append(tot_c)
        
    tot_cues_chars = cue_cum_chars[-1]
    tot_words_chars = word_cum_chars[-1]
    if tot_cues_chars == 0 or tot_words_chars == 0:
        return []
    
    # 4. จับคู่ขอบเขตแต่ละ Cue เข้ากับจุดหยุดพูด (Pause-Snapping)
    cue_end_word = []
    curr_start_word = 0
    
    for k in range(1, len(cues)):
        target_char = int((cue_cum_chars[k] / tot_cues_chars) * tot_words_chars)
        
        # ค้นหาคำที่ใกล้เคียงที่สุดตามสัดส่วน
        best_w = curr_start_word
        min_diff = 999999
        for w_i in range(curr_start_word, len(words)):
            diff = abs(word_cum_chars[w_i] - target_char)
            if diff < min_diff:
                min_diff = diff
                best_w = w_i
                
        # ตรวจสอบช่วง Pause (>= 0.18s) ในละแวกใกล้เคียง เพื่อดึงขอบเขตให้ลงล็อกที่จุดหยุดพูดจริง
        snap_w = best_w
        max_pause = 0.0
        win_low = max(curr_start_word, best_w - 7)
        win_high = min(len(words) - 1, best_w + 7)
        for cand in range(win_low, win_high):
            g = words[cand].get('gap_after', 0.0)
            if g >= 0.18 and g > max_pause:
                max_pause = g
                snap_w = cand
                
        cue_end_word.append(snap_w)
        curr_start_word = snap_w + 1
        
    cue_end_word.append(len(words) - 1)
    
    # 5. สร้างช่วงเวลาสำหรับแต่ละ Cue
    aligned_raw = []
    start_w = 0
    cushion = 0.10  # ขยายเวลาแสดงผลเล็กน้อยเพื่อความสบายตาในการอ่าน
    
    for k in range(len(cues)):
        end_w = cue_end_word[k]
        end_w = max(start_w, min(end_w, len(words) - 1))
        
        st = words[start_w]['start']
        raw_et = words[end_w]['end']
        
        aligned_raw.append({
            'idx': k + 1,
            'st': st,
            'raw_et': raw_et,
            'cue': cues[k]
        })
        start_w = min(end_w + 1, len(words) - 1)
        
    # 6. กฎเหล็ก: รักษาระยะ Dead Air ห้ามลากซับข้ามความเงียบ (Strict Dead-Air Preservation)
    result = []
    total_dead_air = 0.0
    
    for k in range(len(aligned_raw)):
        item = aligned_raw[k]
        st = item['st']
        raw_et = item['raw_et']
        
        if k < len(aligned_raw) - 1:
            next_st = aligned_raw[k+1]['st']
            if next_st > raw_et + 0.05:
                # มีช่วงเงียบ Dead Air จริง -> ตัดจบซับตามเสียงพูด เว้นหน้าจอว่างช่วงเงียบ
                gap = next_st - raw_et
                cush = min(cushion, max(0.0, gap - 0.06))
                et = raw_et + cush
                total_dead_air += (next_st - et)
            else:
                # พูดต่อเนื่องติดกัน -> เชื่อมต่อแบบไร้รอยต่อโดยไม่ซ้อนทับ
                et = min(raw_et, round(next_st - 0.03, 3))
        else:
            et = raw_et + cushion
            
        result.append((round(st, 3), round(et, 3), item['cue']))
        
    if total_dead_air > 0:
        print(f"🛑 [DEAD AIR] ตรวจพบและเว้นช่องว่างหน้าจอตามเสียงเงียบ: {total_dead_air:.2f} วินาที")
        
    return result

def sync_subtitles(folder_path: str = None):
    """ฟังก์ชันหลักสำหรับรัน Auto Sync ภายในโฟลเดอร์ที่กำหนด"""
    print_banner()
    folder = os.path.abspath(folder_path or os.getcwd())
    print(f"📁 โฟลเดอร์เป้าหมาย: {folder}\n")
    
    # 1. ตรวจสอบไฟล์เสียง
    audio_path = find_audio_file(folder)
    if not audio_path:
        print(f"❌ [ERROR] ไม่พบไฟล์เสียง (.mp3, .wav, .m4a) ในโฟลเดอร์นี้")
        return False
        
    print(f"🎵 ตรวจพบไฟล์เสียง: {os.path.basename(audio_path)} ({os.path.getsize(audio_path):,} bytes)")
    
    # 2. ตรวจสอบข้อความซับไตเติล
    srt_path = os.path.join(folder, 'subtitles.srt')
    existing_lines = read_existing_srt_lines(srt_path)
    paras = read_voice_script(folder)
    
    if existing_lines and len(existing_lines) >= 10:
        cues_to_sync = existing_lines
        print(f"📝 ใช้ข้อความซับต้นฉบับจาก subtitles.srt ({len(cues_to_sync)} Cues)")
    elif paras:
        cues_to_sync = segment_voice_to_5_7_words(paras)
        print(f"📝 จัดแบ่งท่อนบทพากย์จาก voice.txt เป็น 5–7 คำ ({len(cues_to_sync)} Cues)")
    else:
        print(f"❌ [ERROR] ไม่พบทั้ง subtitles.srt และ voice.txt ในโฟลเดอร์นี้")
        return False
        
    # 3. รัน Whisper ดึงไทม์แสตมป์
    start_time = time.time()
    words = run_whisper_stt(audio_path)
    if not words:
        print(f"❌ [ERROR] ถอดเสียงไม่สำเร็จ")
        return False
        
    audio_dur = words[-1]['end']
    print(f"✅ ถอดเสียงสำเร็จใน {time.time() - start_time:.2f} วินาที (ความยาวเสียงจริง: {audio_dur:.2f}s)")
    
    # 4. จัดเรียงไทม์แสตมป์
    print(f"[3/3] ⏱️  กำลังซิงค์เวลาข้อความซับเข้ากับเสียงพูด...")
    aligned = align_cues(cues_to_sync, words)
    
    # 5. เขียนไฟล์ subtitles.srt
    output_lines = []
    for idx, (s, e, text) in enumerate(aligned, 1):
        output_lines.append(f"{idx}\n{format_timestamp(s)} --> {format_timestamp(e)}\n{text}\n")
        
    with open(srt_path, 'w', encoding='utf-8-sig') as f:
        f.write("\n".join(output_lines).strip() + "\n")
        
    print(f"🎉 [SUCCESS] บันทึกไฟล์ {os.path.basename(srt_path)} เรียบร้อยแล้ว! (ทั้งหมด {len(aligned)} Cues)")
    
    # 6. Rebuild Dashboard
    builder_script = os.path.join(folder, 'build_dashboard.py')
    if os.path.exists(builder_script):
        print(f"🔄 กำลัง Rebuild Dashboard อัตโนมัติ...")
        res = subprocess.run([sys.executable, builder_script, folder], cwd=folder, capture_output=True, text=True, encoding='utf-8', errors='ignore')
        if res.stdout:
            print(f"   {res.stdout.strip()}")
            
    print(f"\n✨ [ALL DONE] ซิงค์ซับไตเติลตรงตามเสียงพากย์เสร็จสมบูรณ์แบบมือโปร!\n")
    return True

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    sync_subtitles(target)
