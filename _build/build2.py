import sys, os, re, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); DESK=os.path.dirname(ROOT)
sys.path.insert(0,HERE); sys.path.insert(0,DESK+'/Conversational-English/_Docs')
import theme
theme.THEMES['meeting2']=dict(label='Lesson 2 · Meetings', scene_kind='city', icon='speaking', emblem='speaking', tfont='dmserif', bfont='sourcesans', layout='poster', tcase='none', sw='1.6',
    paper='#F6F3EE', ink='#1D2433', muted='#5B6070', accent='#7A4A6A', accent2='#3E5C8A', soft='#E7E3DA', rule='#D2CCBE',
    cover_bg='#2B2540', cover_ink='#F4EFE3', cover_accent='#D9A8C8', cover_muted='#B7AFCB',
    scene=('#4A3F6B','#3A3158','#2B2540','#201B33','#D9A8C8'), banner=theme._BAN('#3E5C8A'), kind_icons={'leadin':'speaking'})
import l2,hw_l2
slides=''.join(l2.S+hw_l2.S)
# put the pron slide / game ordering: s1,s2 then s3 already ordered
shell=open(DESK+'/Conversational-English/Empower-B2-2A - It was getting late and I was lost/index.html',encoding='utf8').read()
a=shell.index('<div id="deck">'); a=shell.index('>',a)+1
b=shell.index('<!-- END #deck -->')
html=shell[:a]+'\n'+slides+'\n'+shell[b:]
html=re.sub(r'<title>.*?</title>','<title>Understanding the meeting</title>',html,count=1)
EXTRA_CSS=''':root{--coral:#7A4A6A;--navy:#1F3B4D;}
.slide .kw-in{display:block;width:100%;box-sizing:border-box;font:inherit;font-size:1.05rem;border:1.5px solid #CFCFC4;border-radius:8px;padding:8px 10px;background:#FBFAF6;resize:none}.slide .kw-in.correct{border-color:#3F7D58;background:#E3F0E6}.slide .kw-in.wrong{border-color:#C4532D;background:#F7E3DD}.slide .kw-in.empty-warn{border-color:#C4532D}
.slide .atab td{background:none!important;padding:0 6px 0 0!important}.slide .atab td:first-child{border:0!important;padding-right:12px!important}.slide .atab .kw-in{padding:7px 10px}

.slide .atab{border-collapse:separate;border-spacing:0 6px;width:100%;margin-top:6px}.slide .atab th{text-align:left;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase;color:#2F7F86;padding:0 10px}.slide .atab td{background:#E3F5EA;padding:6px 10px;font-size:1rem;line-height:1.3;vertical-align:top}.slide .atab td{white-space:nowrap}.slide .atab td:first-child{border-left:4px solid #1A7A4A;border-radius:6px 0 0 6px}.slide .atab td:last-child{border-radius:0 6px 6px 0}

.slide .prow{display:grid!important;grid-template-columns:300px 1fr;gap:18px;align-items:start;padding:8px 14px!important}.slide .pr-l{display:flex;flex-direction:column;gap:6px}.slide .pr3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-top:8px;font-size:1rem;line-height:1.3}.slide .pr3>div{background:#E3F5EA;border-left:4px solid #1A7A4A;padding:5px 10px;border-radius:6px}.slide .pr-d{margin:0}

.slide ul.pl{list-style:none;margin:8px 0 0;padding:0}.slide ul.pl li{background:#E3F5EA;border-left:4px solid #1A7A4A;margin:5px 0;padding:5px 10px;border-radius:6px;font-size:1rem;line-height:1.3}

.swgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;margin-top:10px}
.swrow{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #E1DCCF;border-radius:10px;padding:8px 12px}
.pplay{flex:none;width:36px;height:36px;border-radius:50%;border:0;background:#1F3B4D;color:#fff;font-size:.9rem;cursor:pointer}
.swwords{display:flex;flex-wrap:wrap;gap:4px}
.sw{font:inherit;font-size:1.05rem;background:transparent;border:1.5px solid transparent;border-radius:6px;padding:2px 7px;cursor:pointer;color:#1D2433}
.sw:hover{border-color:#2F7F86}.sw.on{background:#CDE8E6;border-color:#2F7F86}.sw.on.correct{background:#CFE8D5;border-color:#3F7D58}.sw.on.wrong{background:#F5D5CB;border-color:#C4532D}

html{font-size:115%!important}
.slide .trkrow{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:8px}.slide .trk{font:inherit;font-size:1.05rem;background:#fff;border:1.5px solid #CFCFC4;border-radius:10px;padding:10px 8px;cursor:pointer}.slide .trk.on{background:#E9DDE6;border-color:#7A4A6A;font-weight:700}
.slide .rd-box p{margin:0 0 8px}.slide .rd-box .src{font-size:.9rem;color:#5B6070;font-style:italic}.slide .gap.correct{border-color:#3F7D58;background:#E3F0E6}.slide .gap.wrong{border-color:#C4532D;background:#F7E3DD}
.cs-card{background:#fff;border:1px solid #E1DCCF;border-top:5px solid var(--c);border-radius:12px;padding:8px 14px;box-shadow:0 2px 8px rgba(30,36,51,.06);display:flex;flex-direction:column;gap:6px}
.cs-top{display:flex;align-items:center;gap:12px}.cs-n{width:32px;height:32px;border-radius:50%;background:var(--c);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:700}.cs-e{font-size:2rem;line-height:1}
.cs-p{font-size:1.15rem;line-height:1.35;color:#1D2433;font-family:'DM Serif Display',Georgia,serif}
.cs-q{background:#EAF3F2;border-left:4px solid var(--c);border-radius:6px;padding:5px 12px;font-size:1.05rem;line-height:1.35}.cs-l{font-size:.72rem;letter-spacing:.12em;font-weight:700;color:var(--c);margin-bottom:2px}

.colh{display:flex;justify-content:space-between;font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6B6F7E;padding:0 16px 6px 56px}
.pb-wrap{position:relative;margin-top:10px}
.pb summary{list-style:none;display:inline-flex;align-items:center;gap:8px;cursor:pointer;background:#1F3B4D;color:#fff;border-radius:999px;padding:7px 18px;font-size:1rem;font-weight:600;letter-spacing:.02em}
.pb summary::-webkit-details-marker{display:none}.pb[open] summary{background:#2F7F86}
.pb-body{position:absolute;left:0;bottom:calc(100% + 8px);width:1000px!important;max-width:none!important;box-sizing:border-box;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;background:#fff;border:1px solid #D9D3C3;border-radius:14px;padding:14px;box-shadow:0 10px 30px rgba(30,36,51,.25);z-index:30}
.pb-c{border-top:4px solid var(--c);padding-top:6px}.pb-h{font-weight:700;color:var(--c);font-size:.9rem;letter-spacing:.04em;margin-bottom:6px}.pb-p{font-size:1rem;line-height:1.35;padding:5px 0;border-top:1px solid #EEE9DC}

.slide .mv{flex:none;font-size:.85rem;font-weight:700;color:#2F7F86;background:#DDEFEE;border-radius:6px;padding:3px 8px;margin-left:10px}.slide .al-wrap{gap:20px!important}.slide .alq{display:none!important}.slide .alq.show{display:flex!important;align-items:center;margin-bottom:2px!important}
.slide .ex-row:has(.example-badge)::before{content:none!important;display:none!important}
.tk-card{padding:8px 16px!important;background:#fff;border:1px solid #E1DCCF;border-top:5px solid var(--c);border-radius:12px;padding:12px 16px;box-shadow:0 2px 8px rgba(30,36,51,.06)}
.tk-card summary{display:flex;align-items:center;gap:12px;cursor:pointer;list-style:none}.tk-card summary::-webkit-details-marker{display:none}
.tk-n{flex:none;width:34px;height:34px;border-radius:50%;background:var(--c);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:700}
.tk-t{font-family:'DM Serif Display',Georgia,serif;font-size:1.35rem;color:#1D2433;flex:1}
.tk-h{font-size:.85rem;color:var(--c);letter-spacing:.04em}.tk-card[open] .tk-h{display:none}
.tk-card ul{list-style:none;margin:10px 0 2px;padding:0}.tk-card li{font-size:1.05rem;line-height:1.3;padding:3px 0;border-top:1px solid #EEE9DC}.tk-card .hl{background:#CDE8E6}
.slide .grid2:not(.seqg){grid-auto-flow:column!important;grid-template-rows:repeat(2,auto)!important}.slide .swgrid{grid-auto-flow:column!important;grid-template-rows:repeat(4,auto)!important}
.slide .sb-card{background:#fff;border:1px solid #E1DCCF;border-radius:10px;padding:10px 14px}.slide .sb-card summary{font-size:1.1rem;cursor:pointer;font-weight:400}.slide .sb-card p{font-size:1.1rem;line-height:1.5;margin:8px 0 2px;background:#E3F5EA;border-left:4px solid #1A7A4A;padding:6px 10px;border-radius:6px}
.slide .dc-row{margin-bottom:2px!important}.slide .dc{padding:6px 12px!important}.slide .seq-line{padding:1px 10px!important;margin:2px 0!important;line-height:1.25!important}.slide .ai-box,.slide .aibox{padding:8px 14px!important}
.slide details.dk-help:not(.bp-card){width:100%!important;text-align:left}.slide details.dk-help:not(.bp-card)>summary{text-align:left}.slide details.dk-help:not(.bp-card) p{display:inline-block!important;margin:4px 26px 4px 0!important}
.slide .al-scene{padding:8px 12px!important}.slide .alq{padding:4px 12px!important;margin-bottom:4px!important}.slide .dc-row .dc{min-height:0!important}
.slide .dc{padding:10px 14px!important}.slide .dc-row{margin-bottom:8px!important}
.slide .classify-bank{margin-top:16px!important}
.slide .grid2{gap:8px!important}.slide .grid2 .circ-opt{line-height:1.15!important;margin:1px 0!important}.slide .grid2 .qcard .q{margin-bottom:2px!important}
.slide .content h2{margin-bottom:4px!important}.slide .content .instruction{margin-bottom:8px!important}.slide .btn-row.check-dock{margin-top:4px!important}.slide .grid2 .circ-opt{padding:0 12px!important;margin:2px 0!important}.slide .grid2 .qcard{padding:5px 12px!important}
.slide .instruction,.slide .q,.slide .circ-opt,.slide .classify-chip,.slide .classify-col h4,.slide .alq,.slide .gram-note,.slide .wo-chip,.slide .dc-v,.slide .bp-card p{font-weight:400!important}
.slide .grid2 .circ-opt{padding:2px 12px!important;margin:2px 0!important}.slide .grid2 .qcard{padding:8px 14px!important}
.slide .lrow .q{display:flex;align-items:center;gap:12px}.slide .lrow{padding:4px 12px!important}
.slide .wo-row{margin:2px 0!important;padding-top:0!important;padding-bottom:0!important}.slide .wo-line{min-height:40px!important;margin-bottom:6px!important}.slide .wo-bank{margin-top:4px!important}.slide .ex-row.wo-row{padding:4px 8px!important}
.slide .hl{font-weight:700!important;background:#CDE8E6;padding:0 4px;border-radius:3px}
.slide .classify-col h4{font-weight:600!important}
.alq{padding:6px 14px!important;margin-bottom:5px!important}
.bp-card summary{font-weight:800;font-size:1.15rem;cursor:pointer}
.bp-card p{font-size:1.08rem;line-height:1.5;margin:6px 0}
.lrow{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:2px 12px;margin-bottom:3px}.lrow .circ-opt{padding:3px 14px}.copt .circ-opt{padding:3px 12px;margin:3px 0!important}.lrow .q{flex:1;margin:0}.lrow .syl{flex:none;margin:0}
.seq-line{display:flex;gap:10px;align-items:flex-start;width:100%;text-align:left;font:inherit;font-size:1.05rem;line-height:1.3;background:#fff;border:1.5px solid #CFCFC4;border-radius:8px;padding:4px 10px;margin:3px 0;cursor:pointer}
.seq-n{flex:none;display:inline-flex;min-width:26px;height:26px;border-radius:50%;background:#E6E4DA;align-items:center;justify-content:center;font-weight:800}
.seq-line[data-n] .seq-n{background:#1F3B4D;color:#fff}
.seq-line.correct{background:#E3F0E6;border-color:#3F7D58}.seq-line.wrong{background:#F7E3DD;border-color:#C4532D}
.seq-ex{display:flex;gap:10px;align-items:center;font-size:1.05rem;background:#E3F5EA;border:1.5px solid #1A7A4A;border-radius:8px;padding:6px 10px;font-weight:600}
'''
deck=shell[a:shell.index('<!-- END #deck -->')]
SLIDE_CSS=''.join(re.findall(r'<style[^>]*>(.*?)</style>',deck,re.S)) if False else ''
for m in re.finditer(r'<style[^>]*>(.*?)</style>',deck,re.S):
    if any(t in m.group(1) for t in ('.al-wrap','.dc-row','.alq','.rate-row','.pr-wrap')) and m.group(1) not in SLIDE_CSS: SLIDE_CSS+=m.group(1)
