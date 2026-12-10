from lib import *
S=[]
H=lambda t: f'<span class="hl">{t}</span>'
S.append('<div class="slide active" id="s1"></div>\n')
def kw(q,n,show,rows=2,h=56): return f'<div class="qcard" style="padding:4px 12px"><div class="q" style="margin-bottom:2px">{qnum(n)} {q}</div><textarea class="kw-in" rows="{rows}" style="height:{h}px" data-show="{show}"></textarea></div>'
def showdock(i): return f'<div class="btn-row check-dock"><button class="btn-check" onclick="kwShow(\'{i}\')">Show answers</button><button class="btn-reset" onclick="kwReset(\'{i}\')">Reset</button></div>'
def vid(f,w='100%'): return f'<video controls preload="metadata" playsinline src="video/{f}" style="width:{w};border-radius:10px;background:#000;display:block"></video>'
def vslide(id,label,title,ins,f,qs,gid):
    body=instr(' '.join(ins))+f'<div id="{gid}"><div style="display:grid;grid-template-columns:500px 1fr;gap:24px;margin-top:6px;align-items:start;"><div>{vid(f)}</div><div style="display:flex;flex-direction:column;gap:4px;">'+''.join(kw(q,i+1,a,1,34) for i,(q,a) in enumerate(qs))+'</div></div>'+showdock(gid)+'</div>'
    return slide(id,'listening',label,title,body)
