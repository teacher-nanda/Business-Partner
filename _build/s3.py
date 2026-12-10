from lib import *
S=[]
# 10 game 1: al component
lines=['Ten screens at $2,000 each comes to $20,000. That is our standard price.','Because you are buying ten, I can give you 12 percent off.','That makes $17,600. What is your budget?','I’m sorry, I can’t go any lower than that.','What are your priorities? What matters most to you?','How about buying eight screens instead? Would that work?']
S.append(slide('s-game1','speaking','Speaking','Buying ten screens',
 instr('You want to buy ten interactive projection screens. Your budget is $15,000.','Reply to each line from the salesperson and try to reach a good agreement.')+
 help_('Firstly, tell me about …','What are your priorities?','How about if …? Would that work?','Yes, I suppose I can agree to that.','That sounds reasonable.')+'<div class="al-wrap"><div class="al-scene"><div class="al-e">🖥️</div><div class="al-t">Ten projection screens</div><div class="al-s">$2,000 each · Your budget: $15,000</div></div>'
 '<div class="al-qs" id="al-qs">'+''.join(f'<div class="alq" data-i="{i}"><span class="alq-n">{i+1}</span><span>{l}</span></div>' for i,l in enumerate(lines))+'</div></div>'
 '<div class="btn-row" style="justify-content:flex-start;"><button class="btn-check" onclick="alNext()" id="al-btn">&#9654; Salesperson’s next line</button><button class="btn-reset" onclick="alReset()">Start again</button></div>'
 ))
# 11 game 2 dice
S.append(slide('s-game2','speaking','Speaking','Negotiation dice',
 instr('Roll the dice to create a negotiation.','Tell me how it goes: establish the situation, explore their needs, make a suggestion, and reach an agreement.')+
 '<div class="dc-row"><div class="dc"><div class="dc-l">You are talking to</div><div class="dc-v" id="dd-0">?</div></div><div class="dc"><div class="dc-l">You want</div><div class="dc-v" id="dd-1">?</div></div><div class="dc"><div class="dc-l">Their concern</div><div class="dc-v" id="dd-2">?</div></div></div>'
 '<div class="btn-row" style="justify-content:flex-start;"><button class="btn-check" onclick="ddRoll()">🎲 Roll the dice</button></div>'
 +help_('First, let’s look at the facts.','What are your priorities?','How about if …? Would that work?','Yes, I think I can make that happen.')))
# 12 task
S.append(slide('s-task','speaking','Speaking task','Negotiation role play',
 instr('Choose one scenario.','Prepare your position as Role A and think about what Role B wants.','Then say the whole negotiation out loud, with both roles, until you reach an agreement.')+
 '<div class="grid2" style="margin-top:8px;">'
 '<div class="qcard"><div class="q"><b>Scenario 1 · A busy marketing team</b><br>A new website is being launched at the end of the month, and the team is very busy.<br><b>Role A:</b> You want to take three days off to go to a friend’s wedding abroad. This means your colleague will have to do overtime.<br><b>Role B:</b> You are the colleague who would have to do the overtime.</div></div>'
 '<div class="qcard"><div class="q"><b>Scenario 2 · Meeting-room screens</b><br><b>Role A:</b> You want to buy ten interactive projection screens for your company meeting rooms. They cost $2,000 each, but your budget is only $15,000.<br><b>Role B:</b> You are the salesperson. You can usually only give a maximum 12 percent discount on orders between five and ten units.</div></div></div>'
 +note('Afterwards, tell me what went well and what you could improve next time.',style='margin-top:12px;')))
# 13 rating
S.append(slide('s-rate','review','Checkpoint','How well can you do it?',
 instr('Think about the goal of this lesson:','to be aware of different negotiating strategies and use phrases for reaching agreement.','Give yourself a score from 0 (I need more practice) to 5 (I know this well).')+
 '<div class="rate-list"><div class="rate-row"><span class="rt">My score</span>'+''.join(f'<button onclick="ratePick(this)" style="min-width:56px;font-size:1.3rem;">{i}</button>' for i in range(6))+'</div></div>'))
