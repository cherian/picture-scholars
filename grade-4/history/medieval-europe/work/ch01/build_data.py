from pathlib import Path
import json, base64, io, re
from PIL import Image, ImageDraw

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch01-changing-times'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep all faces and action below the upper quarter, with sky or the same room continuing naturally to every edge. No frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
panels, scenes = [], []
def p(sec, slug, pg, cap, book, scene, bubble, vocab=(), core=False, mapkey=None):
    n = len(panels) + 1
    img = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=img+('.svg' if mapkey else '.webp'), alt=cap, caption=cap, book=book,
               bubbles=[dict(who='Guide',kind='speech',text=bubble,x=6,y=5,w=88,notail=True)], vocab=list(vocab))
    if core: row['core'] = True
    if mapkey: row['map'] = mapkey
    else: scenes.append((img,scene+SUFFIX))
    panels.append(row)

p('a','roads-to-rome',2,'Roads from across Europe led to Rome, the center of the empire.',
  'Rome was the center of the empire, and roads from all over Europe led there.',
  'A wide view along {ROMAN_ROAD} toward {ROME_LATE}. The road is empty; no people or animals. This is a natural landscape, not a map.',
  'Follow the roads to Rome.', ['empire'],True)
p('a','ideas-and-laws',2,'The emperor used the roads to spread Roman ideas and laws.',
  'These roads allowed the emperor to spread Roman ideas and laws throughout the vast empire.',
  'Inside a simple late-Roman stone hall, one Roman emperor in a purple-edged wool robe gives a closed blank scroll to one messenger in a tan tunic. Exactly two people. No crown or visible writing.',
  'The roads carried ideas and laws, too.')
p('a','messengers',2,'Messengers carried the emperor’s instructions to governors.',
  'With the system of roads, the emperor could send messengers to carry instructions to the regional governors.',
  'One Roman messenger in a tan tunic walks briskly along {ROMAN_ROAD}, carrying a closed scroll in a leather pouch. Open countryside, exactly one person and no animals.',
  'Instructions could travel across the empire.',core=True)
p('a','goods-and-taxes',2,'Goods and taxes traveled into Rome.',
  'Roads also allowed goods and taxes to travel across the empire into Rome. These goods and taxes kept the powerful Roman Empire running.',
  'Two late-Roman travelers in wool tunics carry a sack of goods and a small closed coin pouch along {ROMAN_ROAD} toward {ROME_LATE}. Exactly two people; no animals or wagon.',
  'Goods and taxes kept the empire running.')
p('a','soldiers-on-the-road',2,'Roman soldiers used roads to enforce the law and defend the empire.',
  'More important, perhaps, was that Roman soldiers used the roads. Their job was to enforce the law and put down any rebellions or attacks on the empire.',
  'Exactly four {ROMAN_SOLDIER} walk in an orderly group on {ROMAN_ROAD} through open countryside. Weapons lowered, no battle or injured people.',
  'Soldiers traveled along these same roads.',core=True)
p('a','stone-road','3-4','Roman roads carried goods across the empire.',
  'Roads like this one in Italy were used to carry goods across the Roman Empire.',
  'A close low view of {ROMAN_ROAD} winding through quiet Italian countryside. Worn fitted stones fill the lower foreground. No people, animals or buildings.',
  'A road could help hold an empire together.')
p('b','invaders-use-roads',4,'The roads also gave outside armies a way into Rome.',
  'The same roads that carried the Roman army out of Rome made it easy for outside invaders to march into the city.',
  'Exactly four non-Roman warriors wearing simple late-antique wool tunics, trousers and leather footwear walk on {ROMAN_ROAD} toward distant {ROME_LATE}. Plain shields and lowered spears, no combat, horned helmets or plate armor.',
  'Invaders could use Roman roads as well.', ['invader','decline'],True)
p('b','rival-generals',4,'Roman generals fought each other because each wanted to become emperor.',
  'Powerful Roman generals were fighting each other. Each general wanted to gain enough power to become emperor.',
  'Two rival late-Roman generals in plain mail and dark red cloaks face each other tensely in a stone courtyard. Exactly two people; hands empty, swords sheathed, no fight or wounds.',
  'Each general wanted the greatest power.')
