from lib import *
S=[]
H=lambda t: f'<span class="hl">{t}</span>'
S.append('<div class="slide active" id="s1"></div>\n')
# 1 lead-in
S.append(slide('s-lead','leadin','Lead-in','The first minutes',
 instr('Think about meetings with people you do not know well.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:8px;align-items:stretch;">'
 '<div class="qcard" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;"><div style="font-size:6rem;line-height:1.1;">💻</div><div class="q" style="justify-content:center;margin-top:12px;">A new project team.<br>A first video meeting.<br>Most faces are new to you.</div></div>'
 '<div style="display:flex;flex-direction:column;gap:14px;justify-content:center;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' What do you usually say in the first minute of a meeting with new people?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' How is meeting people for the first time online different from meeting in person?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' Think of someone who made a great first impression in a meeting. What did they do?</div></div></div></div>'))
# 2 listening: before the meeting
def kw(q,n,show,rows=2): return f'<div class="qcard"><div class="q">{qnum(n)} {q}</div><textarea class="kw-in" rows="{rows}" style="height:62px" data-show="{show}"></textarea></div>'
def showdock(i): return f'<div class="btn-row check-dock"><button class="btn-check" onclick="kwShow(\'{i}\')">Show answers</button><button class="btn-reset" onclick="kwReset(\'{i}\')">Reset</button></div>'
def ab(f): return f'<div class="audio-box" style="margin-bottom:4px;"><audio controls preload="none" src="audio/{f}"></audio></div>'
S.append(slide('s-l1','listening','Listening','Before the meeting starts',
 instr('Sue meets two new colleagues, Angela and Martin, just before their first project meeting.','Listen and answer the questions.')+
 '<div id="x_l1"><div style="display:grid;grid-template-columns:1.25fr 1fr;gap:28px;margin-top:6px;align-items:start;">'
 '<div>'+ab('small-talk.mp3')+'<div style="display:flex;flex-direction:column;gap:4px;">'
 +kw('Which questions does Sue ask?',1,'She asks where Angela is based, and whether they both work in local finance teams.')
 +kw('What do the three of them have in common?',2,'They all joined the company in the last year.')+'</div></div>'
 '<div>'+ab('small-end.mp3')+'<div style="display:flex;flex-direction:column;gap:4px;">'
 +kw('How does Sue end the conversation?',3,'The meeting will start soon. She wants to say hello to the others.')+'</div></div></div>'
 +showdock("x_l1")+'</div>'))
# 3 three introductions
def person(n,clip):
    return (f'<div class="qcard" style="display:flex;flex-direction:column;gap:8px;padding:10px 14px;"><div class="q">{qnum(n)} Speaker {n}</div>'
            f'<div class="audio-box"><audio controls preload="none" src="audio/{clip}"></audio></div></div>')
KEY=[('Ten years; international projects','Financial controlling','Happy to be on it; can achieve a lot'),
     ('Finance in Porto; 50 percent','Not mentioned','Not mentioned'),
     ('Head of Finance in Germany; 20 percent','Finance','It is important')]
cell=lambda k: f'<td><input type="text" class="kw-in" data-show="{k}"></td>'
tbl='<table class="atab"><tr><th></th><th>Experience</th><th>Expertise</th><th>The project</th></tr>'+''.join(f'<tr><td><b>Speaker {i+1}</b></td>'+''.join(cell(k) for k in ks)+'</tr>' for i,ks in enumerate(KEY))+'</table>'
S.append(slide('s-l2','listening','Listening','Three introductions',
 instr('What does each speaker say about experience, expertise, and the project?','Which introduction do you prefer, and why?')+
 '<div id="x_l2"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:8px;">'+person(1,'talk-sue.mp3')+person(2,'talk-angela.mp3')+person(3,'talk-martin.mp3')+'</div>'
 +tbl+showdock("x_l2")+'</div>'))
# 4 three steps
STEPS=[('#2B5C7A','Before the meeting','Be proactive in informal introductions',['Approach people proactively and enthusiastically, and share useful information about yourself.','Ask questions to show you are open and curious.','Find common points to build the relationship.']),
       ('#2F7F86','During the meeting','Build trust in the formal round',['Volunteer to begin the introductions, to create a positive mood.','Give details about your role, expertise and experience.','Show commitment: say something positive about working with the team.']),
       ('#7A5A2F','After the meeting','Close positively',['Show interest in what people said.','Say goodbye to everyone. Offer support and say you are happy to meet again.'])]
S.append(slide('s-kit','grammar','Business skills','A great first impression in three steps',
 instr('A good first impression has three steps.','Open each step to see what to do.')+
 '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:6px;align-items:start;">'+''.join(f'<details class="tk-card" style="--c:{c}"><summary><span class="tk-n">{i+1}</span><span class="tk-t">{n}</span><span class="tk-h">Click to open</span></summary><ul>'+''.join(f'<li>{p}</li>' for p in ps)+'</ul></details>' for i,(c,n,d,ps) in enumerate(STEPS))+'</div>'))
# 5 classify phrases by step
chips=[('e','My current job is Head of Financial Controlling in the UK.','during'),('a','I really liked what you said about your approach to projects in Portugal.','after'),
       ('g','So do you both work in local finance teams?','before'),('f','If you need any help with tickets for the theatre, just let me know.','after'),
       ('c','I’m Sue, from the London office.','before'),('b','I’m happy to start the introductions.','during')]
bank=''.join(f'<button class="classify-chip" data-ans="{t}" onclick="classifyPick(this)">{x}</button>' for _,x,t in chips)
def col(t,h): return f'<div class="classify-col" data-target="{t}" onclick="classifyTarget(this)"><h4>{h}</h4></div>'
cols=col('before','Before the meeting')+col('during','During the meeting')+col('after','After the meeting')
S.append(slide('s-fl','grammar','Functional language','Which step is it?',
 instr('Which step does each of Sue’s phrases belong to?')+f'<div class="classify-bank" id="x_fl-bank">{bank}</div><div class="classify-cols" id="x_fl-cols" style="grid-template-columns:repeat(3,minmax(0,1fr));">{cols}</div>'+
 dock("checkClassifySlide('x_fl')","resetClassifySlide('x_fl')")))
# 6 say it with impact
SB=[('“OK. Angela from Porto.”',f'{H("I’m Angela,")} {H("from the Porto office.")}'),
    ('“Er, been in the company a short time.”',f'{H("I joined")} the company a few months ago.'),
    ('“And also finance, yes.”',f'{H("My background is in")} finance.'),
    ('“I agree. I think this is an important project.”',f'{H("I’m really delighted to be part of this team,")} and {H("I think we can achieve a lot.")}')]
S.append(slide('s-up','speaking','Speaking','Say it with impact',
 instr('Angela and Martin sounded weak in the formal round.','How could they say each line with more impact?')+
 '<div class="grid2" style="margin-top:8px;align-items:start;">'+''.join(f'<details class="dk-help sb-card"><summary>{qnum(i+1)} {s}</summary><p>{a}</p></details>' for i,(s,a) in enumerate(SB))+'</div>'))
# 7 own intro
PBK=[('#2B5C7A','Who you are',['I’m [name], from the [office].','I’m happy to start the introductions.']),
     ('#2F7F86','Experience',['I’ve worked in [industry] for [ten] years.','I joined [company] at the beginning of last year.','I used to work on …']),
     ('#7A5A2F','Role and expertise',['My current job is [job title].','I’m now responsible for …','My background is in …']),
     ('#7A4A6A','The team',['I’m really delighted to be part of this team.','I think we can achieve a lot.','If you need my help in any way, just let me know.'])]
def pb():
    cols=''.join(f'<div class="pb-c" style="--c:{c}"><div class="pb-h">{n}</div>'+''.join(f'<div class="pb-p">{p}</div>' for p in ps)+'</div>' for c,n,ps in PBK)
    return f'<div class="pb-wrap"><details class="pb"><summary>💬 Useful phrases</summary><div class="pb-body">{cols}</div></details></div>'
S.append(slide('s-plan','speaking','Speaking task','Your own introduction',
 instr('Think of a real team you work with, or a team you may join soon.','Introduce yourself to them in about 45 seconds, as you would in the first meeting.')+
 '<div class="grid2" style="margin-top:8px;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' Who you are<br>Your name and where you work</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' Your experience<br>How long, and what you did before</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' Your role and expertise<br>What you do now and what you know best</div></div>'
 '<div class="qcard"><div class="q">'+qnum(4)+' The team<br>Something positive, and an offer to help</div></div></div>'
 ))

PH={'s-up':['I’m [name], from the [office].','I joined [company] last year.','My background is in …','I’m really delighted to be part of this team.','I think we can achieve a lot.'],
    's-plan':['I’m [name], from the [office].','I’ve worked in [industry] for [ten] years.','My current job is [job title].','I’m now responsible for …','I’m really delighted to be part of this team.','If you need my help in any way, just let me know.']}
