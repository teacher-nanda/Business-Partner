from lib import *
S=[]
S.append('<div class="slide" id="hw-cover"></div>\n')
def kw(q,n,show): return f'<div class="qcard" style="padding:6px 12px"><div class="q" style="margin-bottom:2px">{qnum(n)} {q}</div><textarea class="kw-in" rows="1" style="height:32px" data-show="{show}"></textarea></div>'
HW=[('A colleague is talking very fast and you missed a number.','Can we slow down a little? / Just to confirm, what’s the number?'),
    ('Two colleagues are talking at the same time. You have a point.','Sorry, can I just add something here?'),
    ('The discussion has moved away from the agenda.','I’d like to stick to the agenda. We can come back to that later.'),
    ('You want everyone to accept a plan before you end the topic.','So shall we try that? Do we all agree with the idea to …?')]
S.append(slide('hw-1','hw','Homework','HW1 — What would you say?',
 instr('Write what you would say in each situation.')+
 '<div id="x_h1" style="display:flex;flex-direction:column;gap:4px;margin-top:6px">'+''.join(kw(q,i+1,a) for i,(q,a) in enumerate(HW))+'</div>'+
 '<div class="btn-row check-dock"><button class="btn-check" onclick="kwShow(\'x_h1\')">Show answers</button><button class="btn-reset" onclick="kwReset(\'x_h1\')">Reset</button></div>'))
items=[('You want to add a point to what Paweł just said.','Just picking up on what Paweł said, why don’t we …?',['What do you think we should do?','Do we all agree with the idea to …?'],2),
 ('The group has heard three options. You want to close the topic.','Do we all agree with the idea to …?',['One option could be to …','If I can add to that, I think …'],1),
 ('You have no ideas yet and want the group’s input.','Any thoughts on that?',['So shall we try that?','I think the best option here is …'],3),
 ('You like two options and want to stay fair.','There are pros and cons of both options.',['Why don’t we let them try?','Do we all agree with the idea to …?'],2)]
cards=''.join(circ2(f'h{i}',q,c,o,p,i+1) for i,(q,c,o,p) in enumerate(items))
S.append(slide('hw-2','hw','Homework','HW2 — Choose the best phrase',
 instr('What would you say in each situation? Choose the best phrase.')+'<div id="x_hw2" class="copt"><div class="grid2" style="margin-top:6px;">'+cards+'</div></div>'+dock("checkCircSlide('x_hw2')","resetCircSlide('x_hw2')")))
def lk(u,t,d): return f'<div class="qcard" style="padding:8px 14px"><div class="q" style="flex-direction:column;align-items:flex-start;"><a href="{u}" target="_blank" rel="noopener" style="font-size:1.15rem;font-weight:700;color:#7A4A6A">{t}</a><span style="font-weight:400;font-size:1rem;display:block">{d}</span></div></div>'
S.append(slide('hw-3','hw','Homework','HW3 — Watch and react',
 instr('Watch the TED talk, then write your reaction.')+
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px;">'
 +lk('https://www.ted.com/talks/margaret_heffernan_dare_to_disagree','TED talk: Dare to disagree — Margaret Heffernan','Why the best teams do not agree all the time.')
 +lk('https://www.ted.com/ideas/9-common-sense-rules-for-getting-the-most-out-of-meetings/','TED Ideas: rules for meetings — Ray Dalio','Read the full list of nine rules.')+'</div>'
 '<div class="gb-box"><h4>Write about 5 sentences</h4><textarea style="width:100%;min-height:48px;font:inherit;font-size:1.1rem;padding:10px;border:1.5px solid #CFCFC4;border-radius:8px;"></textarea></div>'
 '<div class="gb-box"><h4>Include</h4>'+''.join(f'<label style="display:inline-block;margin:4px 26px 4px 0;font-size:1.05rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['One idea you agree with.','One idea you disagree with, politely.','One change for your next meeting.'])+'</div>'))
prompt=('You are my English conversation partner. I am a B2 business English student. Run a short work meeting with me: we must choose one new tool for our team. Speak naturally and let me interrupt you. Make me practice asking for ideas, adding to ideas, disagreeing politely, and checking agreement. Do not correct me during the meeting. At the end, give me three corrections.')
S.append(slide('hw-4','hw','Homework','HW4 — Practice with AI',
 instr('Copy the prompt, paste it into an AI chat, and practice.','Then read the feedback carefully.')+
 f'<div class="gb-box"><div id="aip4" style="font-size:1.1rem;line-height:1.6;user-select:all;">{prompt}</div></div><div class="btn-row"><button class="btn-check" onclick="aiCopy(\'aip4\',this)">Copy prompt</button></div>'
 '<div class="gb-box"><h4>After the chat</h4>'+''.join(f'<label style="display:inline-block;margin:6px 28px 6px 0;font-size:1.1rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['I wrote down two mistakes the AI corrected.','I used phrases from three different jobs.'])+'</div>'))