p('b','trade-interrupted',4,'Fighting among the generals interrupted business, trade, and government.',
  'However, the fights among the generals undermined Roman law and order. The warring interrupted business, trade, and government.',
  'A late-Roman market stall stands closed beneath a simple stone portico. One worried merchant in a plain tunic stands beside covered baskets. Exactly one person, no soldiers or battle.',
  'Trade and government suffered.',core=True)
p('b','too-much-to-pay',4,'The empire could no longer pay for everything it needed.',
  'In addition, this large empire needed money to build roads, bridges, and buildings, as well as to pay administrators and soldiers. Over time, it became impossible to pay for everything.',
  'One late-Roman administrator in a gray tunic sits at a plain wooden table with a small pile of unmarked coins and an almost empty purse. Simple stone room. No writing or other people.',
  'Roads, buildings, and soldiers all needed money.')
p('c','beyond-boundaries',4,'Groups beyond Rome’s boundaries noticed its growing weakness.',
  'The Roman Empire grew weak enough in the 200s and 300s that it began to attract the attention of various groups that lived on the edges of the empire, or outside its boundaries.',
  'Exactly two late-antique travelers in plain wool tunics and trousers look toward a distant Roman boundary road from open grassy hills. No wall, gate, town or army.',
  'What was happening beyond Rome’s boundaries?', ['boundary'],True)
p('c','a-roman-label',5,'“Barbarians” was the Romans’ label for people with different languages and cultures.',
  'The Romans, who mostly spoke Greek and Latin, looked down on these people who spoke different languages and had different cultures. They labeled them “barbarians.”',
  'One Roman in a simple tunic and one non-Roman traveler in wool trousers and a cloak stand at a country road, talking with different hand gestures. Both are ordinary dignified people. Exactly two people, no weapons or buildings.',
  'That label tells us how Romans saw others.', ['uncultured','uncivilized'])
p('c','skilled-metal-workers',5,'Many of these groups had skilled workers who made beautiful metal objects.',
  'For example, many had skilled metal workers who created beautiful art, jewelry and coins.',
  'One late-antique non-Roman metalworker in a plain wool tunic sits at a small workbench shaping a delicate metal bracelet. Finished jewelry and plain unlettered coins nearby. Simple timber workshop with no outside buildings.',
  'Look at the skill in this work.',core=True)
p('c','many-different-groups',5,'The Roman label covered many different groups.',
  'The Romans referred to a number of groups as barbarians, including the Angles, the Saxons, the Huns, the Vandals, and the Goths (including the Ostrogoths and the Visigoths).',
  'Exactly four ordinary late-antique people with varied faces, wool tunics, trousers and plain cloaks stand along a country path. A respectful illustrative group, no national symbols, labeled costumes or weapons.',
  'One Roman word covered many peoples.')
p('c','angles-and-saxons',5,'The Angles and Saxons eventually drove the Romans out of England.',
  'The Angles and the Saxons lived in what is now Denmark and northern Germany. They eventually drove the Romans out of England.',
  'Two early Germanic warriors in wool tunics and trousers stand on a grassy English coast with plain round shields lowered. Exactly two people, no boats, battle, wounded people or buildings.',
  'The Angles and Saxons moved into England.')
p('c','rome-sacked',5,'The Goths and Vandals attacked and sacked Rome.',
  'The Goths and Vandals attacked and eventually sacked the city of Rome itself.',
  'An empty late-Roman city street after an attack, with a broken clay jar and damaged wooden doorway among low stone houses. No people, blood, bodies, fire or smoke. No Gothic or medieval architecture.',
  'To sack a city meant destruction and theft.', ['sack'])
p('c','meet-the-huns',5,'The Huns were a nomadic people from central Asia.',
  'They were a nomadic people from central Asia called the Huns.',
  'Exactly two Hun herders in practical late-antique wool riding coats, trousers and boots stand on a broad grassy treeless steppe with one horse each. No buildings or wagons.',
  'The Huns came from central Asia.')
p('c','empire-map',6,'Rome’s empire covered parts of Europe, Africa, and Asia.',
  'At its height, the Roman Empire covered parts of Europe, Africa, and Asia.',
  '', 'Find Rome and Constantinople on the map.',core=True,mapkey='empire')
p('d','steppe-herds',6,'The Huns raised sheep, cattle, and horses on the steppe.',
  'The Huns raised sheep, cattle, and horses on the steppe.',
  'One Hun herder in a plain wool coat stands among two sheep, one cow and one horse on a flat grassy treeless steppe. Exactly one person and the four named animals. No buildings.',
  'Their animals needed grass to eat.',core=True)
