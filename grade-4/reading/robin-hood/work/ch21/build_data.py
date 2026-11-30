#!/usr/bin/env python3
import os
import json
from pathlib import Path
W=Path(__file__).resolve().parent
CH=W.parent.parent/'ch21-met-his-death'
sections={'a':'Life away from Sherwood','b':'Back to the greenwood','c':'Seeking help','d':'The faint horn call','e':'The last arrow'}
# sec, page, slug, caption, verbatim Reader, scene
rows=[
('a',261,'royal-archers','Robin’s men serve King Richard as Royal Archers.','Robin Hood and his men, now the Royal Archers, went with King Richard the Lion Hearted through England settling private disputes that had arisen while the King was gone to the Holy Land.','{ROBIN} and {PRINCE_RICHARD} (now King Richard, wearing fine royal robes instead of tournament mail) quietly confer outdoors; peaceful English countryside.'),
('a',261,'countess','Robin brings his Countess to London.','Then the King proceeded amid great pomp and rejoicing to the palace at London, and Robin, the new Earl of Huntingdon, brought his Countess there, where she became one of the finest ladies of the court.','{ROBIN} and {MARIAN} walk inside a medieval London palace hall.'),
('a','261-262','two-bands','Half the archers stay in London; half guard Sherwood.','The Royal Archers were now divided into two bands; one half of them remained in London, while the other half returned to Sherwood to guard the King’s preserves.','A small group of {OUTLAWS} walking among {SHERWOOD}; no London visible.'),
('a',262,'longing','Robin longs for the greenwood and his yeomen.','He longed for the fresh air of the greenwood and the merry society of his yeomen.','{ROBIN} alone gazes wistfully out a London palace window; no imaginary forest outside.'),
('a',262,'bowstring','Watching lads practise, Robin worries about his skill.','Woe is me! I fear my hand is fast losing its old skill at the bowstring!','{ROBIN} watches two lads with longbows at archery practice in a palace courtyard.'),
('a',262,'foreign-lands','Robin gets leave to travel abroad with Marian.','Finally he asked leave to travel in foreign lands, and this was granted to him. He took Maid Marian with him, and together they went through many strange countries.','{ROBIN} and {MARIAN} travel on foot along an unfamiliar quiet country path; no specific geographical landmarks.'),
('a',262,'grief','Marian dies of a plague in an Eastern land. They have been married five years.','Finally, in an Eastern land, Marian sickened of a plague and died. They had been married only five years, and Robin felt as though all the light was gone out from his life.','{ROBIN} alone seated outdoors in quiet grief, hands clasped; Marian completely absent, no sickbed or body.'),
('b',262,'return-court','Robin returns to London seeking active service. Richard is away and Prince John is Regent.','He wandered about the world for a few months longer, trying to forget his grief, then came back to the court at London and sought some commission in active service.','{ROBIN} stands before seated {PRINCE_JOHN} in a medieval palace hall; Richard absent.'),
('b',263,'taunt','Prince John sarcastically mocks Robin’s past life in Sherwood.','Go into Sherwood Forest,” said he coldly, “and kill some more of the King’s deer.','{PRINCE_JOHN} seated speaks coldly to standing {ROBIN} in a palace hall.'),
('b',263,'tower','Robin answers hotly. Prince John orders him imprisoned in the Tower.','He answered Prince John hotly, and the Prince ordered his guards to seize Robin and cast him into the Tower.','{ROBIN} alone behind a closed barred prison door; no restraint or violent contact.'),
('b',263,'freed','Will Stutely and the Royal Archers free Robin. Together they flee to the greenwood.','After lying there for a few weeks, he was released by the faithful Will Stutely and the Royal Archers and all together they fled to the greenwood.','{ROBIN} and {STUTELY} walk toward trees, free and unhurt; no prison in view.'),
('b',263,'old-call','Robin sounds his familiar horn.','There Robin blew the old familiar call, which all had known and loved so well.','{ROBIN} blows his horn standing in {SHERWOOD}.'),
('b',263,'reunion','The men who stayed in Sherwood joyfully greet Robin.','Up came running the remainder of the band, who had been Royal Foresters, and when they saw their old master they embraced him and nearly cried for joy that he had come again to them.','{ROBIN} warmly embraced by two {OUTLAWS} in {SHERWOOD}.'),
('b',263,'waiting','They renounce loyalty to Prince John and wait quietly for King Richard.','All renounced their loyalty to Prince John and lived quietly with Robin in the greenwood, harming no one and only waiting for the day when King Richard would come home again.','{ROBIN} sits peacefully with two {OUTLAWS} in {SHERWOOD}.'),
('c',264,'king-dead','News comes that King Richard has died abroad and King John now reigns.','News reached them of how he had met his death in a foreign land and how John reigned as King.','{ROBIN} alone in {SHERWOOD}, face solemn at news; no messenger, battlefield or body.'),
('c',264,'john-returns','Little John returns. King John has removed him as Sheriff.','The new King has removed me, and it is greatly to my liking, for I have long desired to join you here again in the greenwood.','{ROBIN} embraces {JOHN} in {SHERWOOD}.'),
('c',264,'derbyshire','King John sends so many scouting parties that the outlaws leave Sherwood for Derbyshire.','The new King waged war upon the outlaws soon after this, and he sent so many scouting parties into Sherwood that Robin and his men left the woods for a time and went into Derbyshire.','{ROBIN} leads two {OUTLAWS} along a quiet wooded path; no battle or scouts visible.'),
('c',264,'fever','Robin has been hurt in a skirmish. Though the cut seems to heal, a fever weakens him.','The cut did not seem serious and healed over the top, but it left a lurking fever. Daily his strength ebbed away from him, until he was in sore distress.','Close portrait of {ROBIN} seated fully clothed, tired and feverish, hands resting; no injury shown.'),
('c','264-265','abbey-gate','Near Kirklees Abbey, Robin becomes faint. He dismounts and knocks.','He dismounted weakly and knocked at the abbey gate. A woman shrouded in black peered out.','{ROBIN} standing weakly at a plain abbey gate, {ABBESS} peering from inside; horse outside crop.'),
('c',265,'help','Robin identifies himself and asks for help with his fever.','I am Robin Hood, ill of a fever and in sore need of help.','{ROBIN} speaks wearily to {ABBESS} at abbey gate; no physical contact.'),
('c',265,'face-bathed','She admits Robin, helps him upstairs and bathes his face.','Assisting his fainting frame up a flight of stairs and into a front room, she loosened his collar and bathed his face until he was revived.','{ROBIN} seated upright in front room; {ABBESS} gently holds a clean damp cloth to his face; no medical instruments.'),
('d',265,'old-treatment','The abbess says that bleeding him will lower his fever. This is her claim in the story.','Your fever will sink, if you are bled.','{ABBESS} speaks to fully clothed {ROBIN} seated in abbey front room; hands folded, no treatment or instruments visible.'),
('d',265,'exhausted','After being bled, Robin sleeps nearly all day and wakes exhausted from blood loss.','So she bled him, and he fell into a sleep that lasted nearly all that day; he awoke weak and exhausted from loss of blood.','{ROBIN} awake, fully clothed and sitting propped up, tired face; arms covered; no blood, wounds, treatment or instruments.'),
('d','265-266','uncertain','The story gives two accounts: kindness, or revenge by the former Sheriff’s daughter. It does not settle which is true.','Some say this abbess who bled him did it in all kindness of heart. Others say that she was none other than the former Sheriff’s daughter and found her revenge at last in this cruel deed.','Quiet view of closed plain abbey corridor and light from a window; no people or clues implying guilt.'),
('d',266,'window','No one answers Robin’s call. He looks toward the forest but is too weak to leap down.','He looked longingly through the window at the green of the forest, but he was too weak to make the leap that would be needed to reach the ground.','{ROBIN} seated safely back from open abbey window, looking toward leafy forest; no jumping.'),
('d',266,'three-notes','Robin blows three weak blasts on his horn.','He then thought of his horn, which hung at his knee, and blew out three weak blasts.','{ROBIN} seated upright blows his horn weakly in abbey front room.'),
('d',266,'heard','Little John is nearby in the forest and hears the notes.','Little John was out in the forest nearby, or the notes would never have been heard. At their sound he sprang to his feet.','{JOHN} rises urgently in quiet forest near abbey; no Robin visible.'),
('d',266,'door','Getting no reply, Little John breaks in and reaches Robin’s room.','Failing to get a reply, he beat in the door with frenzied blows of his mighty fist and soon came running up to the room where Robin lay, white and faint.','{JOHN} arriving through open doorway of front room; {ROBIN} awake and propped upright; no breaking impact shown.'),
('e',267,'request','Little John fears treachery and asks to burn Kirklees Hall and its nunnery.','Let me burn Kirklees Hall with fire, and all its nunnery.','{JOHN} speaks in grief to awake seated {ROBIN}; plain abbey room, no flames or imagined destruction.'),
('e',267,'forgive','Robin refuses. He says they must forgive their enemies.','No, good comrade,” answered Robin Hood gently, “I cannot grant such a request. We must forgive all our enemies.','{ROBIN} awake seated upright gently addresses {JOHN} in abbey room.'),
('e',267,'tears','Little John’s tears wet Robin’s hand. Robin rallies and takes his friend’s arm.','Great tears fell from the giant’s eyes and wet his master’s hand. Robin slowly rallied and seized his comrade’s outstretched arm.','Close view of {JOHN} crying while awake {ROBIN} gently takes his arm; only faces and hands.'),
('e',267,'bow','Robin asks Little John to lift him and prepare his bow and arrow.','Give me my good yew bow and fix a broad arrow upon the string.','{JOHN} supports awake {ROBIN} upright beside open window; Robin holds yew longbow with one broad arrow set on string, not yet drawn.'),
('e',267,'last-arrow','Robin’s arrow strikes the largest oak and drops into its shadow. He has chosen where his grave should be.','And with one last mighty effort he sped his shaft out the open window, straight and true, as in the days of old, till it struck the largest oak of them all and dropped in the shadow of the trees.','Outside view of one arrow falling at base of largest oak amid smaller oaks; abbey window distant; no people visible, no grave yet.'),
('e','267-269','bow-at-side','Robin asks that his bow be laid beside him.','Tell the brave hearts to lay me with my bent bow at my side, for it has made sweet music in my ears.','Close view of {ROBIN} awake speaking softly to {JOHN}; bow resting nearby, no prone figure.'),
('e',269,'marian','Robin seems to think he is back with his friends and Marian. Then he dies.','Then all of a sudden Robin’s eye brightened, and he seemed to think he was back once more with the band in the open forest glade.','{ROBIN} still awake, bright eyes looking into distance; close portrait only, no imagined people or death shown.'),
('e',269,'remembered','His friends bury Robin where his arrow fell and mark the spot with a stone. The epitaph remembers his archery and his band.','They buried him where his last arrow had fallen and set up a stone to mark the spot.','Rear view of a memorial stone in oak shade, inscription on the far side facing away and entirely hidden; peaceful forest light; no people, digging, grave opening, coffin or body, absolutely no visible lettering.')]
EDGE=' Only the named people appear. One continuous full-bleed watercolor painting, no text, captions, borders, inset, white margin or blank band. Action and faces below upper quarter, natural scene above. No blood, wounds, bleeding, medical procedure, corpse, dead body, burial body or on-screen killing.'
panels=[];scenes=[]
for n,(sec,pg,slug,caption,book,scene) in enumerate(rows,1):
 p=dict(n=n,sec=sec,pg=pg,img=f'{n:02d}-{slug}.webp',caption=caption,alt=scene,book=book,bubbles=[])
 if n in [1,4,6,7,10,11,14,16,18,22,24,26,30,32,33,36]:p['core']=True
 if n==2:p['vocab']=['pomp']
 panels.append(p);scenes.append((os.path.splitext(p['img'])[0],scene+EDGE))
