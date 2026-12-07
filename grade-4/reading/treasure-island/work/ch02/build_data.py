#!/usr/bin/env python3
"""Build Chapter 2 from the verified Reader and guide in this worktree."""
import os
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch02-black-dog'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. No animals, vessels, buildings, village, '
        'town or distant houses unless this scene names them. One continuous full-bleed watercolor illustration. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, inset, margin or blank band. '
        'Keep faces and action below the upper 30 percent; the same natural setting continues above. '
        'No blood, exposed wound, hanging person, cruel contact or supernatural figure.')
sections = {'a': 'A stranger asks for Bill', 'b': 'Waiting behind the door', 'c': 'Old shipmates quarrel',
            'd': 'The captain falls', 'e': 'The doctor takes charge'}
# Section, printed page, slug, caption, exact Reader words, scene, speaker, bubble, alt.
rows = [
('a',8,'bitter-winter','A bitter winter has come. Jim fears his very ill father may not live until spring.',
 'It was a bitter cold winter, and it was plain that my poor father was unlikely to see the spring.',
 '{MR_HAWKINS} rests alive but weary in an ordinary upstairs bed at {ADMIRAL_BENBOW}. Cold daylight enters a small window. Only the father appears; no snowstorm, grave or death scene.',
 'Jim','Father was very ill.','Jim’s father rests in bed during the cold winter.'),
('a','8-9','morning-walk','One January morning, the captain goes down the beach with his cutlass and telescope.',
 'One January morning very early, the captain set out down the beach, his cutlass swinging under the skirts of the old blue coat, his brass telescope under his arm, his hat tilted back.',
 '{BILLY_BONES} walks alone down the cold English beach in early morning. He wears his hat tilted back, carries a brass telescope under his arm and has a SHEATHED cutlass under the skirts of his blue coat. Right cheek toward viewer. Empty sea, no ships or buildings.',
 'Jim','He went down the beach.','The captain walks on the beach with his telescope and sheathed cutlass.'),
('a',9,'breakfast-table','Jim sets the breakfast table while his mother stays upstairs with his father.',
 'Mother was upstairs with father, and I was setting the breakfast table when the parlor door opened, and a man stepped in on whom I had never set eyes before.',
 '{JIM} alone sets plain dishes on a breakfast table in the parlor of {ADMIRAL_BENBOW}. The closed door is visible behind him. Parents and stranger are outside the crop.',
 'Jim','I was setting the breakfast table.','Jim sets dishes on the inn’s breakfast table.'),
('a',9,'unfamiliar-visitor','A man Jim has never seen steps into the parlor.',
 'Mother was upstairs with father, and I was setting the breakfast table when the parlor door opened, and a man stepped in on whom I had never set eyes before.',
 '{BLACK_DOG} steps through the open parlor door at {ADMIRAL_BENBOW}; {JIM} stands by the breakfast table watching him. Exactly two people. Keep Black Dog’s left hand naturally low; no dog or other animal.',
 'Jim','I had never seen him before.','An unfamiliar pale man enters while Jim watches.'),
('a',9,'left-hand','The pale visitor has two fingers missing from his left hand.',
 'He was a pale creature, missing two fingers of his left hand.',
 'Close view of the pale LEFT hand and sleeve cuff of {BLACK_DOG}, resting naturally low beside the breakfast table at {ADMIRAL_BENBOW}. Exactly two fingers are absent with smooth fully healed old ends. Only hand and cuff; no face, fresh injury, blood or right hand. Do not emphasize which specific fingers are absent.',
 'Jim','Two fingers were missing from his left hand.','The visitor’s left hand has two fingers missing, with old healed ends.'),
('a',9,'asking-for-bill','The stranger asks whether the breakfast is for his mate Bill.',
 '“Is this here table for my mate Bill?” he asked, with a kind of leer.',
 '{BLACK_DOG} stands beside the breakfast table and gives {JIM} an unpleasant sideways look in {ADMIRAL_BENBOW}. Exactly these two people, no contact or weapons drawn.',
 'The stranger','Is this table for my mate Bill?','The visitor questions Jim beside the breakfast table.'),
('a',9,'right-cheek-clue','The stranger describes a cut on Bill’s right cheek. Jim says the captain is out walking.',
 '“Well,” said he, “my mate Bill would likely be called the captain. Let’s say that your captain has a cut on one cheek – the right one. Now, is my mate Bill in this here house?” I told him he was out walking.',
 '{JIM} answers {BLACK_DOG} beside the parlor doorway at {ADMIRAL_BENBOW}. Jim gestures calmly toward the road outside. Only these two people; do not draw Bill, a memory portrait, a new scar or an inset.',
 'Jim','He is out walking.','Jim tells the stranger that the captain is out walking.'),
('b','9-10','watching-door','The stranger peers around the door, waiting for the captain to return.',
 'The stranger stood inside the door, peering round it like a cat waiting for a mouse.',
 '{BLACK_DOG} stands alone just inside the partly open door of {ADMIRAL_BENBOW}, peering cautiously around its edge. No cat, mouse or other person appears.',
 'Jim','He watched the door.','The stranger peers cautiously around the door.'),
('b',10,'ordered-back','When Jim steps outside, the stranger orders him back with an oath that makes him jump.',
 'Once I stepped out myself, but he ordered me in with an oath that made me jump.',
 '{JIM} is just inside the parlor threshold, startled by {BLACK_DOG} speaking sharply from within {ADMIRAL_BENBOW}. Exactly two people, no grabbing, blow or blade.',
 'Jim','His oath made me jump.','Jim looks startled as the stranger orders him inside.'),
('b',10,'hidden-corner','The stranger places Jim behind him. Both hide behind the door.',
 'The stranger put me behind him in the corner, so that we were both hidden by the door.',
 '{BLACK_DOG} stands in the corner behind the open parlor door at {ADMIRAL_BENBOW}. {JIM} stands directly behind him, farther into the corner. Camera sees the hidden side of the door; exact positions clearly visible. Only these two people.',
 'Jim','We were both hidden by the door.','Jim stands behind the stranger in the corner hidden by the door.'),
('b',10,'shared-fear','Jim feels uneasy. Seeing the stranger’s own fear makes Jim more afraid.',
 'I was very uneasy, and it added to my fears that the stranger was frightened himself.',
 'Close view of {JIM} behind {BLACK_DOG} in the corner behind the parlor door of {ADMIRAL_BENBOW}. Both look tense and worried; Black Dog swallows nervously. No other people or ghost.',
 'Jim','He was frightened too.','Jim and the stranger wait with worried faces.'),
('b',10,'ready-cutlass','The stranger loosens his cutlass in its sheath while they wait.',
 'He cleared the hilt of his cutlass and loosened the blade in the sheath.',
 'Close waist-level view of {BLACK_DOG} using his right hand at the hilt of his sheathed cutlass behind the parlor door of {ADMIRAL_BENBOW}. The blade stays almost entirely covered. Left hand and face outside crop. No contact or person threatened.',
 'Jim','He loosened his cutlass.','The stranger keeps a hand on the hilt of his sheathed cutlass.'),
('b',10,'captain-returns','The captain strides in, slams the door, and heads for breakfast.',
 'At last the captain strode in, slammed the door, and marched straight to his breakfast.',
 '{BILLY_BONES} strides alone toward his breakfast table inside {ADMIRAL_BENBOW}, with the parlor door closed behind him. Right cheek visible; he is bareheaded. The hidden stranger and Jim stay outside this crop.',
 'Jim','The captain came straight to breakfast.','The captain strides toward the breakfast table.'),
('b',10,'startled-captain','The stranger calls him Bill. The captain spins around, looking suddenly old and sick.',
 'The captain spun around on his heel. He had the look of a man who sees a ghost, or something worse, if anything can be. Upon my word, I felt sorry to see him, all in a moment, turn so old and sick.',
 'Close view of {BILLY_BONES} alone in the parlor of {ADMIRAL_BENBOW}, turning in alarm with a shocked pale expression. His right cheek scar stays old and healed. No ghost, supernatural shape, animal or second person.',
 'Jim','I felt sorry to see his fear.','The captain turns with a shocked, frightened expression.'),
('c',11,'old-shipmates','The captain recognizes Black Dog. Black Dog calls him his old shipmate Billy.',
 '“And who else?” returned the other, getting more at ease. “Black Dog come to see his old shipmate Billy. Ah, Bill, Bill, we have seen a sight of times, us two, since I lost them two talons,” holding up his mutilated hand.',
 '{BLACK_DOG} faces {BILLY_BONES} in the parlor of {ADMIRAL_BENBOW}, raising his healed left hand low at waist height. The captain looks alarmed. Exactly two adults, both cutlasses sheathed; no dog, contact or fresh wound.',
 'Black Dog','I have come to see my old shipmate.','Black Dog speaks to the captain as an old shipmate.'),
('c',11,'watching-retreat','They sit down to talk. Black Dog sits sideways by the door, watching Bill and his escape route.',
 'When I returned, they were seated–Black Dog next to the door, sitting sideways, to have one eye on his old shipmate, and one on his retreat.',
 '{BLACK_DOG} sits SIDEWAYS nearest the parlor door of {ADMIRAL_BENBOW}; {BILLY_BONES} sits opposite him farther from the door. Black Dog glances toward both his shipmate and the exit. Exactly two adults, no other people.',
 'Jim','Black Dog kept watch on the door.','Black Dog sits sideways by the door, watching the captain and his route out.'),
('c',11,'voices-rise','At first Jim hears only low talk. Then their voices grow louder.',
 'For a long time, I could hear nothing but low gabbling. At last the voices grew higher, and I could pick up a word or two, mostly oaths, from the captain.',
 '{JIM} stands alone outside the parlor doorway at {ADMIRAL_BENBOW}, listening with concern to the adults entirely outside the crop. No written sound effects or imagined scene.',
 'Jim','Their voices grew higher.','Jim listens anxiously outside the parlor.'),
('c',11,'overturned-table','The quarrel turns violent. Jim hears furniture fall, steel clash, and a cry of pain.',
 'Then there was an explosion of oaths and noises – the chair and table went over, a clash of steel followed, and then a cry of pain.',
 'Still life in the parlor of {ADMIRAL_BENBOW}: one overturned wooden chair and overturned table show the aftermath of a quarrel. All people, weapons and fighting are outside the crop. No blood, wound or broken glass.',
 'Jim','The chair and table went over.','An overturned table and chair show the aftermath of the quarrel.'),
('c',11,'black-dog-flees','Black Dog flees with an injured left shoulder. The captain chases him with a drawn cutlass.',
 'The next instant I saw Black Dog in full flight, and the captain hotly pursuing, both with drawn cutlasses. Blood streamed from Black Dog’s left shoulder.',
 '{BLACK_DOG} runs toward the open front door of {ADMIRAL_BENBOW}, well ahead of pursuing {BILLY_BONES}. Both hold cutlasses low, pointing away from bodies. Black Dog’s left shoulder is fully concealed by clothing; no injury or blood visible. Exactly two adults; no blow or contact.',
 'Jim','The captain chased Black Dog.','Black Dog runs ahead of the captain; both hold cutlasses away from bodies.'),
('c','11-13','signboard-stops-blow','The captain aims a terrible blow. The inn’s signboard stops it from reaching Black Dog.',
 'At the door, the captain aimed one last tremendous cut, which would certainly have split Black Dog to the backbone had it not been intercepted by the inn’s signboard.',
 'Close view outside {ADMIRAL_BENBOW}: the captain’s cutlass has struck the plain UNLETTERED wooden hanging signboard. Show only the blade at the board and the hand and blue cuff of {BILLY_BONES} holding its hilt. All heads and bodies outside crop. No person hit, no words or symbols on sign.',
 'Jim','The signboard stopped the blow.','The captain’s cutlass meets the inn’s unlettered wooden signboard.'),
('c',13,'over-the-hill','Despite his injury, Black Dog disappears over the hill in half a minute.',
 'Once on the road, Black Dog, in spite of his wound, disappeared over the hill in half a minute.',
 '{BLACK_DOG} alone runs away over a low hill on an empty English country road. His injured left shoulder stays entirely covered by clothing. No blood, wound, buildings, pursuers or dog.',
 'Jim','He disappeared over the hill.','Black Dog runs over the hill along the country road.'),
('d',13,'unsteady-captain','The captain returns inside, calls for rum, and catches himself against the wall.',
 '“Jim,” says he, “rum.” And he reeled and caught himself with one hand against the wall.',
 '{BILLY_BONES} alone leans unsteadily with one hand against the plaster parlor wall of {ADMIRAL_BENBOW}. His other hand is empty; no drink or weapon. Right cheek visible, expression frightened and weak.',
 'The captain','I must get away from here.','The captain steadies himself against the inn wall.'),
('d',13,'loud-fall','Jim hears a fall and rushes back. The captain is lying on the floor.',
 'I ran to fetch it, but while I was fumbling, I heard a loud fall in the parlor, and running in, saw the captain lying on the floor.',
 'Safe distant view inside {ADMIRAL_BENBOW}: {JIM} enters the parlor and sees {BILLY_BONES} lying fully clothed on the floor, alive but eyes closed. No impact, wound, drink or weapon. Exactly these two people.',
 'Jim','I heard a loud fall.','Jim finds the captain lying on the parlor floor.'),
('d',13,'mother-hurries','Alarmed by the cries and fighting, Jim’s mother comes downstairs.',
 'My mother, alarmed by cries and fighting, came running downstairs.',
 '{MRS_HAWKINS} alone hurries down the simple wooden stairs at {ADMIRAL_BENBOW}, looking alarmed. Everyone else stays out of frame. No fall or injury.',
 'Jim','Mother came running downstairs.','Jim’s mother hurries downstairs with an alarmed expression.'),
('d',13,'helping-together','Jim and his mother raise the captain’s head. He is breathing loudly and with difficulty.',
 'Between us, we raised his head. He was breathing very loud and hard. His eyes were closed, and his face a horrible color.',
 '{JIM} and {MRS_HAWKINS} kneel beside {BILLY_BONES}, who lies fully clothed on the parlor floor in {ADMIRAL_BENBOW}. They gently support his head; eyes closed, face pale. Exactly three people. No wound, blood or equipment.',
 'Jim','We did not know how to help him.','Jim and his mother support the captain’s head while he breathes with difficulty.'),
('d',13,'doctor-arrives','Dr. Livesey arrives to visit Jim’s father and finds this new emergency.',
 'We had no idea what to do to help him, when Dr. Livesey came in to visit my father.',
 '{DR_LIVESEY} stands just inside the parlor doorway of {ADMIRAL_BENBOW}; {JIM} looks up toward him, worried. The captain and Mrs. Hawkins remain outside this close crop. Exactly these two people.',
 'Jim','Dr. Livesey had come to see Father.','Dr. Livesey arrives as Jim looks up for help.'),
('d','13-14','a-stroke','The doctor says the captain has had a stroke, not a sword wound. He sends Mrs. Hawkins back to her husband.',
 '“Wounded? No, the man has had a stroke, as I warned him. Now, Mrs. Hawkins, run upstairs to your husband, and tell him nothing about it. I must do my best to save this fellow’s worthless life. Jim, you get me a basin.”',
 '{DR_LIVESEY} kneels beside fully clothed {BILLY_BONES} on the floor of {ADMIRAL_BENBOW}, while {MRS_HAWKINS} turns toward the stairs. Exactly three adults, no Jim in crop, no injury or modern medical equipment.',
 'Dr. Livesey','He has had a stroke.','The doctor attends to the captain while Mrs. Hawkins turns toward the stairs.'),
('e',14,'bring-a-basin','Jim brings a basin as the doctor asks.',
 'When I got back with the basin, the doctor had already exposed the captain’s great sinewy arm.',
 '{JIM} carries a plain empty basin toward kneeling {DR_LIVESEY} inside {ADMIRAL_BENBOW}. Only these two people appear in this waist-up crop; captain, arm, medical tools and procedure stay outside it.',
 'Jim','I brought the basin.','Jim brings an empty basin to Dr. Livesey.'),
('e',14,'billy-bones','The captain’s tattooed arm bears the words “Billy Bones his fancy.” Jim learns more about the mysterious man.',
 'It was tattooed in several places. “Here’s luck,” “A fair wind,” and “Billy Bones his fancy” were on the forearm.',
 'Close reaction portrait of {JIM} alone looking thoughtfully downward at something entirely outside the crop in the parlor of {ADMIRAL_BENBOW}. No tattoo, writing, arm, gallows, hanging person or medical procedure is visible.',
 'Jim','His arm bore the name Billy Bones.','Jim looks thoughtfully at the captain’s arm outside the crop.'),
('e',14,'old-treatment','The doctor uses bloodletting, taking blood from the captain’s arm. This is a treatment described in the story.',
 '“You hold the basin then,” said he, and with that he took a lancet and opened a vein.',
 'Close view of {JIM} holding an empty basin, his gaze calm and lowered, inside {ADMIRAL_BENBOW}. Only Jim’s upper body and basin are visible. The doctor and captain are outside the crop; no blood, wound, lancet, procedure or treatment instruction is shown.',
 'Jim','I held the basin for the doctor.','Jim holds the basin, with all treatment outside the picture.'),
('e',14,'recognizing-jim','The captain opens his eyes. He frowns at the doctor, then looks relieved when he sees Jim.',
 'A great deal of blood was taken before the captain opened his eyes and looked mistily about him. First he recognized the doctor with an unmistakable frown. Then he saw me, and he looked relieved.',
 'Close view of {BILLY_BONES} resting fully clothed on the parlor floor of {ADMIRAL_BENBOW}, eyes open and relieved as he sees {JIM} kneeling nearby. Exactly two people, arms and basin outside crop, no blood or injury.',
 'Jim','He looked relieved to see me.','The awake captain looks relieved as Jim kneels nearby.'),
('e','14-15','warning-again','Dr. Livesey warns that one glass can lead to more. He tells the captain to stop drinking.',
 '“Hear this: one glass of rum won’t kill you, but if you take one you’ll take another and another, and if you don’t stop, you’ll die – do you understand? Come now, I’ll help you to bed.”',
 '{DR_LIVESEY} kneels and speaks firmly to {BILLY_BONES}, resting awake on the floor of {ADMIRAL_BENBOW}. Exactly two adults. Keep all arms and treatment materials outside the close crop. No drink or weapon.',
 'Dr. Livesey','You must stop drinking.', 'The doctor speaks firmly to the awake captain.'),
('e',15,'upstairs-to-bed','They get the captain upstairs and lay him on his bed.',
 'We managed to hoist him upstairs and laid him on his bed.',
 '{BILLY_BONES} rests alone awake in a simple upstairs bed at {ADMIRAL_BENBOW}, fully clothed above the blankets. His right-cheek scar is healed. No helpers, blood, weapons or modern equipment.',
 'Jim','We laid him on his bed.','The captain rests in the upstairs bed.'),
('e',15,'a-week-of-rest','The doctor says the captain should stay in bed for a week. Another stroke could kill him.',
 '“I have drawn blood enough to keep him quiet awhile,” he said. “He should lie for a week where he is. Another stroke would finish him.”',
 '{DR_LIVESEY} gently takes {JIM} by the arm as they walk along the upstairs passage of {ADMIRAL_BENBOW} toward Jim’s father’s room. Exactly these two people; closed plain doors, no other person or medical equipment.',
 'Dr. Livesey','He should lie here for a week.','Dr. Livesey talks with Jim in the upstairs passage.'),
]
core = {1,2,4,5,7,10,14,15,20,23,27,29,32,34}
panels, scenes = [], []
for n, (sec, pg, slug, caption, book, scene, who, bubble, alt) in enumerate(rows, 1):
    b = dict(who=who, text=bubble, kind='speech', x=4, y=4, w=66, sx=30)
    if who == 'Jim': b['notail'] = True
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=alt, caption=caption, book=book, bubbles=[b])
    if n in core: p['core'] = True
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0], scene + EDGE))