p('d','new-grazing-land',6,'When grasses dried up, the Huns moved to find new grazing land.',
  'As the seasons changed, and the available grasses dried up, the groups moved in search of new grazing lands for their livestock.',
  'Two Hun herders in wool riding coats lead two sheep and one cow across dry flat steppe grass toward greener grass. Exactly two people and three animals, no buildings or extra animals.',
  'New grass meant a new place to live.')
p('d','learning-to-ride',6,'Hun children learned to ride when they were young.',
  'As young children, they learned to ride horses.',
  'One young Hun child in a plain wool tunic and trousers sits steadily on one small horse on the open flat grassy steppe. Calm natural posture; no adults, weapons, buildings or other animals.',
  'Riding began in childhood.')
p('d','horsemen-and-archers',6,'The Huns were skilled horsemen and experts with bows and arrows.',
  'The Huns were skilled horsemen and experts with bows and arrows.',
  'One Hun rider in a wool coat sits on one horse at a halt, holding an unstrung bow and a closed quiver. Open steppe, no targets, battle or other people.',
  'Horse riding and archery were important skills.')
p('d','westward',7,'In the 300s, the Huns began moving westward across Europe.',
  'In the 300s, the Huns, tired of trying to survive on the steppe, began to move westward across Europe.',
  'Exactly three Hun riders in plain wool coats ride across open European grassland on three horses. Side view, a natural scene rather than a map; no arrows, labels, town or castle.',
  'The Huns moved westward.',core=True)
p('e','two-rulers',7,'Attila and his brother Bleda shared power for about ten years.',
  'For about ten years, Attila and his brother Bleda shared the throne as rulers of the Huns.',
  '{ATTILA} sits beside his brother Bleda, another adult Hun man in a muted gray riding coat, at a simple low wooden table inside a plain tent. Exactly two people, no crowns, papers or attendants.',
  'At first, the brothers ruled together.')
p('e','attila-alone',7,'Attila killed his brother and became the sole ruler of the Huns.',
  'But Attila wanted to rule alone. He killed his brother and became the sole king and leader of the Huns.',
  '{ATTILA} stands alone outside a plain wool tent on open steppe. Serious expression, empty hands, no brother, weapon, violence or death shown.',
  'Attila took power for himself.')
p('e','crossing-danube',7,'Attila’s army crossed the Danube and defeated a Roman army.',
  'The Huns crossed the Danube River and crushed a Roman army in eastern Europe.',
  'Exactly three Hun riders wearing wool coats stand with three horses at the grassy bank of a broad river, the Danube. No bridge, boat, Roman soldiers, combat or wounded people.',
  'The Huns crossed the Danube River.')
p('e','allies-in-gaul',7,'Roman soldiers and Visigoths joined forces to defeat the Huns in Gaul.',
  'At one point, a Roman army joined with another barbarian group, the Visigoths, to defeat the Huns in a bloody battle in Gaul (present-day France).',
  'Two {ROMAN_SOLDIER} stand beside two Visigoth warriors in plain wool tunics and mail, all facing the same direction on a grassy field in Gaul. Exactly four people, weapons lowered, no combat, blood or bodies.',
  'Rome and the Visigoths fought together.')
p('e','toward-rome',7,'In 452, Attila swept across northern Italy.',
  'Next, Attila turned his attention to Rome itself. In 452, he swept across northern Italy.',
  '{ATTILA} rides one dark horse across open northern Italian countryside. Low hills and grass, exactly one person and one horse, no buildings or extra riders.',
  'Now Attila turned toward Rome.',core=True)
p('e','leo-rides-out',7,'Pope Leo I rode out to meet Attila in an attempt to save Rome.',
  'In an attempt to save Rome, Pope Leo I, the bishop of Rome, rode out to meet with the feared Hun general.',
  '{LEO} rides one pale horse toward {ATTILA} on one dark horse in open countryside. Exactly two people and two horses. Both remain mounted, looking at one another. No soldiers, city, halo or angels.',
  'Pope Leo went out to meet Attila.')
