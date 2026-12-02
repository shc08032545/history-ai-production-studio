#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_dashboard.py — History AI Production Studio (Clean Copy-Box Dashboard v2.0)

Generates a sleek, dark-mode, step-by-step interactive dashboard (dashboard.html)
with dedicated 1-click Copy cards for:
  1. Assets (Character, Location, Vehicle, Prop, Thumbnail)
  2. คำพูด (Voice Script — full copy, clean TTS copy, and per-scene cards)
  3. Storyboard Sheets (per-scene 2x2 Verbatim cards + quick jump + progress)
  4. Storyboard to Video (per-scene Clean S2V cards + reference badge + progress)
  5. Subtitles (SRT cue cards + Copy All + Download .srt)
  6. Ambient & Header (Instrumental soundtrack + Google Flow Master Header)

Usage:
  python build_dashboard.py [episode_dir] [--serve 8080 | --open]
"""

import html as H
import json
import os
import re
import shutil
import subprocess
import sys


def e(s: str) -> str:
    return H.escape(s or "", quote=True)


def rf(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
        return f.read()


def extract_save_as_map(header_text: str) -> dict:
    """Extract SAVE AS filenames from Header_History.txt checklist."""
    mapping = {}
    if not header_text:
        return mapping
    for line in header_text.splitlines():
        m = re.search(r"\[([A-Z]+-[A-Z0-9]+)\][^\n]*?->\s*SAVE AS:\s*([^\r\n]+)", line, re.IGNORECASE)
        if m:
            mapping[m.group(1).upper()] = m.group(2).strip()
        tm = re.search(r"Main Thumbnail[^\n]*?->\s*SAVE AS:\s*([^\r\n]+)", line, re.IGNORECASE)
        if tm:
            mapping["THUMBNAIL"] = tm.group(1).strip()
        sm = re.search(r"Scene\s*(\d+)\s*Storyboard[^\n]*?->\s*SAVE AS:\s*([^\r\n]+)", line, re.IGNORECASE)
        if sm:
            mapping[f"SB_{int(sm.group(1)):02d}"] = sm.group(2).strip()
    return mapping


def parse_assets(script: str, header: str, save_map: dict) -> list:
    """Extract Character, Location, Vehicle, Prop, and Thumbnail assets cleanly."""
    assets = []
    seen = set()

    def add_asset(cat_key, cat_label, badge, name, prompt, save_as=""):
        key = badge.upper()
        clean_p = (prompt or "").strip()
        if not clean_p or key in seen:
            return
        seen.add(key)
        assets.append(
            {
                "cat": cat_key,
                "cat_label": cat_label,
                "badge": badge,
                "name": name.strip(),
                "save_as": save_as or save_map.get(key, ""),
                "prompt": clean_p,
            }
        )

    # Restrict asset parsing strictly to the Visual Assets section (before scenes start)
    scene_start = re.search(r"(?:^|\r?\n)(?:###\s*\[STEP 4\]|---\s*\r?\n(?:###\s*)?SCENE\s*0?1\b)", script, re.IGNORECASE)
    asset_scope = script[: scene_start.start()] if scene_start else script
    step3 = re.search(r"###\s*\[STEP 3\][^\n]*\r?\n", asset_scope, re.IGNORECASE)
    if step3:
        asset_scope = asset_scope[step3.end() :]

    # 1. Characters (anchored at start of line)
    chars = re.findall(
        r"^\[(CHAR-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\r?\n(?:\s*-\s*Prompt:\s*|Turnaround Prompt:\s*\r?\n)?(.+?)(?=\r?\n\r?\n|\r?\n\[|\r?\nPART|\r?\n###|\Z)",
        asset_scope,
        re.DOTALL | re.MULTILINE,
    )
    for badge, name, pr in chars:
        pr_clean = re.sub(r"^\s*-\s*Prompt:\s*", "", pr.strip())
        add_asset("character", "Character", badge, name, pr_clean)

    # 2. Locations
    locs = re.findall(
        r"^\[(LOC-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\r?\n\s*-\s*Prompt:\s*(.+?)(?=\r?\n\r?\n|\r?\n\[|\r?\nPART|\r?\n###|\Z)",
        asset_scope,
        re.DOTALL | re.MULTILINE,
    )
    for badge, name, pr in locs:
        add_asset("location", "Location", badge, name, pr)

    # 3. Vehicles
    vehs = re.findall(
        r"^\[(VEH-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\r?\n\s*-\s*Prompt:\s*(.+?)(?=\r?\n\r?\n|\r?\n\[|\r?\nPART|\r?\n###|\Z)",
        asset_scope,
        re.DOTALL | re.MULTILINE,
    )
    for badge, name, pr in vehs:
        add_asset("vehicle", "Vehicle", badge, name, pr)

    # 4. Props
    props = re.findall(
        r"^\[(PROP-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\r?\n\s*-\s*Prompt:\s*(.+?)(?=\r?\n\r?\n|\r?\n\[|\r?\nPART|\r?\n###|\Z)",
        asset_scope,
        re.DOTALL | re.MULTILINE,
    )
    for badge, name, pr in props:
        add_asset("prop", "Prop", badge, name, pr)

    # 5. Thumbnail (script.txt STEP 2 or Header_History.txt STEP 2)
    thumb = ""
    tm = re.search(
        r"###\s*\[STEP 2\][^\n]*\r?\n([\s\S]+?)(?=\r?\n###\s*\[STEP 3\]|\Z)",
        script,
        re.IGNORECASE,
    )
    if tm:
        thumb = tm.group(1).strip()
    if not thumb:
        tm2 = re.search(
            r"(?:\[Ultra-high budget Hollywood historical epic film poster\]|Ultra-?realistic historical cinematic)[\s\S]+?(?=\r?\n\r?\n###|\r?\n###|\Z)",
            script,
            re.IGNORECASE,
        )
        if tm2:
            thumb = tm2.group(0).strip()
    if not thumb and header:
        hm = re.search(
            r"STEP 2[^\n]*\r?\n(?:=+\r?\n)?(?:SAVE AS:[^\n]*\r?\n)?(?:Prompt:\s*\r?\n)?([\s\S]+?)(?=\r?\n={4,}|\r?\nSTEP 3|\Z)",
            header,
            re.IGNORECASE,
        )
        if hm:
            thumb = hm.group(1).strip()

    if thumb:
        add_asset(
            "thumbnail",
            "Thumbnail",
            "THUMBNAIL",
            "Main Cinematic Poster (9:16)",
            thumb,
            save_as=save_map.get("THUMBNAIL", "THUMBNAIL_9x16.png"),
        )

    return assets


def parse_storyboard_sheets(sb_text: str) -> list:
    """Parse storyboard_sheets.txt into individual per-scene cards."""
    if not sb_text.strip():
        return []
    cards = []

    # Format A: Verbatim Direct-Prompt blocks
    verbatim_re = re.compile(
        r"-{10,}\r?\nSCENE\s+(\d+)\s+STORYBOARD PROMPT[^\n]*\r?\n"
        r"SAVE AS:\s*([^\r\n]+)\r?\n"
        r"ATTACHED ASSETS:\s*([^\r\n]+)\r?\n-{10,}\r?\n([\s\S]+?)(?=\r?\n-{10,}\r?\nSCENE\s+\d+\s+STORYBOARD|\Z)",
        re.IGNORECASE,
    )
    for m in verbatim_re.finditer(sb_text):
        num = int(m.group(1))
        save_as = m.group(2).strip()
        ref = m.group(3).strip()
        body = m.group(4).strip()
        t_match = re.search(r"SCENE_\d+_STORYBOARD_([^\.]+)", save_as)
        title = t_match.group(1).replace("_", " ").strip() if t_match else f"Scene {num:02d}"
        cards.append(
            {
                "num": num,
                "nn": f"{num:02d}",
                "title": title,
                "save_as": save_as,
                "ref": ref,
                "prompt": body,
            }
        )

    if cards:
        return cards

    # Format B: Legacy commented or dashed SCENE XX headers
    legacy_re = re.compile(
        r"(?:^|\r?\n)[#-]{5,}\r?\n#?\s*SCENE\s*(\d+)\s*[:—\-]+([^\r\n]+)\r?\n([\s\S]+?)(?=(?:\r?\n[#-]{5,}\r?\n#?\s*SCENE\s*\d+)|\Z)",
        re.IGNORECASE,
    )
    for m in legacy_re.finditer(sb_text):
        num = int(m.group(1))
        raw_title = re.sub(r"^\d+:\d+[–\-]\d+:\d+\s*:\s*", "", m.group(2).strip())
        chunk = m.group(3).strip()
        sa = re.search(r"SAVE AS:\s*([^\r\n]+)", chunk, re.IGNORECASE)
        rf_m = re.search(r"(?:ATTACHED ASSETS|REF):\s*([^\r\n]+)", chunk, re.IGNORECASE)
        cards.append(
            {
                "num": num,
                "nn": f"{num:02d}",
                "title": raw_title,
                "save_as": sa.group(1).strip() if sa else f"SCENE_{num:02d}_STORYBOARD.png",
                "ref": rf_m.group(1).strip() if rf_m else "",
                "prompt": chunk,
            }
        )
    return cards


def parse_s2v_cards(d: str, s2v_text: str, scenes: list, save_map: dict) -> list:
    """Parse per-scene S2V cards from storyboard_to_video/ folder, storyboard_to_video.txt, or script.txt."""
    cards = []

    # Priority 1: Individual files in storyboard_to_video/
    s2v_dir = os.path.join(d, "storyboard_to_video")
    if os.path.isdir(s2v_dir):
        files = sorted(f for f in os.listdir(s2v_dir) if f.lower().endswith(".txt"))
        for fn in files:
            m = re.search(r"SCENE_(\d+)_S2V_(.+)\.txt$", fn, re.IGNORECASE)
            if not m:
                continue
            num = int(m.group(1))
            nn = f"{num:02d}"
            title = m.group(2).replace("_", " ").strip()
            body = rf(os.path.join(s2v_dir, fn)).strip()
            ref_m = re.search(r"^REF:\s*(.+)$", body, re.MULTILINE)
            cards.append(
                {
                    "num": num,
                    "nn": nn,
                    "title": title,
                    "ref": ref_m.group(1).strip() if ref_m else "",
                    "sb_file": save_map.get(f"SB_{nn}", f"SCENE_{nn}_STORYBOARD_{title}.png"),
                    "prompt": body,
                }
            )
    if cards:
        cards.sort(key=lambda x: x["num"])
        return cards

    # Priority 2: Fallback to parsed scenes from script.txt
    for s in scenes:
        num = int(s["n"])
        nn = f"{num:02d}"
        ref_line = f"REF: {s['r']}\n\n" if s["r"] else "\n"
        clean_prompt = f"SCENE {nn} -- {s['nm']}\n{ref_line}I2V PROMPT + SHOT CUT + SFX\n{s['comb_i2v']}".strip()
        cards.append(
            {
                "num": num,
                "nn": nn,
                "title": s["nm"],
                "ref": s["r"],
                "sb_file": save_map.get(f"SB_{nn}", f"SCENE_{nn}_STORYBOARD_{s['nm']}.png"),
                "prompt": clean_prompt,
            }
        )
    return cards


def parse_srt_cues(srt_text: str) -> list:
    """Parse subtitles.srt into structured cue items."""
    cues = []
    if not srt_text.strip():
        return cues
    blocks = [b.strip() for b in re.split(r"\r?\n\r?\n", srt_text.strip()) if b.strip()]
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) >= 3:
            cues.append(
                {
                    "idx": lines[0].strip(),
                    "time": lines[1].strip(),
                    "text": " ".join(l.strip() for l in lines[2:]).strip(),
                }
            )
    return cues


def create_dashboard(target_dir=None):
    d = os.path.abspath(target_dir) if target_dir else os.path.dirname(os.path.abspath(__file__))
    script = rf(os.path.join(d, "script.txt"))
    voice = rf(os.path.join(d, "voice.txt"))
    ambient = rf(os.path.join(d, "ambient_sound_prompt.txt"))
    header = rf(os.path.join(d, "Header_History.txt"))
    srt = rf(os.path.join(d, "subtitles.srt"))
    s2v_all = rf(os.path.join(d, "storyboard_to_video.txt"))
    sb_sheets_raw = rf(os.path.join(d, "storyboard_sheets.txt"))

    if not script:
        print(f"[ERROR] ไม่พบ script.txt ใน {d}")
        return False

    title_m = re.search(r"Title:\s*(.+)", script) or re.search(r"GOOGLE FLOW MASTER PIPELINE:\s*(.+)", header)
    title = title_m.group(1).strip() if title_m else os.path.basename(d)
    fmt_m = re.search(r"Format:\s*(.+)", script)
    fmt = fmt_m.group(1).strip() if fmt_m else "9:16 Vertical Historical Documentary"

    save_map = extract_save_as_map(header)
    assets = parse_assets(script, header, save_map)

    # Voice beats
    vlines = [l.strip() for l in voice.splitlines() if l.strip()]
    voice_clean_tts = "\n\n".join(re.sub(r"^\[[^\]]+\]\s*", "", l).strip() for l in vlines)

    # Parse scenes from script.txt
    scenes = []
    for blk in re.split(r"---\s*\r?\n", script):
        sm = re.search(r"(?:###\s*)?SCENE\s*(\d+)\s*[:—\-]+\s*(.+)", blk)
        if not sm:
            continue
        n, nm = sm.group(1), sm.group(2).strip()
        rm = re.search(r"REF\s*:\s*(.+)", blk, re.IGNORECASE)
        vm = re.search(r"VOICE\s*:\s*(.+)", blk, re.IGNORECASE)
        iv = re.search(
            r"(?:VIDEO MOTION PROMPT \(I2V\):?|I2V PROMPT \+ SHOT CUT \+ SFX)\s*\r?\n(.+?)(?=\r?\n\r?\nSFX\s*:|\r?\nSFX\s*:|\Z)",
            blk,
            re.DOTALL,
        )
        i2v = iv.group(1).strip() if iv else ""
        idx = int(n) - 1
        vl = vm.group(1).strip() if vm else (vlines[idx] if idx < len(vlines) else "")
        scenes.append(dict(n=n, nm=nm, r=rm.group(1).strip() if rm else "", comb_i2v=i2v, v=vl))

    scene_voice_map = {int(s["n"]): s["v"] for s in scenes}
    sb_cards = parse_storyboard_sheets(sb_sheets_raw)
    s2v_cards = parse_s2v_cards(d, s2v_all, scenes, save_map)
    srt_cues = parse_srt_cues(srt)

    # Attach matching spoken line to storyboard & s2v cards
    for c in sb_cards:
        c["voice"] = scene_voice_map.get(c["num"], vlines[c["num"] - 1] if c["num"] - 1 < len(vlines) else "")
    for c in s2v_cards:
        c["voice"] = scene_voice_map.get(c["num"], vlines[c["num"] - 1] if c["num"] - 1 < len(vlines) else "")

    # Category counts for Assets filter bar
    cat_counts = {}
    for a in assets:
        cat_counts[a["cat"]] = cat_counts.get(a["cat"], 0) + 1

    # --- Build HTML sections ---
    cat_badge_styles = {
        "character": ("#c084fc", "rgba(192,132,252,.12)", "rgba(192,132,252,.3)"),
        "location": ("#38bdf8", "rgba(56,189,248,.12)", "rgba(56,189,248,.3)"),
        "vehicle": ("#60a5fa", "rgba(96,165,250,.12)", "rgba(96,165,250,.3)"),
        "prop": ("#fb923c", "rgba(251,146,60,.12)", "rgba(251,146,60,.3)"),
        "thumbnail": ("#f5b841", "rgba(245,184,65,.15)", "rgba(245,184,65,.4)"),
    }

    # 1. Assets Cards HTML (Thumbnail first or grouped cleanly by category)
    cat_order = [
        ("character", "Character — ตัวละคร"),
        ("location", "Location — สถานที่"),
        ("vehicle", "Vehicle — ยานพาหนะ"),
        ("prop", "Prop — พร็อพและวัตถุ"),
        ("thumbnail", "Thumbnail — หน้าปก 9:16"),
    ]
    filter_pills_html = f'<button class="filter-pill active" onclick="filterAssets(\'all\', this)">ทั้งหมด ({len(assets)})</button>'
    for ck, _ in cat_order:
        cnt = cat_counts.get(ck, 0)
        if cnt > 0:
            label_short = ck.capitalize()
            filter_pills_html += f'<button class="filter-pill" onclick="filterAssets(\'{ck}\', this)">{label_short} ({cnt})</button>'

    assets_html_parts = []
    a_idx = 0
    for ck, group_title in cat_order:
        group_items = [a for a in assets if a["cat"] == ck]
        if not group_items:
            continue
        col, bg, bdr = cat_badge_styles[ck]
        assets_html_parts.append(
            f'<div class="asset-group" data-group="{ck}">'
            f'<div class="group-heading"><span class="dot" style="background:{col}"></span>{e(group_title)} <span class="group-count">{len(group_items)}</span></div>'
            f'<div class="cards-grid {"grid-single" if ck == "thumbnail" else ""}">'
        )
        for item in group_items:
            cid = f"asset-{a_idx}"
            save_badge = (
                f'<span class="save-pill" title="ชื่อไฟล์บันทึก">{e(item["save_as"])}</span>'
                if item["save_as"]
                else ""
            )
            meta_row = f'<div class="meta-row">{save_badge}</div>' if save_badge else ""
            assets_html_parts.append(
                f'<article class="copy-card" id="card-{cid}" data-track="assets" data-cat="{ck}">'
                f'  <div class="card-head">'
                f'    <div class="card-title-wrap">'
                f'      <span class="code-pill" style="color:{col};background:{bg};border-color:{bdr}">{e(item["badge"])}</span>'
                f'      <h3 class="card-title">{e(item["name"])}</h3>'
                f'    </div>'
                f'    <button class="copy-btn" onclick="copyBox(\'{cid}\', this)">Copy</button>'
                f'  </div>'
                f'  {meta_row}'
                f'  <div class="prompt-box" id="{cid}" data-copy="{e(item["prompt"])}">{e(item["prompt"])}</div>'
                f'</article>'
            )
            a_idx += 1
        assets_html_parts.append("</div></div>")
    assets_html = "\n".join(assets_html_parts)

    # 2. Voice Cards HTML
    voice_cards_parts = []
    for i, vl in enumerate(vlines):
        nn = f"{i + 1:02d}"
        em_m = re.match(r"^\[([^\]]+)\]\s*(.*)$", vl)
        emo = em_m.group(1) if em_m else "narration"
        spoken = em_m.group(2) if em_m else vl
        cid = f"voice-{i}"
        voice_cards_parts.append(
            f'<article class="voice-item" id="card-{cid}" data-track="voice">'
            f'  <div class="voice-left">'
            f'    <span class="scene-badge">SCENE {nn}</span>'
            f'    <span class="emo-pill">[{e(emo)}]</span>'
            f'  </div>'
            f'  <div class="voice-body" id="{cid}" data-copy="{e(vl)}">{e(spoken)}</div>'
            f'  <button class="copy-btn copy-btn-sm" onclick="copyBox(\'{cid}\', this)">Copy</button>'
            f'</article>'
        )
    voice_cards_html = "\n".join(voice_cards_parts)

    # 3. Storyboard Sheets Cards HTML + Quick Jump
    sb_jump_html = "".join(
        f'<a class="jump-chip" href="#card-sb-{c["num"]}">{c["nn"]}</a>' for c in sb_cards
    )
    sb_cards_parts = []
    for c in sb_cards:
        cid = f"sb-{c['num']}"
        voice_strip = (
            f'<div class="voice-quote"><span class="vq-label">คำพูดฉาก {c["nn"]}</span> {e(c["voice"])}</div>'
            if c["voice"]
            else ""
        )
        ref_pill = f'<span class="ref-pill">REF: {e(c["ref"])}</span>' if c["ref"] else ""
        sb_cards_parts.append(
            f'<article class="copy-card" id="card-{cid}" data-track="sb" data-search="{e((c["nn"] + " " + c["title"] + " " + c["ref"] + " " + c["voice"]).lower())}">'
            f'  <div class="card-head">'
            f'    <div class="card-title-wrap">'
            f'      <span class="code-pill pill-emerald">SCENE {c["nn"]}</span>'
            f'      <h3 class="card-title">{e(c["title"])}</h3>'
            f'    </div>'
            f'    <button class="copy-btn copy-btn-emerald" onclick="copyBox(\'{cid}\', this)">Copy Sheet {c["nn"]}</button>'
            f'  </div>'
            f'  <div class="meta-row">'
            f'    <span class="save-pill">{e(c["save_as"])}</span>'
            f'    {ref_pill}'
            f'  </div>'
            f'  {voice_strip}'
            f'  <div class="prompt-box" id="{cid}" data-copy="{e(c["prompt"])}">{e(c["prompt"])}</div>'
            f'</article>'
        )
    sb_cards_html = "\n".join(sb_cards_parts) if sb_cards_parts else '<div class="empty-box">ยังไม่มีข้อมูล storyboard_sheets.txt</div>'

    # 4. Storyboard to Video (S2V) Cards HTML + Quick Jump
    s2v_jump_html = "".join(
        f'<a class="jump-chip jump-rose" href="#card-s2v-{c["num"]}">{c["nn"]}</a>' for c in s2v_cards
    )
    s2v_cards_parts = []
    for c in s2v_cards:
        cid = f"s2v-{c['num']}"
        voice_strip = (
            f'<div class="voice-quote"><span class="vq-label">คำพูดฉาก {c["nn"]}</span> {e(c["voice"])}</div>'
            if c["voice"]
            else ""
        )
        ref_pill = f'<span class="ref-pill">REF: {e(c["ref"])}</span>' if c["ref"] else ""
        s2v_cards_parts.append(
            f'<article class="copy-card" id="card-{cid}" data-track="s2v" data-search="{e((c["nn"] + " " + c["title"] + " " + c["ref"] + " " + c["voice"]).lower())}">'
            f'  <div class="card-head">'
            f'    <div class="card-title-wrap">'
            f'      <span class="code-pill pill-rose">SCENE {c["nn"]}</span>'
            f'      <h3 class="card-title">{e(c["title"])}</h3>'
            f'    </div>'
            f'    <button class="copy-btn copy-btn-rose" onclick="copyBox(\'{cid}\', this)">Copy S2V {c["nn"]}</button>'
            f'  </div>'
            f'  <div class="meta-row">'
            f'    <span class="attach-pill">แนบภาพ: {e(c["sb_file"])}</span>'
            f'    {ref_pill}'
            f'  </div>'
            f'  {voice_strip}'
            f'  <div class="prompt-box" id="{cid}" data-copy="{e(c["prompt"])}">{e(c["prompt"])}</div>'
            f'</article>'
        )
    s2v_cards_html = "\n".join(s2v_cards_parts) if s2v_cards_parts else '<div class="empty-box">ยังไม่มีข้อมูล storyboard_to_video</div>'

    # 5. Subtitles Cue Cards HTML
    srt_rows = []
    for i, cue in enumerate(srt_cues):
        cid = f"srt-cue-{i}"
        srt_rows.append(
            f'<div class="srt-row">'
            f'  <span class="srt-num">#{e(cue["idx"])}</span>'
            f'  <span class="srt-time">{e(cue["time"])}</span>'
            f'  <span class="srt-text" id="{cid}" data-copy="{e(cue["text"])}">{e(cue["text"])}</span>'
            f'  <button class="copy-btn copy-btn-xs" onclick="copyBox(\'{cid}\', this)">Copy</button>'
            f'</div>'
        )
    srt_list_html = "\n".join(srt_rows) if srt_rows else '<div class="empty-box">ยังไม่มีข้อมูล subtitles.srt</div>'

    storage_key = "hist_dash_" + re.sub(r"[^a-zA-Z0-9ก-๙]+", "_", os.path.basename(d))[:48]

    html_doc = f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — Production Copy Board</title>
<link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{
  --bg:#090b10;
  --surface:#10141f;
  --card:#141926;
  --card-hover:#181e2e;
  --box:#0b0e16;
  --bdr:rgba(255,255,255,.08);
  --bdr-strong:rgba(255,255,255,.15);
  --t1:#f3f5fa;
  --t2:#a6b0c3;
  --t3:#6d778c;
  --gold:#f5b841;
  --cyan:#38bdf8;
  --emerald:#22c55e;
  --rose:#fb7185;
  --purple:#c084fc;
  --r:14px;
}}
html{{scroll-behavior:smooth}}
body{{
  font-family:'Prompt',system-ui,-apple-system,sans-serif;
  background:var(--bg);
  color:var(--t1);
  line-height:1.65;
  min-height:100vh;
  background-image:
    radial-gradient(ellipse 80% 40% at 50% -10%, rgba(245,184,65,.09), transparent),
    radial-gradient(ellipse 60% 35% at 90% 20%, rgba(56,189,248,.05), transparent);
}}

/* Top Header */
.topbar{{
  max-width:1080px;
  margin:0 auto;
  padding:28px 20px 18px;
  display:flex;
  flex-wrap:wrap;
  align-items:flex-end;
  justify-content:space-between;
  gap:14px;
}}
.brand-kicker{{
  font-size:11px;
  font-weight:600;
  letter-spacing:.18em;
  text-transform:uppercase;
  color:var(--gold);
  margin-bottom:6px;
}}
.topbar h1{{
  font-size:clamp(1.2rem,2.4vw,1.65rem);
  font-weight:700;
  color:#fff;
  line-height:1.35;
}}
.topbar-sub{{
  font-size:12.5px;
  color:var(--t3);
  margin-top:4px;
}}
.topbar-stats{{
  display:flex;
  gap:8px;
  flex-wrap:wrap;
}}
.stat-chip{{
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:999px;
  padding:6px 13px;
  font-size:12px;
  color:var(--t2);
  display:inline-flex;
  align-items:center;
  gap:6px;
}}
.stat-chip strong{{color:var(--t1);font-weight:600}}

/* Sticky Step Navigation */
.nav-wrap{{
  position:sticky;
  top:0;
  z-index:100;
  background:rgba(9,11,16,.88);
  backdrop-filter:blur(16px);
  border-top:1px solid var(--bdr);
  border-bottom:1px solid var(--bdr);
}}
.nav-inner{{
  max-width:1080px;
  margin:0 auto;
  padding:10px 20px;
  display:flex;
  gap:8px;
  overflow-x:auto;
  scrollbar-width:none;
}}
.nav-inner::-webkit-scrollbar{{display:none}}
.step-tab{{
  display:inline-flex;
  align-items:center;
  gap:8px;
  padding:9px 15px;
  border-radius:11px;
  border:1px solid var(--bdr);
  background:var(--surface);
  color:var(--t2);
  font-family:inherit;
  font-size:13px;
  font-weight:500;
  cursor:pointer;
  white-space:nowrap;
  transition:all .18s ease;
}}
.step-tab:hover{{color:#fff;border-color:var(--bdr-strong);background:var(--card-hover)}}
.step-num{{
  width:21px;
  height:21px;
  border-radius:7px;
  background:rgba(255,255,255,.07);
  color:var(--t2);
  display:inline-flex;
  align-items:center;
  justify-content:center;
  font-size:11.5px;
  font-weight:700;
}}
.step-count{{
  font-size:11px;
  padding:1px 7px;
  border-radius:999px;
  background:rgba(255,255,255,.06);
  color:var(--t3);
}}
.step-tab.active{{
  background:linear-gradient(135deg, rgba(245,184,65,.18), rgba(245,184,65,.06));
  border-color:rgba(245,184,65,.55);
  color:#fff;
  box-shadow:0 4px 20px rgba(245,184,65,.12);
}}
.step-tab.active .step-num{{background:var(--gold);color:#0b0e16}}
.step-tab.active .step-count{{background:rgba(245,184,65,.2);color:var(--gold)}}

/* Main Container */
.main{{
  max-width:1080px;
  margin:0 auto;
  padding:24px 20px 70px;
}}
.panel{{display:none}}
.panel.active{{display:block;animation:fadeIn .22s ease}}
@keyframes fadeIn{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}

/* Panel Header / Action Bar */
.panel-bar{{
  background:var(--surface);
  border:1px solid var(--bdr);
  border-radius:var(--r);
  padding:16px 20px;
  margin-bottom:20px;
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:14px;
}}
.panel-bar h2{{font-size:1.05rem;font-weight:600;color:#fff}}
.panel-bar p{{font-size:12.5px;color:var(--t3);margin-top:2px}}
.bar-actions{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}

/* Filter Pills & Jump Bar */
.filter-bar{{
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  margin-bottom:20px;
}}
.filter-pill{{
  padding:7px 14px;
  border-radius:999px;
  border:1px solid var(--bdr);
  background:var(--surface);
  color:var(--t2);
  font-family:inherit;
  font-size:12.5px;
  font-weight:500;
  cursor:pointer;
  transition:all .15s;
}}
.filter-pill:hover{{color:#fff;border-color:var(--bdr-strong)}}
.filter-pill.active{{background:var(--gold);border-color:var(--gold);color:#090b10;font-weight:600}}

.jump-bar{{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:6px;
  margin-bottom:18px;
  padding:12px 14px;
  background:var(--surface);
  border:1px solid var(--bdr);
  border-radius:12px;
}}
.jump-label{{font-size:11.5px;color:var(--t3);margin-right:4px;font-weight:500}}
.jump-chip{{
  width:30px;
  height:28px;
  border-radius:8px;
  border:1px solid var(--bdr);
  background:var(--box);
  color:var(--t2);
  text-decoration:none;
  font-size:12px;
  font-weight:600;
  display:inline-flex;
  align-items:center;
  justify-content:center;
  transition:all .15s;
}}
.jump-chip:hover{{border-color:var(--emerald);color:var(--emerald);transform:translateY(-1px)}}
.jump-chip.jump-rose:hover{{border-color:var(--rose);color:var(--rose)}}

/* Progress Strip */
.prog-wrap{{
  display:flex;
  align-items:center;
  gap:12px;
  margin-bottom:16px;
}}
.prog-track{{
  flex:1;
  height:7px;
  border-radius:999px;
  background:rgba(255,255,255,.06);
  overflow:hidden;
}}
.prog-fill{{
  height:100%;
  width:0%;
  border-radius:999px;
  background:linear-gradient(90deg,var(--gold),var(--emerald));
  transition:width .3s ease;
}}
.prog-text{{font-size:12px;color:var(--t2);font-weight:600;white-space:nowrap}}

/* Group Headings & Cards Grid */
.asset-group{{margin-bottom:26px}}
.group-heading{{
  display:flex;
  align-items:center;
  gap:9px;
  font-size:13.5px;
  font-weight:600;
  color:var(--t1);
  margin-bottom:12px;
}}
.dot{{width:9px;height:9px;border-radius:50%;flex-shrink:0}}
.group-count{{
  font-size:11px;
  padding:1px 8px;
  border-radius:999px;
  background:rgba(255,255,255,.07);
  color:var(--t3);
}}
.cards-grid{{
  display:grid;
  grid-template-columns:repeat(auto-fill, minmax(460px, 1fr));
  gap:14px;
}}
.cards-grid.grid-single{{grid-template-columns:1fr}}
.stack-list{{display:flex;flex-direction:column;gap:14px}}

/* Copy Card */
.copy-card{{
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:var(--r);
  padding:16px 18px;
  transition:border-color .2s, background .2s;
  scroll-margin-top:86px;
}}
.copy-card:hover{{border-color:var(--bdr-strong);background:var(--card-hover)}}
.copy-card.is-done{{
  border-color:rgba(34,197,94,.45);
  box-shadow:inset 3px 0 0 var(--emerald);
}}
.card-head{{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  margin-bottom:10px;
}}
.card-title-wrap{{display:flex;align-items:center;gap:10px;min-width:0}}
.card-title{{font-size:.96rem;font-weight:600;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.code-pill{{
  font-size:11px;
  font-weight:700;
  padding:3px 10px;
  border-radius:7px;
  border:1px solid transparent;
  flex-shrink:0;
  letter-spacing:.03em;
}}
.pill-emerald{{color:var(--emerald);background:rgba(34,197,94,.12);border-color:rgba(34,197,94,.3)}}
.pill-rose{{color:var(--rose);background:rgba(251,113,133,.12);border-color:rgba(251,113,133,.3)}}
.meta-row{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}}
.save-pill,.ref-pill,.attach-pill{{
  font-family:'JetBrains Mono',monospace;
  font-size:11px;
  padding:3px 9px;
  border-radius:6px;
  border:1px solid var(--bdr);
  background:var(--box);
  color:var(--t2);
}}
.attach-pill{{color:var(--gold);border-color:rgba(245,184,65,.3);background:rgba(245,184,65,.08)}}
.ref-pill{{color:var(--cyan);border-color:rgba(56,189,248,.25);background:rgba(56,189,248,.07)}}

.voice-quote{{
  font-size:13px;
  color:#e4e9f5;
  background:rgba(245,184,65,.07);
  border:1px solid rgba(245,184,65,.2);
  border-radius:9px;
  padding:8px 12px;
  margin-bottom:10px;
}}
.vq-label{{
  display:inline-block;
  font-size:10.5px;
  font-weight:700;
  color:var(--gold);
  background:rgba(245,184,65,.14);
  padding:1px 7px;
  border-radius:5px;
  margin-right:6px;
}}

.prompt-box{{
  background:var(--box);
  border:1px solid rgba(255,255,255,.06);
  border-radius:10px;
  padding:13px 14px;
  font-family:'JetBrains Mono','Prompt',monospace;
  font-size:12.2px;
  line-height:1.7;
  color:#cfd7e8;
  white-space:pre-wrap;
  word-break:break-word;
  max-height:210px;
  overflow-y:auto;
  scrollbar-width:thin;
  scrollbar-color:rgba(255,255,255,.15) transparent;
}}
.prompt-box.tall{{max-height:460px}}

/* Copy & Action Buttons */
.copy-btn,.action-btn{{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:6px;
  padding:8px 16px;
  border-radius:9px;
  border:1px solid rgba(245,184,65,.45);
  background:rgba(245,184,65,.12);
  color:var(--gold);
  font-family:inherit;
  font-size:12.5px;
  font-weight:600;
  cursor:pointer;
  flex-shrink:0;
  transition:all .16s ease;
}}
.copy-btn:hover,.action-btn:hover{{background:var(--gold);color:#090b10;transform:translateY(-1px)}}
.copy-btn-emerald{{border-color:rgba(34,197,94,.45);background:rgba(34,197,94,.12);color:var(--emerald)}}
.copy-btn-emerald:hover{{background:var(--emerald);color:#090b10}}
.copy-btn-rose{{border-color:rgba(251,113,133,.45);background:rgba(251,113,133,.12);color:var(--rose)}}
.copy-btn-rose:hover{{background:var(--rose);color:#090b10}}
.action-btn-ghost{{border-color:var(--bdr-strong);background:var(--card);color:var(--t2)}}
.action-btn-ghost:hover{{background:rgba(255,255,255,.1);color:#fff}}
.copy-btn-sm{{padding:6px 13px;font-size:12px}}
.copy-btn-xs{{padding:4px 10px;font-size:11px;border-radius:7px}}
.copy-btn.copied,.action-btn.copied{{
  background:var(--emerald)!important;
  border-color:var(--emerald)!important;
  color:#06120a!important;
}}

/* Voice List */
.voice-item{{
  display:flex;
  align-items:center;
  gap:14px;
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:12px;
  padding:13px 16px;
  transition:border-color .18s;
}}
.voice-item:hover{{border-color:var(--bdr-strong)}}
.voice-item.is-done{{border-color:rgba(34,197,94,.45);box-shadow:inset 3px 0 0 var(--emerald)}}
.voice-left{{display:flex;flex-direction:column;gap:4px;min-width:96px;flex-shrink:0}}
.scene-badge{{font-size:11px;font-weight:700;color:var(--gold);letter-spacing:.04em}}
.emo-pill{{
  font-family:'JetBrains Mono',monospace;
  font-size:10.5px;
  color:var(--cyan);
  background:rgba(56,189,248,.1);
  border:1px solid rgba(56,189,248,.22);
  padding:1px 7px;
  border-radius:5px;
  width:fit-content;
}}
.voice-body{{flex:1;font-size:14.5px;color:#f3f5fa;line-height:1.65}}

/* Subtitles List */
.srt-list{{
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:var(--r);
  overflow:hidden;
}}
.srt-row{{
  display:grid;
  grid-template-columns:46px 185px 1fr auto;
  align-items:center;
  gap:12px;
  padding:10px 16px;
  border-bottom:1px solid rgba(255,255,255,.045);
}}
.srt-row:last-child{{border-bottom:none}}
.srt-row:hover{{background:rgba(255,255,255,.02)}}
.srt-num{{font-family:'JetBrains Mono',monospace;font-size:11.5px;color:var(--t3);font-weight:600}}
.srt-time{{font-family:'JetBrains Mono',monospace;font-size:11px;color:var(--cyan)}}
.srt-text{{font-size:14px;color:var(--t1)}}

.empty-box{{
  padding:36px;
  text-align:center;
  color:var(--t3);
  background:var(--card);
  border:1px dashed var(--bdr-strong);
  border-radius:var(--r);
}}

/* Toast */
.toast{{
  position:fixed;
  bottom:24px;
  left:50%;
  transform:translate(-50%, 80px);
  background:var(--emerald);
  color:#041209;
  font-weight:700;
  font-size:13px;
  padding:10px 24px;
  border-radius:999px;
  box-shadow:0 10px 30px rgba(34,197,94,.35);
  transition:transform .25s ease;
  z-index:500;
  pointer-events:none;
}}
.toast.show{{transform:translate(-50%, 0)}}

@media (max-width:720px){{
  .cards-grid{{grid-template-columns:1fr}}
  .card-head{{flex-direction:column;align-items:stretch}}
  .copy-btn{{width:100%}}
  .voice-item{{flex-direction:column;align-items:stretch}}
  .srt-row{{grid-template-columns:40px 1fr;gap:6px}}
  .srt-time{{grid-column:2}}
  .srt-text{{grid-column:1 / -1}}
}}
</style>
</head>
<body>

<header class="topbar">
  <div>
    <div class="brand-kicker">History AI Production Studio — Copy Board</div>
    <h1>{e(title)}</h1>
    <div class="topbar-sub">{e(fmt)}</div>
  </div>
  <div class="topbar-stats">
    <span class="stat-chip">Assets <strong>{len(assets)}</strong></span>
    <span class="stat-chip">คำพูด <strong>{len(vlines)}</strong></span>
    <span class="stat-chip">Storyboard <strong>{len(sb_cards)}</strong></span>
    <span class="stat-chip">S2V <strong>{len(s2v_cards)}</strong></span>
    <span class="stat-chip">Subtitles <strong>{len(srt_cues)}</strong></span>
  </div>
</header>

<div class="nav-wrap">
  <nav class="nav-inner" id="main-nav">
    <button class="step-tab active" onclick="switchTab(0, this)"><span class="step-num">1</span>Assets <span class="step-count">{len(assets)}</span></button>
    <button class="step-tab" onclick="switchTab(1, this)"><span class="step-num">2</span>คำพูด <span class="step-count">{len(vlines)}</span></button>
    <button class="step-tab" onclick="switchTab(2, this)"><span class="step-num">3</span>Storyboard Sheets <span class="step-count">{len(sb_cards)}</span></button>
    <button class="step-tab" onclick="switchTab(3, this)"><span class="step-num">4</span>Storyboard to Video <span class="step-count">{len(s2v_cards)}</span></button>
    <button class="step-tab" onclick="switchTab(4, this)"><span class="step-num">5</span>Subtitles <span class="step-count">{len(srt_cues)}</span></button>
    <button class="step-tab" onclick="switchTab(5, this)"><span class="step-num">6</span>Ambient &amp; Header</button>
  </nav>
</div>

<main class="main">

  <!-- TAB 1: ASSETS -->
  <section class="panel active" id="panel-0">
    <div class="panel-bar">
      <div>
        <h2>1. Visual Assets &amp; Thumbnail</h2>
        <p>เจนภาพต้นแบบทั้งหมด (Character, Location, Vehicle, Prop, Thumbnail) แล้วเซฟชื่อไฟล์ตามป้าย SAVE AS</p>
      </div>
      <div class="bar-actions">
        <button class="action-btn action-btn-ghost" onclick="resetProgress('assets')">รีเซ็ตติ๊กถูก</button>
      </div>
    </div>
    <div class="prog-wrap">
      <div class="prog-track"><div class="prog-fill" id="prog-assets"></div></div>
      <span class="prog-text" id="prog-txt-assets">ก๊อปแล้ว 0 / {len(assets)}</span>
    </div>
    <div class="filter-bar">{filter_pills_html}</div>
    {assets_html}
  </section>

  <!-- TAB 2: VOICE -->
  <section class="panel" id="panel-1">
    <div class="panel-bar">
      <div>
        <h2>2. คำพูดพากย์เสียง (Voice Script)</h2>
        <p>บทพากย์ทั้งหมด {len(vlines)} จังหวะ (1 ประโยค = 1 ฉาก) เลือก Copy ทั้งหมดแบบมี Tag อารมณ์ หรือแบบคลีนสำหรับ TTS</p>
      </div>
      <div class="bar-actions">
        <div id="voice-all-raw" data-copy="{e(voice)}" style="display:none"></div>
        <div id="voice-all-clean" data-copy="{e(voice_clean_tts)}" style="display:none"></div>
        <button class="action-btn" onclick="copyBox('voice-all-raw', this)">Copy ทั้งหมด (มี [Tag])</button>
        <button class="action-btn action-btn-ghost" onclick="copyBox('voice-all-clean', this)">Copy แบบคลีน (TTS)</button>
      </div>
    </div>
    <div class="stack-list">{voice_cards_html}</div>
  </section>

  <!-- TAB 3: STORYBOARD SHEETS -->
  <section class="panel" id="panel-2">
    <div class="panel-bar">
      <div>
        <h2>3. Storyboard Sheets (2x2 Grid — {len(sb_cards)} ฉาก)</h2>
        <p>แนบภาพ Asset ตามป้าย REF แล้วกด Copy Sheet รายฉากไปเจนภาพ Storyboard 4 ช่อง</p>
      </div>
      <div class="bar-actions">
        <div id="sb-all-raw" data-copy="{e(sb_sheets_raw)}" style="display:none"></div>
        <button class="action-btn copy-btn-emerald" onclick="copyBox('sb-all-raw', this)">Copy Storyboard ทั้งหมด</button>
        <button class="action-btn action-btn-ghost" onclick="resetProgress('sb')">รีเซ็ตติ๊กถูก</button>
      </div>
    </div>
    <div class="prog-wrap">
      <div class="prog-track"><div class="prog-fill" id="prog-sb"></div></div>
      <span class="prog-text" id="prog-txt-sb">ก๊อปแล้ว 0 / {len(sb_cards)}</span>
    </div>
    <div class="jump-bar"><span class="jump-label">ข้ามไปฉาก:</span>{sb_jump_html}</div>
    <div class="stack-list">{sb_cards_html}</div>
  </section>

  <!-- TAB 4: STORYBOARD TO VIDEO (S2V) -->
  <section class="panel" id="panel-3">
    <div class="panel-bar">
      <div>
        <h2>4. Storyboard to Video (S2V — {len(s2v_cards)} ฉาก)</h2>
        <p>อัปโหลดภาพ Storyboard Sheet ของฉากนั้นเป็น First Frame แล้วกด Copy S2V ไปเจนวิดีโอ (เสียง Foley ล้วน 100%)</p>
      </div>
      <div class="bar-actions">
        <div id="s2v-all-raw" data-copy="{e(s2v_all)}" style="display:none"></div>
        <button class="action-btn copy-btn-rose" onclick="copyBox('s2v-all-raw', this)">Copy S2V ทั้งหมด</button>
        <button class="action-btn action-btn-ghost" onclick="resetProgress('s2v')">รีเซ็ตติ๊กถูก</button>
      </div>
    </div>
    <div class="prog-wrap">
      <div class="prog-track"><div class="prog-fill" id="prog-s2v"></div></div>
      <span class="prog-text" id="prog-txt-s2v">ก๊อปแล้ว 0 / {len(s2v_cards)}</span>
    </div>
    <div class="jump-bar"><span class="jump-label">ข้ามไปฉาก:</span>{s2v_jump_html}</div>
    <div class="stack-list">{s2v_cards_html}</div>
  </section>

  <!-- TAB 5: SUBTITLES -->
  <section class="panel" id="panel-4">
    <div class="panel-bar">
      <div>
        <h2>5. Subtitles (SRT — {len(srt_cues)} บรรทัด)</h2>
        <p>ซับไตเติลภาษาไทยตรงบทพากย์ Verbatim 100% พร้อมนำเข้า CapCut / Premiere Pro</p>
      </div>
      <div class="bar-actions">
        <div id="srt-all-raw" data-copy="{e(srt)}" style="display:none"></div>
        <button class="action-btn" onclick="copyBox('srt-all-raw', this)">Copy SRT ทั้งหมด</button>
        <button class="action-btn action-btn-ghost" onclick="downloadSrt()">ดาวน์โหลด subtitles.srt</button>
      </div>
    </div>
    <div class="srt-list">{srt_list_html}</div>
  </section>

  <!-- TAB 6: AMBIENT & HEADER -->
  <section class="panel" id="panel-5">
    <div class="stack-list">
      <article class="copy-card">
        <div class="card-head">
          <div class="card-title-wrap">
            <span class="code-pill" style="color:var(--purple);background:rgba(192,132,252,.12);border-color:rgba(192,132,252,.3)">AMBIENT</span>
            <h3 class="card-title">Ambient Sound / BGM Prompt (Instrumental Only)</h3>
          </div>
          <button class="copy-btn" onclick="copyBox('ambient-raw', this)">Copy Ambient</button>
        </div>
        <div class="prompt-box tall" id="ambient-raw" data-copy="{e(ambient)}">{e(ambient)}</div>
      </article>

      <article class="copy-card">
        <div class="card-head">
          <div class="card-title-wrap">
            <span class="code-pill" style="color:var(--cyan);background:rgba(56,189,248,.12);border-color:rgba(56,189,248,.3)">HEADER</span>
            <h3 class="card-title">Header_History.txt (Google Flow Master Header)</h3>
          </div>
          <button class="copy-btn" onclick="copyBox('header-raw', this)">Copy Header</button>
        </div>
        <div class="prompt-box tall" id="header-raw" data-copy="{e(header)}">{e(header)}</div>
      </article>
    </div>
  </section>

</main>

<div class="toast" id="toast">คัดลอกเรียบร้อย!</div>

<script>
const STORAGE_KEY = {json.dumps(storage_key)};
const TOTALS = {{ assets: {len(assets)}, sb: {len(sb_cards)}, s2v: {len(s2v_cards)} }};
let state = {{ done: {{}} }};

try {{
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved) state = JSON.parse(saved);
  if (!state || typeof state.done !== 'object') state = {{ done: {{}} }};
}} catch (_) {{}}

function saveState() {{
  try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }} catch (_) {{}}
}}

function switchTab(idx, btn) {{
  document.querySelectorAll('.step-tab').forEach((t, i) => t.classList.toggle('active', i === idx));
  document.querySelectorAll('.panel').forEach((p, i) => p.classList.toggle('active', i === idx));
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function filterAssets(cat, btn) {{
  document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.asset-group').forEach(g => {{
    g.style.display = (cat === 'all' || g.dataset.group === cat) ? '' : 'none';
  }});
}}

function showToast(msg) {{
  const t = document.getElementById('toast');
  t.textContent = msg || 'คัดลอกเรียบร้อย!';
  t.classList.add('show');
  clearTimeout(window.__toastTimer);
  window.__toastTimer = setTimeout(() => t.classList.remove('show'), 1600);
}}

function fallbackCopy(text) {{
  const ta = document.createElement('textarea');
  ta.value = text;
  ta.style.position = 'fixed';
  ta.style.left = '-9999px';
  document.body.appendChild(ta);
  ta.focus();
  ta.select();
  document.execCommand('copy');
  document.body.removeChild(ta);
}}

function copyBox(elemId, btn) {{
  const el = document.getElementById(elemId);
  if (!el) return;
  const text = el.getAttribute('data-copy') || el.textContent || '';
  const doneCb = () => {{
    const prev = btn.innerHTML;
    btn.classList.add('copied');
    btn.textContent = '✓ Copied!';
    setTimeout(() => {{ btn.classList.remove('copied'); btn.innerHTML = prev; }}, 1800);
    const card = btn.closest('[data-track]');
    if (card && card.id) {{
      state.done[card.id] = card.dataset.track;
      card.classList.add('is-done');
      saveState();
      refreshProgress();
    }}
    showToast('คัดลอกลงคลิปบอร์ดแล้ว!');
  }};
  if (navigator.clipboard && window.isSecureContext) {{
    navigator.clipboard.writeText(text).then(doneCb).catch(() => {{ fallbackCopy(text); doneCb(); }});
  }} else {{
    fallbackCopy(text);
    doneCb();
  }}
}}

function refreshProgress() {{
  Object.keys(TOTALS).forEach(track => {{
    const total = TOTALS[track] || 0;
    const count = Object.values(state.done).filter(v => v === track).length;
    const fill = document.getElementById('prog-' + track);
    const txt = document.getElementById('prog-txt-' + track);
    if (fill) fill.style.width = total > 0 ? Math.min(100, (count / total) * 100) + '%' : '0%';
    if (txt) txt.textContent = 'ก๊อปแล้ว ' + count + ' / ' + total;
  }});
}}

function resetProgress(track) {{
  Object.keys(state.done).forEach(k => {{
    if (state.done[k] === track) {{
      delete state.done[k];
      const card = document.getElementById(k);
      if (card) card.classList.remove('is-done');
    }}
  }});
  saveState();
  refreshProgress();
  showToast('รีเซ็ตสถานะแล้ว');
}}

function downloadSrt() {{
  const el = document.getElementById('srt-all-raw');
  const text = el ? (el.getAttribute('data-copy') || '') : '';
  const blob = new Blob(['\\uFEFF' + text], {{ type: 'text/plain;charset=utf-8' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'subtitles.srt';
  a.click();
  URL.revokeObjectURL(a.href);
}}

// Restore copied states from localStorage
Object.keys(state.done).forEach(id => {{
  const card = document.getElementById(id);
  if (card) card.classList.add('is-done');
}});
refreshProgress();
</script>
</body>
</html>
"""

    out = os.path.join(d, "dashboard.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print(f"[SUCCESS] Clean Copy-Box dashboard.html created at {out}")

    # Termux / local HTTP launcher
    sh_path = os.path.join(d, "run_dashboard.sh")
    sh_content = """#!/bin/bash
PORT=8080
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"
if command -v termux-open-url >/dev/null 2>&1; then
    (sleep 1 && termux-open-url "http://localhost:${PORT}/dashboard.html") &
elif command -v xdg-open >/dev/null 2>&1; then
    (sleep 1 && xdg-open "http://localhost:${PORT}/dashboard.html") &
fi
python3 -m http.server $PORT
"""
    with open(sh_path, "w", encoding="utf-8") as f:
        f.write(sh_content)
    try:
        os.chmod(sh_path, 0o755)
    except Exception:
        pass
    return True


def open_in_browser(url_or_file: str):
    if shutil.which("termux-open-url"):
        subprocess.Popen(["termux-open-url", url_or_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif shutil.which("xdg-open"):
        subprocess.Popen(["xdg-open", url_or_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif sys.platform == "win32":
        os.startfile(url_or_file)


if __name__ == "__main__":
    positional = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
    target_dir = positional[0] if positional else None
    ok = create_dashboard(target_dir)
    if not ok:
        sys.exit(1)

    d = os.path.abspath(target_dir) if target_dir else os.path.dirname(os.path.abspath(__file__))
    dash_html = os.path.join(d, "dashboard.html")

    if "--serve" in sys.argv:
        port = 8080
        for i, a in enumerate(sys.argv):
            if a == "--serve" and i + 1 < len(sys.argv) and sys.argv[i + 1].isdigit():
                port = int(sys.argv[i + 1])
        print(f"Serving Dashboard at http://localhost:{port}/dashboard.html")
        open_in_browser(f"http://localhost:{port}/dashboard.html")
        import http.server
        import socketserver

        os.chdir(d)
        with socketserver.TCPServer(("", port), http.server.SimpleHTTPRequestHandler) as httpd:
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\nServer stopped.")
    elif "--open" in sys.argv:
        open_in_browser(dash_html)