quiz = [
 (1,'What season is it when Black Dog arrives?',['A bitter cold winter','A warm summer','A rainy spring','An early autumn'],0,'It is a bitter cold winter.'),
 (3,'What is Jim doing when the stranger enters?',['Mending a coat','Setting the breakfast table','Carrying a sea chest','Cleaning a telescope'],1,'Jim is setting the breakfast table.'),
 (5,'What is unusual about the stranger’s left hand?',['It holds a gold watch','It is painted blue','It is missing two fingers','It has six fingers'],2,'Two fingers of his left hand are missing.'),
 (7,'Which cheek does the stranger say has a cut?',['The left one','Both cheeks','Neither cheek','The right one'],3,'The stranger says the cut is on the right cheek.'),
 (10,'Where do Jim and the stranger hide?',['Behind the door','In the sea chest','Under the bed','Behind the signboard'],0,'Both are hidden by the door.'),
 (11,'What adds to Jim’s fear while he waits?',['The sea turns rough','The stranger is frightened himself','His father calls out','The breakfast burns'],1,'The stranger is frightened himself, and this adds to Jim’s fears.'),
 (12,'What weapon does the stranger loosen in its sheath?',['A pistol','A musket','A cutlass','A pike'],2,'He loosens the blade of his cutlass in its sheath.'),
 (15,'How does Black Dog describe Billy?',['His doctor','His landlord','His gardener','His old shipmate'],3,'Black Dog calls Billy his old shipmate.'),
 (16,'Where does Black Dog sit during their talk?',['Next to the door','Beside the upstairs bed','Under the window','On the stairs'],0,'Black Dog is seated next to the door, watching his retreat.'),
 (20,'What stops the captain’s final cut?',['A heavy curtain','The inn’s signboard','A brass telescope','A chair cushion'],1,'The inn’s signboard intercepts the cut.'),
 (21,'Where does Black Dog disappear?',['Into a cellar','Under the table','Over the hill','Across the harbor'],2,'Black Dog disappears over the hill.'),
 (22,'What supports the captain when he reels?',['The breakfast table','A chest lid','The stair rail','One hand against the wall'],3,'He catches himself with one hand against the wall.'),
 (24,'What brings Jim’s mother downstairs?',['Cries and fighting','A dinner bell','A knock from a guest','The sound of rain'],0,'Cries and fighting alarm her.'),
 (26,'Whom has Dr. Livesey come to visit?',['Black Dog','Jim’s father','The squire','A sailor at the beach'],1,'Dr. Livesey comes to visit Jim’s father.'),
 (27,'What does the doctor say has happened to the captain?',['A broken leg','A sword wound','A stroke','A fall from a horse'],2,'The doctor says the captain has had a stroke.'),
 (28,'What does Jim bring to the doctor?',['A blanket','A telescope','A coat','A basin'],3,'Jim comes back with the basin.'),
 (29,'Which name is written on the captain’s forearm?',['Billy Bones','John Trelawney','Jim Hawkins','Dr. Livesey'],0,'Billy Bones his fancy is written on his forearm.'),
 (31,'How does the captain look when he sees Jim after waking?',['Furious','Relieved','Amused','Proud'],1,'When he sees Jim, he looks relieved.'),
 (34,'How long does the doctor say the captain should lie in bed?',['For a month','For one hour','For a week','For a year'],2,'The doctor says he should lie for a week.'),
]
mc, counts = [], {}
for i, (pn,q,options,answer,why) in enumerate(quiz,1):
    p=panels[pn-1]
    ev=p['book']
    if pn==26: ev='We had no idea what to do to help him, when Dr. Livesey came in to visit my father.'
    if pn==27: ev='“Wounded? No, the man has had a stroke, as I warned him.'
    if pn==31: ev='Then he saw me, and he looked relieved.'
    if pn==34: ev='He should lie for a week where he is.'
    pg=13 if pn==27 else p['pg']
    item=dict(id=f'mc-{i}',q=q,o=options,a=answer,why=why+f' (p. {pg}).',evidence=ev,src='Practice',pg=pg,panel=pn)
    if counts.get(p['sec'],0)<2: item['sec']=p['sec']
    counts[p['sec']]=counts.get(p['sec'],0)+1
    mc.append(item)