p('e','a-legend',7,'A legend says Attila thought he saw a halo above the pope’s head.',
  'But, as the legend goes, in a dramatic face-to-face meeting, Attila thought he saw a halo above the pope’s head.',
  'A closer neutral view of {ATTILA} and {LEO} face to face on their respective dark and pale horses in open countryside. Exactly two people and two horses. No halo, heavenly light or angels: the written lesson explains the legend, while the picture shows only the meeting.',
  'The book calls the halo story a legend.')
p('e','weakened-forces',8,'Historians note that Attila’s forces were very weak by then.',
  'Modern historians note, however, that Attila’s forces were very weak at this point.',
  'Exactly three weary Hun soldiers in plain wool coats rest seated on grass with lowered heads beside three tethered horses. No wounds, bodies, visible disease, buildings or extra people.',
  'Historians also point to a weakened army.',core=True)
p('e','huns-retreat',8,'After Attila died, the weakened Huns retreated into eastern Europe.',
  'Soon after this meeting, Attila became sick and died. Without their leader, and weakened by disease, the Huns retreated into eastern Europe.',
  'Exactly three weary Hun riders ride three horses away across empty European countryside. No Attila, body, illness symptoms, battle or buildings.',
  'Without Attila, the Huns retreated.')
p('f','two-centers',9,'The empire had split into western and eastern parts.',
  'Eventually, the Roman Empire was split into two parts—the Western Roman Empire centered in Rome and the Eastern Roman Empire ruled from Constantinople.',
  'A natural waterfront view of {CONSTANTINOPLE}. Quiet stone buildings and water, no people, text, map, flags or boats. This scene illustrates the eastern capital only.',
  'Rome in the west; Constantinople in the east.',core=True)
p('f','end-in-the-west',9,'In 476, Odoacer attacked Rome. No new western emperor was named.',
  'Finally, in 476, a German king named Odoacer (/oe*doh*ae*ser/) attacked Rome and killed the emperor. Since no new emperor was named, the date 476 is sometimes used to mark the end of the Western Roman Empire.',
  'An empty late-Roman audience hall with one vacant wooden throne, plain stone columns and an open doorway. No people, bodies, weapons, crown, banners or inscriptions. Quiet aftermath, no attack shown.',
  '476 marks an ending in the west.')
p('f','east-continues',9,'The Eastern Roman Empire lasted for almost another thousand years.',
  'The Eastern Roman Empire, which was not conquered, lasted for almost another thousand years.',
  'A wide early-Byzantine view of {CONSTANTINOPLE} above calm blue water in daylight. No people, boats, minarets, modern buildings or visible text.',
  'The eastern empire continued.',core=True)

vocab = {k:dict(w=k,d=d) for k,d in [
 ('empire','a group of countries controlled by a single authority'),
 ('decline','gradual loss of importance and power'),
 ('invader','a person or group that comes into a country by force'),
 ('boundary','the edge of a country or of an area; its outside limits'),
 ('uncultured','showing poor manners and bad taste; crude'),
 ('uncivilized','not advanced socially or culturally'),
 ('sack','to destroy and steal things in a city or building, usually with an army')]}
mc=[]
def q(i,sec,pg,question,opts,answer,evidence,why):
    mc.append(dict(id=f'mc-{i}',sec=sec,pg=pg,q=question,o=opts,a=answer,src='Practice',evidence=evidence,why=why))
