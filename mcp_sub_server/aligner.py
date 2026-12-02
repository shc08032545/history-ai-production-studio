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

def format_timestamp(seconds: float) -> str:
    seconds = max(0.0, seconds)
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis >= 1000:
        millis = 999
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"

class RobustThaiAligner:
    def __init__(self, model_size="small", device="cpu", compute_type="int8"):
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def align(self, audio_path: str, raw_script_text: str, max_words: int = 6, max_chars: int = 22) -> List[Tuple[float, float, str]]:
        # Transcribe without aggressive VAD to capture 100% of spoken words
        segments_gen, info = self.model.transcribe(
            audio_path,
            language="th",
            vad_filter=False,
            word_timestamps=True
        )
        segs = list(segments_gen)
        if not segs:
            raise RuntimeError("No speech detected in audio.")

        results = []
        for s in segs:
            txt = clean_thai_line(s.text)
            if not txt:
                continue
            words = [w.strip() for w in word_tokenize(txt, engine="newmm") if w.strip()]
            if not words:
                continue
                
            # Group into 5-7 word chunks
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

            seg_dur = s.end - s.start
            sub_dur = seg_dur / len(chunks)
            for j, c in enumerate(chunks):
                st = s.start + j * sub_dur
                et = s.start + (j + 1) * sub_dur if j < len(chunks) - 1 else s.end
                results.append((st, et, c))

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