tf=[]
for i,(pn,statement,answer,why) in enumerate([
 (2,'The captain takes a brass telescope on his morning walk.',True,'His brass telescope is under his arm.'),
 (5,'Black Dog is missing two fingers from his right hand.',False,'The missing fingers are on his left hand.'),
 (10,'Jim and the stranger hide behind the door.',True,'They are both hidden by the door.'),
 (11,'The stranger seems frightened while waiting.',True,'Jim sees that the stranger is frightened himself.'),
 (16,'Black Dog sits far from the door.',False,'He sits next to the door.'),
 (20,'The inn’s signboard stops the captain’s cut.',True,'The signboard intercepts the cut.'),
 (24,'Jim’s mother comes downstairs because she hears singing.',False,'She is alarmed by cries and fighting.'),
 (26,'Dr. Livesey has come to visit Jim’s father.',True,'He comes in to visit Jim’s father.'),
 (33,'The captain is laid on his bed upstairs.',True,'They hoist him upstairs and lay him on his bed.'),
 (34,'The doctor says the captain should rest for one hour.',False,'He says the captain should lie for a week.'),
],1):
    p=panels[pn-1]
    tf.append([statement,answer,('True. ' if answer else 'Fib. ')+why+f' (p. {p["pg"]}).',dict(id=f'tf-{i}',src='Practice',evidence=p['book'],pg=p['pg'],panel=pn)])

