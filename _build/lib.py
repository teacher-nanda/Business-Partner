import re, html as _h
def esc(s): return s
def slide(id, kind, label, title, body):
    return (f'<div class="slide" id="{id}">\n <div class="banner banner-{kind}"><span>{label}</span></div>\n'
            f' <div class="slide-main"><div class="content">\n <h2>{title}</h2>\n{body}\n </div></div>\n</div>\n')
def instr(*lines): return '<p class="instruction">'+'<br>'.join(lines)+'</p>'
def irow(lines, audio=None):
    a=''
    if audio:
        a='<div class="ins-audio" style="display:flex;gap:10px;flex-wrap:nowrap;">'+''.join(f'<div class="audio-box"><audio controls preload="none" src="audio/{x}"></audio></div>' for x in audio)+'</div>'
    return f'<div class="irow">{instr(*lines)}{a}</div>'
def note(*lines, style=''): return f'<div class="gram-note" style="{style}">'+'<br>'.join(lines)+'</div>'
def dock(check, reset): return f'<div class="btn-row check-dock"><button class="btn-check" onclick="{check}">Check Answers</button><button class="btn-reset" onclick="{reset}">Reset</button></div>'
def help_(*lines, summary='💡 Stuck? Click here for options'):
    return f'<details class="dk-help" style="margin-top:8px;"><summary>{summary}</summary>'+''.join(f'<p>{l}</p>' for l in lines)+'</details>'
def qnum(n): return f'<span class="circ-num">{n}</span>'
def circ(group, q, options, correct_idx, n):
    """options: list of strings; correct_idx 1-based"""
    ans=options[correct_idx-1]
    btns=''.join(f'<button class="circ-opt" data-correct="{ans}" data-group="{group}" onclick="circPick(this)" style="display:block;width:100%;white-space:normal;text-align:left;margin:6px 0;border-radius:12px;border:2px solid var(--navy);">{o}</button>' for o in options)
    return (f'<div class="qcard"><div class="q">{qnum(n)} {q}</div><div class="syl" style="display:block;border:0;background:none;box-shadow:none;">{btns}</div></div>')
def circ_row(group,q,options,correct_idx,n):
    ans=options[correct_idx-1]
    btns=''.join(f'<button class="circ-opt" data-correct="{ans}" data-group="{group}" onclick="circPick(this)">{o}</button>' for o in options)
    return f'<div class="qcard"><div class="q">{qnum(n)} {q}</div><div class="syl">{btns}</div></div>'
def card(title, body):  # click to open
    return f'<details class="dk-help bp-card"><summary>{title}</summary>{body}</details>'
def wo(n, chips, ans, example=False):
    if example:
        c=''.join(f'<button class="wo-chip" style="pointer-events:none">{x}</button>' for x in chips)
        return (f'<div class="ex-row wo-row"><span class="example-badge">{n}</span><div class="wo"><div class="wo-line" style="border-bottom-color:#1A7A4A;background:#E3F5EA;">{c}</div></div></div>')
    c=''.join(f'<button class="wo-chip" onclick="woPick(this)">{x}</button>' for x in chips)
    return f'<div class="ex-row wo-row">{qnum(n)}<div class="wo" data-ans="{ans}"><div class="wo-line"></div><div class="wo-bank">{c}</div></div></div>'
def circ2(group,q,correct,others,pos,n,row=False):
    o=list(others); o.insert(pos-1,correct)
    return (circ_row if row else circ)(group,q,o,pos,n)

def lrow(group,q,options,correct_idx,n):
    ans=options[correct_idx-1]
    btns=''.join(f'<button class="circ-opt" data-correct="{ans}" data-group="{group}" onclick="circPick(this)">{o}</button>' for o in options)
    return f'<div class="qcard lrow"><div class="q">{qnum(n)} {q}</div><div class="syl">{btns}</div></div>'

def ph_block(by_id, accent='#2F7F86'):
    import json
    css=('<style>.ph-wrap{position:absolute;right:26px;bottom:78px;z-index:25;display:flex;flex-direction:column;align-items:flex-end;}'
     '.ph-btn{font:inherit;font-size:1.02rem;font-weight:700;color:%s;background:#fff;border:1.5px solid %s;border-radius:999px;padding:7px 16px;cursor:pointer;box-shadow:0 2px 8px rgba(18,52,59,.12);}'
     '.ph-btn:hover{background:#F2F6F5;}'
     '.ph-bubble{display:none;position:relative;background:#FFF8E6;border:1.5px solid #E3CF9A;border-radius:18px;padding:12px 20px 12px;margin-bottom:12px;min-width:270px;max-width:440px;box-shadow:0 6px 18px rgba(18,52,59,.16);}'
     '.ph-wrap.open .ph-bubble{display:block;}'
     '.ph-bubble:after{content:"";position:absolute;right:34px;bottom:-9px;width:16px;height:16px;background:#FFF8E6;border-right:1.5px solid #E3CF9A;border-bottom:1.5px solid #E3CF9A;transform:rotate(45deg);}'
     '.ph-title{font-size:.8rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#9A7A2E;margin-bottom:6px;}'
     '.ph-line{font-size:1.2rem;line-height:1.45;color:#12343B;font-weight:600;padding-left:16px;position:relative;}'
     '.ph-line:before{content:"";position:absolute;left:0;top:.62em;width:7px;height:7px;border-radius:50%%;background:#E0B94A;}</style>')%(accent,accent)
    js=('<script>var PH_BY_ID=%s;(function(){var M=PH_BY_ID;document.querySelectorAll(".slide").forEach(function(s){var l=M[s.id];if(!l||!l.length||s.querySelector(".ph-wrap"))return;'
        'var w=document.createElement("div");w.className="ph-wrap";w.innerHTML=\'<div class="ph-bubble"><div class="ph-title">Useful phrases</div>\'+l.map(function(t){return \'<div class="ph-line">\'+t+\'</div>\';}).join("")+\'</div><button class="ph-btn" type="button" onclick="this.parentNode.classList.toggle(\\\'open\\\')">\\ud83d\\udcac Useful phrases</button>\';s.appendChild(w);});})();</script>')%json.dumps(by_id,ensure_ascii=False)
    return css+js