# Bubble text retells speech printed in the Reader; artwork remains text-free.
bubble_rows={
 5:('Robin Hood','I fear my hand is losing its skill!'),
 9:('Prince John','Go into Sherwood Forest and kill more of the King’s deer.'),
 16:('Little John','I have long desired to join you here again.'),
 20:('Robin Hood','I am ill of a fever and need help.'),
 22:('Abbess','Your fever will sink, if you are bled.'),
 27:('Little John','I fear my master is near dead!'),
 29:('Little John','Let me burn Kirklees Hall and its nunnery.'),
 30:('Robin Hood','We must forgive all our enemies.'),
 32:('Robin Hood','Give me my good yew bow.'),
 34:('Robin Hood','Lay me with my bent bow at my side.'),
 35:('Robin Hood','Marian! My Marian—come at last!')}
for n,(who,text) in bubble_rows.items():
 panels[n-1]['bubbles']=[dict(who=who,text=text,kind='speech',x=4,y=4,w=60,sx=30)]
alts=[
 'Robin and King Richard confer in the countryside.',
 'Robin and Marian walk together inside a palace.',
 'Archers walk through Sherwood Forest.',
 'Robin gazes wistfully from a palace window.',
 'Robin watches two lads practising archery.',
 'Robin and Marian travel along a quiet country path.',
 'Robin sits alone in grief.',
 'Robin stands before Prince John at court.',
 'Prince John speaks coldly to Robin.',
 'Robin waits behind a barred prison door.',
 'Robin and Will Stutely walk free toward the trees.',
 'Robin sounds his familiar horn in Sherwood.',
 'Two foresters embrace Robin in welcome.',
 'Robin sits peacefully with his men.',
 'Robin listens with a solemn face in Sherwood.',
 'Robin embraces Little John in the greenwood.',
 'Robin leads his men along a wooded path.',
 'A tired Robin rests fully clothed.',
 'Robin stands at the abbey gate as a woman peers out.',
 'Robin speaks wearily to the abbess.',
 'The abbess bathes Robin’s face with a cloth.',
 'The abbess speaks while Robin rests; no treatment is shown.',
 'Robin sits awake and exhausted, his arms covered.',
 'An empty abbey corridor gives no clue to the abbess’s motive.',
 'Robin looks toward the forest from a safe place inside the window.',
 'Robin blows his horn weakly.',
 'Little John rises urgently in the nearby forest.',
 'Little John arrives through Robin’s doorway.',
 'Little John speaks in grief to Robin.',
 'Robin gently addresses Little John.',
 'Little John cries while Robin takes his arm.',
 'Little John supports Robin beside the window with the bow.',
 'An arrow drops into the shade of a large oak.',
 'Robin speaks softly to Little John, with his bow nearby.',
 'Robin’s eyes brighten as he looks into the distance.',
 'A simple stone stands in the quiet shade of oak trees.']