head=shell[:a]
for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',head[head.index('/* ===== EDITORIAL THEME'):]):
    sel=m.group(1).strip()
    if re.search(r'\.(al-|alq|dc-|dc\b|dc\.|dc\s|rate-|rt\b)',sel) and 'EDITORIAL' not in sel: SLIDE_CSS+=m.group(0)+'\n'
k=html.rindex('</style>',0,html.index('<script')); html=html[:k]+SLIDE_CSS+EXTRA_CSS+html[k:]
EXTRA_JS='''<script>
function kwCheck(id){document.getElementById(id).querySelectorAll('.kw-in').forEach(function(x){var v=x.value.trim();x.classList.remove('correct','wrong','empty-warn');if(!v){x.classList.add('empty-warn');return;}var ok=x.dataset.kw.split(';').every(function(g){return new RegExp(g,'i').test(v);});x.classList.add(ok?'correct':'wrong');});}
function kwShow(id){document.getElementById(id).querySelectorAll('.kw-in').forEach(function(x){x.value=x.dataset.show;x.classList.remove('empty-warn','wrong');x.classList.add('correct');});}
function kwReset(id){document.getElementById(id).querySelectorAll('.kw-in').forEach(function(x){x.value='';x.classList.remove('correct','wrong','empty-warn');});}
var _g1=0;function g1Roll(){var S=["Your team must choose a new project tool.", "A colleague is presenting numbers very fast.", "The meeting is running 15 minutes over.", "Your manager wants to cancel your project.", "Two colleagues are talking at the same time.", "You think the deadline is unrealistic.", "A client complaint has just arrived.", "Everyone is silent after a question."],M=["Ask them to slow down.", "Interrupt politely.", "Confirm what you understood.", "Disagree politely.", "Add to someone\u2019s idea.", "Suggest an option.", "Check that everyone agrees.", "Bring the group back to the agenda."];var a=Math.floor(Math.random()*S.length),b=Math.floor(Math.random()*M.length);document.getElementById('g1s').textContent=S[a];document.getElementById('g1m').textContent=M[b];_g1++;document.getElementById('g1n').textContent='Round '+_g1;}
var _pa=null;function pPlay(s,b){if(_pa){_pa.pause();}_pa=new Audio(s);_pa.play();}
function swPick(b){var r=b.closest('.swgrid');r.querySelectorAll('.sw').forEach(function(x){x.classList.remove('correct','wrong');});b.classList.toggle('on');}
function swCheck(id){document.getElementById(id).querySelectorAll('.sw.on').forEach(function(x){x.classList.add(x.dataset.s==='1'?'correct':'wrong');});}
function swReset(id){document.getElementById(id).querySelectorAll('.sw').forEach(function(x){x.classList.remove('on','correct','wrong');});}
function seqPick(b){var root=b.closest('[id^="x_seq"]');var n=b.querySelector('.seq-n');root.querySelectorAll('.seq-line').forEach(function(x){x.classList.remove('correct','wrong');});
 if(b.dataset.n){var x=+b.dataset.n;delete b.dataset.n;n.textContent='';root.querySelectorAll('.seq-line[data-n]').forEach(function(l){var v=+l.dataset.n;if(v>x){l.dataset.n=v-1;l.querySelector('.seq-n').textContent=v-1;}});return;}
 var k=root.querySelectorAll('.seq-line[data-n]').length+2;b.dataset.n=k;n.textContent=k;}
function seqCheck(id){document.getElementById(id).querySelectorAll('.seq-line[data-n]').forEach(function(l){l.classList.remove('correct','wrong');l.classList.add(+l.dataset.n===+l.dataset.pos?'correct':'wrong');});}
function seqReset(id){document.getElementById(id).querySelectorAll('.seq-line').forEach(function(l){delete l.dataset.n;l.querySelector('.seq-n').textContent='';l.classList.remove('correct','wrong');});}
var DD=[["your manager","a client","a supplier","a colleague from another department","a new team member"],["an extra week to finish a project","a later deadline for a report","to work from home two days a week","a bigger budget for training","three days off in a busy month"],["the team is already very busy","the budget is limited","other people will ask for the same","the deadline cannot move","there is not enough time to decide"]],_ddLast=[-1,-1,-1];
function ddRoll(){for(var d=0;d<3;d++){var n;do{n=Math.floor(Math.random()*DD[d].length);}while(n===_ddLast[d]);_ddLast[d]=n;document.getElementById('dd-'+d).textContent=DD[d][n];}}
</script>
'''
k=html.rindex('</body>'); html=html[:k]+EXTRA_JS+html[k:]
import lib
k=html.rindex('</body>'); html=html[:k]+lib.ph_block(l2.PH,'#7A4A6A')+html[k:]
html=theme.apply_theme(html,'meeting2',title_html='Understanding<br><em>the meeting</em>',sub='')
import json
LAB={'s1':'Cover','s-lead':'Lead-in - Meetings in English','s-case':'The case - Where should we produce?','s-ph':'Functional language - Phrases that move a meeting','s-dlg':'Practice - The sales meeting','s-bl':'Speaking - Make it sound professional','s-aud':'Listening - Two team cultures','s-v1':'Video 1 - A direct reply','s-v2':'Video 2 - A polite interruption','s-v3':'Video 3 - Finding common ground','s-v4':'Video 4 - Building on an idea','s-v5':'Video 5 - Reaching the decision','s-fl':'Functional language - Exchanging ideas','s-moves':'Business skills - When you lose the thread','s-read1':'Reading - Rules for a meeting','s-read2':'Reading - Questions','s-g1':'Speaking game - Spin the meeting','s-g2':'Speaking game - Reach a decision','s-plan':'Speaking task - Your next meeting','hw-cover':'Homework','hw-1':'HW1 - Complete the sales meeting','hw-2':'HW2 - Choose the best phrase','hw-3':'HW3 - Watch and react','hw-4':'HW4 - Practice with AI'}
ids=re.findall(r'<div class="slide(?: active)?" id="([^"]+)"',slides)
html=re.sub(r'var slideIds = \[.*?\];','var slideIds = '+json.dumps(ids)+';',html,count=1,flags=re.S)
html=re.sub(r'var slideLabels = \[.*?\];','var slideLabels = '+json.dumps([LAB[i] for i in ids])+';',html,count=1,flags=re.S)
html=re.sub(r"DECKS\['dk-[^']*'\] = \[.*?\];\n?",'',html,flags=re.S)
lesson=ROOT+'/BP-B2-L2 - Understanding the meeting'
os.makedirs(lesson+'/video',exist_ok=True)
html=html.replace('https://teacher-nanda.github.io/Conversational-English/Empower-B2-2A%20-%20It%20was%20getting%20late%20and%20I%20was%20lost/','https://teacher-nanda.github.io/Business-Partner/BP-B2-L2%20-%20Understanding%20the%20meeting/')
html=html.replace('Empower B2 2A \\2014  It was getting late and I was lost','Business Partner B2 \\2014 Understanding the meeting').replace('Empower B2 · 2A – It was getting late and I was lost','Business Partner B2 · Understanding the meeting').replace('Empower B2 · 2A','Business Partner B2 · Understanding the meeting')
open(lesson+'/index.html','w',encoding='utf8').write(html)
print('built',len(html), len(re.findall(r'<div class="slide',html)))
