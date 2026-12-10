from lib import *
S=[]
# 5 A / B / Both
st=[('Explains why the system was introduced.','Both'),('Focuses more on the new company policy.','Version A'),('Focuses more on the individual’s needs.','Version B'),
    ('Gives examples of how the new company policy doesn’t work for them.','Both'),('Tells the other person what to do to adapt to the new policy.','Version A'),
    ('Suggests working together on a solution.','Version A'),('Suggests reviewing their agreement on a regular basis.','Version B')]
ordr=[['Version A','Version B','Both'],['Both','Version A','Version B'],['Version B','Both','Version A'],['Version A','Both','Version B'],['Both','Version B','Version A'],['Version B','Version A','Both'],['Version A','Version B','Both']]
cards=''.join(lrow(f'ab{i}',t,ordr[i],ordr[i].index(a)+1,i+1) for i,(t,a) in enumerate(st))
S.append(slide('s-l2c','listening','Listening','Who does what?',
 irow(['Listen to both versions again.','Does the speaker do each thing in Version A, Version B, or both?'],['negotiation-A.mp3','negotiation-B.mp3'])+
 f'<div id="x_l2c"><div style="margin-top:6px;">{cards}</div></div>'+dock("checkCircSlide('x_l2c')","resetCircSlide('x_l2c')")))
# 6 two strategies
S.append(slide('s-strat','reading','Two strategies','Positional or principled?',
 instr('Open each card and read the definition.','Then decide which approach each version used.')+
 '<div class="grid2" style="margin-top:6px;">'+
 card('Positional negotiation','<p>A strategy in which you have a particular idea, interest or position, and look for ways in which you and the other person can agree, with each of you getting some of the things you want.</p><p>You focus on what is best for you, and try to achieve the result you want.</p>')+
 card('Principled negotiation','<p>A strategy in which you look for common interests, consider the needs and values of others, and focus on getting a result that is good for both of you and on keeping and improving your relationship with the other person.</p>')+
 '</div><div id="x_strat"><div style="margin-top:10px;">'+
 lrow('st1','Version A was a ___ negotiation.',['Positional','Principled'],1,1)+
 lrow('st2','Version B was a ___ negotiation.',['Principled','Positional'],1,2)+
 '</div></div>'+dock("checkCircSlide('x_strat')","resetCircSlide('x_strat')")+
 note('Which approach was more successful?','Why?',style='margin-top:10px;')))
# 7 functional language classify
chips=[('b','Yes, I think I can make that happen.','reach'),('e','Firstly, tell me about how this situation affects you.','est'),('a','How about if we lift the blockage until 10 p.m.? Would that work?','offer'),
       ('f','What are your priorities?','explore'),('d','Yes, I suppose I can agree to that.','reach'),('g','Let me make sure I fully understand your perspective.','est'),('c','How would you feel about having an extension?','explore')]
bank=''.join(f'<button class="classify-chip" data-ans="{t}" onclick="classifyPick(this)">{x}</button>' for _,x,t in chips)
def col(t,h,given): return f'<div class="classify-col" data-target="{t}" onclick="classifyTarget(this)"><h4>{h}</h4>'+''+'</div>'
cols=(col('est','Establish the situation',['First, let’s look at the facts.','We need to accept the fact that some job losses are inevitable.'])+
      col('explore','Explore the other person’s values and needs',['How could you imagine this working?'])+
      col('offer','Offer suggestions',['I think the best thing would be to introduce the changes gradually.','Maybe this suggestion would work. What about sharing the costs?'])+
      col('reach','Reach agreement',['That sounds reasonable.']))
S.append(slide('s-fl','grammar','Functional language','Reaching agreement in a negotiation',
 instr('These phrases come from the two negotiations.','Which stage of a negotiation does each phrase belong to?')+
 f'<div class="classify-bank" id="x_fl-bank">{bank}</div><div class="classify-cols" id="x_fl-cols" style="grid-template-columns:repeat(4,minmax(0,1fr));">{cols}</div>'+
 dock("checkClassifySlide('x_fl')","resetClassifySlide('x_fl')")))
S.append(slide('s-fl2','grammar','Functional language','Phrases for each stage',
 instr('Open each card to see the phrases for that stage.','Which ones could you use in your own job?')+
 '<div class="grid2" style="margin-top:8px;">'+
 card('Establish the situation','<p>First, let’s look at the facts.</p><p>We need to accept the fact that some job losses are inevitable.</p><p>Firstly, tell me about how this situation affects you.</p><p>Let me make sure I fully understand your perspective.</p>')+
 card('Explore the other person’s values and needs','<p>How could you imagine this working?</p><p>How would you feel about having an extension?</p><p>What are your priorities?</p>')+
 card('Offer suggestions','<p>I think the best thing would be to introduce the changes gradually.</p><p>Maybe this suggestion would work. What about sharing the costs?</p><p>How about if we lift the blockage until 10 p.m.? Would that work?</p>')+
 card('Reach agreement','<p>That sounds reasonable.</p><p>Yes, I think I can make that happen.</p><p>Yes, I suppose I can agree to that.</p>')+'</div>'))
# 8 word order
c1=wo(1,['How about','if we think','of some','other options','before making','a decision?'],'',True)
w=[wo(2,['this','try and look','from','another','perspective.','at','Let\'s'],'Let\'s try and look at this from another perspective.'),
   wo(3,['to approach','there','this situation?','is','another way'],'Is there another way to approach this situation?'),
   wo(3,['solution','for us','how','find a','we','all?','might','that works'],'How might we find a solution that works for us all?'),
   wo(4,['mutually','can','outcome?','how','a','we','identify','satisfactory'],'How can we identify a mutually satisfactory outcome?'),
   wo(5,['of?','aren\'t','thinking','what','we'],'What aren\'t we thinking of?')]
S.append(slide('s-wo','grammar','Functional language','Finding solutions together',
 instr('Put the words in the correct order to make sentences for finding solutions during a negotiation.')+
 f'<div class="compact" id="x_wo">{c1}{w[0]}{w[2]}{w[3]}</div>'+
 dock("checkWO('x_wo')","resetWO('x_wo')")))
# 9 pronunciation
ph=['That sounds reasonable.','What are your priorities?','You have to understand …','I can agree to that.','For some of us it’s necessary.','Let me make sure.','Let’s look at the facts.','I think I can make that happen.']
S.append(slide('s-pron','pron','Pronunciation','Stress in phrases',
 irow(['Some phrases have a characteristic stress pattern, for example: You <b>WANTED</b> to <b>SEE</b> me?','Listen. Which two words are stressed in each phrase?','Then listen again and repeat.'],['stress-phrases.mp3'])+
 '<div class="grid2">'+''.join(f'<div class="qcard"><div class="q">{qnum(i+1)} {p}</div></div>' for i,p in enumerate(ph))+'</div>'))
