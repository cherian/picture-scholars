#!/usr/bin/env python3
"""Rebuild Chapter15 content from reviewed Reader quotations; no image writes."""
import os
import json
from pathlib import Path

W = Path(__file__).resolve().parent
CH = W.parent.parent / 'ch15-bishop-dined'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. No town, castle, houses or bridge unless named.'
        ' One continuous full-bleed watercolor illustration, no text, frame, border, white margin or blank band.'
        ' Faces and action below the upper quarter; the same natural scene continues above. No blood, wounds, dead animals, bodies or cruel contact.')
DISGUISE = ('Robin has a dirt-stained face, an old wool cap with a tail over one ear and hair poking through a hole in its top,'
            ' and a tattered long cloak over his hunter’s clothes. His six roadside companions, including Will Scarlet and Much, are likewise in ragged dirty shepherd disguises;'
            ' override only those roadside men’s usual fine clothes. Do not disguise Little John or Will Stutely. Keep Robin’s roadside party in disguise throughout this day.')
scenes = []
panels = []

def P(sec, pg, slug, caption, book, scene, who, speech, core=False, vocab=None, thought=False):
    if DISGUISE in scene:
        scene = scene.replace(DISGUISE, '')
        # Apply costumes only to people already in this scene, never add a cast.
        for token, costume in {
            '{ROBIN}': ' (clothing override: dirt-stained face, old wool cap with a tail over one ear and hair through a hole in its top, tattered long cloak over hunter’s clothes)',
            '{WILL}': ' (clothing override: ragged dirty shepherd clothes, not his usual scarlet silk)',
            '{MUCH}': ' (clothing override: ragged dirty shepherd clothes, not his usual cook’s apron)',
        }.items():
            scene = scene.replace(token, token + costume)
    n = len(panels) + 1
    b = dict(who=who, text=speech, kind='thought' if thought else 'speech', x=4, y=4, w=55)
    if thought: b['notail'] = True
    else: b['sx'] = 30
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=caption, caption=caption,
             book=book, bubbles=[b])
    if core: p['core'] = True
    if vocab: p['vocab'] = vocab
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0], scene + EDGE))

sections = {'a':'A dinner trap', 'b':'The Bishop gives orders', 'c':'The trap closes',
            'd':'An unwilling dinner guest', 'e':'The price of dinner'}

P('a','192-193','welcome-news',
  'Robin heard that the Bishop of Hereford would ride through the forest that morning. This was soon after Sir Richard’s visit.',
  'Not many days after Sir Richard of the Lea came to Sherwood Forest, word reached Robin Hood that the Bishop of Hereford would be riding that way on that morning.',
  '{ROBIN} alone in {SHERWOOD}, his face brightening at news he has heard; no messenger or Bishop visible.',
  'Robin Hood','I have long wanted to entertain the Bishop!',True)
P('a','192-193','dinner-plan',
  'Robin ordered his men to kill a deer. He meant to make the Bishop dine with him—and pay well for dinner.',
  'The Bishop of Hereford shall dine with me today and pay well for his dinner.',
  '{ROBIN} on the left speaks to {MUCH} on the right in {SHERWOOD}. No deer or cooking visible yet.',
  'Robin Hood','The Bishop shall dine with me and pay well!')
P('a',193,'beside-highway',
  'Much asked whether to prepare the deer at their usual place. Robin chose the highway instead, where they could watch for the Bishop.',
  'We will dress it by the highway side and watch for the Bishop closely, in case he should ride some other way.',
  '{ROBIN} points toward a country highway beside {SHERWOOD}, with {MUCH} listening. No deer or buildings.',
  'Robin Hood','We will wait beside the highway.',vocab=['dress'])
P('a',193,'watch-other-roads',
  'Most of the band went with Little John and Will Stutely to watch other roads through the forest.',
  'So Robin gave his orders, and most of his men went to different parts of the forest, under Will Stutely and Little John, to watch other roads.',
  '{JOHN} and {STUTELY} stand near a fork in forest paths, giving directions to a group of {OUTLAWS}. No road signs.',
  'Little John','We will watch the other roads.',True)
P('a','193-194','seven-shepherds',
  'Robin stayed on the main road with six men, including Will Scarlet and Much. All seven disguised themselves as shepherds.',
  'Robin Hood took six of his men, including Will Scarlet and Much, and placed himself in full view on the main road. This little company disguised themselves as shepherds.',
  'Exactly seven men stand beside a forest highway: {ROBIN}, {WILL}, {MUCH}, and four unnamed adult outlaws in ragged dirty shepherd clothes. '+DISGUISE+' No sheep are present.',
  'Robin Hood','Today we look like shepherds.',True)
P('a',194,'ragged-disguise',
  'Robin’s wool cap had a hole with hair poking through. Dirt covered his face, and a ragged cloak hid his hunter’s clothes.',
  'Robin had an old wool cap, with a tail to it, hanging over his ear, and a shock of hair stood straight up through a hole in the top.',
  'Close view of {ROBIN} alone beside a woodland road. '+DISGUISE+' Show the hole in the cap and the tuft of hair clearly.',
  'Robin Hood','Would you recognize me?',thought=True)