q('roads','a',2,'What was at the center of the Roman Empire?', ['Rome','The steppe','Northern Germany','England'],0,panels[0]['book'],'Rome was the center of the empire. (p. 2)')
q('messengers','a',2,'Who carried the emperor’s instructions to regional governors?', ['Metal workers','Messengers','Herders','Visigoths'],1,panels[2]['book'],'The emperor could send messengers along the roads. (p. 2)')
q('goods','a',2,'What traveled across the empire into Rome?', ['Hun herds','Germanic art only','Goods and taxes','Grassy plains'],2,'Roads also allowed goods and taxes to travel across the empire into Rome.','Goods and taxes helped keep the empire running. (p. 2)')
q('generals','b',4,'What did each fighting Roman general want to become?', ['A metal worker','A herder','A governor’s messenger','Emperor'],3,'Each general wanted to gain enough power to become emperor.','Each general wanted the power to become emperor. (p. 4)')
q('warring','b',4,'What did the warring interrupt?', ['Business, trade, and government','The seasons on the steppe','The growth of grass','The making of Greek words'],0,'The warring interrupted business, trade, and government.','Fights among the generals weakened Roman law and order. (p. 4)')
q('label','c',5,'What did the Greek word behind “barbarian” mean?', ['Soldier','Foreigner','Emperor','Metal worker'],1,'The word barbarian comes from a Greek word meaning foreigner.','The word came from a Greek word meaning foreigner. (p. 5)')
q('metal','c',5,'What did skilled metal workers in many of these groups create?', ['Roman roads','Grazing land','Beautiful art, jewelry and coins','Regional governors'],2,panels[12]['book'],'Their skilled metal workers made beautiful objects. (p. 5)')
q('sack','c',5,'Which groups attacked and sacked Rome?', ['The Angles and Saxons','The Romans and governors','The Huns and messengers','The Goths and Vandals'],3,panels[15]['book'],'The Goths and Vandals sacked Rome. (p. 5)')
q('herds','d',6,'Which animals did the Huns raise?', ['Sheep, cattle, and horses','Lions, elephants, and camels','Dogs, cats, and pigs','Chickens, ducks, and geese'],0,panels[18]['book'],'The Huns raised sheep, cattle, and horses on the steppe. (p. 6)')
q('moving','d',6,'What did the Huns search for as grasses dried up?', ['More Roman taxes','New grazing lands','Beautiful jewelry','Regional governors'],1,panels[19]['book'],'They moved in search of new grazing lands for their livestock. (p. 6)')
q('skills','d',6,'What skills does the Reader describe the Huns as having?', ['Building Roman roads','Speaking Greek and Latin','Horsemanship and using bows and arrows','Making Roman laws'],2,'The Huns were skilled horsemen and experts with bows and arrows.','The book describes skilled horsemen and experts with bows and arrows. (p. 6)')
q('leo','e',7,'Who rode out to meet Attila in an attempt to save Rome?', ['Odoacer','Bleda','A regional governor','Pope Leo I'],3,panels[28]['book'],'Pope Leo I, the bishop of Rome, rode out to meet Attila. (p. 7)')
q('legend','e',7,'What does the legend say Attila thought he saw?', ['A halo above the pope’s head','A road through the sea','A new throne for Bleda','A city on the steppe'],0,panels[29]['book'],'The Reader calls this a legend: Attila thought he saw a halo. (p. 7)')
q('weak','e',8,'What do modern historians note about Attila’s forces?', ['They were building roads','They were very weak','They were regional governors','They were paying Roman taxes'],1,panels[30]['book'],'Modern historians note that the forces were very weak. (p. 8)')
q('west','f',9,'Which city was the center of the Western Roman Empire?', ['Central Asia','Gaul','Rome','Denmark'],2,panels[32]['book'],'The western part was centered in Rome. (p. 9)')
q('odoacer','f',9,'Who attacked Rome in 476?', ['Attila','Bleda','Pope Leo I','Odoacer'],3,'Finally, in 476, a German king named Odoacer (/oe*doh*ae*ser/) attacked Rome and killed the emperor.','The Reader names the German king Odoacer. (p. 9)')
q('east','f',9,'Where was the Eastern Roman Empire ruled from?', ['Constantinople','Northern Germany','England','Gaul'],0,panels[32]['book'],'Constantinople was the center in the east. (p. 9)')

tf=[]
def fib(i,sec,statement,truth,pg,why,evidence):
    tf.append([statement,truth,('True. ' if truth else 'Fib. ')+why+f' (p. {pg})',dict(id=f'tf-{i}',sec=sec,evidence=evidence)])
fib('roads','a','Only Roman soldiers could travel on Roman roads.',False,4,'Outside invaders used those roads too.',panels[6]['book'])
fib('money','b','The empire could easily pay for everything it needed.',False,4,'Over time, it became impossible to pay for everything.','Over time, it became impossible to pay for everything.')
fib('art','c','Many groups labeled barbarians had skilled metal workers.',True,5,'They made beautiful art, jewelry and coins.',panels[12]['book'])
fib('huns','c','The Huns were a nomadic people from central Asia.',True,5,'The Reader places their origins in central Asia.',panels[16]['book'])
fib('children','d','Hun children waited until adulthood to learn to ride.',False,6,'They learned to ride as young children.',panels[20]['book'])
fib('bleda','e','Attila and Bleda shared the throne for about ten years.',True,7,'The brothers ruled together at first.',panels[23]['book'])
fib('attack','e','Attila decided to attack Rome after meeting Pope Leo.',False,8,'He decided not to attack Rome.','Regardless of the reasons, Attila decided not to attack Rome.')
fib('end','f','The Eastern Roman Empire ended at the same time as the western part.',False,9,'The Eastern Roman Empire lasted almost another thousand years.',panels[34]['book'])

