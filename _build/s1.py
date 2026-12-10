from lib import *
S=[]
S.append('<div class="slide active" id="s1"></div>\n')
# 1 lead-in
S.append(slide('s-lead','leadin','Lead-in','Reaching an agreement',
 instr('Let’s talk about negotiating.','Share your ideas and experience.')+
 '<div class="grid2" style="margin-top:10px;">'+
 ''.join(f'<div class="qcard"><div class="q">{qnum(i+1)} {q}</div></div>' for i,q in enumerate([
  'Think about a time you reached an agreement with someone.<br>What happened?<br>Why were you successful?',
  'Now think about a time you did not reach an agreement.<br>What happened?<br>Why were you unsuccessful?',
  'Is it better to begin a negotiation with one specific goal, or with a range of possible options?',
  'Is it better to find out the other person’s view in advance, or to find it out during the negotiation?',
  'Is it better to plan everything in advance, or to just listen and react to what the other person says?']))+'</div>'))
# 2 vocab before listening
S.append(slide('s-pre','vocab','Vocabulary','Words you will hear',
 instr('Open each card to see the meaning.','Then use each word in a sentence about your own job.')+
 '<div class="grid3" style="margin-top:8px;">'+
 card('policy','<p>A plan or rule that a company decides to follow.</p><p><i>The company has a new policy of not letting employees check work emails after 8 p.m.</i></p>')+
 card('priority','<p>Something that is the most important to you.</p><p><i>That’s a key priority for me.</i></p>')+
 card('adapt','<p>To change what you do so that it fits a new situation.</p><p><i>You have to adapt to the new policy.</i></p>')+'</div>'))
# 3 listening version A
S.append(slide('s-l2a','listening','Listening','A negotiation: Version A',
 irow(['You will hear a manager and an employee talk about a new company policy.','Choose the best answer for each question.'],['negotiation-A.mp3'])+
 '<div id="x_l2a"><div class="grid3" style="margin-top:8px;">'+
 circ2('a1','What is Isabella unhappy about?','The new policy of not being able to access work emails after 8 p.m.',['The amount of work she has to do in the evenings','Having to travel to clients in other countries'],2,1)+
 circ2('a2','Who is the new policy for?','All employees',['Only the managers','Only the employees with children'],3,2)+
 circ2('a3','What is the new policy trying to prevent?','People working electronically after they leave the office and into the night',['Clients calling the company at night','Employees leaving the office too early'],1,3)+
 '</div></div>'+dock("checkCircSlide('x_l2a')","resetCircSlide('x_l2a')")))
# 4 version B
S.append(slide('s-l2b','listening','Listening','A negotiation: Version B',
 irow(['Now you will hear a different version of the conversation.','Choose the best answer for each question.'],['negotiation-B.mp3'])+
 '<div id="x_l2b"><div class="grid3" style="margin-top:8px;">'+
 circ2('b1','Why does Daniel need to communicate with clients in the evenings?','He has many clients in other continents',['He is on a business trip abroad','He wants to finish work early'],3,1)+
 circ2('b2','What is a priority for the company?','That the team has a good work–life balance',['That all employees work in the evenings','That clients can always reach the team'],1,2)+
 circ2('b3','What is a priority for Daniel?','To have dinner with his kids and put them to bed every day',['To work from the office until midnight','To change to a different job'],2,3)+
 '</div></div>'+dock("checkCircSlide('x_l2b')","resetCircSlide('x_l2b')")))