vdefs=[('leer','leer','An unpleasant look that can make someone uneasy.',9),
 ('oath','oath','Here, an angry or rude expression.',10),
 ('hilt','hilt','The handle of a sword or cutlass.',10),
 ('sheath','sheath','A cover that holds a blade safely when it is not being used.',10),
 ('shipmate','shipmate','Someone who sails on the same ship as another person.',11),
 ('retreat','retreat','Here, a way to get away from danger.',11),
 ('sinewy','sinewy','Strong and muscular.',14),
 ('basin','basin','A wide bowl used to hold liquid.',14)]
vocab={key:dict(w=word,d=definition,src=f'Meaning written for this comic from Reader context (p. {pg}).') for key,word,definition,pg in vdefs}
for pn,key in [(6,'leer'),(9,'oath'),(12,'hilt'),(12,'sheath'),(15,'shipmate'),(16,'retreat'),(28,'sinewy'),(30,'basin')]:
    panels[pn-1].setdefault('vocab',[]).append(key)
fill=dict(title='Fill in the book’s words',intro='Practice written for this comic. Choose the book’s exact word. One word in each bank is extra.',banks=[])
fill_specs=[[(5,'left','He was a pale creature, missing two fingers of his left hand.'),(10,'door',panels[9]['book']),
             (12,'sheath',panels[11]['book']),(13,'breakfast',panels[12]['book'])],
            [(21,'hill',panels[20]['book']),(24,'downstairs',panels[23]['book']),
             (28,'basin',panels[27]['book']),(34,'week','He should lie for a week where he is.')]]
