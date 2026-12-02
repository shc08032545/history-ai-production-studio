import re
import os
from typing import List, Tuple
from faster_whisper import WhisperModel
from pythainlp.tokenize import word_tokenize

def clean_thai_line(line: str) -> str:
    """Strip formatting, markdown, dialogue prefixes, quotes, and punctuation."""
    line = re.sub(r'\[.*?\]', '', line)
    line = re.sub(r'\(.*?\)', '', line)
    line = re.sub(r'^[\wก-๙\s]+[:：]', '', line)
    for char in ['"', "'", '“', '”', '‘', '’', '—', '-', '…', '...', '?', '!', '*', '#']:
        line = line.replace(char, '')
    return re.sub(r'\s+', '', line).strip()

def extract_spoken_sentences(raw_text: str) -> List[str]:
    """Extract clean narration sentences/paragraphs, ignoring metadata."""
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

def split_sentence_into_short_clauses(sentence: str, max_words: int = 6, max_chars: int = 22) -> List[str]:
    """
    Break a sentence into short, punchy 1-line subtitle chunks:
    - 5 to 7 words maximum
    - ~20-22 characters (approx. half-screen width for vertical video)
    - Natural Thai word boundaries using PyThaiNLP
    - No internal spaces
    """
    rough_parts = re.split(r'[…—\?!,\.\n\r]+', sentence)
    clauses = []
    
    for part in rough_parts:
        part = clean_thai_line(part)
        if not part:
            continue
            
        words = [w.strip() for w in word_tokenize(part, engine="newmm") if w.strip()]
        
        curr_words = []
        curr_len = 0
        
        for w in words:
            # Check if adding this word exceeds limits
            if (len(curr_words) >= max_words) or (curr_len + len(w) > max_chars and len(curr_words) >= 3):
                if curr_words:
                    clauses.append("".join(curr_words))
                curr_words = [w]
                curr_len = len(w)
            else:
                curr_words.append(w)
                curr_len += len(w)
                
        if curr_words:
            clauses.append("".join(curr_words))
            
    return clauses

def format_timestamp(seconds: float) -> str:
    """Format seconds into standard SRT timestamp HH:MM:SS,mmm"""
    seconds = max(0.0, seconds)
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis >= 1000:
        millis = 999
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"

class DeadAirAwareAligner:
    def __init__(self, model_size="small", device="cpu", compute_type="int8"):
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def align(self, audio_path: str, raw_script_text: str, max_words: int = 6, max_chars: int = 22) -> List[Tuple[float, float, str]]:
        # 1. Transcribe with VAD to get acoustic speech islands and detect dead air
        segments_gen, info = self.model.transcribe(
            audio_path,
            language="th",
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=250),
            word_timestamps=True
        )
        segs = list(segments_gen)
        if not segs:
            raise RuntimeError("No speech detected in audio.")

        # 2. Extract canonical sentences
        raw_sentences = extract_spoken_sentences(raw_script_text)
        if not raw_sentences:
            raise ValueError("No narration sentences found in script.")

        # 3. Identify Dead Air Gaps (>0.35s) to group Whisper segments into Speech Audio Clusters
        clusters = []
        current_cluster = [segs[0]]

        for i in range(1, len(segs)):
            prev_seg = segs[i - 1]
            curr_seg = segs[i]
            gap = curr_seg.start - prev_seg.end

            if gap >= 0.35: # Dead air detected
                clusters.append(current_cluster)
                current_cluster = [curr_seg]
            else:
                current_cluster.append(curr_seg)
        clusters.append(current_cluster)

        # 4. Map each sentence to its corresponding time cluster and split into short 5-7 word chunks
        results = []
        cluster_idx = 0
        
        for sent_idx, raw_sent in enumerate(raw_sentences):
            clauses = split_sentence_into_short_clauses(raw_sent, max_words=max_words, max_chars=max_chars)
            if not clauses:
                continue

            # Assign cluster(s) to this sentence
            if cluster_idx < len(clusters):
                active_cluster = clusters[cluster_idx]
                c_start = active_cluster[0].start
                c_end = active_cluster[-1].end
                cluster_idx += 1
            else:
                c_start = results[-1][1] if results else 0.0
                c_end = segs[-1].end

            # Distribute short clauses inside this cluster's exact start and end
            cluster_dur = c_end - c_start
            total_clause_chars = sum(len(cl) for cl in clauses)
            
            c_offset = c_start
            for cl_idx, cl in enumerate(clauses):
                if cl_idx == len(clauses) - 1:
                    cl_end = c_end
                else:
                    cl_dur = (len(cl) / max(1, total_clause_chars)) * cluster_dur
                    cl_end = c_offset + cl_dur

                results.append((c_offset, cl_end, cl))
                c_offset = cl_end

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