# homework
S.append('<div class="slide" id="hw-cover"></div>\n')
d=[('a','Can we talk for a minute?'),('g','Sure. What’s up?'),('d','I’m not happy about the new charges for the staff car park. I have to drive to work, and I shouldn’t have to pay for parking.'),
   ('i','We need to accept the fact that maintaining the car park is a big expense for the company, but fewer than half of the staff use it.'),('c','But it’s always been free!'),
   ('h','I know. But that has to change. How do you feel about ride sharing with other drivers from your area?'),
   ('e','Well, maybe. But how could you imagine this working? Are there other drivers from my area? I don’t know any.'),
   ('f','How about if we try to find out? We could find out where all the drivers are based and organize a ride-sharing club. Would that work?'),
   ('b','Yes, that sounds reasonable. I suppose I can agree to that.')]
pos={k:i+1 for i,(k,_) in enumerate(d)}; txt=dict(d)
show=['e','c','i','b','f','d','h','g']
def line(k): return f'<button class="seq-line" data-pos="{pos[k]}" onclick="seqPick(this)"><span class="seq-n"></span><span>{txt[k]}</span></button>'
half=len(show)//2
S.append(slide('hw-1','hw','Homework','HW1 — Put the conversation in order',
 instr('Put this conversation about new charges for the staff car park in the correct order.')+
 '<div id="x_seq"><div class="seq-ex"><span class="example-badge">1</span><span>'+txt['a']+'</span></div><div class="grid2" style="margin-top:8px;"><div class="seq-col">'+''.join(line(k) for k in show[:half])+'</div><div class="seq-col">'+''.join(line(k) for k in show[half:])+'</div></div></div>'+
 dock("seqCheck('x_seq')","seqReset('x_seq')")))
items=[('You want to check the facts together before you talk about solutions.','First, let’s look at the facts.',['That sounds reasonable.','Yes, I think I can make that happen.'],2),
 ('You want to find out what matters most to the other person.','What are your priorities?',['Maybe this suggestion would work.','Yes, I suppose I can agree to that.'],1),
 ('You want to suggest a solution.','Maybe this suggestion would work.',['What are your priorities?','How could you imagine this working?'],3),
 ('You are happy with the offer and want to agree.','That sounds reasonable.',['Let me make sure I fully understand your perspective.','First, let’s look at the facts.'],2),
]
cards=''.join(circ2(f'h{i}',q,c,o,p,i+1) for i,(q,c,o,p) in enumerate(items))
S.append(slide('hw-2','hw','Homework','HW2 — Choose the best phrase',
 instr('What would you say in each situation? Choose the best phrase.')+'<div id="x_hw2" class="copt"><div class="grid2" style="margin-top:6px;">'+cards+'</div></div>'+dock("checkCircSlide('x_hw2')","resetCircSlide('x_hw2')")))
S.append(slide('hw-3','hw','Homework','HW3 — Write your own negotiation',
 instr('Think of something you would like to negotiate at work, such as a deadline, a budget, or time off.','Write a short conversation between you and the other person.')+
 '<div class="gb-box"><textarea style="width:100%;min-height:110px;font:inherit;font-size:1.1rem;padding:10px;border:1.5px solid #CFCFC4;border-radius:8px;" placeholder=""></textarea></div>'
 '<div class="gb-box"><h4>Check your writing</h4>'+''.join(f'<label style="display:block;margin:6px 0;font-size:1.1rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['I established the situation.','I asked about the other person’s priorities.','I made a suggestion.','We reached an agreement.'])+'</div>'))
prompt=('You are my English conversation partner. I am a B2 business English student. Let\u2019s practice a negotiation at work. Choose a realistic situation and play the other person. '
 'I want to practice a principled negotiation, so I will establish the situation, explore your values and needs, offer suggestions, and try to reach agreement. '
 'Ask one question at a time and wait for my answer. Do not correct me during the conversation. '
 'After about 10 messages, give me feedback with my mistakes, corrected sentences, and three better phrases for negotiating.')
S.append(slide('hw-4','hw','Homework','HW4 — Practice with AI',
 instr('Copy the prompt, paste it into an AI chat, and negotiate.','Then read the feedback carefully.')+
 f'<div class="gb-box"><div id="aip4" style="font-size:1.1rem;line-height:1.6;user-select:all;">{prompt.encode().decode("unicode_escape")}</div></div><div class="btn-row"><button class="btn-check" onclick="aiCopy(\'aip4\',this)">Copy prompt</button></div>'
 '<div class="gb-box"><h4>After the chat</h4>'+''.join(f'<label style="display:inline-block;margin:6px 28px 6px 0;font-size:1.1rem;"><input type="checkbox" style="width:20px;height:20px;vertical-align:middle;margin-right:10px;">{t}</label>' for t in ['I wrote down two mistakes the AI corrected.','I used at least three phrases from this lesson.'])+'</div>'))