for p,alt in zip(panels,alts):p['alt']=alt
def Q(n,pn,q,o,a,sec=None):
 p=panels[pn-1];d=dict(id=f'mc-{n}',q=q,o=o,a=a,evidence=p['book'],src='Practice',why=f'{o[a]} (p. {p["pg"]}).')
 if sec:d['sec']=sec
 return d
mc=[
 Q(1,1,'What did Robin and his men become?',['Royal Archers','Royal cooks','Palace builders','Ship captains'],0,'a'),
 Q(2,4,'What did Robin long for?',['The fresh air of the greenwood','A new palace','A sea voyage','A larger title'],0,'a'),
 Q(3,6,'Who travelled with Robin?',['Maid Marian','Little John','The Sheriff','The abbess'],0),
 Q(4,7,'How long had Robin and Marian been married when she died?',['Five years','A few weeks','One month','One day'],0),
 Q(5,10,'Where did Prince John order Robin imprisoned?',['The Tower','Kirklees Abbey','Sherwood','Derbyshire'],0,'b'),
 Q(6,11,'Who helped free Robin?',['Will Stutely and the Royal Archers','The abbess','The former Sheriff','Marian'],0,'b'),
 Q(7,14,'Whose return did the band await?',['King Richard’s','The Sheriff’s','The Bishop’s','The tinker’s'],0),
 Q(8,16,'Why was Little John pleased to lose his office?',['He desired to join Robin in the greenwood','He desired to go abroad','He desired to live in the Tower','He desired to guard the palace'],0,'c'),
 Q(9,17,'Where did Robin’s band go when King John sent scouts?',['Derbyshire','London','The Holy Land','The Tower'],0,'c'),
 Q(10,18,'What remained after Robin’s cut seemed to heal?',['A lurking fever','A desire for palace life','A royal commission','A new title'],0),
 Q(11,20,'What help did Robin say he needed?',['Help because he was ill of a fever','Help to build a bridge','Help to hold a feast','Help to win a tournament'],0),
 Q(12,22,'What did the abbess say bleeding would do?',['Make his fever sink','Make his arrows fly farther','Bring Richard home','Make him a Sheriff'],0,'d'),
 Q(13,26,'How did Robin use his horn in the abbey?',['He blew three weak blasts','He played a merry song','He gave it to the abbess','He hid it outside'],0,'d'),
 Q(14,27,'Why could Little John hear Robin’s horn?',['He was in the forest nearby','He was in London','He was at sea','He was in the Tower'],0),
 Q(15,30,'What did Robin say they must do toward their enemies?',['Forgive all their enemies','Burn their homes','Take their horses','Send them abroad'],0,'e'),
 Q(16,32,'What did Robin ask Little John to put on his bowstring?',['A broad arrow','A written message','A small stone','A flower'],0,'e'),
 Q(17,33,'What did the last arrow strike?',['The largest oak','The abbey gate','The palace roof','The Tower door'],0),
 Q(18,36,'Where did his friends bury Robin?',['Where his last arrow had fallen','In London’s palace','At sea','At the Tower'],0)]