# 1 lead-in
S.append(slide('s-lead','leadin','Lead-in','Meetings in English',
 instr('Think about meetings you attend in English.')+
 '<div style="display:grid;grid-template-columns:1fr 1.5fr;gap:20px;margin-top:8px;align-items:stretch;">'
 '<div class="qcard" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;"><div style="font-size:6rem;line-height:1.1;">🎧</div><div class="q" style="justify-content:center;margin-top:12px;">Fast speech, overlapping voices, a decision to reach</div></div>'
 '<div style="display:flex;flex-direction:column;gap:14px;justify-content:center;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' When did you last lose the thread in a meeting in English? What did you do?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' Which is harder for you: interrupting politely or disagreeing? Why?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' What do you wish you could say in your meetings, but usually keep to yourself?</div></div></div></div>'))
# 2 case
def who(e,n,r,c): return f'<div class="qcard" style="border-top:5px solid {c};display:flex;gap:12px;align-items:center;padding:8px 14px;"><div style="font-size:2.4rem">{e}</div><div class="q" style="margin:0"><b>{n}</b><br><span style="font-weight:400">{r}</span></div></div>'
S.append(slide('s-case','reading','The case','Where should we produce?',
 instr('Read the situation before you watch the meeting.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:6px;align-items:start;">'
 '<div style="display:flex;flex-direction:column;gap:8px;">'
 +who('👩‍💼','Emma','Finance and quality adviser','#2B5C7A')
 +who('🧑‍💼','Claudio','Emma’s colleague and coach','#2F7F86')
 +who('🧔','Sanjit','Partner at EN-Tek','#7A5A2F')
 +who('👨‍💻','Paweł','Sanjit’s colleague at EN-Tek','#7A4A6A')+'</div>'
 '<div style="display:flex;flex-direction:column;gap:14px;">'
 '<div class="gram-note" style="margin:0;">Two companies are launching a product together. An auditor has just reported that the factories in Bangladesh are too weak. Emma believes production should move to China. Sanjit trusts his local producers. Today Emma must give both teams her recommendation.</div>'
 '<div class="qcard"><div class="q">'+qnum(1)+' How do you think the meeting will go?</div></div></div></div>'))
# 3-7 videos
S.append(vslide('s-v1','Video 1','A direct reply',('Sanjit asks about coaching the local team.','Watch and answer.'),'l2-polite-vs-blunt.mp4',[
 ('How does Sanjit start his suggestion?','He says “I was wondering, however …” and asks a question about coaching the people who work locally.'),
 ('What does Paweł say before he adds his point?','“If I can add to that, …”'),
 ('How does Emma answer? Is it softened?','She says “I don’t think that makes sense” because it adds time, money and risk. She does not soften it.'),
 ('How does Sanjit react?','He says “OK … I understand”, but he explains the vision. He is not convinced.')],'x_v1'))
# audio: team cultures (classify)
cch=[('Roles overlap.','b'),('Each person has a clear role.','a'),('One leader decides, which is faster.','a'),
     ('People share ideas and decide together.','b'),('Everyone shares leadership.','b'),('People give expert recommendations.','a')]
cbank=''.join(f'<button class="classify-chip" data-ans="{t}" onclick="classifyPick(this)">{x}</button>' for x,t in cch)
def ccol(t,h): return f'<div class="classify-col" data-target="{t}" onclick="classifyTarget(this)"><h4>{h}</h4></div>'
S.append(slide('s-aud','listening','Listening','Two team cultures',
 '<div class="irow">'+instr('A consultant describes two ways of working in a team.','Listen and sort what she says.')+'<div class="ins-audio"><div class="audio-box"><audio controls preload="none" src="audio/team-cultures.mp3"></audio></div></div></div>'
 +f'<div class="classify-bank" id="x_au-bank">{cbank}</div><div class="classify-cols" id="x_au-cols" style="grid-template-columns:repeat(2,minmax(0,1fr));">'+ccol('a','Culture A')+ccol('b','Culture B')+'</div>'
 +dock("checkClassifySlide('x_au')","resetClassifySlide('x_au')")))
def vgrid(f,right,gid,dk):
    return f'<div id="{gid}"><div style="display:grid;grid-template-columns:500px 1fr;gap:24px;margin-top:6px;align-items:start;"><div>{vid(f)}</div><div>{right}</div></div>{dk}</div>'
# v2 circ
cq=[('What does Sanjit say to interrupt Emma?','“Sorry to interrupt, Emma, but …”',['“Excuse me, a question first?”','“Please let me finish.”'],1),
    ('What reason does he give?','He trusts the local producers.',['China is too expensive.','He wants to delay.'],3),
]
S.append(slide('s-v2','listening','Video 2','A polite interruption',
 instr('Emma is speaking. Watch what Sanjit does.')+vgrid('l2-interrupt.mp4','<div id="x_c2" class="copt">'+''.join(circ2(f'c{i}',q,c,o,p,i+1,row=(i==1)) for i,(q,c,o,p) in enumerate(cq))+'</div>','x_v2',dock("checkCircSlide('x_c2')","resetCircSlide('x_c2')"))))
# v3 gap-fill
def gp(rx,w=110): return f'<input type="text" class="kw-in gap" data-kw="{rx}" style="width:{w}px;display:inline-block;margin:0 4px;vertical-align:middle;height:32px;padding:0 8px">'
gl=[('We all want the '+gp('^same$')+' thing here: efficient production, good product '+gp('^quality$')+', a successful '+gp('^project$')+'.'),
    ('There are pros and '+gp('^cons$')+' of both locations. I’m sure you’ll '+gp('^agree$')+'.'),
    ('All of which makes this decision a '+gp('^complex$')+' one for everyone here.')]
rows=''.join(f'<div class="qcard" style="padding:6px 12px;font-size:1.1rem;line-height:1.7">{qnum(i+1)} {t}</div>' for i,t in enumerate(gl))
S.append(slide('s-v3','listening','Video 3','Finding common ground',
 instr('Emma answers Sanjit calmly this time. Complete what she says.')+vgrid('l2-common-ground.mp4','<div style="display:flex;flex-direction:column;gap:6px">'+rows+'</div>','x_v3',dock("kwCheck('x_v3')","kwReset('x_v3')"))))
# 8 classify
chips=[('b','Why don’t we …?','b'),('e','Do we all agree with …?','e'),('a','What do you think we should do?','a'),
 ('d','If I can add to that, I think …','d'),('c','I don’t think it makes sense to …','c'),('b2','One option could be to …','b'),
 ('a2','What’s the best way to …?','a'),('c2','There are pros and cons of both.','c'),('e2','So shall we try that?','e'),('d2','Just picking up on what Paweł said, …','d')]
bank=''.join(f'<button class="classify-chip" data-ans="{t}" onclick="classifyPick(this)">{x}</button>' for _,x,t in chips)
def col(t,h): return f'<div class="classify-col" data-target="{t}" onclick="classifyTarget(this)"><h4>{h}</h4></div>'
cols=col('a','Requesting ideas')+col('b','Contributing ideas')+col('c','Responding to ideas')+col('d','Developing ideas')+col('e','Moving to a decision')
S.append(slide('s-fl','grammar','Functional language','Exchanging ideas',
 instr('Which job does each phrase from the meeting do?')+f'<div class="classify-bank" id="x_fl-bank">{bank}</div><div class="classify-cols" id="x_fl-cols" style="grid-template-columns:repeat(5,minmax(0,1fr));">{cols}</div>'+
 dock("checkClassifySlide('x_fl')","resetClassifySlide('x_fl')")))
SQ=[('a','Let them do a small production run.',2),('b','Do the same with the team in China.',3),('c','Check the results and decide.',4)]
def sl(t,p): return f'<button class="seq-line" data-pos="{p}" onclick="seqPick(this)"><span class="seq-n"></span><span>{t}</span></button>'
sqh='<div class="seq-ex"><span>Give the local team a chance to prove themselves.</span></div><div style="margin-top:8px">'+sl(SQ[2][1],4)+sl(SQ[0][1],2)+sl(SQ[1][1],3)+'</div>'
S.append(slide('s-v4','listening','Video 4','Building on an idea',
 instr('Sanjit builds on Paweł’s idea. Put his plan in order.')+vgrid('l2-proposal.mp4','<div id="x_seq4">'+sqh+'</div>','x_v4',dock("seqCheck('x_seq4')","seqReset('x_seq4')"))))
dq=[('How does Emma check that everyone accepts the plan?','“Do we all agree with the idea …?”',['“Who disagrees?”','“I decide for everyone.”'],3),
    ('Which word shows she accepts Sanjit’s proposal?','“Sounds fair.”',['“Impossible.”','“Later.”'],1)]
S.append(slide('s-v5','listening','Video 5','Reaching the decision',
 instr('Emma closes the discussion. Watch and choose.')+vgrid('l2-decision.mp4','<div id="x_c5" class="copt">'+''.join(circ2(f'd{i}',q,c,o,p,i+1,row=(i==1)) for i,(q,c,o,p) in enumerate(dq))+'</div>','x_v5',dock("checkCircSlide('x_c5')","resetCircSlide('x_c5')"))))
# 9 moves
MV=[('#2B5C7A','Slow it down',['Can we slow down a little?','Could you just go over that idea again?']),
    ('#2F7F86','Check you understood',['Just to confirm, what’s the target amount?','Could you just go over that idea again?']),
    ('#7A5A2F','Step in',['Can I stop you for a second?','Sorry, can I just add something here?']),
    ('#7A4A6A','Keep it on track',['We can come back to that later.','I’d like to stick to the agenda.','Let her finish the point she is trying to make, please.'])]
S.append(slide('s-moves','grammar','Business skills','When you lose the thread',
 instr('Four moves keep you in the meeting.','Open a move to see the phrases.')+
 '<div class="grid2" style="margin-top:8px;align-items:start;">'+''.join(f'<details class="tk-card" style="--c:{c}"><summary><span class="tk-n">{i+1}</span><span class="tk-t">{n}</span><span class="tk-h">Click to open</span></summary><ul>'+''.join(f'<li>{p}</li>' for p in ps)+'</ul></details>' for i,(c,n,ps) in enumerate(MV))+'</div>'))
# 10-11 reading
TXT=('<p>Ray Dalio, who built a huge investment firm, wrote down his rules for meetings. Here are six of them.</p>'
 '<p><b>One leader.</b> Every meeting needs one person who is responsible for its goal and decides how to reach it.</p>'
 '<p><b>Right format.</b> Decide first: is this an open debate, or just information? Invite people accordingly.</p>'
 '<p><b>No drifting.</b> Do not jump between topics without finishing any of them.</p>'
 '<p><b>The two-minute rule.</b> Let each person speak for two minutes without interruption, so good thinking is not lost.</p>'
 '<p><b>Watch the fast talkers.</b> Some people rush their points past everyone. Slow them down and ask questions until you really understand.</p>'
 '<p><b>Finish properly.</b> Close each topic with the conclusion. Record decisions and tasks, with an owner and a due date, and name someone to take notes.</p>'
 '<p class="src">Based on Ray Dalio’s rules, published on TED Ideas.</p>')
S.append(slide('s-read1','reading','Reading','Rules for a meeting that works',
 instr('Read the rules quickly.','Which two would help most in your own meetings? Why?')+'<div class="gb-box rd-box" style="max-height:470px;overflow:auto;font-size:1.1rem;line-height:1.45;column-count:2;column-gap:36px;">'+TXT+'</div>'))
S.append(slide('s-read2','reading','Reading','Rules for a meeting that works',
 instr('Answer the questions about the text.')+
 '<div id="x_r2"><div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:6px;align-items:start;"><div style="display:flex;flex-direction:column;gap:4px;">'
 +kw('Who decides how a meeting is run?',1,'One leader, who is responsible for the goal of the meeting.',1,34)
 +kw('What is the two-minute rule?',2,'Each person speaks for two minutes without being interrupted.',1,34)
 +kw('What should you do with fast talkers?',3,'Slow them down and ask questions until you understand.',1,34)
 +kw('What should you record at the end?',4,'The conclusions, decisions and tasks, each with an owner and a due date.',1,34)
 +'</div><div class="gb-box rd-box" style="max-height:300px;overflow:auto;font-size:1rem;line-height:1.4;margin:0;">'+TXT+'</div></div>'+showdock('x_r2')+'</div>'))
# 12 game 1
SIT=['Your team must choose a new project tool.','A colleague is presenting numbers very fast.','The meeting is running 15 minutes over.','Your manager wants to cancel your project.','Two colleagues are talking at the same time.','You think the deadline is unrealistic.','A client complaint has just arrived.','Everyone is silent after a question.']
MOVE=['Ask them to slow down.','Interrupt politely.','Confirm what you understood.','Disagree politely.','Add to someone’s idea.','Suggest an option.','Check that everyone agrees.','Bring the group back to the agenda.']
S.append(slide('s-g1','speaking','Speaking game','Spin the meeting',
 instr('Spin to get a situation and a move.','Say what you would say, in two or three sentences.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:10px;">'
 '<div class="qcard" style="min-height:130px;border-top:5px solid #2B5C7A;"><div class="q" style="flex-direction:column;align-items:flex-start;"><span style="font-size:.85rem;letter-spacing:.1em;color:#2B5C7A;font-weight:700">SITUATION</span><span id="g1s" style="font-size:1.35rem;margin-top:6px">Press Spin</span></div></div>'
 '<div class="qcard" style="min-height:130px;border-top:5px solid #7A4A6A;"><div class="q" style="flex-direction:column;align-items:flex-start;"><span style="font-size:.85rem;letter-spacing:.1em;color:#7A4A6A;font-weight:700">YOUR MOVE</span><span id="g1m" style="font-size:1.35rem;margin-top:6px">Press Spin</span></div></div></div>'
 '<div class="btn-row" style="margin-top:14px"><button class="btn-check" onclick="g1Roll()">🎲 Spin</button><span id="g1n" style="margin-left:16px;font-size:1.1rem;color:#5B6070"></span></div>'))
# 13 game 2
D=[('The new guy in my team keeps missing deadlines. I’m the only one who has noticed.'),('I’ve been asked to go on a research trip. It’s a great opportunity, but it’s when I’m supposed to be visiting my parents in Australia.')]
trk=''.join(f'<button class="trk" onclick="this.classList.toggle(\'on\')">{t}</button>' for t in ['Requested ideas','Contributed an idea','Responded to an idea','Developed an idea','Moved to a decision'])
S.append(slide('s-g2','speaking','Speaking game','Reach a decision',
 instr('You lead the discussion and I give ideas.','Ask for ideas, respond, build on them, and end with a decision.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:8px;">'
 +''.join(f'<details class="dk-help sb-card"><summary>{qnum(i+1)} Situation {i+1}</summary><p>“{d}”</p></details>' for i,d in enumerate(D))+'</div>'
 '<div class="gram-note" style="margin-top:12px;"><b>Score yourself.</b> Tap each job you did during the discussion.</div>'
 '<div class="trkrow">'+trk+'</div>'))
# 14 own meeting
S.append(slide('s-plan','speaking','Speaking task','Your next meeting',
 instr('Think about a real meeting you will attend soon.')+
 '<div class="grid2" style="margin-top:8px;">'
 '<div class="qcard"><div class="q">'+qnum(1)+' The meeting<br>Who will be there, and what must be decided?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(2)+' Your idea<br>What will you suggest, and how will you introduce it?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(3)+' The risk<br>Who might disagree, and how will you reply?</div></div>'
 '<div class="qcard"><div class="q">'+qnum(4)+' The thread<br>What will you say if you lose the thread?</div></div></div>'))
# phrase teaching cards
PC=[('#2B5C7A','Requesting ideas',['Any thoughts on that?','What do you think we should do?','What’s the best way to handle this?']),
    ('#2F7F86','Contributing ideas',['I think the best option here is to …','Why don’t we let my local guys try …?','One option could be to create a clearer set of requirements.']),
    ('#7A5A2F','Responding to ideas',['There are pros and cons of both approaches.','If we do that, then it will lead to higher standards.','I think it makes sense to … / I don’t think it makes sense to …']),
    ('#7A4A6A','Developing ideas',['If I can add to that, I think …','Just picking up on what Paweł said, why don’t we …?']),
    ('#3E5C8A','Moving to a decision',['So shall we try that?','Do we all agree with the idea to run two pilots?'])]
S.append(slide('s-ph','grammar','Functional language','Phrases that move a meeting',
 instr('These phrases came from the meeting you just watched.','Open a group to see the phrases.')+
 '<div style="display:flex;flex-direction:column;gap:6px;margin-top:6px;">'+''.join(f'<details class="tk-card" style="--c:{c};padding:6px 16px!important"><summary><span class="tk-n">{i+1}</span><span class="tk-t">{n}</span><span class="tk-h">Click to open</span></summary><ul>'+''.join(f'<li>{p}</li>' for p in ps)+'</ul></details>' for i,(c,n,ps) in enumerate(PC))+'</div>'))
# dialogue gap-fill (book)
def gp2(rx,n): return f'<input type="text" class="kw-in gap" data-kw="{rx}" style="width:230px;display:inline-block;margin:2px 4px;vertical-align:middle;height:32px;padding:0 10px" placeholder="{n}">'
DL=[('Manuela','Tom, how are sales?'),('Tom','Not good. We’re around 25 percent down on target.'),
 ('Manuela','So, we need to increase sales. '+gp2('what do you think we should do',1)+'? Jack?'),
 ('Jack',gp2('why don.?t we',2)+' organize a special promotion? Customers like discounts.'),
 ('Tom','I’m not sure. '+gp2('if we do that,? then',3)+' we’ll damage our margin. I prefer to cut staff.'),
 ('Hugo',gp2('just picking up on what',4)+' Tom said about margins, why not talk to our suppliers and ask for a special discount?'),
 ('Manuela','Good idea. OK, '+gp2('so shall we try',5)+' that first? Jack, could you look into it more?')]
drows=''.join(f'<div style="display:flex;gap:12px;align-items:center;font-size:1.1rem;line-height:1.3;"><b style="flex:none;width:100px">{a}:</b><div>{t}</div></div>' for a,t in DL)
S.append(slide('s-dlg','grammar','Practice','The sales meeting',
 instr('Complete the sales meeting with phrases for exchanging ideas.')+'<div id="x_dlg" class="gb-box" style="margin-top:6px">'+drows+'</div>'+dock("kwCheck('x_dlg')","kwReset('x_dlg')")))
# blunt -> polite
BL=[('“You’re talking too fast.”','Can we slow down a little?'),('“Wait. I want to say something.”','Sorry, can I just add something here?'),('“Say that again.”','Could you just go over that idea again?'),('“That’s not what this meeting is about.”','I’d like to stick to the agenda. We can come back to that later.')]
S.append(slide('s-bl','speaking','Speaking','Make it sound professional',
 instr('These lines sound too blunt for a meeting.','What could you say instead?')+
 '<div class="grid2" style="margin-top:8px;align-items:start;">'+''.join(f'<details class="dk-help sb-card"><summary>{qnum(i+1)} {a}</summary><p>{H(b)}</p></details>' for i,(a,b) in enumerate(BL))+'</div>'))
# reorder
import re
keep=['s1','s-lead','s-case','s-v1','s-v2','s-v3','s-ph','s-fl','s-dlg','s-bl','s-moves','s-g1','s-g2','s-plan']
def _id(x): return re.search(r'id="([^"]+)"',x).group(1)
_m={_id(x):x for x in S}
S=[_m[k] for k in keep]
PH={'s-g1':['Can we slow down a little?','Sorry to interrupt, but …','Just to confirm, …','I’m not sure that makes sense because …','Just picking up on what [name] said, …','Do we all agree with the idea to …?'],
 's-g2':['What do you think we should do?','Any thoughts on that?','Why don’t we …?','One option could be to …','If we do that, then it will …','So shall we try that?','Do we all agree with the idea to …?'],
 's-plan':['I’d like to suggest …','Sorry, can I just add something here?','Just to confirm, …','We can come back to that later.','So shall we try that?']}