P('b',194,'bishop-approaches',
  'The men prepared to cook their deer over a small fire. The portly Bishop rode toward them with ten armed men behind him.',
  'They quickly shot themselves a deer and were preparing to cook it over a small fire, when a little dust was seen blowing along the highway and out of it came the portly Bishop, cantering along, with ten men-at-arms at his heels.',
  'A forest highway: {BISHOP} rides a horse at the front of exactly ten mounted medieval men-at-arms. Only these eleven riders appear. Dust rises behind them. Crop out the cooking party entirely; no deer carcass.',
  'The Bishop','Who is using the King’s deer?',True,['portly'])
P('b',194,'sharp-question',
  'The Bishop rode straight toward the disguised outlaws. He sharply questioned their right to take the King’s deer.',
  '“Who are you to make so free with the King’s deer?” he asked sharply.',
  'Close view of mounted {BISHOP} on the right sternly addressing standing {ROBIN} on the left by the woodland road. '+DISGUISE+' Guards and companions are outside this tight view.',
  'The Bishop','Who lets you use the King’s deer?')
P('b',194,'shepherd-answer',
  'Robin tugged awkwardly at his cap and claimed they were shepherds. He was keeping up the disguise.',
  '“We are shepherds,” answered Robin Hood, pulling at his cap awkwardly.',
  '{ROBIN} alone in a close view beside the woodland highway, tugging at his old wool cap as he speaks to someone out of view. '+DISGUISE,
  'Robin Hood','We are shepherds.')
P('b',194,'feast-day',
  'Robin said it was a feast day. The men wanted to be merry and eat deer where so many deer lived.',
  'It’s one of our feast days, and we wish to be merry and dine on deer, out here where they are so many.',
  '{ROBIN} on the left speaks calmly to mounted {BISHOP} on the right, by a woodland road. '+DISGUISE+' No deer or food visible in this close two-person view.',
  'Robin Hood','It is one of our feast days.')
P('b',195,'guard-names-bishop',
  'Robin asked the visitor’s name. An angry guard announced that this was the Bishop of Hereford and demanded polite speech.',
  '“It’s my lord Bishop of Hereford, fellow!” interjected one of the guards fiercely. “See that you keep a civil tongue in your head.”',
  'One mounted medieval guard on the right sternly addresses standing {ROBIN} on the left beside a woodland road. '+DISGUISE+' Only those two people are visible.',
  'A guard','Speak civilly to the Bishop of Hereford!',vocab=['civil'])
P('b',195,'mind-own-flocks',
  'Will Scarlet answered with a sharp joke. A churchman, he said, should mind his own flocks instead of theirs.',
  '“If he is a churchman,” retorted Will Scarlet, “he would do better to mind his own flocks rather than concern himself with ours.”',
  'Close view of {WILL} standing on the left and speaking firmly to mounted {BISHOP} on the right by the woodland road. '+DISGUISE+' Will wears ragged shepherd clothes, not scarlet silk.',
  'Will Scarlet','Mind your own flocks, my lord!')
P('b',195,'sheriff-threat',
  'The Bishop called them rude and ordered them to leave their stolen roast. He would take them before the Sheriff of Nottingham.',
  'Quit your stolen roast and march along with me, for you shall be brought before the Sheriff of Nottingham immediately.',
  'Mounted {BISHOP} in the right half of the image points down the woodland highway as he gives an angry order. Only the Bishop appears in this close view; no food or weapons in use.',
  'The Bishop','You shall go before the Sheriff!',True)
P('c',195,'robin-kneels',
  'Robin knelt and asked for pardon. He reminded the Bishop that taking lives did not suit his religious calling.',
  '“Pardon, your excellence!” said Robin, dropping on his knees. “Pardon, I pray you. It does not become your calling to take so many lives away.”',
  '{ROBIN} kneels on the left side of a woodland road, speaking up to {BISHOP} who remains mounted on the right. '+DISGUISE+' No one touches or harms another.',
  'Robin Hood','Does taking lives suit your calling?',True,['calling'])
P('c',195,'no-mercy',
  'The Bishop refused mercy. He said he would pardon them when he saw them hanged, and ordered his men to seize them.',
  '“I’ll pardon you when I see you hanged!” said the Bishop. “Seize them, men!”',
  'Close view of {BISHOP} mounted on a horse, giving an angry order. The upper forest canopy remains calm. No prisoners, ropes, gallows, violence or contact shown.',
  'The Bishop','Seize them!')
P('c',195,'hidden-horn',
  'Robin sprang away before the guards could seize him. From under his ragged cloak he drew his horn and summoned the band.',
  'But Robin had already sprung away. And from underneath his ragged cloak he drew his trusty horn and blew those piercing notes that summoned the band.',
  '{ROBIN} alone standing safely beside the woodland road and blowing a horn held in his hands, tattered cloak drawn aside. '+DISGUISE+' No guard touching him.',
  'Robin Hood','Come, my band!',True)