# Rotate option positions without changing marked meaning.
for n,q in enumerate(mc):
 k=n%4;q['o']=q['o'][k:]+q['o'][:k];q['a']=(-k)%4
facts=[(3,'Half the Royal Archers returned to Sherwood.',True,'Half returned to guard the King’s preserves.'),(7,'Marian died of a plague.',True,'Marian sickened of a plague and died.'),(11,'Will Stutely freed Robin alone.',False,'Will Stutely and the Royal Archers freed him.'),(14,'The band waited for Prince John to come home.',False,'They waited for King Richard.'),(16,'King John removed Little John as Sheriff.',True,'Little John said King John had removed him.'),(19,'Robin knocked at the abbey gate.',True,'Robin dismounted and knocked.'),(24,'The book settles that the abbess acted for revenge.',False,'Some say kindness; others say revenge.'),(26,'Robin blew three strong blasts at the abbey.',False,'The three blasts were weak.'),(30,'Robin agreed to burn the nunnery.',False,'Robin refused and said they must forgive all enemies.'),(36,'A stone marked Robin’s grave.',True,'His friends set up a stone to mark the spot.')]
tf=[[s,a,f'{why} (p. {panels[pn-1]["pg"]}).',{'id':f'tf-{n}','evidence':panels[pn-1]['book']}] for n,(pn,s,a,why) in enumerate(facts,1)]
vdefs=[('pomp','A grand public display or ceremony.',261),('Regent','A person who rules while the king is away.',262),('renounced','Gave up or rejected.',263),('skirmishes','Small fights between opposing groups.',264),('ebbed','Gradually became less.',264),('abbess','The woman in charge of an abbey of nuns.',265),('treachery','Betrayal of someone’s trust.',267),('rallied','Recovered some strength.',267)]
vocab={w:{'w':w,'d':d,'src':f'Meaning written for this comic; used in the Reader (p. {pg}).'} for w,d,pg in vdefs}
fill={'title':'Fill in the blanks','intro':'Choose the Reader’s word. One short word is extra.','banks':[{'id':'book','title':'Words from the story','note':'Exact sentences from Chapter 21.','extra':['slowly'],'items':[]}]}
for n,(pn,word) in enumerate([(4,'air'),(5,'skill'),(14,'day'),(20,'fever'),(25,'leap'),(26,'three'),(31,'rallied'),(36,'stone')],1):
 p=panels[pn-1];fill['banks'][0]['items'].append(dict(id=f'fill-{n}',src='book',pg=p['pg'],a=[word],s=p['book'].replace(word,'___',1)))
