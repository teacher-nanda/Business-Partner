from lib import *
S=[]
S.append('<div class="slide" id="hw-cover"></div>\n')
d=[('a','So, my name’s Mike Foley and I’m based in the New York office.'),('b','I’ve been with the company now for around five years.'),('c','I’ve always worked in IT.'),
   ('d','In the past, I used to work on the service desk.'),('e','Since last year, I’ve been working far more internationally.'),('f','I have to travel quite a bit.'),
   ('g','I really enjoy it, but the job is quite stressful at times.'),('h','I’m really excited to be working on this project.'),('i','Just finally, if you need my help in any way, don’t hesitate to ask.')]
pos={k:i+1 for i,(k,_) in enumerate(d)}; txt=dict(d)
show=['g','d','i','b','f','h','c','e']
def line(k): return f'<button class="seq-line" data-pos="{pos[k]}" onclick="seqPick(this)"><span class="seq-n"></span><span>{txt[k]}</span></button>'
half=len(show)//2
S.append(slide('hw-1','hw','Homework','HW1 — Put the introduction in order',
 instr('Mike Foley introduces himself to a new project team.','Put his sentences in the correct order.')+
 '<div id="x_seq"><div class="seq-ex"><span>'+txt['a']+'</span></div><div class="grid2 seqg" style="margin-top:8px;"><div class="seq-col">'+''.join(line(k) for k in show[:half])+'</div><div class="seq-col">'+''.join(line(k) for k in show[half:])+'</div></div></div>'+
 dock("seqCheck('x_seq')","seqReset('x_seq')")))
items=[('A colleague also joined last year, like you.','Oh really? Me, too.',['I’m happy to start the introductions.','If you need any help, just let me know.'],2),
 ('The leader asks who wants to begin. You do.','I’m happy to start the introductions.',['So do you both work in local finance teams?','I really liked what you said about your approach.'],1),
 ('After the meeting, you praise an idea.','I really liked what you said about your approach.',['My current job is Head of Finance.','I’m really delighted to be part of this team.'],3),
 ('You end with something positive about the team.','I’m really delighted to be part of this team.',['I joined the company at the beginning of last year.','Oh really? Me, too.'],1)]
cards=''.join(circ2(f'h{i}',q,c,o,p,i+1) for i,(q,c,o,p) in enumerate(items))
S.append(slide('hw-2','hw','Homework','HW2 — Choose the best phrase',
 instr('What would you say in each situation? Choose the best phrase.')+'<div id="x_hw2" class="copt"><div class="grid2" style="margin-top:6px;">'+cards+'</div></div>'+dock("checkCircSlide('x_hw2')","resetCircSlide('x_hw2')")))
S.append(slide('hw-3','hw','Homework','HW3 — Write your introduction',
 instr('Write a personal introduction for a new project team, about eight sentences.','Include your role, your experience, and something positive about the team.')+
 '<div class="gb-box"><textarea style="width:100%;min-height:110px;font:inherit;font-size:1.1rem;padding:10px;border:1.5px solid #CFCFC4;border-radius:8px;" placeholder=""></textarea></div>'
 '<div class="gb-box"><h4>Check your writing</h4>'+''.join(f'<label style="display:block;margin:6px 0;font-size:1.1rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['I said who I am and where I work.','I gave details about my experience and expertise.','I said something positive about the team.','I offered my help.'])+'</div>'))
prompt=('You are my English conversation partner. I am a B2 business English student. Pretend we are two colleagues about to join a project meeting, and we have never met. Start with small talk, then ask me to introduce myself to the team. Ask one question at a time and do not correct me during the chat. After about 10 messages, give me feedback with my mistakes, corrected sentences, and three better phrases.')
S.append(slide('hw-4','hw','Homework','HW4 — Practice with AI',
 instr('Copy the prompt, paste it into an AI chat, and practice.','Then read the feedback carefully.')+
 f'<div class="gb-box"><div id="aip4" style="font-size:1.1rem;line-height:1.6;user-select:all;">{prompt}</div></div><div class="btn-row"><button class="btn-check" onclick="aiCopy(\'aip4\',this)">Copy prompt</button></div>'
 '<div class="gb-box"><h4>After the chat</h4>'+''.join(f'<label style="display:inline-block;margin:6px 28px 6px 0;font-size:1.1rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['I wrote down two mistakes the AI corrected.','I used at least three phrases from this lesson.'])+'</div>'))
