#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_dashboard.py — History AI Production Studio (Side Panel Copy Board v2.1)

Generates a sleek dark-mode Side Panel interactive dashboard (dashboard.html)
optimized for both full-screen and split-screen / side-by-side workflows:
  1. Assets (Character, Location, Vehicle, Prop, Thumbnail + Copy All + Copy Per Category)
  2. คำพูด (Voice Script — Copy All, Copy Clean TTS, and per-scene cards)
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
    scene_start = re.search(
        r"(?:^|\r?\n)(?:###\s*\[STEP 4\]|---\s*\r?\n(?:###\s*)?SCENE\s*0?1\b)",
        script,
        re.IGNORECASE,
    )
    asset_scope = script[: scene_start.start()] if scene_start else script
    step3 = re.search(r"###\s*\[STEP 3\][^\n]*\r?\n", asset_scope, re.IGNORECASE)
    if step3:
        asset_scope = asset_scope[step3.end() :]

    # 1. Characters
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


def format_assets_bundle(items: list) -> str:
    """Format a list of asset dicts into a clean copyable prompt bundle."""
    blocks = []
    for item in items:
        save_line = f"SAVE AS: {item['save_as']}\n" if item["save_as"] else ""
        blocks.append(f"[{item['badge']}] {item['name']}\n{save_line}{item['prompt']}")
    return "\n\n--------------------------------------------------------------------------------\n\n".join(blocks)