qa=[
 dict(id='qa-roads',core=True,q='How did roads help keep the Roman Empire together? How did roads come to also hurt the Roman Empire?',model='Roads carried ideas, instructions, goods, and taxes. They also enabled Roman soldiers to travel to put down revolts. However, outside invaders could use the roads just as easily as Roman armies could.',modelSrc='tg',look=[dict(point='Ideas, instructions, goods, taxes, and soldiers could travel.',pg=2),dict(point='Outside invaders could use the same roads.',pg=4)]),
 dict(id='qa-generals',core=True,q='What happened among Roman generals that caused problems for the Roman Empire?',model='They began fighting with each other.',modelSrc='tg',look=[dict(point='Roman generals fought one another.',pg=4),dict(point='Their fighting harmed the empire.',pg=4)]),
 dict(id='qa-attila-character',core=True,q='What words (adjectives) would you use to describe Attila? Why?',model='I would call Attila cruel because he killed his brother. I would also call him a skilled general because he led the Huns in conquering other groups.',modelSrc='sample',look=[dict(point='Use what Attila did to his brother to support your view.',pg=7),dict(point='Use his conquests to support another word you choose.',pg=7)]),
 dict(id='qa-attila',core=True,q='What stopped Attila’s advance on Rome?',model='A legend says Attila thought he saw a halo above Pope Leo. Modern historians note that his forces were very weak. Attila may also have known Roman armies were approaching from the east. Regardless of the reasons, he decided not to attack Rome.',modelSrc='sample',look=[dict(point='The book calls the halo a legend.',pg='7-8'),dict(point='His forces were weak; he may have known armies were approaching.',pg=8)])
]
# Guided-reading questions are unnumbered; verify their exact words without invented tgq numbers.
tg_normalized = re.sub(r'[^a-z0-9]', '', (W / 'tg.txt').read_text().lower())
for item in qa:
    assert re.sub(r'[^a-z0-9]', '', item['q'].lower()) in tg_normalized, item['id']

qa_ev={
 'qa-roads':[[2,'These roads allowed the emperor to spread Roman ideas and laws throughout the vast empire.'],[2,panels[2]['book']],[2,'Roads also allowed goods and taxes to travel across the empire into Rome.'],[2,panels[4]['book']],[4,panels[6]['book']]],
 'qa-generals':[[4,'Powerful Roman generals were fighting each other.'],[4,'This conflict was harmful for the health and well-being of the empire.']],
 'qa-attila-character':[[7,'He killed his brother and became the sole king and leader of the Huns.'],[7,'Attila became known as a brilliant but cruel general.'],[7,'He led the Huns westward, conquering other groups and leaving a trail of destruction.']],
 'qa-attila':[[7,panels[29]['book']],[8,panels[30]['book']],[8,'Attila may also have been aware that Roman armies were approaching from the east.'],[8,'Regardless of the reasons, Attila decided not to attack Rome.']]
}

fill_specs=[
 ('empire',2,'Rome was the center of the empire, and roads from all over Europe led there.','empire'),
 ('generals',4,'Powerful Roman generals were fighting each other.','generals'),
 ('emperor',4,'Each general wanted to gain enough power to become emperor.','emperor'),
 ('foreigner',5,'The word barbarian comes from a Greek word meaning foreigner.','foreigner'),
 ('huns',5,'They were a nomadic people from central Asia called the Huns.','Huns'),
 ('horses',6,'As young children, they learned to ride horses.','horses'),
 ('grazing',6,panels[19]['book'],'grazing'),
 ('attila',7,'But Attila wanted to rule alone.','Attila')]