P('c','195-196','escape-blocked',
  'The Bishop realized it was a trap. He turned his horse to flee, but his own men blocked his way.',
  'Being a coward, he wheeled his horse sharply and would have ridden off down the road, but his own men blocked his way.',
  '{BISHOP} on his horse tries to turn on a woodland road, facing three of his own mounted guards who block the narrow space ahead. The other guards are outside the crop. No collision or falling.',
  'The Bishop','Let me past!',thought=True)
P('c',196,'outlaws-emerge',
  'Little John’s men appeared on one side. Will Stutely’s men came from the other. The Bishop was surrounded.',
  'Little John’s men came from one side and Will Stutely’s from the other.',
  'A woodland highway: {JOHN} and a small group of {OUTLAWS} emerge from bushes on the left; {STUTELY} and another small group of {OUTLAWS} emerge from the right. No clashing weapons. Bishop is out of frame.',
  'Little John','The band is here!',True)
P('c',196,'begging-pardon',
  'Now a prisoner, the Bishop begged for the mercy he had refused. He said he would have taken another road if he had known.',
  '“O pardon, O pardon, I pray you,” said the Bishop. “For if I had known it was you, I’d have gone some other way.”',
  'Close view of {BISHOP} with a worried face asking standing {ROBIN} for mercy beside a woodland road. Crop both at chest level so no unproved dismount is shown. '+DISGUISE+' No restraints or contact.',
  'The Bishop','If I had known, I would have gone another way!')
P('c',196,'dinner-insistence',
  'Robin said he would treat the Bishop better than the Bishop had meant to treat him. The unwanted dinner invitation still stood.',
  'I will even treat you better than you would have treated me. Come along with me. I have already planned for you to dine with me this day.',
  'Chest-level view of {ROBIN} on the left addressing anxious {BISHOP} on the right in {SHERWOOD}. '+DISGUISE+' No rough handling or ropes.',
  'Robin Hood','You will dine with me today.')
P('d',196,'forest-journey',
  'The Bishop was dragged away, and his horse carried the half-cooked venison. The outlaws took the whole company toward a clearing near Barnesdale.',
  'So the unwilling bishop was dragged away, with the half-cooked venison upon the back of his own horse; and Robin and his band took charge of the whole company and led them through the forest till they came to an open space near Barnesdale.',
  'Non-graphic upper-body view of {ROBIN} leading a woodland journey, with {JOHN}, {STUTELY}, {OUTLAWS}, an unwilling {BISHOP} and his guards following. '+DISGUISE+' Focus on faces and the forest path; crop out the horse cargo. Crop out legs and hands, so no dragging contact, bonds or carcass is visible.',
  'Robin Hood','On to the clearing near Barnesdale.')
P('d',196,'cooking-again',
  'In the clearing, Much resumed cooking. A second, fatter deer also roasted on the other side of the fire.',
  'Much, the miller’s son, began roasting the deer again, while another and fatter beast was set to sizzle on the other side of the fire.',
  '{MUCH} tends a small fire in a forest clearing near Barnesdale. '+DISGUISE+' Show only prepared browned venison pieces on simple cooking supports on either side, not whole animals, bones or gore. Much is the only visible person.',
  'Much','Dinner is cooking again.',vocab=['venison'])
P('d','196-197','hungry-bishop',
  'The smell reached the Bishop. His morning ride had made him hungry, so he readily answered the call to dinner.',
  'The morning’s ride had made him hungry, and he did not hesitate when they called him to dinner.',
  'Close view of {BISHOP} alone in a forest clearing, sniffing the air with interest and looking toward a meal outside the image. Warm late-day woodland light.',
  'The Bishop','That does smell good.',thought=True)
P('d',197,'beside-robin',
  'Robin placed his unwilling guest beside himself. The Bishop settled down to eat.',
  'Robin gave him the place beside himself, and the Bishop prepared to eat.',
  'Exactly two men seated together in a woodland clearing: {ROBIN} on the left and {BISHOP} on the right, with cooked venison steaks on simple dishes and horn tankards before them. '+DISGUISE+' No extra people.',
  'Robin Hood','Sit here beside me.',True)
P('d',197,'grace-first',
  'Robin reminded the Bishop to say grace—a prayer before eating. Their own chaplain was away. The Bishop reddened and hurried through the prayer in Latin.',
  'The Bishop reddened, but pronounced grace in Latin hastily and then settled himself to make the best of his lot.',
  '{BISHOP} seated on the right with hands held for prayer, slightly embarrassed; {ROBIN} seated quietly beside him on the left. Cooked food remains untouched on dishes. '+DISGUISE+' No Tuck in the scene.',
  'Robin Hood','Please say grace for us.',True,['grace','chaplain'])