def parse_storyboard_sheets(sb_text: str) -> list:
    """Parse storyboard_sheets.txt into individual per-scene cards."""
    if not sb_text.strip():
        return []
    cards = []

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
    """Parse per-scene S2V cards from storyboard_to_video/ folder or script.txt."""
    cards = []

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
    assets_all_bundle = format_assets_bundle(assets)

    vlines = [l.strip() for l in voice.splitlines() if l.strip()]
    voice_clean_tts = "\n\n".join(re.sub(r"^\[[^\]]+\]\s*", "", l).strip() for l in vlines)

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

    for c in sb_cards:
        c["voice"] = scene_voice_map.get(c["num"], vlines[c["num"] - 1] if c["num"] - 1 < len(vlines) else "")
    for c in s2v_cards:
        c["voice"] = scene_voice_map.get(c["num"], vlines[c["num"] - 1] if c["num"] - 1 < len(vlines) else "")

    cat_counts = {}
    for a in assets:
        cat_counts[a["cat"]] = cat_counts.get(a["cat"], 0) + 1

    cat_badge_styles = {
        "character": ("#c084fc", "rgba(192,132,252,.12)", "rgba(192,132,252,.3)"),
        "location": ("#38bdf8", "rgba(56,189,248,.12)", "rgba(56,189,248,.3)"),
        "vehicle": ("#60a5fa", "rgba(96,165,250,.12)", "rgba(96,165,250,.3)"),
        "prop": ("#fb923c", "rgba(251,146,60,.12)", "rgba(251,146,60,.3)"),
        "thumbnail": ("#f5b841", "rgba(245,184,65,.15)", "rgba(245,184,65,.4)"),
    }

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
            filter_pills_html += f'<button class="filter-pill" onclick="filterAssets(\'{ck}\', this)">{ck.capitalize()} ({cnt})</button>'

    assets_html_parts = []
    a_idx = 0
    for ck, group_title in cat_order:
        group_items = [a for a in assets if a["cat"] == ck]
        if not group_items:
            continue
        col, bg, bdr = cat_badge_styles[ck]
        grp_bundle = format_assets_bundle(group_items)
        grp_copy_id = f"asset-grp-{ck}"
        assets_html_parts.append(
            f'<div class="asset-group" data-group="{ck}">'
            f'  <div class="group-bar">'
            f'    <div class="group-heading"><span class="dot" style="background:{col}"></span>{e(group_title)} <span class="group-count">{len(group_items)}</span></div>'
            f'    <div id="{grp_copy_id}" data-copy="{e(grp_bundle)}" style="display:none"></div>'
            f'    <button class="copy-btn copy-btn-xs action-btn-ghost" onclick="copyBox(\'{grp_copy_id}\', this)">Copy หมวด {ck.capitalize()}</button>'
            f'  </div>'
            f'  <div class="cards-grid-full {"single-col" if ck == "thumbnail" else ""}">'
        )
        for item in group_items:
            cid = f"asset-{a_idx}"
            save_badge = f'<span class="save-pill">{e(item["save_as"])}</span>' if item["save_as"] else ""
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
        assets_html_parts.append("  </div>\n</div>")
    assets_html = "\n".join(assets_html_parts)

    # 2. Voice Cards
    voice_cards_parts = []
    for i, vl in enumerate(vlines):
        nn = f"{i + 1:02d}"
        em_m = re.match(r"^\[([^\]]+)\]\s*(.*)$", vl)
        emo = em_m.group(1) if em_m else "narration"
        spoken = em_m.group(2) if em_m else vl
        cid = f"voice-{i}"
        voice_cards_parts.append(
            f'<article class="voice-item" id="card-{cid}" data-track="voice">'
            f'  <div class="voice-top">'
            f'    <div class="voice-badges"><span class="scene-badge">SCENE {nn}</span><span class="emo-pill">[{e(emo)}]</span></div>'
            f'    <button class="copy-btn copy-btn-xs" onclick="copyBox(\'{cid}\', this)">Copy</button>'
            f'  </div>'
            f'  <div class="voice-body" id="{cid}" data-copy="{e(vl)}">{e(spoken)}</div>'
            f'</article>'
        )
    voice_cards_html = "\n".join(voice_cards_parts)

    # 3. Storyboard Sheets Cards
    sb_jump_html = "".join(f'<a class="jump-chip" href="#card-sb-{c["num"]}">{c["nn"]}</a>' for c in sb_cards)
    sb_cards_parts = []
    for c in sb_cards:
        cid = f"sb-{c['num']}"
        voice_strip = (
            f'<div class="voice-quote"><span class="vq-label">คำพูด {c["nn"]}</span> {e(c["voice"])}</div>'
            if c["voice"]
            else ""
        )
        ref_pill = f'<span class="ref-pill">REF: {e(c["ref"])}</span>' if c["ref"] else ""
        sb_cards_parts.append(
            f'<article class="copy-card" id="card-{cid}" data-track="sb">'
            f'  <div class="card-head">'
            f'    <div class="card-title-wrap">'
            f'      <span class="code-pill pill-emerald">SCENE {c["nn"]}</span>'
            f'      <h3 class="card-title">{e(c["title"])}</h3>'
            f'    </div>'
            f'    <button class="copy-btn copy-btn-emerald" onclick="copyBox(\'{cid}\', this)">Copy {c["nn"]}</button>'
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

    # 4. S2V Cards
    s2v_jump_html = "".join(f'<a class="jump-chip jump-rose" href="#card-s2v-{c["num"]}">{c["nn"]}</a>' for c in s2v_cards)
    s2v_cards_parts = []
    for c in s2v_cards:
        cid = f"s2v-{c['num']}"
        voice_strip = (
            f'<div class="voice-quote"><span class="vq-label">คำพูด {c["nn"]}</span> {e(c["voice"])}</div>'
            if c["voice"]
            else ""
        )
        ref_pill = f'<span class="ref-pill">REF: {e(c["ref"])}</span>' if c["ref"] else ""
        s2v_cards_parts.append(
            f'<article class="copy-card" id="card-{cid}" data-track="s2v">'
            f'  <div class="card-head">'
            f'    <div class="card-title-wrap">'
            f'      <span class="code-pill pill-rose">SCENE {c["nn"]}</span>'
            f'      <h3 class="card-title">{e(c["title"])}</h3>'
            f'    </div>'
            f'    <button class="copy-btn copy-btn-rose" onclick="copyBox(\'{cid}\', this)">Copy {c["nn"]}</button>'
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

    # 5. Subtitles
    srt_rows = []
    for i, cue in enumerate(srt_cues):
        cid = f"srt-cue-{i}"
        srt_rows.append(
            f'<div class="srt-row">'
            f'  <div class="srt-meta"><span class="srt-num">#{e(cue["idx"])}</span><span class="srt-time">{e(cue["time"])}</span></div>'
            f'  <div class="srt-bottom">'
            f'    <span class="srt-text" id="{cid}" data-copy="{e(cue["text"])}">{e(cue["text"])}</span>'
            f'    <button class="copy-btn copy-btn-xs" onclick="copyBox(\'{cid}\', this)">Copy</button>'
            f'  </div>'
            f'</div>'
        )
    srt_list_html = "\n".join(srt_rows) if srt_rows else '<div class="empty-box">ยังไม่มีข้อมูล subtitles.srt</div>'

    storage_key = "hist_sp_" + re.sub(r"[^a-zA-Z0-9ก-๙]+", "_", os.path.basename(d))[:48]

    html_doc = f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — Side Panel Copy Board</title>
<link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{
  --bg:#080a0f;
  --rail:#0d111a;
  --surface:#121724;
  --card:#151b2a;
  --card-hover:#1a2235;
  --box:#0a0d14;
  --bdr:rgba(255,255,255,.08);
  --bdr-strong:rgba(255,255,255,.16);
  --t1:#f3f5fa;
  --t2:#a6b0c3;
  --t3:#6d778c;
  --gold:#f5b841;
  --cyan:#38bdf8;
  --emerald:#22c55e;
  --rose:#fb7185;
  --purple:#c084fc;
  --r:12px;
}}
html{{scroll-behavior:smooth}}
body{{
  font-family:'Prompt',system-ui,-apple-system,sans-serif;
  background:var(--bg);
  color:var(--t1);
  line-height:1.6;
  min-height:100vh;
  overflow-x:hidden;
}}

/* Side Panel App Shell */
.app-shell{{
  display:grid;
  grid-template-columns:256px minmax(0, 1fr);
  min-height:100vh;
}}

/* Left Side Panel Navigation */
.side-rail{{
  position:sticky;
  top:0;
  height:100vh;
  background:var(--rail);
  border-right:1px solid var(--bdr);
  padding:18px 14px;
  display:flex;
  flex-direction:column;
  gap:14px;
  overflow-y:auto;
  scrollbar-width:thin;
  scrollbar-color:rgba(255,255,255,.12) transparent;
}}
.rail-brand{{
  padding:10px 10px 14px;
  border-bottom:1px solid var(--bdr);
}}
.rail-kicker{{
  font-size:10px;
  font-weight:700;
  letter-spacing:.18em;
  text-transform:uppercase;
  color:var(--gold);
  margin-bottom:5px;
}}
.rail-title{{
  font-size:14px;
  font-weight:700;
  color:#fff;
  line-height:1.4;
}}
.rail-sub{{
  font-size:11px;
  color:var(--t3);
  margin-top:4px;
}}

.rail-nav{{
  display:flex;
  flex-direction:column;
  gap:6px;
  flex:1;
}}
.nav-item{{
  width:100%;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  padding:10px 11px;
  border-radius:10px;
  border:1px solid transparent;
  background:transparent;
  color:var(--t2);
  font-family:inherit;
  font-size:13px;
  font-weight:500;
  cursor:pointer;
  text-align:left;
  transition:all .16s ease;
}}
.nav-item:hover{{background:rgba(255,255,255,.04);color:#fff}}
.nav-item-left{{display:flex;align-items:center;gap:9px;min-width:0}}
.nav-num{{
  width:22px;
  height:22px;
  border-radius:7px;
  background:rgba(255,255,255,.07);
  color:var(--t2);
  display:inline-flex;
  align-items:center;
  justify-content:center;
  font-size:11.5px;
  font-weight:700;
  flex-shrink:0;
}}
.nav-label{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.nav-badge{{
  font-family:'JetBrains Mono',monospace;
  font-size:10.5px;
  padding:2px 7px;
  border-radius:999px;
  background:rgba(255,255,255,.06);
  color:var(--t3);
  flex-shrink:0;
}}
.nav-item.active{{
  background:linear-gradient(135deg, rgba(245,184,65,.18), rgba(245,184,65,.05));
  border-color:rgba(245,184,65,.45);
  color:#fff;
}}
.nav-item.active .nav-num{{background:var(--gold);color:#080a0f}}
.nav-item.active .nav-badge{{background:rgba(245,184,65,.2);color:var(--gold)}}

.rail-footer{{
  border-top:1px solid var(--bdr);
  padding-top:12px;
  display:flex;
  flex-direction:column;
  gap:8px;
}}
.rail-prog-row{{display:flex;justify-content:space-between;font-size:11.5px;color:var(--t2)}}
.rail-prog-row strong{{color:var(--emerald)}}

/* Right Main Workspace — 100% Full Width */
.workspace{{
  min-width:0;
  padding:20px 28px 70px;
  width:100%;
  max-width:none;
}}
.panel{{display:none}}
.panel.active{{display:block;animation:fadeIn .18s ease}}
@keyframes fadeIn{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:translateY(0)}}}}

/* Sticky Section Action Header */
.panel-bar{{
  position:sticky;
  top:0;
  z-index:40;
  background:rgba(8,10,15,.92);
  backdrop-filter:blur(14px);
  border:1px solid var(--bdr);
  border-radius:var(--r);
  padding:14px 16px;
  margin-bottom:14px;
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:10px;
}}
.panel-bar h2{{font-size:15.5px;font-weight:700;color:#fff}}
.panel-bar p{{font-size:12px;color:var(--t3);margin-top:2px}}
.bar-actions{{display:flex;flex-wrap:wrap;gap:7px;align-items:center}}

/* Progress Bar */
.prog-wrap{{display:flex;align-items:center;gap:10px;margin-bottom:14px}}
.prog-track{{flex:1;height:6px;border-radius:999px;background:rgba(255,255,255,.06);overflow:hidden}}
.prog-fill{{height:100%;width:0%;border-radius:999px;background:linear-gradient(90deg,var(--gold),var(--emerald));transition:width .25s ease}}
.prog-text{{font-size:11.5px;color:var(--t2);font-weight:600;white-space:nowrap}}

/* Filter & Jump */
.filter-bar{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}}
.filter-pill{{
  padding:6px 12px;
  border-radius:999px;
  border:1px solid var(--bdr);
  background:var(--surface);
  color:var(--t2);
  font-family:inherit;
  font-size:12px;
  font-weight:500;
  cursor:pointer;
  transition:all .15s;
}}
.filter-pill:hover{{color:#fff;border-color:var(--bdr-strong)}}
.filter-pill.active{{background:var(--gold);border-color:var(--gold);color:#080a0f;font-weight:600}}

.jump-bar{{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:5px;
  margin-bottom:14px;
  padding:10px 12px;
  background:var(--surface);
  border:1px solid var(--bdr);
  border-radius:10px;
}}
.jump-label{{font-size:11px;color:var(--t3);margin-right:3px;font-weight:500}}
.jump-chip{{
  width:28px;
  height:26px;
  border-radius:7px;
  border:1px solid var(--bdr);
  background:var(--box);
  color:var(--t2);
  text-decoration:none;
  font-size:11.5px;
  font-weight:600;
  display:inline-flex;
  align-items:center;
  justify-content:center;
  transition:all .14s;
}}
.jump-chip:hover{{border-color:var(--emerald);color:var(--emerald)}}
.jump-chip.jump-rose:hover{{border-color:var(--rose);color:var(--rose)}}

/* Asset Groups */
.asset-group{{margin-bottom:22px}}
.group-bar{{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  margin-bottom:10px;
}}
.group-heading{{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--t1)}}
.dot{{width:8px;height:8px;border-radius:50%;flex-shrink:0}}
.group-count{{font-size:10.5px;padding:1px 7px;border-radius:999px;background:rgba(255,255,255,.07);color:var(--t3)}}
.stack-list{{display:flex;flex-direction:column;gap:12px}}
.cards-grid-full{{
  display:grid;
  grid-template-columns:repeat(auto-fill, minmax(520px, 1fr));
  gap:14px;
}}
.cards-grid-full.single-col{{grid-template-columns:1fr}}

/* Copy Cards */
.copy-card{{
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:var(--r);
  padding:14px 15px;
  transition:border-color .18s, background .18s;
  scroll-margin-top:96px;
}}
.copy-card:hover{{border-color:var(--bdr-strong);background:var(--card-hover)}}
.copy-card.is-done{{border-color:rgba(34,197,94,.45);box-shadow:inset 3px 0 0 var(--emerald)}}
.card-head{{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:8px}}
.card-title-wrap{{display:flex;align-items:center;gap:8px;min-width:0}}
.card-title{{font-size:14px;font-weight:600;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.code-pill{{
  font-size:10.5px;
  font-weight:700;
  padding:2px 8px;
  border-radius:6px;
  border:1px solid transparent;
  flex-shrink:0;
}}
.pill-emerald{{color:var(--emerald);background:rgba(34,197,94,.12);border-color:rgba(34,197,94,.3)}}
.pill-rose{{color:var(--rose);background:rgba(251,113,133,.12);border-color:rgba(251,113,133,.3)}}
.meta-row{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}}
.save-pill,.ref-pill,.attach-pill{{
  font-family:'JetBrains Mono',monospace;
  font-size:10.5px;
  padding:2px 8px;
  border-radius:5px;
  border:1px solid var(--bdr);
  background:var(--box);
  color:var(--t2);
  word-break:break-all;
}}
.attach-pill{{color:var(--gold);border-color:rgba(245,184,65,.3);background:rgba(245,184,65,.08)}}
.ref-pill{{color:var(--cyan);border-color:rgba(56,189,248,.25);background:rgba(56,189,248,.07)}}

.voice-quote{{
  font-size:12.5px;
  color:#e4e9f5;
  background:rgba(245,184,65,.07);
  border:1px solid rgba(245,184,65,.2);
  border-radius:8px;
  padding:7px 10px;
  margin-bottom:8px;
}}
.vq-label{{
  display:inline-block;
  font-size:10px;
  font-weight:700;
  color:var(--gold);
  background:rgba(245,184,65,.14);
  padding:1px 6px;
  border-radius:4px;
  margin-right:5px;
}}

.prompt-box{{
  background:var(--box);
  border:1px solid rgba(255,255,255,.06);
  border-radius:9px;
  padding:11px 12px;
  font-family:'JetBrains Mono','Prompt',monospace;
  font-size:11.8px;
  line-height:1.65;
  color:#cfd7e8;
  white-space:pre-wrap;
  word-break:break-word;
  max-height:185px;
  overflow-y:auto;
  scrollbar-width:thin;
  scrollbar-color:rgba(255,255,255,.15) transparent;
}}
.prompt-box.tall{{max-height:420px}}

/* Buttons */
.copy-btn,.action-btn{{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:5px;
  padding:7px 13px;
  border-radius:8px;
  border:1px solid rgba(245,184,65,.45);
  background:rgba(245,184,65,.13);
  color:var(--gold);
  font-family:inherit;
  font-size:12px;
  font-weight:600;
  cursor:pointer;
  flex-shrink:0;
  transition:all .15s ease;
}}
.copy-btn:hover,.action-btn:hover{{background:var(--gold);color:#080a0f}}
.copy-btn-emerald{{border-color:rgba(34,197,94,.45);background:rgba(34,197,94,.12);color:var(--emerald)}}
.copy-btn-emerald:hover{{background:var(--emerald);color:#080a0f}}
.copy-btn-rose{{border-color:rgba(251,113,133,.45);background:rgba(251,113,133,.12);color:var(--rose)}}
.copy-btn-rose:hover{{background:var(--rose);color:#080a0f}}
.action-btn-ghost{{border-color:var(--bdr-strong);background:var(--surface);color:var(--t2)}}
.action-btn-ghost:hover{{background:rgba(255,255,255,.1);color:#fff}}
.copy-btn-xs{{padding:4px 10px;font-size:11px;border-radius:7px}}
.copy-btn.copied,.action-btn.copied{{
  background:var(--emerald)!important;
  border-color:var(--emerald)!important;
  color:#05140a!important;
}}

/* Voice Cards */
.voice-item{{
  background:var(--card);
  border:1px solid var(--bdr);
  border-radius:11px;
  padding:11px 13px;
  transition:border-color .16s;
}}
.voice-item:hover{{border-color:var(--bdr-strong)}}
.voice-item.is-done{{border-color:rgba(34,197,94,.45);box-shadow:inset 3px 0 0 var(--emerald)}}
.voice-top{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}}
.voice-badges{{display:flex;align-items:center;gap:6px}}
.scene-badge{{font-size:11px;font-weight:700;color:var(--gold)}}
.emo-pill{{
  font-family:'JetBrains Mono',monospace;
  font-size:10px;
  color:var(--cyan);
  background:rgba(56,189,248,.1);
  border:1px solid rgba(56,189,248,.22);
  padding:1px 6px;
  border-radius:5px;
}}
.voice-body{{font-size:14px;color:#f3f5fa;line-height:1.6}}

/* Subtitles */
.srt-list{{background:var(--card);border:1px solid var(--bdr);border-radius:var(--r);overflow:hidden}}
.srt-row{{padding:10px 13px;border-bottom:1px solid rgba(255,255,255,.045)}}
.srt-row:last-child{{border-bottom:none}}
.srt-row:hover{{background:rgba(255,255,255,.02)}}
.srt-meta{{display:flex;align-items:center;gap:8px;margin-bottom:3px}}
.srt-num{{font-family:'JetBrains Mono',monospace;font-size:11px;color:var(--t3);font-weight:600}}
.srt-time{{font-family:'JetBrains Mono',monospace;font-size:10.5px;color:var(--cyan)}}
.srt-bottom{{display:flex;align-items:center;justify-content:space-between;gap:10px}}
.srt-text{{font-size:13.5px;color:var(--t1)}}

.empty-box{{padding:28px;text-align:center;color:var(--t3);background:var(--card);border:1px dashed var(--bdr-strong);border-radius:var(--r)}}

.toast{{
  position:fixed;
  bottom:20px;
  right:20px;
  transform:translateY(80px);
  background:var(--emerald);
  color:#041209;
  font-weight:700;
  font-size:12.5px;
  padding:9px 20px;
  border-radius:999px;
  box-shadow:0 10px 28px rgba(34,197,94,.35);
  transition:transform .22s ease;
  z-index:500;
  pointer-events:none;
}}
.toast.show{{transform:translateY(0)}}

/* Narrow Side-Panel Mode (when snapped beside Meta AI / Google Flow <= 760px) */
@media (max-width:760px){{
  .app-shell{{grid-template-columns:1fr}}
  .side-rail{{
    position:sticky;
    top:0;
    height:auto;
    z-index:120;
    border-right:none;
    border-bottom:1px solid var(--bdr);
    padding:10px 12px;
    gap:8px;
  }}
  .rail-brand{{padding:0 0 8px}}
  .rail-title{{font-size:13px}}
  .rail-sub,.rail-footer{{display:none}}
  .rail-nav{{
    display:grid;
    grid-template-columns:repeat(3, minmax(0, 1fr));
    gap:5px;
  }}
  .nav-item{{padding:7px 8px;font-size:11.5px;justify-content:flex-start}}
  .nav-badge{{display:none}}
  .nav-num{{width:18px;height:18px;font-size:10.5px}}
  .workspace{{padding:14px 12px 60px}}
  .cards-grid-full{{grid-template-columns:1fr}}
  .panel-bar{{position:static}}
}}
</style>
</head>
<body>

<div class="app-shell">
  <!-- LEFT SIDE PANEL -->
  <aside class="side-rail">
    <div class="rail-brand">
      <div class="rail-kicker">History Copy Panel</div>
      <div class="rail-title">{e(title)}</div>
      <div class="rail-sub">{e(fmt)}</div>
    </div>

    <nav class="rail-nav" id="rail-nav">
      <button class="nav-item active" onclick="switchTab(0, this)">
        <span class="nav-item-left"><span class="nav-num">1</span><span class="nav-label">Assets</span></span>
        <span class="nav-badge" id="nav-cnt-assets">0/{len(assets)}</span>
      </button>
      <button class="nav-item" onclick="switchTab(1, this)">
        <span class="nav-item-left"><span class="nav-num">2</span><span class="nav-label">คำพูด</span></span>
        <span class="nav-badge">{len(vlines)}</span>
      </button>
      <button class="nav-item" onclick="switchTab(2, this)">
        <span class="nav-item-left"><span class="nav-num">3</span><span class="nav-label">Storyboard</span></span>
        <span class="nav-badge" id="nav-cnt-sb">0/{len(sb_cards)}</span>
      </button>
      <button class="nav-item" onclick="switchTab(3, this)">
        <span class="nav-item-left"><span class="nav-num">4</span><span class="nav-label">S2V Video</span></span>
        <span class="nav-badge" id="nav-cnt-s2v">0/{len(s2v_cards)}</span>
      </button>
      <button class="nav-item" onclick="switchTab(4, this)">
        <span class="nav-item-left"><span class="nav-num">5</span><span class="nav-label">Subtitles</span></span>
        <span class="nav-badge">{len(srt_cues)}</span>
      </button>
      <button class="nav-item" onclick="switchTab(5, this)">
        <span class="nav-item-left"><span class="nav-num">6</span><span class="nav-label">Ambient / Header</span></span>
        <span class="nav-badge">2</span>
      </button>
    </nav>

    <div class="rail-footer">
      <div class="rail-prog-row"><span>ความคืบหน้ารวม</span><strong id="rail-total-pct">0%</strong></div>
      <div class="prog-track"><div class="prog-fill" id="rail-total-bar"></div></div>
      <button class="action-btn action-btn-ghost copy-btn-xs" style="width:100%" onclick="resetAllProgress()">รีเซ็ตติ๊กทั้งหมด</button>
    </div>
  </aside>

  <!-- RIGHT MAIN PANEL -->
  <main class="workspace">

    <!-- 1. ASSETS -->
    <section class="panel active" id="panel-0">
      <div class="panel-bar">
        <div>
          <h2>1. Assets &amp; Thumbnail</h2>
          <p>Character, Location, Vehicle, Prop, Thumbnail (ทั้งหมด {len(assets)} ชิ้น)</p>
        </div>
        <div class="bar-actions">
          <div id="assets-all-raw" data-copy="{e(assets_all_bundle)}" style="display:none"></div>
          <button class="action-btn" onclick="copyBox('assets-all-raw', this)">Copy Assets ทั้งหมด</button>
          <button class="action-btn action-btn-ghost" onclick="resetProgress('assets')">รีเซ็ต</button>
        </div>
      </div>
      <div class="prog-wrap">
        <div class="prog-track"><div class="prog-fill" id="prog-assets"></div></div>
        <span class="prog-text" id="prog-txt-assets">ก๊อปแล้ว 0 / {len(assets)}</span>
      </div>
      <div class="filter-bar">{filter_pills_html}</div>
      {assets_html}
    </section>

    <!-- 2. VOICE -->
    <section class="panel" id="panel-1">
      <div class="panel-bar">
        <div>
          <h2>2. คำพูดพากย์เสียง ({len(vlines)} ฉาก)</h2>
          <p>1 ประโยค = 1 ฉาก เลือก Copy ทั้งหมดแบบมี Tag หรือแบบคลีนสำหรับ TTS</p>
        </div>
        <div class="bar-actions">
          <div id="voice-all-raw" data-copy="{e(voice)}" style="display:none"></div>
          <div id="voice-all-clean" data-copy="{e(voice_clean_tts)}" style="display:none"></div>
          <button class="action-btn" onclick="copyBox('voice-all-raw', this)">Copy ทั้งหมด</button>
          <button class="action-btn action-btn-ghost" onclick="copyBox('voice-all-clean', this)">Copy คลีน (TTS)</button>
        </div>
      </div>
      <div class="stack-list">{voice_cards_html}</div>
    </section>

    <!-- 3. STORYBOARD SHEETS -->
    <section class="panel" id="panel-2">
      <div class="panel-bar">
        <div>
          <h2>3. Storyboard Sheets ({len(sb_cards)} ฉาก)</h2>
          <p>แนบภาพ Asset ตาม REF แล้วกด Copy รายฉากเพื่อเจนแผ่น 2x2 Grid</p>
        </div>
        <div class="bar-actions">
          <div id="sb-all-raw" data-copy="{e(sb_sheets_raw)}" style="display:none"></div>
          <button class="action-btn copy-btn-emerald" onclick="copyBox('sb-all-raw', this)">Copy ทั้งหมด</button>
          <button class="action-btn action-btn-ghost" onclick="resetProgress('sb')">รีเซ็ต</button>
        </div>
      </div>
      <div class="prog-wrap">
        <div class="prog-track"><div class="prog-fill" id="prog-sb"></div></div>
        <span class="prog-text" id="prog-txt-sb">ก๊อปแล้ว 0 / {len(sb_cards)}</span>
      </div>
      <div class="jump-bar"><span class="jump-label">ฉาก:</span>{sb_jump_html}</div>
      <div class="cards-grid-full">{sb_cards_html}</div>
    </section>

    <!-- 4. STORYBOARD TO VIDEO -->
    <section class="panel" id="panel-3">
      <div class="panel-bar">
        <div>
          <h2>4. Storyboard to Video ({len(s2v_cards)} ฉาก)</h2>
          <p>แนบภาพ Storyboard Sheet ของฉากนั้นเป็น First Frame แล้วกด Copy S2V</p>
        </div>
        <div class="bar-actions">
          <div id="s2v-all-raw" data-copy="{e(s2v_all)}" style="display:none"></div>
          <button class="action-btn copy-btn-rose" onclick="copyBox('s2v-all-raw', this)">Copy ทั้งหมด</button>
          <button class="action-btn action-btn-ghost" onclick="resetProgress('s2v')">รีเซ็ต</button>
        </div>
      </div>
      <div class="prog-wrap">
        <div class="prog-track"><div class="prog-fill" id="prog-s2v"></div></div>
        <span class="prog-text" id="prog-txt-s2v">ก๊อปแล้ว 0 / {len(s2v_cards)}</span>
      </div>
      <div class="jump-bar"><span class="jump-label">ฉาก:</span>{s2v_jump_html}</div>
      <div class="cards-grid-full">{s2v_cards_html}</div>
    </section>

    <!-- 5. SUBTITLES -->
    <section class="panel" id="panel-4">
      <div class="panel-bar">
        <div>
          <h2>5. Subtitles ({len(srt_cues)} บรรทัด)</h2>
          <p>ซับไตเติลภาษาไทย Verbatim 100% พร้อมนำเข้า CapCut / Premiere Pro</p>
        </div>
        <div class="bar-actions">
          <div id="srt-all-raw" data-copy="{e(srt)}" style="display:none"></div>
          <button class="action-btn" onclick="copyBox('srt-all-raw', this)">Copy SRT ทั้งหมด</button>
          <button class="action-btn action-btn-ghost" onclick="downloadSrt()">ดาวน์โหลด .srt</button>
        </div>
      </div>
      <div class="srt-list">{srt_list_html}</div>
    </section>

    <!-- 6. AMBIENT & HEADER -->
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
              <h3 class="card-title">Header_History.txt (Master Header)</h3>
            </div>
            <button class="copy-btn" onclick="copyBox('header-raw', this)">Copy Header</button>
          </div>
          <div class="prompt-box tall" id="header-raw" data-copy="{e(header)}">{e(header)}</div>
        </article>
      </div>
    </section>

  </main>
</div>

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
  document.querySelectorAll('.nav-item').forEach((t, i) => t.classList.toggle('active', i === idx));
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
    setTimeout(() => {{ btn.classList.remove('copied'); btn.innerHTML = prev; }}, 1600);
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
  let grandDone = 0;
  let grandTotal = 0;
  Object.keys(TOTALS).forEach(track => {{
    const total = TOTALS[track] || 0;
    const count = Object.values(state.done).filter(v => v === track).length;
    grandDone += count;
    grandTotal += total;
    const fill = document.getElementById('prog-' + track);
    const txt = document.getElementById('prog-txt-' + track);
    const navCnt = document.getElementById('nav-cnt-' + track);
    if (fill) fill.style.width = total > 0 ? Math.min(100, (count / total) * 100) + '%' : '0%';
    if (txt) txt.textContent = 'ก๊อปแล้ว ' + count + ' / ' + total;
    if (navCnt) navCnt.textContent = count + '/' + total;
  }});
  const pct = grandTotal > 0 ? Math.round((grandDone / grandTotal) * 100) : 0;
  const pctEl = document.getElementById('rail-total-pct');
  const barEl = document.getElementById('rail-total-bar');
  if (pctEl) pctEl.textContent = pct + '%';
  if (barEl) barEl.style.width = pct + '%';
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

function resetAllProgress() {{
  Object.keys(state.done).forEach(k => {{
    const card = document.getElementById(k);
    if (card) card.classList.remove('is-done');
  }});
  state.done = {{}};
  saveState();
  refreshProgress();
  showToast('รีเซ็ตทั้งหมดแล้ว');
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
    print(f"[SUCCESS] Side Panel Copy Board dashboard.html created at {out}")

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
