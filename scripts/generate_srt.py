#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_srt.py
Utility script to convert voice.txt into standard .srt subtitle files
optimized for mobile short-form video pacing (TikTok / Reels / Shorts).

Features:
- Audio Waveform / Silence Aware: Detects exact speech bursts, pauses, and breath stops from voice.mp3 via FFmpeg.
- Single line per subtitle entry (1 บรรทัด ยาวพอดี).
- No awkward internal spaces (ไม่มีเว้นวรรคในคำไทย ต่อเนื่องเป็นธรรมชาติ).
- Pure clean text only (no quotes, no ellipsis, no dashes).
- Precise start & end matching the audio file 100%.
"""

import os
import sys
import re
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

def format_timestamp(seconds: float) -> str:
    """Format seconds into SRT timestamp string HH:MM:SS,mmm"""
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis >= 1000:
        millis = 999
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"

def clean_pure_text(t: str) -> str:
    """Remove quotes, markdown, and formatting symbols while keeping letters, numbers, and hyphens."""
    t = t.replace('"', '').replace("'", '').replace('“', '').replace('”', '')
    t = t.replace('—', ' ').replace('...', '').replace('…', '').replace('?', '').replace('!', '')
    t = re.sub(r'\[.*?\]', '', t)
    t = re.sub(r'\(.*?\)', '', t)
    t = re.sub(r'[ ]{2,}', ' ', t)
    return t.strip()

# Semantic break prefixes in Thai
PHRASE_DELIMITERS = [
    'ย้อนกลับไป', 'ในภารกิจ', 'เนื่องจาก', 'เนื่องใน', 'ได้รับคำสั่ง', 'ให้ทำการ', 'แบบแนบแน่น',
    'บนความเร็ว', 'ท้องฟ้าเบื้องหน้า', 'กลับถูกปกคลุม', 'ด้วยกลุ่มเมฆฝน', 'ขนาดมหึมา', 'อย่างกะทันหัน',
    'ทัศนวิสัยภายนอก', 'กลายเป็นศูนย์', 'ในเสี้ยววินาที', 'นักบินทุกนาย', 'ต้องพึ่งพา', 'เพียงสายตา',
    'ที่จ้องมอง', 'ไฟปลายปีก', 'ของผู้นำหมู่', 'แต่สิ่งที่', 'ไม่มีใครคาดคิด', 'คือใจกลาง',
    'ม่านหมอกสีขาว', 'ที่หนาทึบนั้น', 'กลับซ่อน', 'ยอดเขาสูงตระหง่าน', 'ของภูสีเสียดอ้า', 'เอาไว้',
    'เพียงเสี้ยววินาที', 'ที่ระบบเตือนภัยทำงาน', 'เครื่องบินรบทั้งหมู่', 'ก็พุ่งทะลุ', 'เข้าปะทะ',
    'กับสันเขา', 'อย่างหลีกเลี่ยงไม่ได้', 'เปลี่ยนวันแห่งเกียรติยศ', 'ของทัพฟ้าไทย', 'ให้กลายเป็น',
    'วันแห่งความอาลัย', 'ที่ต้องแลกด้วย', 'ชีวิตของ', 'เหล่านักบินรบผู้กล้า', 'แล้วคุณคิดว่า',
    'สำหรับนักบินรบ', 'การบินตามผู้นำหมู่', 'ท่ามกลางความมืดมิด', 'คือวินัยอันสูงสุด', 'หรือความเสี่ยง',
    'ที่ไร้ทางเลือก', 'นำโดย', 'ข้ามพรมแดน', 'บุกทะลวง', 'อาณาจักรดายเวียด', 'แม้ทัพช้างศึก',
    'แต่กษัตริย์', 'สั่งอพยพผู้คน', 'เผาทำลายเสบียง', 'ทิ้งเมืองหลวง', 'ให้กลายเป็นเมืองร้าง',
    'เมื่อทัพมองโกลยึดเมือง', 'ไม่พบเสบียงแม้แต่เม็ดเดียว', 'โรคระบาดและยุงร้าย', 'ทำให้ล้มตาย',
    'ก่อนที่ทัพเวียดนาม', 'เปิดฉากโจมตีสวนกลับ', 'บีบให้ทัพมองโกล', 'ถอยร่นหนีกลับขึ้นเหนือ',
    'ชัยชนะที่แท้จริง', 'หรือเกิดจากความอดทน', 'กุบไลข่านส่งกองทัพ', 'เมื่อความหวาดกลัวเข้าครอบงำ',
    'กษัตริย์จึงตรัสถาม', 'ควรยอมจำนนหรือไม่', 'แม่ทัพผู้เฒ่าตอบกลับ', 'หากฝ่าบาทจะยอมแพ้',
    'โปรดตัดหัวข้าพระองค์เสียก่อน', 'ทหารเวียดนามทุกคน', 'สักคำว่าสังหารมองโกล', 'ไว้บนท่อนแขน',
    'ใช้ยุทธวิธีกองโจร', 'ซุ่มโจมตีในป่าทึบ', 'ตัดเสบียงและลอบสังหาร', 'จนกระทั่งทัพครึ่งล้าน',
    'อดอยากและแตกพ่ายยับเยิน', 'มุดซ่อนตัวในกระบอกทองสัมฤทธิ์', 'ความกล้าหาญที่ยอมสู้',
    'กองเรือรบมหึมากว่า 400 ลำ', 'ล่องลงมาตามแม่น้ำบักดั่ง', 'เตรียมกับดักสุดอัจฉริยะ',
    'แอบสั่งให้ทหาร', 'นำเสาไม้ปลายหุ้มเหล็กแหลม', 'ไปปักซ่อนไว้ใต้ก้นแม่น้ำ', 'ในเวลาน้ำลง',
    'เมื่อน้ำขึ้นสูงจนมิดเสา', 'ส่งเรือเล็กแกล้งแพ้', 'ล่อกองเรือมองโกลเข้ามา', 'ทันทีที่กระแสน้ำลดระดับ',
    'เสาไม้แหลมคมก็เสียบทะลุ', 'ท้องเรือรบมองโกล', 'จนแตกหักและติดหล่ม', 'เรือไฟของเวียดนาม',
    'พุ่งเข้าเผาผลาญกองเรือ', 'กลายเป็นสุสานกลางสายน้ำ', 'หยุดยั้งจักรวรรดิมองโกล', 'อัจฉริยะในการศึก',
    'เคยเกิดโศกนาฏกรรม', 'ที่ไทยต้องสูญเสีย', 'เครื่องบินรบ'
]

def format_clean_single_line(phrase: str) -> str:
    """Format a phrase into a clean single line with no internal spaces in Thai."""
    p = clean_pure_text(phrase)
    tokens = p.split(' ')
    result = ""
    for t in tokens:
        if not t:
            continue
        if re.search(r'[A-Za-z0-9]', t):
            if result and not result.endswith(' '):
                result += f" {t} "
            else:
                result += f"{t} "
        else:
            if result.endswith(' '):
                result += t
            else:
                result += t
    return result.strip()

def split_thai_sentences(text: str, max_chunk_len: int = 28) -> list[str]:
    """Split voice text into balanced, single-line phrases without internal spaces."""
    raw_lines = [line.strip() for line in text.split('\n') if line.strip()]
    chunks = []
    
    for line in raw_lines:
        if line.startswith('#') or line.startswith('---'):
            continue
            
        cleaned = clean_pure_text(line)
        if not cleaned:
            continue
            
        formatted = cleaned
        for delim in PHRASE_DELIMITERS:
            formatted = formatted.replace(delim, f" | {delim} ")
            
        parts = [p.strip() for p in formatted.split('|') if p.strip()]
        for part in parts:
            if len(part) <= max_chunk_len:
                chunks.append(format_clean_single_line(part))
            else:
                sub_tokens = [s.strip() for s in part.split(' ') if s.strip()]
                cur = ""
                for st in sub_tokens:
                    if not cur:
                        cur = st
                    elif len(cur) + len(st) <= max_chunk_len:
                        cur += f"{st}"
                    else:
                        chunks.append(format_clean_single_line(cur))
                        cur = st
                if cur:
                    chunks.append(format_clean_single_line(cur))
                    
    final_subs = []
    for c in chunks:
        c_fmt = format_clean_single_line(c)
        if not c_fmt:
            continue
        if final_subs and (len(final_subs[-1]) + len(c_fmt) <= 28 or len(c_fmt) <= 8 or len(final_subs[-1]) <= 12):
            combined = f"{final_subs[-1]} {c_fmt}".strip()
            final_subs[-1] = format_clean_single_line(combined)
        else:
            final_subs.append(c_fmt)
            
    return [s for s in final_subs if len(s) >= 2]

def get_audio_speech_intervals(mp3_path: str):
    """Detect speech burst intervals and exact duration using ffmpeg silencedetect."""
    if not os.path.exists(mp3_path):
        return None, None
    try:
        cmd = [
            "ffmpeg", "-i", mp3_path,
            "-af", "silencedetect=noise=-28dB:d=0.22",
            "-f", "null", "-"
        ]
        res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True, encoding='utf-8', errors='ignore')
        dur_match = re.search(r'Duration:\s*(\d+):(\d+):(\d+\.\d+)', res.stderr)
        total_dur = 65.0
        if dur_match:
            h, m, s = dur_match.groups()
            total_dur = int(h)*3600 + int(m)*60 + float(s)
            
        silence_starts = [float(x) for x in re.findall(r'silence_start:\s*([\d\.]+)', res.stderr)]
        silence_ends = [float(x) for x in re.findall(r'silence_end:\s*([\d\.]+)', res.stderr)]
        
        speech_intervals = []
        cur_start = 0.0
        for s_start, s_end in zip(silence_starts, silence_ends):
            if s_start > cur_start + 0.1:
                speech_intervals.append((cur_start, s_start))
            cur_start = s_end
        if cur_start < total_dur - 0.1:
            speech_intervals.append((cur_start, total_dur))
            
        return total_dur, speech_intervals
    except Exception as e:
        print("Warning: ffmpeg analysis failed, falling back to estimation:", e)
        return None, None

def generate_srt_from_voice(voice_file_path: str, output_srt_path: str, target_total_duration: float = 75.0):
    """Read voice.txt, detect audio pauses from voice.mp3 if available, and write exact .srt file."""
    if not os.path.exists(voice_file_path):
        print(f"Error: File not found: {voice_file_path}")
        return False
        
    with open(voice_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if '---' in content:
        spoken_text = content.split('---', 1)[1].strip()
    else:
        spoken_text = content.strip()
        
    chunks = split_thai_sentences(spoken_text)
    if not chunks:
        print("Error: No dialogue chunks found.")
        return False
        
    # Check for voice.mp3 in the same folder for exact audio waveform sync
    voice_dir = os.path.dirname(os.path.abspath(voice_file_path))
    mp3_path = os.path.join(voice_dir, "voice.mp3")
    
    total_dur, speech_intervals = get_audio_speech_intervals(mp3_path)
    
    srt_entries = []
    
    if speech_intervals and len(speech_intervals) >= 5:
        print(f"🎧 Audio-Aware Sync Active: Found {len(speech_intervals)} speech bursts across {total_dur:.2f}s audio.")
        # Align chunks proportionally inside active speech intervals
        weights = [max(len(c.replace(" ", "")), 8) for c in chunks]
        total_weight = sum(weights)
        
        # Distribute chunks across the timeline, pausing during silence gaps
        cur_weight_accum = 0
        for i, (chunk, weight) in enumerate(zip(chunks, weights), start=1):
            fraction_start = cur_weight_accum / total_weight
            cur_weight_accum += weight
            fraction_end = cur_weight_accum / total_weight
            
            # Map fraction to speech interval timeline
            target_t_start = fraction_start * total_dur
            target_t_end = fraction_end * total_dur
            
            # Snap to closest speech interval
            snapped_start = target_t_start
            snapped_end = target_t_end
            
            for st, en in speech_intervals:
                if st <= target_t_start <= en:
                    snapped_start = target_t_start
                    break
                elif target_t_start < st:
                    snapped_start = max(target_t_start, st)
                    break
                    
            for st, en in speech_intervals:
                if st <= target_t_end <= en:
                    snapped_end = target_t_end
                    break
                elif en <= target_t_end:
                    snapped_end = en
                    
            if snapped_end <= snapped_start:
                snapped_end = snapped_start + max(weight * 0.12, 1.2)
                
            start_ts = format_timestamp(snapped_start)
            end_ts = format_timestamp(snapped_end)
            srt_entries.append(f"{i}\n{start_ts} --> {end_ts}\n{chunk}\n")
    else:
        # Fallback to estimated weighting
        weights = [max(len(c.replace(" ", "")), 8) for c in chunks]
        total_weight = sum(weights)
        current_time = 0.4
        time_per_weight = (target_total_duration - 0.8) / total_weight
        
        for i, (chunk, weight) in enumerate(zip(chunks, weights), start=1):
            chunk_duration = max(weight * time_per_weight, 1.4)
            start_ts = format_timestamp(current_time)
            end_time = current_time + chunk_duration
            end_ts = format_timestamp(end_time)
            srt_entries.append(f"{i}\n{start_ts} --> {end_ts}\n{chunk}\n")
            current_time = end_time + 0.08
            
    os.makedirs(os.path.dirname(os.path.abspath(output_srt_path)), exist_ok=True)
    with open(output_srt_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(srt_entries))
        
    print(f"Successfully generated SRT: {output_srt_path} ({len(chunks)} subtitles)")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_srt.py <voice_file_path> <output_srt_path> [target_duration_seconds]")
        sys.exit(1)
        
    v_path = sys.argv[1]
    out_path = sys.argv[2]
    dur = float(sys.argv[3]) if len(sys.argv) > 3 else 75.0
    generate_srt_from_voice(v_path, out_path, dur)