for bi,group in enumerate(fill_specs,1):
    bank=dict(id=f'bank-{bi}',title=f'Book words {bi}',extra=['telescope' if bi==1 else 'shoulder'],items=[])
    for pn,answer,sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}',src='book',practice=True,pg=panels[pn-1]['pg'],s=re.sub(r'\b'+re.escape(answer)+r'\b','___',sentence,count=1),a=[answer]))
    fill['banks'].append(bank)

keys=json.loads((W/'keys.json').read_text())
qa=dict(title='Answer in your own words',intro='Questions 1–3 and their printed answers are word for word from Alice R. Marshall’s Teacher’s Guide. Question 4 and its sample answer were written for this comic from the book.',items=[])
qae={}
checks={1:[('Two fingers are missing.',9),('The missing fingers are on his left hand.',9)],2:[('The stranger is frightened while waiting.',10),('The captain looks suddenly old and sick.',10)],
        3:[('The fight and chase come before the fall.','11-13'),('The doctor says the captain has been drinking and has had a stroke. The cause is not settled by the story.',14)]}
for i in range(1,4):
    record=keys['studyResponses'][f'tg-ch02-q{i}']
    item=dict(id=f'qa-{i}',core=True,tgq=i,tgSection='Questions: Black Dog Appears and Disappears',q=record['question'],model=record['response'],modelSrc='tg',look=[dict(point=p,pg=pg) for p,pg in checks[i]])
    if i==3: item['note']='The guide leaves the cause uncertain. The Reader reports the quarrel, the fall and the doctor’s warning about drinking; it does not settle one precise cause.'
    qa['items'].append(item)
