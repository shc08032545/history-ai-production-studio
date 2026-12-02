#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
split_s2v.py
Splits a master storyboard_to_video.txt file into individual per-scene files
inside <episode_dir>/storyboard_to_video/SCENE_XX_S2V_<Title>.txt.

Supports all three production formats used across history_prompts:
1. Standardized clean format:    SCENE 01 -- บัลลังก์ทองแห่งแบกแดด
2. S2V motion header format:     # S2V MOTION PROMPT — SCENE 01: ผลพวงแห่งความพินาศ
3. Legacy commented format:      # STORYBOARD TO VIDEO (S2V) PROMPT -- SCENE 01

Usage:
    python scripts/split_s2v.py <episode_dir>
"""

import os
import re
import sys

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def split_s2v_file(episode_dir: str) -> int:
    episode_dir = os.path.abspath(episode_dir)
    s2v_path = os.path.join(episode_dir, "storyboard_to_video.txt")
    if not os.path.exists(s2v_path):
        print(f"Error: storyboard_to_video.txt not found in {episode_dir}")
        return 0

    out_dir = os.path.join(episode_dir, "storyboard_to_video")
    os.makedirs(out_dir, exist_ok=True)

    with open(s2v_path, "r", encoding="utf-8-sig") as f:
        text = f.read()

    # Format 1: Standardized clean S2V blocks ("SCENE 01 -- Title")
    clean_pattern = (
        r"(^SCENE\s+(\d+)\s*(?:--|-|—|:)\s*(.+?)\r?\n[\s\S]+?)"
        r"(?=(?:^\s*SCENE\s+\d+\s*(?:--|-|—|:))|\Z)"
    )
    matches = list(re.finditer(clean_pattern, text, re.MULTILINE))

    # Format 2: "# S2V MOTION PROMPT — SCENE 01: Title"
    if not matches:
        motion_pattern = (
            r"(^#\s*S2V\s+MOTION\s+PROMPT\s*(?:--|-|—|:)\s*SCENE\s+(\d+)\s*[:—\-]+\s*(.+?)\r?\n[\s\S]+?)"
            r"(?=(?:^\s*-{10,}\s*\r?\n\s*#\s*S2V\s+MOTION\s+PROMPT|^\s*#\s*S2V\s+MOTION\s+PROMPT)|\Z)"
        )
        matches = list(re.finditer(motion_pattern, text, re.MULTILINE))

    # Format 3: Legacy "# STORYBOARD TO VIDEO (S2V) PROMPT -- SCENE 01"
    if not matches:
        legacy_pattern = (
            r"(# =+\s*\r?\n# STORYBOARD TO VIDEO \(S2V\) PROMPT -- SCENE (\d+)\s*\r?\n"
            r"# Title:\s*(.+?)\r?\n[\s\S]+?)"
            r"(?=(?:# =+\s*\r?\n# STORYBOARD TO VIDEO \(S2V\) PROMPT -- SCENE \d+)|\Z)"
        )
        matches = list(re.finditer(legacy_pattern, text))

    if not matches:
        print("Warning: No S2V scene blocks matched in storyboard_to_video.txt")
        return 0

    for m in matches:
        block = re.sub(r"\r?\n-{10,}\s*$", "", m.group(1).strip()).strip()
        sc_num = int(m.group(2))
        sc_title = m.group(3).strip()
        clean_title = re.sub(r'[\\/*?:"<>|]', "", sc_title).strip() or f"Scene_{sc_num:02d}"
        fname = f"SCENE_{sc_num:02d}_S2V_{clean_title}.txt"
        out_path = os.path.join(out_dir, fname)
        with open(out_path, "w", encoding="utf-8") as out_f:
            out_f.write(block + "\n")
        print(f"Created: {fname}")

    print(f"Done! Split {len(matches)} S2V scene files into {out_dir}")
    return len(matches)


if __name__ == "__main__":
    target_dir = sys.argv[1] if len(sys.argv) >= 2 else os.getcwd()
    count = split_s2v_file(target_dir)
    sys.exit(0 if count > 0 else 1)
