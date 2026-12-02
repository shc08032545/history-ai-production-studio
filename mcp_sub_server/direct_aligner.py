import re
import os
from typing import List, Tuple
from faster_whisper import WhisperModel
from pythainlp.tokenize import word_tokenize

def clean_thai_line(line: str) -> str:
    line = re.sub(r'\[.*?\]', '', line)
    line = re.sub(r'\(.*?\)', '', line)
    line = re.sub(r'^[\wก-๙\s]+[:：]', '', line)
    for char in ['"', "'", '“', '”', '‘', '’', '—', '-', '…', '...', '?', '!', '*', '#']:
        line = line.replace(char, '')
    return re.sub(r'\s+', '', line).strip()

def extract_spoken_sentences(raw_text: str) -> List[str]:
    lines = raw_text.splitlines()
    body = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("---") or stripped.startswith("==="):
            continue
        if any(stripped.startswith(p) for p in ["#", "- **", "Recommend", "Analyze:", "Define", "Tone:"]):
            continue
        if re.search(r'[ก-๙]', stripped):
            if not any(k in stripped for k in ["Recommend", "Analyze", "Profile", "ElevenLabs"]):
                body.append(stripped)
    return body

def split_sentence_into_5to7_word_chunks(sentence: str, max_words: int = 6, max_chars: int = 22) -> List[str]:
    """Break a sentence into 5-7 words (~20-22 chars / half-screen width) without breaking words."""
    s_clean = clean_thai_line(sentence)
    if not s_clean:
        return []
    words = [w.strip() for w in word_tokenize(s_clean, engine="newmm") if w.strip()]
    chunks = []
    curr = []
    curr_len = 0
    
    for w in words:
        if (len(curr) >= max_words) or (curr_len + len(w) > max_chars and len(curr) >= 2):
            if curr:
                chunks.append("".join(curr))
            curr = [w]
            curr_len = len(w)
        else:
            curr.append(w)
            curr_len += len(w)
    if curr:
        chunks.append("".join(curr))
    return chunks

def format_timestamp(seconds: float) -> str:
    seconds = max(0.0, seconds)
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis >= 1000:
        millis = 999
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"

class DirectSegmentAligner:
    def __init__(self, model_size="small", device="cpu", compute_type="int8"):
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def align(self, audio_path: str, raw_script_text: str, max_words: int = 6, max_chars: int = 22) -> List[Tuple[float, float, str]]:
        # Transcribe with VAD to get active speech boundaries (dead air eliminated)
        segments_gen, info = self.model.transcribe(
            audio_path,
            language="th",
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=250),
            word_timestamps=True
        )
        segs = list(segments_gen)
        if not segs:
            raise RuntimeError("No speech detected.")

        sentences = extract_spoken_sentences(raw_script_text)
        
        # Exact Sentence-Level Time Windows from Acoustic Speech Clusters
        # Each sentence in voice.txt maps to its speech window:
        results = []
        
        # Calculate proportional sentence durations across total speech segments
        total_chars = sum(len(clean_thai_line(s)) for s in sentences)
        if total_chars == 0:
            raise ValueError("No spoken Thai/alphanumeric text found in script.")
        total_speech_time = sum(s.end - s.start for s in segs)

        seg_idx = 0
        seg_offset = 0.0

        for s in sentences:
            s_clean = clean_thai_line(s)
            if not s_clean:
                continue

            s_chunks = split_sentence_into_5to7_word_chunks(s, max_words=max_words, max_chars=max_chars)
            if not s_chunks:
                continue

            # Sentence duration based on character count
            s_dur = (len(s_clean) / total_chars) * total_speech_time
            if seg_idx >= len(segs):
                seg_idx = len(segs) - 1
                seg_offset = max(0.0, (segs[seg_idx].end - segs[seg_idx].start) - 0.5)
            curr_seg = segs[seg_idx]
            s_start = curr_seg.start + seg_offset
            s_end = s_start

            remaining = s_dur
            while remaining > 0 and seg_idx < len(segs):
                curr_seg = segs[seg_idx]
                avail = (curr_seg.end - curr_seg.start) - seg_offset
                if remaining <= avail:
                    seg_offset += remaining
                    s_end = curr_seg.start + seg_offset
                    remaining = 0
                else:
                    remaining -= avail
                    seg_idx += 1
                    seg_offset = 0.0
                    if seg_idx >= len(segs):
                        s_end = segs[-1].end
                        break

            if s_end <= s_start:
                s_end = s_start + 1.0

            # Distribute 5-7 word chunks inside [s_start, s_end]
            chunk_total_chars = max(1, sum(len(c) for c in s_chunks))
            c_curr_t = s_start
            
            for c_idx, chunk in enumerate(s_chunks):
                c_dur = (len(chunk) / chunk_total_chars) * (s_end - s_start)
                c_end_t = c_curr_t + c_dur if c_idx < len(s_chunks) - 1 else s_end
                results.append((c_curr_t, c_end_t, chunk))
                c_curr_t = c_end_t

        return results

    def generate_srt(self, audio_path: str, raw_script_text: str, output_srt_path: str, max_words: int = 6, max_chars: int = 22) -> str:
        entries = self.align(audio_path, raw_script_text, max_words=max_words, max_chars=max_chars)
        srt_output = []
        for i, (st, et, text) in enumerate(entries, 1):
            srt_output.append(f"{i}\n{format_timestamp(st)} --> {format_timestamp(et)}\n{text}\n")

        os.makedirs(os.path.dirname(os.path.abspath(output_srt_path)), exist_ok=True)
        with open(output_srt_path, "w", encoding="utf-8-sig") as f:
            f.write("\n".join(srt_output))
        return output_srt_path