qae['qa-1']=[[9,panels[4]['book']]]
qae['qa-2']=[[10,panels[10]['book']],[10,panels[13]['book']]]
qae['qa-3']=[[11,panels[18]['book']],[13,panels[22]['book']],[14,'“There’s no Black Dog here,” said the doctor. “You have been drinking and you have had a stroke. I have just dragged you out of the grave.']]
qa['items'].append(dict(id='qa-4',core=True,src='Practice',q='How does Jim help when the captain collapses?',model='Jim and his mother raise the captain’s head. Jim got a basin and held it when the doctor asked. Then Jim helps the doctor get the captain upstairs and lay him on his bed.',modelSrc='sample',look=[dict(point='Jim and his mother raise the captain’s head.',pg=13),dict(point='Jim got the basin and held it.',pg=14)]))
qae['qa-4']=[[13,'Between us, we raised his head.'],[14,panels[27]['book']],[14,panels[29]['book']],[15,panels[32]['book']]]

deep=[]
for level,q,starter,pns,points,talk in [
 ('why','Why does the stranger’s fear make the waiting harder for Jim?','Jim is already uneasy, and...',[10,11],[('The two are hidden behind the door.',10),('The stranger’s fear adds to Jim’s fear.',10)],'Explain the link Jim himself gives.'),
 ('compare','Compare Black Dog’s manner toward Jim with his feelings while waiting.','He gives Jim orders, but...',[9,11],[('He orders Jim back inside with an oath.',10),('He is frightened himself while waiting.',10)],'Can someone act forcefully and still feel afraid?'),
 ('whatif','What might have happened if the inn’s signboard had not stopped the captain’s cut?','Without the signboard, Black Dog might...',[19,20],[('The drawn cutlasses might help explain the danger.',11),('The signboard stopped the blow, so without it Black Dog might have been hurt much worse.','11-13')],'Use the book’s account without adding a new event or a graphic description.'),
 ('judge','Does Dr. Livesey show responsibility when he helps the captain? Use two details.','I think the doctor... because...',[27,34],[('He tries to save the captain’s life.','13-14'),('He warns about another stroke and orders rest.',15)],'Support your opinion with what the doctor does. You may weigh the details differently.'),
]:
    deep.append(dict(id=f'deep-{level}',level=level,q=q,starter=starter,premises=[dict(text=panels[pn-1]['book'],pg=panels[pn-1]['pg']) for pn in pns],look=[dict(point=point,pg=pg) for point,pg in points],talk=talk))