# Exact chapter study questions, including the Guide’s spelling Huntington.
qas=[
('Why is Robin Hood not really happy with his new life as the Earl of Huntington? What does he do to try to change his mood?','He began to tire of the customs of city life. He longed for the fresh air of the greenwood and the society of his yeomen. He asked leave to travel in foreign lands. He took Maid Marian with him.',[4,6]),
('Explain what happens to Marian.','In an Eastern land, Marian sickened of a plague and died. They had been married only five years.',[7]),
('Why is Robin Hood thrown into the Tower of London on his return? What does he do after Will Stutely frees him?','Prince John receives Robin with a sarcastic smile. His cold words about killing more of the King’s deer are a taunt. The taunt fires Robin’s blood, and Robin answers hotly. Prince John orders him into the Tower. After Will Stutely and the Royal Archers free him, they flee to the greenwood. Robin sounds his horn and rejoins his men. They renounce loyalty to Prince John and wait for King Richard.',[9,10,11,12,14]),
('Why does Little John also come to live in the greenwood once more?','King John removes Little John as Sheriff. Little John is pleased because he has long wanted to join Robin again in the greenwood.',[16]),
('When Robin enters the Abbey, the abbess bleeds him. What is this supposed to do for him? Who do some say is the real identity of the abbess?','The abbess says his fever will sink. Some say she was the former Sheriff’s daughter and found her revenge. Others say she did it in kindness of heart. The book gives both, without telling which is true.',[22,23,24]),
('What happens when Robin Hood blows his horn?','Little John hears the three weak blasts because he is nearby. He came running to the abbey. When no one answers, he breaks in and reaches Robin’s room.',[26,27,28]),
('When Little John sees that Robin is dying, what does he ask of Robin? What is Robin’s reply?','Little John requested to burn Kirklees Hall and its nunnery. Robin refuses. He says they must forgive their enemies and that he has never hurt a woman, or any man in a woman’s company.',[29,30]),
('Explain how the spot for Robin Hood’s grave is chosen.','Robin tells Little John to lift him and fix an arrow upon his bowstring. Robin wants to be buried where his arrow falls among the oaks. He shoots through the window; the arrow strikes the largest oak and drops in its shade. His friends buried him there.',[32,33,36]),
('What does Robin’s epitaph say?','It names Robert, Earl of Huntingdon, whom people called Robin Hood. It says no archer was as good as he was and England will never see such outlaws as him and his men again.',[36])]
qa={'title':'Answer in your own words','intro':'These nine study questions are copied word for word from Judy Gardner’s 2003 Teacher’s Guide. The guide gives no answers; these are book-backed sample answers.','items':[]};QAE={}
for n,(q,m,pns) in enumerate(qas,1):
 look=[{'point':panels[p-1]['book'],'pg':panels[p-1]['pg']} for p in pns]
 if n==2:look=[{'point':'Marian sickened of a plague and died in an Eastern land.','pg':262},{'point':'They had been married only five years.','pg':262}]
 if n==4:look=[{'point':'King John removed Little John.','pg':264},{'point':'Little John had long desired to join Robin in the greenwood.','pg':264}]
 if n==9:look=[{'point':'Robert, Earl of Huntingdon, was called Robin Hood.','pg':269},{'point':'The stone remembers his archery and his men.','pg':269}]
 item=dict(id=f'qa-{n}',tgq=n,q=q,model=m,modelSrc='sample',look=look)
 if n in [1,3,5,8]:item['core']=True
 qa['items'].append(item);QAE[item['id']]=[[int(str(panels[p-1]['pg']).split('-')[0]),panels[p-1]['book']] for p in pns]