P('d',197,'laughter-and-wine',
  'The Bishop began smiling at the jokes. Will Stutely kept refilling his wine, and the afternoon wore on toward sunset.',
  'Stutely filled the Bishop’s tankard with wine each time he emptied it, and the Bishop got mellower and mellower as the afternoon shadows lengthened on towards sunset.',
  '{STUTELY} stands and pours wine from a plain jug into seated {BISHOP}’s horn tankard in a woodland clearing; {ROBIN} sits beside the Bishop. '+DISGUISE+' Adults only, no spilling or drunken caricature.',
  'The Bishop','I must remember how late it is.',thought=True)
P('d','197-198','dinner-cost',
  'At dusk the Bishop worried about the price of his dinner. Robin had drunk only one cup of ale and stayed sober.',
  '“I wish,” said he gravely to Robin, who had soberly drunk only one cup of ale, “that you would tell me what I owe you.',
  'In dusk light, seated {BISHOP} on the right speaks worriedly to seated {ROBIN} on the left in the forest clearing. '+DISGUISE+' Empty dishes and horn tankards, no additional people.',
  'The Bishop','What do I owe you?',vocab=['soberly'])
P('e',198,'saddlebags',
  'Little John went to the saddlebags. The Bishop had collected Sir Richard’s debt that very morning and was carrying it home.',
  'He had collected Sir Richard’s debt that very morning and was even then carrying it home.',
  '{JOHN} stands beside the Bishop’s horse in a woodland clearing, examining its saddlebags. The Bishop remains seated in the clearing in the background, watching and speaking. Only John, the Bishop and the horse appear. No coins scattered yet.',
  'The Bishop','The gold is for the church!',True)
P('e',198,'gold-returns',
  'Little John spread the Bishop’s cloak on the ground and poured out four hundred gold pieces. It was the very money Robin had lent Sir Richard!',
  'But Little John had already gone to the saddlebags, and when he returned he laid the Bishop’s cloak on the ground and poured out four hundred glittering gold pieces. It was the identical money Robin lent Sir Richard a short while before!',
  '{JOHN} pours a generous heap of plain gold coins onto the Bishop’s rich cloak spread on the forest ground. {ROBIN} and {BISHOP} look down at it. '+DISGUISE+' Bishop’s outer cloak is off and beneath the coins. No numbers or writing on coins.',
  'Little John','Here is the gold from the saddlebags!',True,['identical'])
P('e','198-199','robin-accuses',
  'Robin said the dinner was free, but he would take the gold to help others. He accused the Bishop of robbing and oppressing poor people.',
  'But on account of those you have robbed and oppressed I take this money, and I will use it to a far more worthy purpose than you would.',
  '{ROBIN} on the left addresses {BISHOP} on the right sternly but without touching him. Gold lies on the Bishop’s cloak between them in the forest clearing. '+DISGUISE+' Bishop wears his robe without outer cloak.',
  'Robin Hood','You should aid poor people, not oppress them.',True,['oppress'])
P('e','199-200','forced-dance',
  'The Bishop refused to sing or dance. Little John seized him and forced him to dance while the band laughed. At last the Bishop sank down, exhausted.',
  'Then we must help you,” said Little John, and he seized the fat, struggling churchman and began to hop up and down.',
  'Non-graphic view focusing only on {ALLAN} playing his harp in the woodland clearing as Robin has called for music. The forced dance happens outside this view; do not depict the Bishop, contact, humiliation, a fall, or injury.',
  'Allan-a-Dale','Robin has called for music.',thought=True)
P('e',200,'backward-ride',
  'Little John set the exhausted Bishop on his horse facing its tail. He led the horse toward the highway and sent the Bishop toward Nottingham.',
  'Little John picked him up as though he were a log of wood and, carrying him to his horse, set him on it facing the animal’s tail.',
  '{BISHOP} sits securely but unhappily backwards on his horse, facing its tail, on a woodland path; {JOHN} stands by the horse’s head holding its bridle and leading it slowly. Horse head points right, Bishop’s face points left. No fall, injury or rough contact. Bishop in robe without his outer cloak.',
  'Little John','This way to the high road.',True)