order=dict(title='Put the visit in order',prompt='Follow the events of this one visit. The book gives their sequence, not exact dates.',steps=[])
for i,(pn,text) in enumerate([(4,'A stranger enters while Jim sets breakfast.'),(10,'The stranger hides Jim behind the door.'),(13,'The captain returns to breakfast.'),(21,'Black Dog escapes over the hill.'),(23,'Jim finds the captain on the floor.'),(33,'The captain is laid on his bed upstairs.')],1):
    it=dict(id=f'event-{i}',text=text,evidence=panels[pn-1]['book'])
    if i>1:it['after']=f'event-{i-1}'
    order['steps'].append(it)
cause=[
 dict(id='cause-oath',cause='The stranger orders Jim in with an oath.',effect='The oath makes Jim jump.',evidence=panels[8]['book']),
 dict(id='cause-fear',cause='The stranger is frightened himself.',effect='This adds to Jim’s fears.',evidence=panels[10]['book'],effectFirst=True),
 dict(id='cause-mother',cause='Cries and fighting alarm Jim’s mother.',effect='She comes running downstairs.',evidence=panels[23]['book']),
]
book_quotes=[
 dict(id='quote-blackdog',quote='I’ll have a glass of rum, and we’ll sit down, and talk square, like old mates,',who='Black Dog',options=['Black Dog','The captain','The doctor'],pg=11,attribution='“I’ll have a glass of rum, and we’ll sit down, and talk square, like old mates,” said Black Dog.'),
 dict(id='quote-captain',quote='You’ve run me down. Speak up: what is it?',who='The captain',options=['Black Dog','The captain','The doctor'],pg=11,attribution='“Now look here,” said the captain. “You’ve run me down. Speak up: what is it?”'),
 dict(id='quote-doctor',quote='There’s no Black Dog here,',who='The doctor',options=['Black Dog','The captain','The doctor'],pg=14,attribution='“There’s no Black Dog here,” said the doctor.'),
]
lesson=dict(meta=dict(standard=2,pages='8 to 15',requireRefs=True),sections=sections,panels=panels,vocab=vocab,cards=list(vocab),matchWords=True,
            mc=dict(mode='boss',intro='Practice written for this comic from the book. Follow the unexpected visitor, the quarrel, and the doctor’s response.',items=mc),
            tf=dict(mode='fib',intro='Practice written for this comic. Check each claim against the book.',items=tf),fill=fill,qa=qa,deep=deep,order=order,cause=cause,bookQuotes=book_quotes,
            badge=dict(name='Careful Reader of Black Dog’s Visit'))
