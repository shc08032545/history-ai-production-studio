import os, re, html as H

def e(s): return H.escape(s)

def rf(p):
    if not os.path.exists(p): return ''
    with open(p, 'r', encoding='utf-8', errors='ignore') as f: return f.read()

def create_dashboard(target_dir=None):
    d = os.path.abspath(target_dir) if target_dir else os.path.dirname(os.path.abspath(__file__))
    script = rf(os.path.join(d, 'script.txt'))
    voice = rf(os.path.join(d, 'voice.txt'))
    ambient = rf(os.path.join(d, 'ambient_sound_prompt.txt'))
    header = rf(os.path.join(d, 'Header_History.txt'))
    srt = rf(os.path.join(d, 'subtitles.srt'))
    s2v = rf(os.path.join(d, 'storyboard_to_video.txt'))
    sb_sheets = rf(os.path.join(d, 'storyboard_sheets.txt'))

    if not script:
        print(f'[ERROR] ไม่พบ script.txt ใน {d}')
        return False

    title_m = re.search(r'Title:\s*(.+)', script) or re.search(r'Title:\s*(.+)', header)
    title = title_m.group(1).strip() if title_m else os.path.basename(d)

    fmt_m = re.search(r'Format:\s*(.+)', script)
    fmt = fmt_m.group(1).strip() if fmt_m else ''

    thumb_m = re.search(
        r'(?:\[Ultra-high budget Hollywood historical epic film poster\]|Ultra realistic historical cinematic poster)(.+?)(?=\n\n\s*###|\n\s*###|\Z)',
        script,
        re.DOTALL,
    )
    thumb = thumb_m.group(0).strip() if thumb_m else ''
    if not thumb and header:
        hm = re.search(r'STEP 2[^\n]*\n(?:[^\n]*\n)?(?:Prompt:\s*\n)?([\s\S]+?)(?=\n={4,}|\nSTEP 3|\Z)', header, re.IGNORECASE)
        if hm:
            thumb = hm.group(1).strip()

    chars = re.findall(r'\[(CHAR-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\n(?:\s*-\s*Prompt:\s*)?(.+?)(?=\n\n|\n\[|\Z)', script, re.DOTALL)
    locs = re.findall(r'\[(LOC-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\n\s*-\s*Prompt:\s*(.+?)(?=\n\n|\n\[|\Z)', script, re.DOTALL)
    vehs = re.findall(r'\[(VEH-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\n\s*-\s*Prompt:\s*(.+?)(?=\n\n|\n\[|\Z)', script, re.DOTALL)
    props = re.findall(r'\[(PROP-[A-Z0-9]+)\]\s*([^\n:]+?)(?::[^\n]*)?\n\s*-\s*Prompt:\s*(.+?)(?=\n\n|\n\[|\Z)', script, re.DOTALL)

    vlines = [l.strip() for l in voice.split('\n') if l.strip()]

    scenes = []
    for blk in re.split(r'---\s*\n', script):
        sm = re.search(r'(?:###\s*)?SCENE\s*(\d+)\s*[:—\-]\s*(.+)', blk)
        if not sm: continue
        n, nm = sm.group(1), sm.group(2).strip()
        tm = re.search(r'(?:Time|TIMING)\s*[:\]]\s*(.+?)(?:\s*\||\n|\Z)', blk, re.IGNORECASE)
        rm = re.search(r'REF\s*:\s*(.+)', blk, re.IGNORECASE)
        vm = re.search(r'VOICE\s*:\s*(.+)', blk, re.IGNORECASE)
        
        im = re.search(r'(?:IMAGE PROMPT \(First Frame\):?|IMAGE PROMPT)\s*\n(.+?)(?=\n\n(?:VIDEO|I2V)|\n(?:VIDEO|I2V)|\Z)', blk, re.DOTALL)
        iv = re.search(r'(?:VIDEO MOTION PROMPT \(I2V\):?|I2V PROMPT \+ SHOT CUT \+ SFX)\s*\n(.+?)(?=\n\nSFX\s*:|\nSFX\s*:|\Z)', blk, re.DOTALL)
        sx = re.search(r'(?:^|\n)SFX\s*:\s*(.+?)(?=\n\n|\n---|\Z)', blk, re.DOTALL)

        img = im.group(1).strip() if im else ''
        i2v = iv.group(1).strip() if iv else ''
        sfx_raw = sx.group(1).strip() if sx else ''
        sfx_clean = re.sub(r'^(?:SFX\s*[:.]\s*)+', '', sfx_raw, flags=re.IGNORECASE).strip()

        if sfx_clean and '[SFX]' not in i2v:
            comb_i2v = f"{i2v}\n\n\nsfx. {sfx_clean}"
        else:
            comb_i2v = i2v

        idx = int(n) - 1
        vl = vm.group(1).strip() if vm else (vlines[idx] if idx < len(vlines) else '')
        scenes.append(dict(n=n, nm=nm, t=tm.group(1).strip() if tm else '', r=rm.group(1).strip() if rm else '', img=img, i2v=i2v, sfx=sfx_clean, comb_i2v=comb_i2v, v=vl))

    total = len(scenes)

    scene_colors = [
        ('#00e0ff', 'rgba(0,224,255,.08)', 'rgba(0,224,255,.2)'),
        ('#ff8820', 'rgba(255,136,32,.08)', 'rgba(255,136,32,.2)'),
        ('#e840a0', 'rgba(232,64,160,.08)', 'rgba(232,64,160,.2)'),
        ('#18d878', 'rgba(24,216,120,.08)', 'rgba(24,216,120,.2)'),
        ('#a855f7', 'rgba(168,85,247,.08)', 'rgba(168,85,247,.2)'),
        ('#f43f5e', 'rgba(244,63,94,.08)', 'rgba(244,63,94,.2)'),
        ('#38bdf8', 'rgba(56,189,248,.08)', 'rgba(56,189,248,.2)'),
        ('#facc15', 'rgba(250,204,21,.08)', 'rgba(250,204,21,.2)'),
        ('#fb923c', 'rgba(251,146,60,.08)', 'rgba(251,146,60,.2)'),
        ('#34d399', 'rgba(52,211,153,.08)', 'rgba(52,211,153,.2)'),
    ]

    def rc(badge, name, prompt, idx):
        return ('<div class="card ref-card">\n'
                '  <div class="rc-row"><span class="pill">' + e(badge) + '</span><strong>' + e(name) + '</strong></div>\n'
                '  <p id="ref-txt-' + str(idx) + '" data-copy="' + e(prompt) + '">' + e(prompt) + '</p>\n'
                '  <button class="btn btn-cyan" onclick="cpById(\'ref-txt-' + str(idx) + '\', this)">Copy</button>\n'
                '</div>')

    ref_idx = 0
    rc_c = ''
    for c in chars:
        rc_c += rc(c[0], c[1].strip(), c[2].strip(), ref_idx)
        ref_idx += 1

    rc_l = ''
    for l in locs:
        rc_l += rc(l[0], l[1].strip(), l[2].strip(), ref_idx)
        ref_idx += 1

    rc_v = ''
    for v_item in vehs:
        rc_v += rc(v_item[0], v_item[1].strip(), v_item[2].strip(), ref_idx)
        ref_idx += 1

    rc_p = ''
    for p in props:
        rc_p += rc(p[0], p[1].strip(), p[2].strip(), ref_idx)
        ref_idx += 1

    sc_html = ''
    for i, s in enumerate(scenes):
        n = s['n']
        col, colbg, colbdr = scene_colors[i % len(scene_colors)]
        sc_html += ('\n    <div class="card scene-card" id="sc' + n + '" style="border-left:3px solid ' + col + '">\n'
                    '      <div class="scene-top">\n'
                    '        <div class="scene-num" style="background:linear-gradient(140deg,' + col + ',' + col + 'dd)">' + n + '</div>\n'
                    '        <div class="scene-info">\n'
                    '          <div class="scene-name">' + e(s['nm']) + '</div>\n'
                    '          <div class="scene-tags"><span class="tag" style="background:' + colbg + ';color:' + col + ';border-color:' + colbdr + '">' + e(s['t']) + '</span><span class="tag" style="background:rgba(0,224,255,.06);color:#00e0ff;border-color:rgba(0,224,255,.12)">' + e(s['r']) + '</span></div>\n'
                    '        </div>\n'
                    '      </div>\n'
                    '      <div class="scene-voice" style="background:' + colbg + ';border-color:' + colbdr + '">' + e(s['v']) + '</div>\n'
                    '      <div class="scene-body">\n'
                    '        <div class="prompt-half">\n'
                    '          <div class="prompt-head"><span class="glow-dot" style="background:#00e0ff;box-shadow:0 0 8px #00e0ff"></span> IMAGE PROMPT (First Frame)</div>\n'
                    '          <p class="prompt-content" id="img' + n + '" data-copy="' + e(s['img']) + '">' + e(s['img']) + '</p>\n'
                    '          <button class="btn btn-cyan" onclick="cpById(\'img' + n + '\', this)">Copy Image</button>\n'
                    '        </div>\n'
                    '        <div class="prompt-divider"></div>\n'
                    '        <div class="prompt-half">\n'
                    '          <div class="prompt-head"><span class="glow-dot" style="background:' + col + ';box-shadow:0 0 8px ' + col + '"></span> VIDEO MOTION PROMPT (I2V + SFX)</div>\n'
                    '          <p class="prompt-content" id="i2v' + n + '" data-copy="' + e(s['comb_i2v']) + '">' + e(s['comb_i2v']) + '</p>\n'
                    '          <button class="btn btn-orange" onclick="cpById(\'i2v' + n + '\', this)">Copy I2V</button>\n'
                    '        </div>\n'
                    '      </div>\n'
                    '    </div>')


    # S2V scene cards generation (Clean Rule 12 Format)
    s2v_cards_html = ''
    for i, s in enumerate(scenes):
        n = s['n']
        nn = f"{int(n):02d}"
        nm = s['nm']
        col, colbg, colbdr = scene_colors[i % len(scene_colors)]
        sb_file = f"SCENE_{nn}_STORYBOARD_{nm}.png"
        ref_line = f"REF: {s['r']}\n\n" if s['r'] else "\n"
        s2v_clean = f"SCENE {nn} -- {nm}\n{ref_line}I2V PROMPT + SHOT CUT + SFX\n{s['comb_i2v']}".strip()
        s2v_cards_html += f"""
<div class="card ref-card" style="border-left:3px solid {col};margin-bottom:14px;padding:16px 20px">
  <div class="rc-row" style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px">
    <div style="display:flex;align-items:center;gap:10px">
      <span class="pill" style="background:{colbg};color:{col};font-weight:700">SCENE {nn}</span>
      <strong style="font-size:1.02em">{e(nm)}</strong>
    </div>
    <span class="tag" style="background:rgba(244,63,94,.1);color:#f43f5e;border:1px solid rgba(244,63,94,.25);font-size:.7em;border-radius:6px;padding:3px 8px">&#9654; {e(sb_file)}</span>
  </div>
  <div style="font-size:.82em;color:var(--t3);margin-bottom:10px;padding:6px 12px;background:rgba(0,0,0,.2);border-radius:6px">{e(s['v'])}</div>
  <p id="s2v-card-{i}" data-copy="{e(s2v_clean)}" style="font-size:.82em;color:var(--t2);max-height:160px;overflow-y:auto;white-space:pre-wrap;background:rgba(0,0,0,.35);padding:12px;border-radius:8px;border:1px solid rgba(255,255,255,.03);margin-bottom:12px">{e(s2v_clean)}</p>
  <div style="display:flex;gap:10px">
    <button class="btn btn-sm" style="border-color:{col};color:{col}" onclick="cpById('s2v-card-{i}', this)">Copy Scene {nn} S2V</button>
  </div>
</div>
"""

    vl_html = ''
    for i, v in enumerate(vlines):
        col, colbg, colbdr = scene_colors[i % len(scene_colors)]
        vl_html += ('<div class="voice-row">\n'
                    '  <span class="voice-num" style="background:' + colbg + ';color:' + col + '">' + f'{i+1:02d}' + '</span>\n'
                    '  <span class="voice-txt" id="v-line-' + str(i) + '" data-copy="' + e(v) + '">' + e(v) + '</span>\n'
                    '  <button class="btn btn-sm btn-orange" onclick="cpById(\'v-line-' + str(i) + '\', this)">Copy</button>\n'
                    '</div>\n')

    tabs = ['Thumbnail', 'References', f'Scenes ({total})', 'Storyboard Sheets', 'Voice', 'Ambient', 'Subtitles', 'Header', 'S2V']
    tab_colors = ['#00e0ff', '#a855f7', '#ff8820', '#34d399', '#facc15', '#e840a0', '#18d878', '#38bdf8', '#f43f5e']
    tab_html = ''.join('<button class="nav-tab' + (' active' if i==0 else '') + '" data-color="' + tab_colors[i] + '" onclick="sw(' + str(i) + ',\'' + tab_colors[i] + '\')">' + t + '</button>' for i, t in enumerate(tabs))

    html_template = """<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prompt Board</title>
<link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#07070e;--s1:#0c0c18;--card-bg:rgba(18,18,36,.7);--bdr:rgba(60,60,120,.25);--t1:#ededf8;--t2:#9090ae;--t3:#5a5a75;--cyan:#00e0ff;--orange:#ff8820;--mag:#e840a0;--green:#18d878;--blue:#38bdf8;--purple:#a855f7;--r:14px}
body{font-family:'Prompt',sans-serif;background:var(--bg);color:var(--t1);font-size:15px;line-height:1.75;-webkit-font-smoothing:antialiased}
body::before{content:'';position:fixed;inset:0;background:
  radial-gradient(ellipse at 15% 5%,rgba(0,224,255,.04),transparent 45%),
  radial-gradient(ellipse at 85% 15%,rgba(168,85,247,.04),transparent 40%),
  radial-gradient(ellipse at 50% 95%,rgba(255,136,32,.03),transparent 45%);pointer-events:none;z-index:0}

.hero{position:relative;padding:48px 24px 36px;text-align:center;border-bottom:1px solid var(--bdr);z-index:1}
.hero::before{content:'';position:absolute;top:-60px;left:50%;transform:translateX(-50%);width:700px;height:320px;background:radial-gradient(ellipse,rgba(0,224,255,.06),transparent 60%),radial-gradient(ellipse at 60% 80%,rgba(168,85,247,.04),transparent 50%);pointer-events:none}
.hero h1{font-size:1.4em;font-weight:800;background:linear-gradient(120deg,#fff 20%,var(--cyan) 60%,var(--purple));-webkit-background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 24px rgba(0,224,255,.12))}
.hero .sub{color:var(--t3);font-size:.76em;font-weight:500;margin-top:6px;letter-spacing:.18em;text-transform:uppercase}
.hero .badge{display:inline-block;margin-top:12px;padding:5px 18px;border-radius:24px;font-size:.74em;font-weight:600;background:linear-gradient(135deg,rgba(0,224,255,.08),rgba(168,85,247,.08));color:var(--cyan);border:1px solid rgba(0,224,255,.15)}

.nav{display:flex;justify-content:center;gap:4px;padding:10px 16px;background:var(--s1);border-bottom:1px solid var(--bdr);position:sticky;top:0;z-index:50;overflow-x:auto;scrollbar-width:none;backdrop-filter:blur(16px)}
.nav::-webkit-scrollbar{display:none}
.nav-tab{padding:10px 18px;border-radius:10px;font-size:.82em;font-weight:600;color:var(--t2);cursor:pointer;border:1px solid transparent;background:transparent;transition:all .25s;white-space:nowrap;font-family:inherit}
.nav-tab:hover{color:var(--t1);background:rgba(255,255,255,.03)}
.nav-tab.active{color:#fff;border-color:currentColor;box-shadow:0 0 20px currentColor;text-shadow:0 0 10px currentColor}

.pn{display:none;max-width:820px;margin:0 auto;padding:28px 20px;position:relative;z-index:1}
.pn.on{display:block;animation:fadeUp .35s ease}
@keyframes fadeUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}

.card{background:var(--card-bg);backdrop-filter:blur(16px);border:1px solid var(--bdr);border-radius:var(--r);transition:border-color .3s,box-shadow .3s}
.card:hover{box-shadow:0 4px 30px rgba(0,0,0,.35)}

.sec-label{display:flex;align-items:center;justify-content:center;gap:8px;font-size:.72em;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:10px}
.glow-dot{width:8px;height:8px;border-radius:50%;flex-shrink:0;animation:glowPulse 2s infinite}
@keyframes glowPulse{0%,100%{opacity:.7}50%{opacity:1}}
.cat-label{display:flex;align-items:center;gap:8px;font-size:.72em;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--purple);margin:28px 0 12px}.cat-label:first-child{margin-top:0}

.thumb-card{padding:28px;text-align:center}
.thumb-card p{font-size:.88em;color:var(--t2);margin:18px auto 22px;max-width:680px;text-align:left;line-height:1.85;white-space:pre-wrap}

.ref-card{padding:18px 20px;margin-bottom:12px}
.rc-row{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.pill{background:linear-gradient(135deg,rgba(168,85,247,.12),rgba(0,224,255,.08));color:var(--purple);padding:3px 12px;border-radius:6px;font-size:.72em;font-weight:700}
.ref-card p{font-size:.85em;color:var(--t2);margin-bottom:12px;line-height:1.8;white-space:pre-wrap}

.scene-card{margin-bottom:20px;overflow:hidden}
.scene-top{display:flex;align-items:center;gap:16px;padding:18px 24px}
.scene-num{width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.2em;font-weight:800;color:#000;flex-shrink:0;box-shadow:0 0 22px rgba(255,136,32,.15)}
.scene-info{flex:1}
.scene-name{font-weight:700;font-size:1.08em}
.scene-tags{display:flex;gap:6px;margin-top:5px;flex-wrap:wrap}
.tag{padding:3px 10px;border-radius:6px;font-size:.7em;font-weight:600;border:1px solid}
.scene-voice{padding:12px 24px;border-top:1px solid;font-size:.85em;font-weight:400}
.scene-body{display:grid;grid-template-columns:1fr 1px 1fr}
.prompt-half{padding:22px 24px}
.prompt-divider{background:var(--bdr)}
.prompt-head{display:flex;align-items:center;gap:8px;font-size:.72em;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--t3);margin-bottom:14px}
.prompt-content{font-size:.85em;color:var(--t2);line-height:1.85;margin-bottom:18px;white-space:pre-wrap}

.voice-card{overflow:hidden}.voice-header{padding:24px 24px 16px;text-align:center}
.voice-row{display:flex;align-items:flex-start;gap:12px;padding:14px 24px;border-bottom:1px solid rgba(255,255,255,.025);transition:background .15s}
.voice-row:hover{background:rgba(255,255,255,.02)}.voice-row:last-child{border-bottom:none}
.voice-num{flex-shrink:0;width:32px;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:.72em;font-weight:700}
.voice-txt{flex:1;font-size:.85em;color:var(--t2);line-height:1.8}

.file-card{padding:28px;text-align:center}
.file-card pre{text-align:left;font-size:.84em;color:var(--t2);line-height:1.8;white-space:pre-wrap;word-break:break-word;max-height:500px;overflow-y:auto;margin-top:18px;padding:18px;background:rgba(0,0,0,.25);border-radius:12px;border:1px solid rgba(255,255,255,.04);scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.08) transparent}

.btn{display:inline-flex;align-items:center;gap:6px;padding:10px 22px;border-radius:10px;font-size:.82em;font-weight:600;cursor:pointer;transition:all .2s;border:1px solid var(--bdr);background:rgba(255,255,255,.025);color:var(--t1);font-family:'Prompt',sans-serif}
.btn:hover{transform:translateY(-1px)}.btn:active{transform:scale(.97)}
.btn-sm{padding:7px 14px;font-size:.76em;border-radius:8px}
.btn-cyan{border-color:rgba(0,224,255,.25);color:var(--cyan)}.btn-cyan:hover{background:var(--cyan);color:#000;box-shadow:0 0 28px rgba(0,224,255,.3)}
.btn-orange{border-color:rgba(255,136,32,.25);color:var(--orange)}.btn-orange:hover{background:var(--orange);color:#000;box-shadow:0 0 28px rgba(255,136,32,.3)}
.btn-mag{border-color:rgba(232,64,160,.25);color:var(--mag)}.btn-mag:hover{background:var(--mag);color:#000;box-shadow:0 0 28px rgba(232,64,160,.3)}
.btn-green{border-color:rgba(24,216,120,.25);color:var(--green)}.btn-green:hover{background:var(--green);color:#000;box-shadow:0 0 28px rgba(24,216,120,.3)}
.btn-blue{border-color:rgba(56,189,248,.25);color:var(--blue)}.btn-blue:hover{background:var(--blue);color:#000;box-shadow:0 0 28px rgba(56,189,248,.3)}
.btn-purple{border-color:rgba(168,85,247,.25);color:var(--purple)}.btn-purple:hover{background:var(--purple);color:#000;box-shadow:0 0 28px rgba(168,85,247,.3)}
.btn.ok{background:var(--green)!important;border-color:var(--green)!important;color:#000!important;box-shadow:0 0 28px rgba(24,216,120,.4)!important}

.prog{display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:22px}
.prog-bar{flex:1;max-width:500px;height:5px;background:rgba(255,255,255,.04);border-radius:3px;overflow:hidden}
.prog-fill{height:100%;width:0%;background:linear-gradient(90deg,var(--cyan),var(--green),var(--orange));border-radius:3px;transition:width .4s;box-shadow:0 0 10px rgba(0,224,255,.3)}
.prog-txt{font-size:.78em;color:var(--t3);font-weight:600}

.toast{position:fixed;bottom:-60px;left:50%;transform:translateX(-50%);background:linear-gradient(135deg,var(--green),#10b981);color:#000;padding:12px 30px;border-radius:12px;font-weight:700;font-size:.85em;z-index:200;transition:bottom .3s;box-shadow:0 0 36px rgba(24,216,120,.35)}
.toast.on{bottom:28px}

@media(max-width:680px){
  .hero{padding:28px 16px 20px}
  .hero h1{font-size:1.15em}
  .hero .badge{font-size:.7em;padding:4px 12px}
  .nav{justify-content:flex-start;padding:8px 12px;gap:6px}
  .nav-tab{padding:8px 14px;font-size:.76em;min-height:40px}
  .pn{padding:16px 12px}
  .scene-top{padding:14px 16px;flex-direction:column;align-items:flex-start;gap:10px}
  .scene-body{grid-template-columns:1fr}
  .prompt-half{padding:16px 18px}
  .prompt-divider{height:1px;width:100%}
  .btn{width:100%;min-height:44px;justify-content:center;font-size:.86em;margin-top:8px}
  .voice-row{flex-direction:column;align-items:stretch;gap:8px;padding:14px 16px}
  .voice-row .btn-sm{width:100%;min-height:40px;justify-content:center}
  .ref-card .btn{width:100%}
  .toast{width:85%;text-align:center;font-size:.85em}
}
</style>
</head>
<body>

<div class="hero">
  <h1>{{TITLE}}</h1>
  <div class="sub">Prompt Board</div>
  <div class="badge">{{FMT}}</div>
</div>

<nav class="nav">{{TAB_HTML}}</nav>

<div class="pn on" id="p0">
  <div class="card thumb-card">
    <div class="sec-label" style="color:var(--cyan)"><span class="glow-dot" style="background:var(--cyan);box-shadow:0 0 8px var(--cyan)"></span> Thumbnail Prompt</div>
    <p id="thumb-txt" data-copy="{{THUMB}}">{{THUMB}}</p>
    <button class="btn btn-cyan" onclick="cpById('thumb-txt', this)">Copy Thumbnail</button>
  </div>
</div>

<div class="pn" id="p1">
  <div class="cat-label"><span class="glow-dot" style="background:var(--purple);box-shadow:0 0 8px var(--purple)"></span> Characters</div>
  {{RC_C}}
  <div class="cat-label"><span class="glow-dot" style="background:var(--cyan);box-shadow:0 0 8px var(--cyan)"></span> Locations</div>
  {{RC_L}}
  {{RC_V_BLOCK}}
  {{RC_P_BLOCK}}
</div>

<div class="pn" id="p2">
  <div class="prog"><div class="prog-bar"><div class="prog-fill" id="pf"></div></div><div class="prog-txt" id="pt">0 / {{TOTAL}}</div></div>
  {{SC_HTML}}
</div>

<div class="pn" id="p3">
  <div class="card file-card">
    <div class="sec-label" style="color:#34d399"><span class="glow-dot" style="background:#34d399;box-shadow:0 0 8px #34d399"></span> Storyboard Sheets (2x2 Grid Verbatim)</div>
    <button class="btn btn-green" onclick="cpById('sb-sheets-pre', this)">Copy Storyboard Sheets</button>
    <pre id="sb-sheets-pre" data-copy="{{SB_SHEETS}}">{{SB_SHEETS}}</pre>
  </div>
</div>

<div class="pn" id="p4">
  <div class="card voice-card">
    <div class="voice-header">
      <div class="sec-label" style="color:var(--orange)"><span class="glow-dot" style="background:var(--orange);box-shadow:0 0 8px var(--orange)"></span> Voice Script ({{VL_COUNT}} Lines)</div>
      <div id="voice-raw" data-copy="{{VOICE_RAW}}" style="display:none">{{VOICE_RAW}}</div>
      <button class="btn btn-orange" style="margin-top:10px" onclick="cpById('voice-raw', this)">Copy ทั้งหมด</button>
    </div>
    {{VL_HTML}}
  </div>
</div>

<div class="pn" id="p5">
  <div class="card file-card">
    <div class="sec-label" style="color:var(--mag)"><span class="glow-dot" style="background:var(--mag);box-shadow:0 0 8px var(--mag)"></span> Ambient Sound Prompt</div>
    <button class="btn btn-mag" onclick="cpById('ambient-pre', this)">Copy Ambient</button>
    <pre id="ambient-pre" data-copy="{{AMBIENT}}">{{AMBIENT}}</pre>
  </div>
</div>

<div class="pn" id="p6">
  <div class="card file-card">
    <div class="sec-label" style="color:var(--green)"><span class="glow-dot" style="background:var(--green);box-shadow:0 0 8px var(--green)"></span> Subtitles (SRT)</div>
    <button class="btn btn-green" onclick="cpById('srt-pre', this)">Copy Subtitles</button>
    <pre id="srt-pre" data-copy="{{SRT}}">{{SRT}}</pre>
  </div>
</div>

<div class="pn" id="p7">
  <div class="card file-card">
    <div class="sec-label" style="color:var(--blue)"><span class="glow-dot" style="background:var(--blue);box-shadow:0 0 8px var(--blue)"></span> Header History (Google Flow)</div>
    <button class="btn btn-blue" onclick="cpById('header-pre', this)">Copy Header</button>
    <pre id="header-pre" data-copy="{{HEADER}}">{{HEADER}}</pre>
  </div>
</div>

<div class="pn" id="p8">
  <div class="card file-card" style="margin-bottom:20px;text-align:center">
    <div class="sec-label" style="color:#f43f5e"><span class="glow-dot" style="background:#f43f5e;box-shadow:0 0 8px #f43f5e"></span> Storyboard to Video Prompts (S2V)</div>
    <p style="font-size:.84em;color:var(--t2);max-width:640px;margin:0 auto 16px;line-height:1.7">
      อัปโหลดภาพ 2x2 Storyboard Sheet เป็น Reference / First Frame และใช้ Prompt ด้านล่างเจนวิดีโอแต่ละ Scene
    </p>
    <div style="display:flex;justify-content:center;gap:12px">
      <button class="btn" style="border-color:rgba(244,63,94,.35);color:#f43f5e" onclick="cpById('s2v-pre', this)">Copy All S2V Prompts</button>
    </div>
    <pre id="s2v-pre" data-copy="{{S2V}}" style="display:none">{{S2V}}</pre>
  </div>
  {{S2V_CARDS}}
</div>

<div class="toast" id="toast">Copied!</div>

<script>
const T = {{TOTAL}};
let done = new Set();

function sw(i, col) {
  document.querySelectorAll('.nav-tab').forEach((t, j) => {
    t.classList.toggle('active', j === i);
    if (j === i) {
      t.style.color = col;
      t.style.borderColor = col;
      t.style.boxShadow = '0 0 20px ' + col + '55';
      t.style.textShadow = '0 0 10px ' + col + '88';
    } else {
      t.style.color = '';
      t.style.borderColor = 'transparent';
      t.style.boxShadow = '';
      t.style.textShadow = '';
    }
  });
  document.querySelectorAll('.pn').forEach((p, j) => p.classList.toggle('on', j === i));
}

function cpById(elemId, btn) {
  const elem = document.getElementById(elemId);
  if (!elem) return;
  const text = elem.getAttribute('data-copy') || elem.innerText || elem.textContent;
  copyText(text, btn);
}

function copyText(text, btn) {
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(text).then(() => showSuccess(btn)).catch(() => fallbackCopy(text, btn));
  } else {
    fallbackCopy(text, btn);
  }
}

function fallbackCopy(text, btn) {
  const textArea = document.createElement('textarea');
  textArea.value = text;
  textArea.style.position = 'fixed';
  textArea.style.left = '-999999px';
  textArea.style.top = '-999999px';
  document.body.appendChild(textArea);
  textArea.focus();
  textArea.select();
  try {
    document.execCommand('copy');
    showSuccess(btn);
  } catch (err) {
    console.error('Copy fallback error:', err);
  }
  document.body.removeChild(textArea);
}

function showSuccess(btn) {
  let o = btn.innerHTML;
  btn.classList.add('ok');
  btn.textContent = 'Copied!';
  setTimeout(() => {
    btn.classList.remove('ok');
    btn.innerHTML = o;
  }, 2200);

  let sc = btn.closest('.scene-card');
  if (sc) {
    let id = sc.id.replace('sc', '');
    done.add(id);
    document.getElementById('pf').style.width = (done.size / T * 100) + '%';
    document.getElementById('pt').textContent = done.size + ' / ' + T;
  }
  let t = document.getElementById('toast');
  t.classList.add('on');
  setTimeout(() => t.classList.remove('on'), 1600);
}

sw(0, '{{FIRST_COL}}');
</script>
</body>
</html>"""

    rc_v_block = ("<div class='cat-label'><span class='glow-dot' style='background:var(--blue);box-shadow:0 0 8px var(--blue)'></span> Vehicles</div>" + rc_v) if rc_v else ""
    rc_p_block = ("<div class='cat-label'><span class='glow-dot' style='background:var(--orange);box-shadow:0 0 8px var(--orange)'></span> Props</div>" + rc_p) if rc_p else ""

    html = (html_template
            .replace('{{TITLE}}', e(title))
            .replace('{{FMT}}', e(fmt))
            .replace('{{TAB_HTML}}', tab_html)
            .replace('{{THUMB}}', e(thumb))
            .replace('{{RC_C}}', rc_c)
            .replace('{{RC_L}}', rc_l)
            .replace('{{RC_V_BLOCK}}', rc_v_block)
            .replace('{{RC_P_BLOCK}}', rc_p_block)
            .replace('{{TOTAL}}', str(total))
            .replace('{{SC_HTML}}', sc_html)
            .replace('{{SB_SHEETS}}', e(sb_sheets))
            .replace('{{VL_COUNT}}', str(len(vlines)))
            .replace('{{VOICE_RAW}}', e(voice))
            .replace('{{VL_HTML}}', vl_html)
            .replace('{{AMBIENT}}', e(ambient))
            .replace('{{SRT}}', e(srt))
            .replace('{{HEADER}}', e(header))
            .replace('{{FIRST_COL}}', tab_colors[0])
            .replace('{{S2V}}', e(s2v))
            .replace('{{S2V_CARDS}}', s2v_cards_html))

    out = os.path.join(d, "dashboard.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[SUCCESS] dashboard.html created at {out}")

    # สร้าง Shortcut run_dashboard.sh สำหรับเปิดใน Termux อัตโนมัติ
    sh_path = os.path.join(d, "run_dashboard.sh")
    sh_content = """#!/bin/bash
# History Bot Dashboard Termux Launcher
PORT=8080
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "=============================================="
echo "History Bot Dashboard (Mobile Termux Mode)"
echo "=============================================="
echo "Opening browser and starting server on port $PORT..."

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

def open_in_browser(url_or_file):
    import subprocess, shutil
    if shutil.which("termux-open-url"):
        subprocess.Popen(["termux-open-url", url_or_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif shutil.which("xdg-open"):
        subprocess.Popen(["xdg-open", url_or_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    import sys
    positional = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
    target_dir = positional[0] if positional else None
    create_dashboard(target_dir)
    d = os.path.abspath(target_dir) if target_dir else os.path.dirname(os.path.abspath(__file__))
    dash_html = os.path.join(d, "dashboard.html")

    if "--serve" in sys.argv:
        port = 8080
        for i, a in enumerate(sys.argv):
            if a == "--serve" and i + 1 < len(sys.argv) and sys.argv[i+1].isdigit():
                port = int(sys.argv[i+1])
        print(f"🌐 กำลังเปิด Local Web Server: http://localhost:{port}/dashboard.html")
        open_in_browser(f"http://localhost:{port}/dashboard.html")
        import http.server, socketserver
        os.chdir(d)
        with socketserver.TCPServer(("", port), http.server.SimpleHTTPRequestHandler) as httpd:
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\n🛑 หยุดการทำงานของเซิร์ฟเวอร์")
    elif "--open" in sys.argv:
        open_in_browser(dash_html)