image_alts = [
 'Robin’s face brightens as he thinks about the Bishop’s visit.',
 'Robin tells Much his plan for the Bishop’s dinner.',
 'Robin points out the highway to Much.',
 'Little John and Will Stutely direct outlaws toward forest paths.',
 'Robin and six men stand beside the road in ragged shepherd disguises.',
 'Hair pokes through a hole in Robin’s old wool cap above his dirt-stained face.',
 'The Bishop rides along the highway with ten armed men behind him.',
 'The mounted Bishop questions Robin beside the woodland road.',
 'Robin tugs at his old cap as he speaks.',
 'Robin calmly answers the mounted Bishop.',
 'A mounted guard sternly addresses Robin.',
 'Will Scarlet, dressed as a shepherd, answers the Bishop.',
 'The mounted Bishop angrily points down the highway.',
 'Robin kneels before the Bishop, who remains on his horse.',
 'The Bishop gives an angry order from his horse.',
 'Robin blows the horn he has drawn from under his cloak.',
 'The Bishop turns his horse but finds his guards blocking the road.',
 'Little John’s group and Will Stutely’s group emerge on opposite sides of the road.',
 'The worried Bishop pleads with Robin.',
 'Robin speaks firmly to the anxious Bishop.',
 'An upper-body view shows Robin leading the Bishop and the company through the forest.',
 'Much tends prepared venison over a small fire in the clearing.',
 'The Bishop sniffs the air with interest.',
 'Robin and the Bishop sit together with the meal before them.',
 'The Bishop pauses for prayer beside Robin before the meal.',
 'Will Stutely pours wine into the Bishop’s horn tankard.',
 'The Bishop speaks worriedly to Robin as dusk falls.',
 'Little John examines the horse’s saddlebags while the Bishop remains seated behind him.',
 'Little John pours gold onto the Bishop’s cloak while Robin and the Bishop watch.',
 'Robin sternly addresses the Bishop with the gold between them.',
 'Allan-a-Dale plays his harp; the forced dance is outside the picture.',
 'The Bishop faces his horse’s tail while Little John leads it toward the road.',
]
assert len(image_alts) == len(panels)
for panel, alt in zip(panels, image_alts):
    panel['alt'] = alt

V = {}
vdefs = [
 ('portly','Having a large, round body.',194,'Teacher’s Guide, Vocabulary List 3; used in the Reader (p. 194). Meaning written for this comic.'),
 ('dress','To prepare an animal’s meat for cooking.',193,''),
 ('civil','Polite and respectful.',195,''),
 ('calling','The work or duty a person feels they should do.',195,''),
 ('venison','Meat from a deer.',196,''),
 ('grace','A prayer of thanks said before a meal.',197,''),
 ('chaplain','A person who leads prayers and gives religious care to a group.',197,''),
 ('soberly','Without becoming drunk.',197,''),
 ('identical','Exactly the same.',198,''),
 ('oppress','To treat people cruelly or unfairly by using power over them.',199,'')]
for word,meaning,pg,src in vdefs:
    V[word] = {'w':word,'d':meaning,'src':src or f'Meaning written for this comic; the word is used in the book (p. {pg}).'}

def Q(n,sec,q,options,a,ev,pg,why=None):
    item=dict(id=f'mc-{n}',q=q,o=options,a=a,evidence=ev,src='Practice',why=why or f'{options[a]} (p. {pg}).')
    if sec:item['sec']=sec
    return item

mc=[
 Q(1,'a','Whom did Robin expect to ride through the forest?', ['The Sheriff’s daughter','The Bishop of Hereford','Queen Eleanor','Middle the tinker'],1,panels[0]['book'],192),
 Q(2,'a','Where did Robin want to prepare the deer?', ['Inside a castle','At a church','By the highway side','In London'],2,'We will dress it by the highway side and watch for the Bishop closely, in case he should ride some other way.',193),
 Q(3,None,'Who led men to watch the other roads?', ['Will Stutely and Little John','The Bishop and his guards','Sir Richard and his son','Allan and his wife'],0,panels[3]['book'],193),
 Q(4,None,'What did Robin’s roadside company disguise themselves as?', ['Royal archers','Merchants','Knights','Shepherds'],3,'This little company disguised themselves as shepherds.','193–194',why='Shepherds (pp. 193–194).'),
 Q(5,'b','Who rode at the Bishop’s heels?', ['Ten men-at-arms','The Queen’s ladies','A company of tinkers','Friar Tuck’s dogs'],0,panels[6]['book'],194),
 Q(6,'b','Where did the Bishop say he would take the men?', ['To Queen Eleanor','Before the Sheriff of Nottingham','To Sir Richard’s castle','To a tournament'],1,panels[12]['book'],195),
 Q(7,None,'What did Will Scarlet say the Bishop should mind?', ['His horse’s saddle','The King’s targets','His own flocks','Robin’s dinner bill'],2,panels[11]['book'],195),
 Q(8,'c','What did Robin draw from beneath his cloak?', ['A warrant','A harp','A purse','His trusty horn'],3,panels[15]['book'],195),
 Q(9,'c','What blocked the Bishop’s escape?', ['His own men','A fallen tower','A flock of sheep','A broken bridge'],0,panels[16]['book'],'195–196'),
 Q(10,None,'Who came from the two sides of the road?', ['The King’s archers and the Sheriff','Little John’s men and Will Stutely’s men','The Queen and her ladies','Sir Richard and his family'],1,panels[17]['book'],196),
 Q(11,'d','Where did the outlaws lead the company?', ['To London’s court','To a village church','To an open space near Barnesdale','To a tournament field'],2,panels[20]['book'],196),
 Q(12,'d','Who began roasting the deer again?', ['The Bishop','Will Stutely','Maid Marian','Much, the miller’s son'],3,panels[21]['book'],196),
 Q(13,None,'What had made the Bishop hungry?', ['The morning’s ride','A night of singing','The archery contest','A long swim'],0,panels[22]['book'],197),
 Q(14,None,'In what language did the Bishop say grace?', ['Welsh','Latin','French','English'],1,panels[24]['book'],197),
 Q(15,None,'Who kept filling the Bishop’s tankard?', ['Sir Richard','The Sheriff','Stutely','The tinker'],2,panels[25]['book'],197),
 Q(16,'e','Whose debt had the Bishop collected that morning?', ['Allan-a-Dale’s','The Sheriff’s','Queen Eleanor’s','Sir Richard’s debt'],3,panels[27]['book'],198),
 Q(17,'e','What did Little John pour out on the cloak?', ['Four hundred glittering gold pieces','A bag of fine flour','A silver bugle','A handful of pebbles'],0,panels[28]['book'],198),
 Q(18,None,'Where had this gold come from before the Bishop received it?', ['The King’s prize chest','Robin’s loan to Sir Richard','The tinker’s workshop','The Sheriff’s wedding gift'],1,'It was the identical money Robin lent Sir Richard a short while before!',198),
 Q(19,None,'What did Robin say he would do with the money?', ['Keep it for the Bishop','Give it to the Sheriff','Use it for a far more worthy purpose','Hide it in London'],2,panels[29]['book'],199),
 Q(20,None,'Which way did the Bishop face on his horse at the end?', ['Toward the horse’s head','Toward a church door','Toward Little John’s face','Toward the animal’s tail'],3,panels[31]['book'],200)
]