fills=[dict(id='fill-'+key,s=sent.replace(word,'____',1),a=[word],src='book',pg=pg) for key,pg,sent,word in fill_specs]
deep=[
 dict(id='deep-why',level='why',q='Why could the same roads both strengthen and weaken the Roman Empire?',premises=[dict(text='Roads carried goods and taxes into Rome.',pg=2),dict(text='Outside invaders used the roads to march into the city.',pg=4)],starter='The roads helped Rome because… But they also…',look=[dict(point='Explain one way the roads helped the empire.',pg=2),dict(point='Explain how invaders could use them.',pg=4)],talk='Which use of the roads would worry a Roman governor most?'),
 dict(id='deep-compare',level='compare',q='How did Roman ideas about “barbarians” compare with the metal workers’ skills?',premises=[dict(text='Romans looked down on people with different languages and cultures.',pg=5),dict(text='Many of those groups had skilled metal workers.',pg=5)],starter='The Romans thought… Yet the book shows…',look=[dict(point='Describe the Roman label as a point of view.',pg=5),dict(point='Use the beautiful art, jewelry, or coins as evidence.',pg=5)],talk='What can someone miss by looking down on another group?'),
 dict(id='deep-whatif',level='whatif',q='Imagine you were a Roman general. What might happen if the generals worked together?',premises=[dict(text='Each general wanted to become emperor.',pg=4),dict(text='Their warring interrupted business, trade, and government.',pg=4)],starter='If the generals worked together, perhaps…',look=[dict(point='Maybe trade and government could work more easily.',pg=4),dict(point='The empire might still face the cost of roads, buildings, and soldiers.',pg=4)],talk='Which problem might remain even if the generals stopped fighting?'),
 dict(id='deep-judge',level='judge',q='Which hurt Rome more: fighting among generals or invasions? Support your view.',premises=[dict(text='Fights among generals undermined Roman law and order.',pg=4),dict(text='Odoacer attacked Rome in 476, and no new emperor was named.',pg=9)],starter='I think… mattered more because…',look=[dict(point='Use a fact about the fighting among generals.',pg=4),dict(point='Use a fact about an invasion. Either view can be supported.',pg=9)],talk='Could the two problems have made one another worse?')
]
cause=[
 dict(id='cause-roads',cause='The roads reached across the empire.',effect='The emperor could send messengers to governors.',evidence='With the system of roads, the emperor could send messengers to carry instructions to the regional governors.'),
 dict(id='cause-warring',cause='The generals fought one another.',effect='Business, trade, and government were interrupted.',evidence='However, the fights among the generals undermined Roman law and order. The warring interrupted business, trade, and government.'),
 dict(id='cause-grass',cause='Available grasses dried up.',effect='Groups moved to find new grazing lands.',evidence=panels[19]['book'])
]
# Three short checkpoint questions per section; all items remain in the full banks.
checkpoint_ids = {
    'mc-roads', 'mc-messengers', 'tf-roads',
    'mc-generals', 'mc-warring', 'tf-money',
    'mc-label', 'mc-metal', 'tf-huns',
    'mc-herds', 'mc-moving', 'tf-children',
    'mc-leo', 'mc-legend', 'mc-weak',
    'mc-west', 'mc-east', 'tf-end',
}
for item in mc:
    if item['id'] not in checkpoint_ids:
        item.pop('sec', None)
for item in tf:
    if item[3]['id'] not in checkpoint_ids:
        item[3].pop('sec', None)