QAE['qa-3'].insert(0,[263,'The taunt fired Robin’s blood.'])
QAE['qa-3'].insert(0,[262,'He received him with a sarcastic smile.'])
QAE['qa-7'].append([267,'Moreover, you know I never hurt a woman in all my life, nor any man when in a woman’s company.'])
QAE['qa-8'].insert(0,[267,'Out yonder among the oaks—where this arrow falls—let them dig my grave.'])
QAE['qa-9']=[[269,'Here underneath this little stone Lies Robert, Earl of Huntingdon; Never archer as he so good, And people called him Robin Hood. Such outlaws as he and his men England will never see again.']]
def D(level,q,starter,pns,look,talk):return dict(id='deep-'+level,level=level,q=q,starter=starter,premises=[{'text':panels[p-1]['book'],'pg':panels[p-1]['pg']} for p in pns],look=[{'point':t,'pg':pg} for t,pg in look],talk=talk)
deep=[D('why','Why does Robin refuse Little John’s request?','Robin refuses because...',[29,30],[('Use Robin’s call to forgive enemies.',267),('Explain how that call answers Little John’s request.',267)],'How can grief affect a person’s choices?'),D('compare','Compare Robin’s feelings at court with his men’s feelings when he returns.','At court Robin... His men...',[4,13],[('Robin longs for the greenwood.',262),('The men embrace him and nearly cry for joy.',263)],'What makes a place feel like home?'),D('whatif','What might happen if Little John were farther from the abbey?','He might...',[26,27],[('Maybe he would miss the weak notes.',266),('Say might: your answer is a possibility.',266)],'Why does the narrator mention how near Little John is?'),D('judge','What part of Robin’s character should his friends remember most?','I would remember... because...',[30,33,36],[('Use two story details to support your opinion.','267-269'),('Different choices can be supported.','267-269')],'Would you emphasize his skill, his friendships, or his forgiveness?')]
data=dict(meta={'standard':2,'pages':'261 to 269'},sections=sections,panels=panels,vocab=vocab,cards=list(vocab),matchWords=True,mc={'mode':'boss','title':'Boss quiz','intro':'Follow Robin’s final journey.','items':mc},tf={'mode':'fib','title':'Fact or Fib','intro':'Keep the narrator’s uncertainty.','items':tf},fill=fill,qa=qa,deep=deep,comicSays={'panels':[5,9,16,20,22,27,29,30,32,34,35]},badge={'name':'Faithful Friend of the Greenwood'})
layout=W/'layout-fixes.json'
if layout.exists():
 for p in panels:
  for ix,values in json.loads(layout.read_text()).get(Path(p['img']).stem,{}).items():
   assert set(values)<={'x','y','w','sx','notail'}
   p['bubbles'][int(ix)].update(values)
CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')
(W/'scenes.tsv').write_text(''.join(f'{a}\t{b}\n' for a,b in scenes))
(W/'qa-evidence.json').write_text(json.dumps(QAE,ensure_ascii=False,indent=1)+'\n')
(W/'keys.json').write_text(json.dumps({'source':'Judy Gardner 2003 Chapter 21 study questions; no supplied study answers. All scored items Reader practice. No official vocabulary exercise used.','answers':{},'vocab':['pomp']},indent=1)+'\n')
(W/'align-exceptions.txt').write_text('neg|mc-7|Harming no one does not negate their waiting for King Richard.\nneg|mc-10|Did not seem serious describes the cut; fever is explicitly present.\nneg|mc-14|Would never have been heard is a counterfactual; Little John was explicitly nearby.\nneg|mc-15|Refusal concerns burning the nunnery; forgiveness is explicitly urged.\n'+''.join(f'vocab|{w}|Authored child-level definition; Reader uses word on p{pg} without defining it.\n' for w,d,pg in vdefs))
(W/'PANEL-PLAN.md').write_text('# Chapter 21\n36 panels: A7 B7 C7 D7 E8; 16 core. 18 Boss; 10 Fact/Fib; 8 fill; 9 exact TG Q&A (4 core); 4 deep. Word-match and Reader fill games. Gentle art shows no blood, treatment, corpse or burial body. Death remains explicit in text. Abbess identity and motive remain uncertain.\n')
print('36 panels, 18 Boss, 10 Fib, 9 TG questions')