def F(n,sec,statement,answer,why,ev):
    m={'id':f'tf-{n}','evidence':ev}
    if sec:m['sec']=sec
    return [statement,answer,why,m]
tf=[
 F(1,'a','Robin meant to make the Bishop pay well for dinner.',True,'Fact. Robin said the Bishop would dine with him and pay well (p. 193).',panels[1]['book']),
 F(2,None,'Robin wore a new silk cap for his disguise.',False,'Fib. He wore an old wool cap with a hole in the top (p. 194).',panels[5]['book']),
 F(3,'b','Robin said his company were shepherds.',True,'Fact. Robin answered that they were shepherds (p. 194).',panels[8]['book']),
 F(4,'c','The Bishop offered pardon as soon as Robin asked.',False,'Fib. He said he would pardon them when he saw them hanged (p. 195).',panels[14]['book']),
 F(5,None,'The Bishop’s own men blocked his attempted escape.',True,'Fact. His own men blocked his way (pp. 195–196).',panels[16]['book']),
 F(6,'d','Robin placed the Bishop beside himself at dinner.',True,'Fact. Robin gave him the place beside himself (p. 197).',panels[23]['book']),
 F(7,None,'The Bishop said grace in English.',False,'Fib. The Bishop pronounced grace in Latin (p. 197).',panels[24]['book']),
 F(8,'e','The gold was the money Robin had lent Sir Richard.',True,'Fact. It was the identical money Robin lent Sir Richard (p. 198).','It was the identical money Robin lent Sir Richard a short while before!'),
 F(9,None,'The Bishop agreed at once to sing for the outlaws.',False,'Fib. He refused to sing or dance (p. 199).','“Neither will I do,” snarled the Bishop.'),
 F(10,None,'Little John set the Bishop on the horse facing its head.',False,'Fib. Little John set him facing the animal’s tail (p. 200).',panels[31]['book'])
]

order={'title':'Put it in order','prompt':'Follow the trap, the meal, and the gold.','steps':[]}
for i,(text,pn) in enumerate([
 ('Robin plans the Bishop’s dinner.',2),('Robin’s men disguise themselves as shepherds.',5),
 ('Robin sounds his horn.',16),('The outlaws lead the company near Barnesdale.',21),
 ('The Bishop says grace in Latin.',25),('Little John pours out the gold.',29),
 ('Little John sets the Bishop on his horse facing its tail.',32)],1):
    step={'id':f'o{i}','text':text,'evidence':panels[pn-1]['book']}
    if i>1:step['after']=f'o{i-1}'
    order['steps'].append(step)