if (W/'layout-fixes.json').exists():
    fixes=json.loads((W/'layout-fixes.json').read_text())
    for p in panels:
        for ix,values in fixes.get(Path(p['img']).stem,{}).items():p['bubbles'][int(ix)].update(values)
CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=1)+';\n')
(W/'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qae,ensure_ascii=False,indent=1)+'\n')
exceptions=[f'vocab|{key}|Meaning written for this comic, checked against Reader context p. {pg}.' for key,word,definition,pg in vdefs]
exceptions += ['neg|mc-2|Never describes Jim’s unfamiliarity with the visitor, not whether he is setting breakfast.',
               'neg|tf-6|The counterfactual had it not been intercepted confirms that the signboard did intercept the cut.',
               'neg|tf-8|No idea refers to the family’s uncertainty, not the doctor’s reason for visiting.',
               'neg|mc-10|The counterfactual says the cut would have struck Black Dog had it not been intercepted; the positive answer correctly names the intercepting signboard.',
               'neg|mc-14|No idea refers to Jim and his mother’s uncertainty; it does not negate the doctor’s stated visit to Jim’s father.',
               'neg|mc-15|The doctor rejects a wound with No, then positively states that the captain has had a stroke.']
(W/'align-exceptions.txt').write_text('\n'.join(exceptions)+'\n')
(W/'PANEL-PLAN.md').write_text('''# Chapter 2 panel plan

34 pictures in Reader order: A 7 arrival panels; B 7 waiting panels; C 7 quarrel and escape panels; D 6 collapse and rescue panels; E 7 doctor and rest panels. Fourteen core panels cover every section.

19 Boss Practice questions, 10 Fact/Fib, two checkpoint questions per section, 8 book-word fills, 8 vocabulary cards, 4 core Q&A (three verbatim guide questions/models plus one Reader sample), four deep prompts, and order, cause/effect, book quotation and word-match games. No map is needed.

Keep the stroke’s cause uncertain. Missing fingers are healed; Black Dog’s left shoulder wound and the bloodletting stay outside the art. The captain’s right-cheek scar remains healed and on the correct side. The signboard is unlettered. Tattoo words remain quoted in text, never in generated art. No invented ghost or literal cat/mouse.
''')
readme=['# Chapter 2: panel-to-page rows','','| Panel | Picture | Printed Reader page | Main idea |','|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['', '## Teacher Guide and Reader decisions','',
 '- Guide PDF p.11 Q1–3 and their answers are preserved word for word. Q3 explicitly leaves the stroke’s cause uncertain; a separate note also preserves the Reader’s limits. The comic does not diagnose a single cause.',
 '- A fourth core Q&A question and model are labeled Practice/sample and supported by verbatim Reader evidence. There are no official scoring keys: all Boss, Fact/Fib and fill answers are Reader practice; keys.json is unchanged.',
 '- The Reader’s bloodletting is retold as an event in the story, without procedural teaching or visible treatment. Sword injury, blood, tattoo writing and the hanging tattoo are excluded from art. The text retains consequential events.',
 '- Cross-page quotations include the walk (pp.8–9), door comparison (pp.9–10), diagnosis (pp.13–14) and drinking warning (pp.14–15). The signboard sentence spans pp.11–13 because p.12 is an illustration without narrative.',
 '- Eight vocabulary definitions are child-friendly meanings written for this comic and documented in align-exceptions.txt. They are not represented as printed guide definitions.',
 '- Black Dog’s missing left fingers, Billy’s right-cheek scar, and Black Dog’s injured left shoulder follow the Reader. Art shows no fresh wound. Black Dog is a person, never an animal.',
 '- No map is needed; the chapter follows one visit to the inn and supplies no map-based task.', '']
(W/'readme-rows.md').write_text('\n'.join(readme))
print(f'Chapter 2: {len(panels)} panels; {len(core)} core; {len(mc)} Boss; {len(tf)} Fact/Fib; 8 fills; 4 Q&A; 4 deep.')
