from lib import *
S=[]

PBK=[('#3E4A7A','Understand the situation',['Let me make sure I fully understand your perspective.','First, let’s look at the facts.']),
     ('#B07A26','Ask about needs',['What are your priorities?','How would you feel about …?']),
     ('#3A7C7A','Make a suggestion',['How about if …? Would that work?','I think the best thing would be to …']),
     ('#7A4A6A','Agree',['That sounds reasonable.','Yes, I think I can make that happen.'])]
def pb():
    cols=''.join(f'<div class="pb-c" style="--c:{c}"><div class="pb-h">{n}</div>'+''.join(f'<div class="pb-p">{p}</div>' for p in ps)+'</div>' for c,n,ps in PBK)
    return f'<div class="pb-wrap"><details class="pb"><summary>💬 Useful phrases</summary><div class="pb-body">{cols}</div></details></div>'
H=lambda t: f'<span class="hl">{t}</span>'
S.append('<div class="slide active" id="s1"></div>\n')
# 1 hook
S.append(slide('s-lead','leadin','Lead-in','Rules you did not choose',
 instr('Imagine this situation at your company.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:8px;align-items:stretch;">'
 '<div class="qcard" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;"><div style="font-size:6rem;line-height:1.1;">⏰</div><div class="q" style="justify-content:center;margin-top:12px;">Your company blocks work email after 8 p.m.<br>But many of your clients are in another time zone.</div></div>'
 '<div style="display:flex;flex-direction:column;gap:14px;justify-content:center;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' What would you do?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' Have you ever had to ask for something at work and hear “no”? What happened?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' What makes a negotiation end well for both people?</div></div></div></div>'))
# 2 listening: match clip to stage
stages=['Understand the situation','Ask about needs','Make a suggestion','Agree']
def srow(g,clip,ans,n):
    btns=''.join(f'<button class="circ-opt" data-correct="{stages[ans]}" data-group="{g}" onclick="circPick(this)">{s}</button>' for s in stages)
    return f'<div class="qcard lrow"><div class="q">{qnum(n)}<span class="audio-box" style="margin-left:10px;"><audio controls preload="none" src="audio/{clip}"></audio></span></div><div class="syl">{btns}</div></div>'
S.append(slide('s-l2','listening','Listening','A manager handles a request',
 instr('A manager meets an employee who is unhappy about the new email rule.','Listen to four short moments.','What is the manager doing each time?')+
 '<div id="x_l2" class="copt" style="margin-top:6px;">'+srow('c1','clip-k3.mp3',2,1)+srow('c2','clip-k1.mp3',0,2)+srow('c3','clip-k4.mp3',3,3)+srow('c4','clip-k2.mp3',1,4)+'</div>'+
 dock("checkCircSlide('x_l2')","resetCircSlide('x_l2')")))
# 3 toolkit
TK=[('#3E4A7A','Understand the situation',[f'{H("Let me make sure")} I fully understand your perspective.',f'{H("Firstly, tell me about")} how this situation affects you.',f'{H("First, let’s look at")} the facts.']),
    ('#B07A26','Ask about needs',[f'{H("What are your priorities?")}',f'{H("How could you imagine")} this working?',f'{H("How would you feel about")} having an extension?']),
    ('#3A7C7A','Make a suggestion',[f'{H("How about if")} we lift the blockage until 10 p.m.? {H("Would that work?")}',f'{H("I think the best thing would be to")} …',f'{H("Maybe this suggestion would work.")}']),
    ('#7A4A6A','Agree',[f'{H("That sounds reasonable.")}',f'{H("Yes, I think I can make that happen.")}',f'{H("Yes, I suppose I can agree to that.")}'])]
S.append(slide('s-kit','grammar','Functional language','Your negotiation toolkit',
 instr('Four moves help you reach an agreement.','Open each card to see the phrases.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:row;gap:8px 24px;margin-top:2px;align-items:start;">'+''.join(f'<details class="tk-card" style="--c:{c}"><summary><span class="tk-n">{i+1}</span><span class="tk-t">{n}</span><span class="tk-h">Click to open</span></summary><ul>'+''.join(f'<li>{p}</li>' for p in ps)+'</ul></details>' for i,(c,n,ps) in enumerate(TK))+'</div>'))
# 5 classify (stage sort)
chips=[('b','Yes, I think I can make that happen.','reach'),('e','Firstly, tell me about how this situation affects you.','est'),('a','How about if we lift the blockage until 10 p.m.?','offer'),
       ('d','Yes, I suppose I can agree to that.','reach'),('g','Let me make sure I fully understand your perspective.','est'),('c','What are your priorities?','explore')]
bank=''.join(f'<button class="classify-chip" data-ans="{t}" onclick="classifyPick(this)">{x}</button>' for _,x,t in chips)
def col(t,h): return f'<div class="classify-col" data-target="{t}" onclick="classifyTarget(this)"><h4>{h}</h4></div>'
cols=col('est','Understand the situation')+col('explore','Ask about needs')+col('offer','Make a suggestion')+col('reach','Agree')
S.append(slide('s-fl','grammar','Functional language','Which move is it?',
 instr('Which move does each phrase belong to?')+f'<div class="classify-bank" id="x_fl-bank">{bank}</div><div class="classify-cols" id="x_fl-cols" style="grid-template-columns:repeat(4,minmax(0,1fr));">{cols}</div>'+
 dock("checkClassifySlide('x_fl')","resetClassifySlide('x_fl')")))
# 6 say it better
SB=[("“You have to cover my shift on Friday.”",f'{H("Would it work for you if")} we swapped shifts on Friday?'),
    ("“Your price is too high. Lower it.”",f'{H("Let me make sure I fully understand")} your costs. {H("How about if")} we meet in the middle? {H("Would that work?")}'),
    ("“That plan will never work.”",f'{H("Let me make sure I fully understand your perspective.")} {H("Maybe this suggestion would work.")}'),
    ("“I need the report today. No excuses.”",f'{H("What are your priorities?")} {H("I think the best thing would be to")} send me the first part today.')]
S.append(slide('s-up','speaking','Speaking','Say it better',
 instr('These sentences sound too direct for a negotiation.','How could you say each one in a more collaborative way?')+
 '<div class="grid2" style="margin-top:8px;align-items:start;">'+''.join(f'<details class="dk-help sb-card"><summary>{qnum(i+1)} {s}</summary><p>{a}</p></details>' for i,(s,a) in enumerate(SB))+'</div>'
))
# 7 pronunciation
PH=[('That sounds reasonable.', [0, 2]), ('What are your priorities?', [0, 3]), ('You have to understand …', [1, 3]), ('I can agree to that.', [2, 4]), ('For some of us it’s necessary.', [1, 5]), ('Let me make sure.', [0, 3]), ('Let’s look at the facts.', [0, 3]), ('I think I can make that happen.', [1, 6])]
def prow(i,txt,st):
    ws=txt.split(' ')
    chips=''.join(f'<button class="sw" data-s="{1 if k in st else 0}" onclick="swPick(this)">{w}</button>' for k,w in enumerate(ws))
    return f'<div class="swrow">{qnum(i+1)}<button class="pplay" onclick="pPlay(\'audio/st{i+1}.mp3\',this)">▶</button><div class="swwords">{chips}</div></div>'
S.append(slide('s-pron','pron','Pronunciation','Stress in phrases',
 irow(['In many phrases, two words carry the stress, for example: You <span class="hl">WANTED</span> to <span class="hl">SEE</span> me?','Listen to each phrase and mark the two stressed words.'])+
 '<div id="x_st" class="swgrid">'+''.join(prow(i,x,s) for i,(x,s) in enumerate(PH))+'</div>'+dock("swCheck('x_st')","swReset('x_st')")))
# 8 solutions
CS=[('#3E4A7A','🚗','The company will start charging for parking next month.',f'{H("How about if")} we think of some other options before making a decision?'),
    ('#B07A26','🗓️','Weekly meetings take two hours and nobody finishes their work.',f'{H("Let’s try and look at")} this from another perspective.'),
    ('#3A7C7A','💻','Two teams need the same meeting room every Monday morning.',f'{H("How might we")} find a solution that works for us all?'),
    ('#7A4A6A','📦','A supplier wants to raise its prices by 10 percent.',f'{H("How can we identify")} a mutually satisfactory outcome?')]
S.append(slide('s-wo','speaking','Speaking','Finding solutions together',
 instr('Choose a workplace problem.','Start with the question shown, then keep looking for a solution that works for both sides.')+
 '<div class="grid2" style="margin-top:8px;gap:14px 24px;align-items:stretch;">'+''.join(f'<div class="cs-card" style="--c:{c}"><div class="cs-top"><span class="cs-n">{i+1}</span><span class="cs-e">{e}</span><span class="cs-p">{p}</span></div><div class="cs-q"><div class="cs-l">START WITH</div>{q}</div></div>' for i,(c,e,p,q) in enumerate(CS))+'</div>'))
# 9 game1
lines=[('I need three days off next month.','Understand the situation'),
       ('It is my sister’s wedding. But I know we are busy.','Ask about needs'),
       ('The deliveries are my main worry.','Make a suggestion'),
       ('I would have to ask my colleague first.','Make a suggestion'),
       ('She said yes! I can finish both deliveries first.','Agree'),
       ('Thank you! I will send you my plan by Friday.','Agree')]
S.append(slide('s-game1','speaking','Speaking','Time off before a busy week',
 instr('You are the manager. An employee asks you for three days off next month.','Read what your employee says,','then answer out loud with the move shown on the right.')+
 '<div class="al-wrap" style="align-items:flex-start;"><div style="display:flex;flex-direction:column;gap:12px;flex:none;width:320px;min-width:0;margin-right:30px;"><div class="al-scene"><div class="al-e">👔</div><div class="al-t">You are the manager</div><div class="al-s">Goal: a solution that<br>works for both sides</div></div>'
 '<div class="btn-row" style="justify-content:flex-start;margin:0;"><button class="btn-check" onclick="alNext()" id="al-btn">&#9654; Next line</button><button class="btn-reset" onclick="alReset()">Restart</button></div>'
 +'</div>'
 '<div style="flex:1;"><div class="colh"><span>Your employee says</span><span>You answer with</span></div><div class="al-qs" id="al-qs">'+''.join(f'<div class="alq" data-i="{i}"><span class="alq-n">{i+1}</span><span style="flex:1">{l}</span><span class="mv">{m}</span></div>' for i,(l,m) in enumerate(lines))+'</div></div></div>'))
# 10 dice
S.append(slide('s-game2','speaking','Speaking','Negotiation dice',
 instr('Roll the dice to create a negotiation.','Say the whole conversation out loud, with both people, using the four moves.')+
 '<div class="dc-row"><div class="dc"><div class="dc-l">You are talking to</div><div class="dc-v" id="dd-0">?</div></div><div class="dc"><div class="dc-l">You want</div><div class="dc-v" id="dd-1">?</div></div><div class="dc"><div class="dc-l">Their concern</div><div class="dc-v" id="dd-2">?</div></div></div>'
 '<div class="btn-row" style="justify-content:flex-start;"><button class="btn-check" onclick="ddRoll()">🎲 Roll the dice</button></div>'
 ))
# 11 own negotiation planner
S.append(slide('s-plan','speaking','Speaking task','Your own negotiation',
 instr('Choose something you really need to negotiate at work, such as a deadline, a budget, or more flexibility.','Plan each move in your head, then say the negotiation out loud.')+
 '<div class="grid2" style="margin-top:8px;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' Understand the situation<br>What are the facts?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' Ask about needs<br>What does the other person care about most?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' Make a suggestion<br>What can you offer?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(4)+' Agree<br>What would a good agreement sound like?</div></div></div>'
 ))

MOVES=['Let me make sure I fully understand your perspective.','What are your priorities?','How about if …? Would that work?','I think the best thing would be to …','That sounds reasonable.']
PH={'s-up':['Would it work for you if …?','Let me make sure I fully understand …','How about if we …?','What are your priorities?','I think the best thing would be to …'],
    's-wo':['How about if we …?','How might we …?','Let’s try and look at this from another perspective.','How can we identify a mutually satisfactory outcome?'],
    's-game1':MOVES,'s-game2':MOVES,'s-plan':MOVES}