fill={'title':'Fill in the blanks','intro':'Choose the Reader’s exact word. One word in the bank is extra.','banks':[
 {'id':'book','title':'Sentences from the book','note':'These sentences come from Chapter 15.','extra':['castle'],'items':[
 {'id':'fill-cap','src':'book','pg':194,'a':['cap'],'s':'Robin had an old wool ___, with a tail to it, hanging over his ear, and a shock of hair stood straight up through a hole in the top.'},
 {'id':'fill-shepherds','src':'book','pg':'193-194','a':['shepherds'],'s':'This little company disguised themselves as ___.'},
 {'id':'fill-horn','src':'book','pg':195,'a':['horn'],'s':'And from underneath his ragged cloak he drew his trusty ___ and blew those piercing notes that summoned the band.'},
 {'id':'fill-hungry','src':'book','pg':197,'a':['hungry'],'s':'The morning’s ride had made him ___, and he did not hesitate when they called him to dinner.'},
 {'id':'fill-place','src':'book','pg':197,'a':['place'],'s':'Robin gave him the ___ beside himself, and the Bishop prepared to eat.'},
 {'id':'fill-Latin','src':'book','pg':197,'a':['Latin'],'s':'The Bishop reddened, but pronounced grace in ___ hastily and then settled himself to make the best of his lot.'},
 {'id':'fill-debt','src':'book','pg':198,'a':['debt'],'s':'He had collected Sir Richard’s ___ that very morning and was even then carrying it home.'},
 {'id':'fill-identical','src':'book','pg':198,'a':['identical'],'s':'It was the ___ money Robin lent Sir Richard a short while before!'}]}]}

def D(level,q,starter,premises,look,talk):
    return dict(id='deep-'+level,level=level,q=q,starter=starter,
                premises=[dict(text=t,pg=p) for t,p in premises],look=[dict(point=t,pg=p) for t,p in look],talk=talk)
deep=[
 D('why','Why does the Bishop become Robin’s prisoner instead of taking the disguised men to the Sheriff?',
   'The Bishop cannot carry out his order because...',
   [('Robin blew his horn and summoned the band.',195),('The Bishop’s own men blocked his way, and outlaws came from both sides.','195-196')],
   [('You explained how Robin summoned the band.',195),('You used the blocked escape and the outlaws on both sides.','195-196')],
   'Which part of Robin’s preparation makes the trap work?'),
 D('compare','Compare the Bishop’s demand for punishment with Robin’s treatment of his prisoner.',
   'The Bishop threatens to... Robin instead...',
   [('The Bishop said he would pardon them when he saw them hanged.',195),('Robin gave the Bishop dinner, took the gold, and let him go.','197-200')],
   [('You compared the threat to hang the men with the meal and release.','195-200'),('You also considered the money taken and the forced dance.','198-200')],
   'Does treating someone better than they planned to treat you make every part of your treatment fair?'),
 D('whatif','What might Robin do with the Bishop’s gold next?',
   'Robin might use the money to... because...',
   [('Robin said he would use the money to aid his friend.','198-199'),('Robin said he would use it for a far more worthy purpose.',199)],
   [('You offered a possible use that fits Robin’s words.','198-199'),('You said might or could: this chapter does not show what happens next.',200)],
   'How is a prediction different from an event the book has already shown?'),
 D('judge','Was the way the outlaws treated the Bishop at the end fair? Use two details.',
   'I think their treatment was fair / unfair / partly fair because...',
   [('The Bishop had threatened to have the disguised men hanged.',195),('Little John forced the Bishop to dance and then set him on his horse facing its tail.','199-200')],
   [('You used the Bishop’s threat and at least one action by the outlaws.','195-200'),('You gave reasons for your judgment; either view can be supported.','195-200')],
   'What other choice could the outlaws have made after taking the gold?')
]

qa_rows=[
 ('Describe Robin Hood’s preparations when he hears the Bishop is coming.',
  'Robin orders a deer killed and prepared beside the highway. Most of the band went under Little John and Will Stutely to watch other roads. Robin and six men, including Will Scarlet and Much, took their place on the main road disguised as ragged shepherds.',
  [('A deer and a place beside the highway',193),('Men watch other roads',193),('Robin and six men dress as shepherds','193-194')],[2,3,4,5],True),
 ('Describe the Bishop’s behavior when he meets Robin and his men.',
  'He asked sharply who gave them permission to take the King’s deer. He calls them sassy and orders them before the Sheriff. When Robin asked for pardon, the Bishop threatens hanging and orders his men to seize them.',
  [('He questions them sharply',194),('He orders them to the Sheriff',195),('He threatens hanging instead of pardon',195)],[8,13,15],True),
 ('What does Robin mean when he tells the Bishop, “It does not become your calling to take so many lives away?”',
  'Robin means that a churchman should show mercy instead of being ready to hang people. Robin asked for pardon. Later Robin says that the Bishop should use his office to help poor people instead of oppressing them.',
  [('Robin says a churchman should show mercy',195),('Robin says his office should aid people',199)],[14],False),
 ('Why do you think the Bishop reddens when Robin Hood must remind him to say grace?',
  'I think he knows he should have said grace before Robin reminded him. A churchman should lead them in prayer. The book says he reddens and says grace hastily in Latin. It does not say what he is thinking.',
  [('Robin reminds him to say grace',197),('The Bishop reddens and prays hastily; you said why you think he does so',197)],[25],False),
 ('What is ironic about the money Little John finds in the Bishop’s saddlebags?',
  'Robin has just lent Sir Richard the money to pay the Bishop. The Bishop collected that debt this morning, and now the same gold has come back to Robin’s band. The return of their own gold makes this ironic.',
  [('The Bishop collected Sir Richard’s debt that morning',198),('The gold is the identical money Robin lent Sir Richard',198)],[28,29],True),
 ('When the Bishop claims he is a poor man, what is Robin’s answer?',
  'Robin says the Bishop has been cruel to poor people when he should have helped them. He accuses the Bishop of robbery and oppression. Robin says he will take the money and use it for a more worthy purpose.',
  [('Robin accuses the Bishop of cruelty and robbery',199),('Robin says he will use the money for a worthy purpose',199)],[30],False),
 ('Are you bothered by the way Robin and his men treat the Bishop at the end of the story? Explain.',
  'Yes. The Bishop threatened them, but I am bothered that Little John forces him to dance until he is exhausted. To set him on his horse facing its tail also seems cruel to me. They could have let him go without the forced dance or the ride facing the horse’s tail. You may have a different answer, with reasons from the book.',
  [('You said what you think of the forced dance or the ride facing the horse’s tail','199-200'),('You also mentioned the Bishop’s threat to hang them',195)],[15,31,32],True)
]
qa={'title':'Answer in your own words','intro':'All seven questions are copied word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide gives no answers. These sample answers were written for this comic; opinion answers can differ.','items':[]}
QAE={}
for n,(q,model,look,pnums,core) in enumerate(qa_rows,1):
    item=dict(id=f'qa-{n}',tgq=n,q=q,model=model,modelSrc='sample',look=[dict(point=t,pg=p) for t,p in look])
    if core:item['core']=True
    if n in (4,7):item['note']='This answer includes interpretation or opinion. Support your view with the book.'
    qa['items'].append(item)
    QAE[item['id']]=[[int(str(panels[k-1]['pg']).split('-')[0]),panels[k-1]['book']] for k in pnums]