L=dict(meta=dict(pages='2 to 9',standard=2,creditExtra='. The scene illustrations were generated with Codex; the map was drawn as an SVG graphic'),sections=dict(a='Roads Lead to Rome',b='An Empire in Decline',c='People on the Move',d='Life on the Steppe',e='Attila the Hun',f='The End of the Roman Empire'),panels=panels,
 bq=dict(question='What changes led to the decline of the Western Roman Empire?',placeholder='Think about the generals, money, trade, and invaders.',boardTitle='Changes that weakened Rome',reasons=[['Fighting generals','Generals wanted power and fought one another.',8],['Interrupted trade','Warring disrupted business, trade, and government.',9],['Too much to pay for','The empire could not pay for everything it needed.',10],['Outside invasions','Invaders used Roman roads and attacked Roman lands.',7]],summary='Problems inside the empire and attacks from outside worked together to weaken it.'),
 vocab=vocab,cards=list(vocab),matchWords=True,
 tf=dict(mode='fib',title='Fact or Fib?',intro='Check each claim against the Reader.',items=tf),
 mc=dict(mode='boss',title='Boss Quiz',intro='Use the comic and the Reader to explain each answer.',items=mc),
 timeline=[dict(year='452',text='Attila and the Huns threatened Rome. Pope Leo I rode out to meet him.')],
 order=dict(title='Put the changes in order',prompt='Use the dates in the Reader.',steps=[dict(id='order-200',text='Some non-Roman groups wanted to march into Rome.',year=200,yearText='Around 200 CE',evidence='Beginning around 200 CE, some non-Roman groups of people wanted to do just that.'),dict(id='order-452',text='Attila swept across northern Italy.',year=452,evidence='In 452, he swept across northern Italy.'),dict(id='order-476',text='Odoacer attacked Rome.',year=476,evidence='Finally, in 476, a German king named Odoacer (/oe*doh*ae*ser/) attacked Rome and killed the emperor.')]),
 cause=cause,
 bookQuotes=[dict(id='quote-horsemen',quote='They are unable to put their feet on the ground. They live and sleep on their horses.',who='A Roman historian',attribution='So good was their horsemanship that one Roman historian described the Huns this way: “They are unable to put their feet on the ground. They live and sleep on their horses.”',options=['A Roman historian','Pope Leo I','Attila'],pg=6)],
 fill=dict(title='Words from the Reader',intro='Each sentence comes from the book.',banks=[dict(id='reader-words',title='Choose the missing word',items=fills)]),
 qa=dict(title='Talk it through',intro='Questions from the Teacher Guide. Two sample answers are written for this comic; the others use the guide’s models.',items=qa),deep=deep,badge=dict(name='Changing Times Explorer'))

keys=dict(source='CKHG Medieval Europe Teacher Guide: Ch1 guided reading and Check for Understanding; AP1.3 official key in report.txt. No Unit Assessment MC is scored here because its first questions combine Ch1 and Ch2.',answers={},vocab=list(vocab),bqPoints=4,timelineYears=['452'],activityKeys={'AP1.3':{'1':'Po River, Rhône River, Rhine River, Danube River','2':'Pyrenees','3':'Examples include London, Canterbury, Hastings, Toulouse, Paris, Rome, Barcelona, Seville','4':'Visigoths','5':'about 500 miles'}})

maps=[dict(name='18-empire-map',key='empire',title='Roman Empire at its height: shaded extent is approximate. Dashed country borders are modern reference lines. Numbers locate the two capitals named in the Reader.',bbox=[-14,24,46,59],parallels=[30,52],rotate=[-14,0],outline=[[-7,35],[-9,37],[-9,43],[-2,44],[-5,49],[-6,50],[-5,55],[-2,55],[2,53],[2,50],[5,52],[7,50],[10,48],[15,48],[20,47],[25,47],[29,45],[34,45],[39,41],[44,40],[43,36],[39,33],[35,31],[34,29],[29,30],[25,32],[20,32],[15,31],[10,34],[6,36],[0,36],[-7,35]],medallion='road-symbol',medPos=[135,760,65],labels=[dict(t='EUROPE',x=750,y=380,cls='cty'),dict(t='AFRICA',x=720,y=815,cls='cty'),dict(t='ASIA',x=1360,y=510,cls='cty'),dict(t='Mediterranean Sea',x=875,y=710,cls='sea sm'),dict(t='Atlantic Ocean',x=270,y=520,cls='sea sm')],pins=[dict(n=1,lon=12.5,lat=41.9,text='Rome: the center of the Western Roman Empire.',cap=True),dict(n=2,lon=28.97,lat=41.01,text='Constantinople: the center of the Eastern Roman Empire.',cap=True)])]

(CH/'data.js').write_text('window.LESSON = '+json.dumps(L,ensure_ascii=False,indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_ev,ensure_ascii=False,indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys,ensure_ascii=False,indent=2)+'\n')
(W/'maps.json').write_text(json.dumps(maps,ensure_ascii=False,indent=2)+'\n')
im=Image.new('RGB',(180,180),'#ecdcb4');draw=ImageDraw.Draw(im)
draw.polygon([(55,180),(75,0),(105,0),(140,180)],fill='#9f9681')
for y in range(20,180,30):draw.line((55,y,140,y),fill='#5a4528',width=2)
buf=io.BytesIO();im.save(buf,format='PNG');(W/'assets'/'road-symbol.b64').write_text(base64.b64encode(buf.getvalue()).decode())
print(f'Wrote {len(panels)} panels, {len(scenes)} Codex scenes, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(qa)} Q&A')