QAE['qa-1'][0]=[192,'I have long desired to entertain the bishop in the greenwood, and this is too good a chance to let slip. Come, men, kill me a good fat deer.']
QAE['qa-3'].append([199,'Does not the whole countryside speak of your cruelty to the poor and ignorant—you who should use your great office to aid instead of oppress them?'])
QAE['qa-4'].insert(0,[197,'Nay, my lord, but we are accustomed to say grace before eating'])
QAE['qa-6'][0][0]=199
QAE['qa-6'].insert(0,[199,'Have you not been guilty of far greater robbery than this, even though less open?'])
QAE['qa-7'].append([200,'At last he sank in a heap, fuddled with wine and quite exhausted.'])

data=dict(meta={'standard':2,'pages':'192 to 200','creditExtra':', with the relevant Vocabulary List 3 word portly; its meaning was written for this comic'},
          sections=sections,panels=panels,vocab=V,cards=list(V),matchWords=True,
          mc={'mode':'boss','title':'Boss quiz','intro':'Follow the Bishop’s changing fortunes in Chapter 15.','items':mc},
          tf={'mode':'fib','title':'Fact or Fib','intro':'Use what the Reader says.','items':tf},
          order=order,fill=fill,qa=qa,deep=deep,comicSays={'panels':[4,8,9,11,12,14,15,29]},
          badge={'name':'Careful Judge of the Greenwood'})
fix=W/'layout-fixes.json'
if fix.exists():
    for p in panels:
        for ix,values in json.loads(fix.read_text()).get(Path(p['img']).stem,{}).items():
            assert set(values)<={'x','y','w','sx','notail'}
            p['bubbles'][int(ix)].update(values)
CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')
(W/'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(QAE,ensure_ascii=False,indent=1)+'\n')
(W/'keys.json').write_text(json.dumps({'source':'Judy Gardner 2003 TG Chapter15 study questions, no supplied answers; List3 word portly used on Reader p194. All scored items are Reader practice; no official TG exercise key used.','answers':{},'vocab':['portly']},ensure_ascii=False,indent=1)+'\n')
exc='# Authored child-level definitions, checked in Reader context.\n'
exc+=''.join(f'vocab|{word}|Meaning written for this comic; used in Reader p{pg}; no definition is supplied there.\n' for word,_,pg,_ in vdefs)
exc+='neg|mc-1|Not many days describes elapsed time; it does not negate that the expected visitor is the Bishop.\nneg|mc-13|Did not hesitate describes his response to dinner; the same sentence explicitly says the ride made him hungry.\n'
(W/'align-exceptions.txt').write_text(exc)
(W/'PANEL-PLAN.md').write_text('# Chapter15 panel plan\n\n32panels: A6, B7, C7, D7, E5. Reader order, printed192–200.\n20Boss,10Fact/Fib,8Reader fill-ins,7exact TG Q&A(4core),4Think deep; order and comic dialogue games plus word match.\nNo graphic violence; coercion retained in text and open for critical discussion.\n')
print(f'Ch15: {len(panels)} panels, {sum(p.get("core",False) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fib, {len(qa_rows)} TG Q&A.')
