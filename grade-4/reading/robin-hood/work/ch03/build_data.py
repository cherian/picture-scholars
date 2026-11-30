#!/usr/bin/env python3
"""Authoring script for Chapter 3 (How Robin Hood Turned Butcher and Entered the Sheriff's Service, book pp. 31-42). Run: python3 -I build_data.py
Writes ../../ch03-turned-butcher/data.js and work/ch03/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch03/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (Judy Gardner, 2003), word for word; the guide has no answers, so the sample answers were written for this comic. Quiz items are "Practice" proved by a book sentence."""
import json, os
PICFIX = {
 '08-butcher-cart': ' One single continuous scene with NO line or divider across it.',
 '09-terror': ' The brown horse is harnessed to the front of the cart. The butcher\'s apron is clean white with NO stains or marks.',
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch03-turned-butcher', 'data.js')

def t(text, who='Robin Hood', x=3, y=4, w=44): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(text, who, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)

ROBIN = ('Robin Hood, a nimble young Englishman of about twenty-one with flowing light-brown hair to his shoulders, brown eyes and no beard, '
         'dressed in Lincoln green (a forest-green wool tunic and hood), with a longbow, a quiver of arrows and a short sword at his side')
RBUTCHER = ('Robin Hood disguised as a butcher: a young man with flowing light-brown hair to his shoulders, brown eyes and no beard, '
            'in a butcher\'s plain off-white shirt and a long white apron')
BUTCHER = 'a stout, cheerful butcher with a round red face, in a plain off-white shirt and a long clean white apron (no stains)'
CART = 'a wooden two-wheeled cart loaded with joints of meat wrapped in cloth, pulled by a slow brown horse'
SHERIFF = 'the Sheriff of Nottingham, a lean, proud man with a thin face, in rich dark robes'
BISHOP = 'the Bishop of Hereford, a fat churchman in rich robes'
JOHN_SERV = ('Little John, a giant of a man, almost a head taller than anyone else, very broad and strong, with short fair hair and a short fair beard, '
             'dressed as a servingman in a plain brown tunic')
STUTELY = 'Will Stutely, a tall, swarthy, muscular man with dark hair, in Lincoln green'
OUTLAWS = 'outlaws in Lincoln green (forest-green wool tunics and hoods) with longbows'
BUTCHERS = 'a group of butchers in plain shirts and long aprons'
HALL = 'the Sheriff\'s grand banqueting room with a long wooden table, stone walls and tall candles'
NOGORE = ' No blood, no wounds, no one hit or hurt.'
SUBS = [('RBUTCHER', RBUTCHER), ('BUTCHERS', BUTCHERS), ('BUTCHER', BUTCHER), ('ROBIN', ROBIN), ('CART', CART), ('SHERIFF', SHERIFF), ('BISHOP', BISHOP),
        ('JOHN_SERV', JOHN_SERV), ('STUTELY', STUTELY), ('OUTLAWS', OUTLAWS), ('HALL', HALL)]
EDGE = ' Full-bleed painting to every edge of the image: no border, no frame line, no white margin, no text.'
_n = [0]; SCENES = []; SLUG = {}
def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    _n[0] += 1; n = _n[0]; img = f'{n:02d}-{slug}.webp'; SLUG[slug] = n
    d = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if core: d['core'] = True
    sc = scene
    for k, v in SUBS: sc = sc.replace(k, v)
    SCENES.append((os.path.splitext(img)[0], sc + EDGE + PICFIX.get(os.path.splitext(img)[0], '')))
    return d

panels = [
# ---------- a: Trouble in the glade (pp. 31-32)
P('a', 31, 'sheriffs-men', 'Outlaws in a glade turn in alarm as the Sheriff\'s men appear.',
  'Three days later, one of Will Stutely\'s men shot a fine <b>stag</b>. As they stepped out to get it, <b>twenty of the Sheriff\'s men</b> appeared at the end of the glade!',
  [s('The Sheriff\'s men!', 'An outlaw', x=3)],
  'As he and others had stepped from cover to seize it, twenty of the Sheriff’s men appeared at the end of the glade.',
  'A forest glade: three OUTLAWS step out from the trees and turn in alarm. At the far end of the glade, a line of the Sheriff\'s men in helmets with bows has just appeared. No deer in view.', vocab=['stag']),
P('a', 31, 'all-fours', 'The outlaws drop flat to the ground as arrows fly over their heads.',
  'Will\'s men dropped down on <b>all fours</b>, just in time! A shower of arrows whistled over their heads.',
  [s('Down!', 'An outlaw', x=3)],
  'Will’s men dropped down on all fours, barely in time to hear a shower of arrows whistle above their heads.',
  'In the forest glade, three OUTLAWS drop flat onto hands and knees in the grass while a shower of arrows flies high above their heads.' + NOGORE, core=True),
P('a', '31-32', 'no-closer', 'Outlaws shoot back from behind trees; the Sheriff\'s men stay back.',
  'Then the outlaws shot back from behind the trees. After that, the Sheriff\'s men would come <b>no closer</b>.',
  [t('They will not come closer now.', who='An outlaw')],
  'Then from behind the trees they sent back such an answer that the Sheriff’s men would come no closer.',
  'OUTLAWS kneel behind thick tree trunks, drawing their longbows. Far away across the glade, the Sheriff\'s men hang back behind their shields, not coming closer.' + ' No blood or visible wounds.'),
P('a', 32, 'sheriff-red', 'The Sheriff, red with rage, shouts at his men.',
  'Back in town, the Sheriff turned <b>red with rage</b>. Were his men afraid to fight Robin Hood face to face? If only he could get Robin within his reach!',
  [s('If only I could get him within my reach once!', 'The Sheriff', x=53)],
  '“What,” he gasped, “do my men fear to fight this Robin Hood face to face?',
  'In a stone hall in Nottingham, SHERIFF, red-faced with rage, shakes his fist at a group of his men in helmets, who stand with their heads down.', core=True),
# ---------- b: Robin turns butcher (pp. 32-34)
P('b', 32, 'john-missing', 'Robin paces uneasily at the outlaws\' camp.',
  'Then <b>Little John was missing</b>. One man had seen him talking with a beggar. Days passed, and Robin grew <b>uneasy</b>. Had the King\'s Foresters captured him?',
  [t('Where is Little John?')],
  'He feared the King’s Foresters had captured Little John.',
  'At the outlaws\' forest camp under a great oak, ROBIN paces with a worried face, looking down the forest path. OUTLAWS sit by the cold fire, also worried.', vocab=['uneasy']),
P('b', 32, 'i-must-go', 'Robin springs up with his bow and a short sword.',
  'At last Robin could not keep still. He took his bow, arrows and a short sword. He would go to Nottingham! Perhaps the Sheriff knew news of &ldquo;the best <b>quarterstaff</b> in the <b>shire</b>&rdquo;: Little John.',
  [s('I must go to Nottingham!', 'Robin Hood', x=3)],
  '“I must go to Nottingham,” he cried.',
  'ROBIN springs up and grabs his longbow and quiver, a short sword already at his side, with a determined face. OUTLAWS rise around him.', vocab=['quarterstaff', 'shire'], core=True),
P('b', 33, 'west-gate', 'Robin points toward the edge of the wood, giving orders.',
  'His men wanted to come, but Robin said no. They must <b>tarry</b> at the edge of the wood across from the town\'s <b>west gate</b>. They might be needed tomorrow night.',
  [s('Wait opposite the west gate.', 'Robin Hood', x=3)],
  '“Nay,” he said, “but tarry in the edge of the wood opposite the west gate of the town, and you may be of service tomorrow night.”',
  'ROBIN points through the trees toward a distant stone town wall with a gate, giving orders to other OUTLAWS, who nod.'),
P('b', 33, 'butcher-cart', 'A stout butcher drives a horse and a heavy cart of meat along the road.',
  'On the road, Robin heard a rumbling. Up came a stout <b>butcher</b>, whistling. His horse walked slowly because the cart was so heavy with meat.',
  [t('A butcher on his way to market...')],
  'Back at a bend in the road he heard a rumbling, when up drove a stout butcher, whistling gaily and driving a horse that walked slowly because of the weight of meat loaded in the cart.',
  'At a bend in a country road beside the forest, BUTCHER sits whistling on CART. ROBIN stands at the roadside watching him come.', core=True),
P('b', 34, 'terror', 'The butcher throws up his hands in fright.',
  'When Robin told his name, the butcher was in <b>terror</b>. He had heard how Robin took money from fat priests and knights. But he was only a poor butcher who needed to pay his <b>rent</b>!',
  [s('The saints protect me!', 'The butcher', x=53)],
  '“The saints protect me!” said the butcher in terror.',
  'On the cart, BUTCHER throws up his hands in fright, eyes wide. ROBIN stands beside the cart, smiling kindly and holding up an open hand to calm him.'),
P('b', 34, 'not-a-penny', 'Robin smiles kindly at the butcher.',
  'Robin told him not to worry. He would not take even a penny from an <b>honest</b> man. But he wanted to strike a <b>bargain</b>.',
  [s('I would not take as much as a penny from you.', 'Robin Hood', x=3)],
  'I would not take as much as a penny from you, for I love an honest face and a good name with my neighbors.',
  'Close view: ROBIN smiles warmly up at BUTCHER on the cart, one hand on the cart rail. The butcher begins to relax.', vocab=['bargain']),
P('b', 34, 'five-gold', 'Robin hands the butcher a full purse and takes the reins.',
  'Robin wanted to be a butcher for a day! He bought the meat, the cart, the horse, and the butcher\'s <b>goodwill</b> for <b>five gold pieces</b>. The butcher was overjoyed.',
  [s('Heaven bless ye, good Robin!', 'The butcher', x=53)],
  'Could you sell me your meat, your cart, your horse, and your goodwill for five gold pieces?”',
  'BUTCHER, overjoyed, jumps down from the cart and holds a fat leather purse, handing the horse\'s reins to ROBIN.', vocab=['goodwill'], core=True),
P('b', 34, 'change-clothes', 'Robin, now in a butcher\'s apron, drives the cart toward town.',
  'They swapped <b>garments</b> (clothes). Robin told the butcher to hurry home, because the Foresters might shoot at him in Lincoln green. Robin put on the butcher\'s shirt and <b>apron</b> and drove to town.',
  [t('Now I am a butcher!')],
  'So he donned the butcher’s shirt and apron and drove to the town.',
  'On the road, RBUTCHER sits on CART, driving it toward the distant walls of Nottingham with a big grin. Behind him, the real butcher hurries away the other way in a green tunic.', vocab=['garments', 'don'], core=True),
# ---------- c: The jolly butcher (pp. 34-37)
P('c', '34-35', 'no-notion', 'Robin leads his horse into the busy butchers\' market.',
  'In Nottingham, Robin boldly led his horse to the butchers\' <b>stalls</b> in the marketplace. He had <b>no idea</b> what price to ask for his meat!',
  [t('What price should I ask?')],
  'He had no notion of the price to ask for his meat, but thus he called aloud:',
  'A busy medieval marketplace in Nottingham with butchers\' wooden stalls under striped awnings. RBUTCHER leads his slow brown horse and meat cart in among the stalls, scratching his head.'),
P('c', 35, 'song', 'Robin stands on his cart and sings to the crowd.',
  'So he sang out a silly song: three pennies\' worth of meat for <b>one penny</b>!',
  [s('Good meat, come buy, come buy!', 'Robin Hood', x=3)],
  'Three pennies’ worth go for one penny,',
  'RBUTCHER stands on the back of his meat cart in the marketplace, one arm raised, singing loudly and cheerfully. People turn to look and laugh.'),
P('c', 35, 'crowd', 'A crowd of townspeople pushes around Robin\'s cart to buy meat.',
  'People <b>crowded</b> around his cart. He really did sell three times as much meat for one penny as the other butchers!',
  [s('Three pennies\' worth for one!', 'A townswoman', x=53)],
  'People crowded round his cart, for he really did sell three times as much for one penny as was sold by the other butchers.',
  'A big crowd of townspeople presses around the meat cart, holding out pennies and baskets. RBUTCHER hands out wrapped meat, laughing.', core=True),
P('c', 35, 'angry-butchers', 'The other butchers frown and whisper together at their stalls.',
  'The other butchers were <b>angry</b>, because he was taking their trade. They put their heads together. Had he sold his father\'s land? Had he stolen the meat?',
  [s('Who is this fellow?', 'A butcher', x=53)],
  'But the other butchers were angry when they found how he was taking their trade, and so they put their heads together.',
  'BUTCHERS stand together behind their empty stalls, frowning and whispering, heads close together, glaring toward the busy cart in the distance.'),
P('c', 35, 'sang-louder', 'Robin laughs and sings even louder.',
  'Robin heard what they said, but he only <b>laughed</b> and sang his song louder. The people laughed too.',
  [t('Let them grumble!')],
  'Robin heard these sayings, but only laughed and sang his song louder.',
  'RBUTCHER throws back his head, laughing and singing loudly beside his nearly empty cart, while the crowd laughs along.'),
P('c', 37, 'guild', 'The butchers invite Robin to join them.',
  'Then the butchers said that if he wanted to sell meat with them, he must join their <b>guild</b> and follow its rules. Today the guild would dine at the <b>Sheriff\'s mansion</b>!',
  [s('Come, brother butcher!', 'A butcher', x=53), s('I\'ll go with you!', 'Robin Hood', x=3)],
  '“Come, brother butcher, if you would sell meat with us you must join our guild and go by the rules of our trade.”',
  'BUTCHERS gather around RBUTCHER beside his empty cart; one puts a friendly hand on his shoulder and points up the street.', vocab=['guild']),
P('c', 37, 'innkeeper', 'Robin leaves his horse and cart with a friendly innkeeper.',
  'He had sold all his meat. He left his horse and cart with a friendly <b>innkeeper</b> and followed the butchers to the mansion.',
  [s('Keep them safe for me!', 'Robin Hood', x=3)],
  'Then, having sold all his meat, he left his horse and cart in the care of a friendly innkeeper and followed the butchers to the mansion.',
  'In front of a timbered inn, RBUTCHER hands the horse\'s reins to a smiling innkeeper in an apron. The empty cart stands behind. BUTCHERS wait up the street.'),
# ---------- d: The Sheriff's feast (pp. 37-39)
P('d', 37, 'profit', 'The Sheriff enters his banqueting room with great pomp.',
  'The Sheriff often <b>hosted</b> the guilds on Fair days. Why? He made a pretty <b>profit</b> from the fees they paid him to trade in the market. He had already come in with great <b>pomp</b> when Robin and the butchers entered.',
  [t('Their fees fill my purse.', who='The Sheriff', x=53)],
  'It was the Sheriff’s custom to host guilds of the trades from time to time on Fair days, for he got a pretty profit out of the fees they paid him for the right to trade in the marketplace.',
  'HALL: SHERIFF is ALREADY standing inside the banqueting room near the head of the long table, proud, with servants bowing to him. Across the room, RBUTCHER and three or four BUTCHERS are just entering through the door, EMPTY-HANDED (they have sold all their meat: NO meat anywhere), aprons clean white with NO stains.', vocab=['profit', 'pomp'], core=True),
P('d', 37, 'right-hand', 'The Sheriff waves Robin to the seat at his right hand.',
  'The butchers whispered to the Sheriff that this fellow was <b>mad</b>: he sold more meat for one penny than they could sell for three. So the Sheriff seated Robin at his <b>right hand</b>.',
  [s('Sit here, by me!', 'The Sheriff', x=53)],
  'The Sheriff motioned Robin to sit by his right hand at the head of the table, for one or two butchers had whispered to him:',
  'HALL: at the head of the long table, SHERIFF waves RBUTCHER to the chair at his right hand. A butcher leans to whisper in the Sheriff\'s ear.', core=True),
P('d', 38, 'willing-to-cheat', 'The Sheriff laughs loudly at Robin\'s jokes.',
  'The book says the Sheriff was <b>willing to cheat</b> any man. He thought this foolish butcher might be cheated! He laughed loudly at Robin\'s <b>jests</b>, and soon the whole table roared.',
  [t('A fool I can cheat!', who='The Sheriff', x=53)],
  'The Sheriff was willing to cheat any man, and he was glad to have a guest who promised to enliven the feast.',
  'HALL: SHERIFF laughs loudly, slapping the table, as RBUTCHER tells a joke with a big grin. The BUTCHERS around the table roar with laughter.', vocab=['jest'], core=True),
P('d', 38, 'grace', 'The fat Bishop comes in last to say grace.',
  'Last of all came the <b>Bishop of Hereford</b>, to say <b>grace</b> (a prayer before eating). He sat on the Sheriff\'s other side.',
  [t('A fine feast tonight.', who='The Bishop', x=53)],
  'Then the lord Bishop of Hereford came in, last of all, to say grace and take his seat on the other side of the Sheriff.',
  'HALL: BISHOP stands at the table with his hands raised, saying grace. SHERIFF and RBUTCHER bow their heads.', vocab=['grace']),
P('d', 38, 'pay-for-all', 'Robin stands at the feast with his cup raised.',
  'Robin stood up. Be merry, he said: he would pay for all, even if it cost <b>five pounds</b> and more! The butchers cheered.',
  [s('I\'ll pay for all!', 'Robin Hood', x=3), s('Hear! Hear!', 'The butchers', x=56)],
  'Now, my fine fellows, be merry and drink deep, for I’ll pay for all before I go my way, though it cost me five pounds and more.',
  'HALL: RBUTCHER stands up at the table holding up a cup, smiling. Servants carry in big platters of food. The BUTCHERS cheer.'),
P('d', '38-39', 'five-hundred-head', 'Robin leans toward the Sheriff, talking about cattle.',
  'The Sheriff said Robin must have many <b>cattle</b> and much land to spend so freely. Robin said he and his brothers had <b>five hundred head</b> of cattle that they could not sell.',
  [s('Five hundred head, and none sold.', 'Robin Hood', x=3)],
  '“My brothers and I have five hundred head, and none of them have we been able to sell.',
  'HALL: RBUTCHER leans close to SHERIFF, talking in a low voice and spreading his hands. The Sheriff listens with a sly, interested face.', vocab=['cattle']),
P('d', 39, 'greed', 'The Sheriff\'s eyes gleam with greed.',
  'At this, the Sheriff\'s <b>greed</b> began to rise.',
  [t('Five hundred head!', who='The Sheriff', x=53)],
  'At this the Sheriff’s greed began to rise.',
  'Close view at the table: SHERIFF\'s eyes gleam greedily, a sly smile on his thin face, his fingers rubbing together.', vocab=['greed'], core=True),
P('d', 39, 'twenty-gold', 'Robin holds up his fingers as if counting.',
  'Robin said he would sell <b>five hundred and ten</b> cattle for just <b>twenty pieces of gold</b>. Was that too much to ask?',
  [s('Five hundred and ten, for twenty pieces of gold!', 'Robin Hood', x=3)],
  '“Five hundred and ten, by actual count, that I would sell for twenty pieces of gold.',
  'HALL: RBUTCHER counts on his fingers with an innocent face, while SHERIFF stares at him, amazed.'),
P('d', 39, 'nudge', 'The Sheriff nudges the fat Bishop in the ribs and chuckles.',
  'Was there ever such an <b>idiot butcher</b>? thought the Sheriff. He nudged the Bishop in his fat ribs. He said he would buy the cattle himself, to &ldquo;help&rdquo; Robin.',
  [s('I will buy them myself.', 'The Sheriff', x=53)],
  'Was there ever such an idiot butcher, thought the Sheriff, as he nudged the Bishop in his fat ribs.',
  'HALL: SHERIFF chuckles and nudges BISHOP in the ribs with his elbow; the Bishop smirks. RBUTCHER smiles innocently beside them.', core=True),
P('d', 39, 'near-gamewell', 'Robin shakes his head and points far away.',
  'The Sheriff told him to bring the herd to market. But Robin said the cattle were grazing all over, near <b>Gamewell</b>. Would the Sheriff come and choose them himself tomorrow?',
  [s('Will you not come and choose your own beasts?', 'Robin Hood', x=3)],
  'I cannot easily do that, for they are grazing in scattered fashion, over near Gamewell.',
  'HALL: RBUTCHER shakes his head politely and points far away, as if to distant fields. SHERIFF nods, agreeing.'),
# ---------- e: A face at the feast (pp. 40-41)
P('e', 40, 'overnight', 'Robin looks around the table at the sleepy guests.',
  'The Sheriff told Robin to stay the night. Robin did <b>not like</b> that idea, but he did not want the Sheriff to <b>doubt</b> him. The butchers were drunk, and the Bishop was almost asleep. &ldquo;Agreed,&rdquo; said Robin.',
  [t('Stay the night here? Hmm...')],
  'Robin did not like the idea of staying overnight at the Sheriff’s house.',
  'HALL, late in the evening: RBUTCHER glances around the long table, thinking. BISHOP sits in his chair, almost asleep; BUTCHERS slump sleepily over their cups.', vocab=['cups']),
P('e', 40, 'servingman', 'A giant servingman with a tray stops, surprised, at the door.',
  'Then the door opened, and a <b>servingman</b> came in with a tray of spiced wine. Robin gave a start of surprise! The servingman stood still, then turned and left. It was <b>Little John</b>!',
  [t('Little John!')],
  'At the sight of the fellow’s face Robin gave a start of surprise that he instantly checked.',
  'HALL: at the open door, JOHN_SERV holds a tray of cups and stops still, staring. Across the room at the table, RBUTCHER stares back, surprised, hiding it quickly.', core=True),
P('e', '40-41', 'faithful', 'Robin sits thinking hard at the feast.',
  'A dozen questions flashed through Robin\'s mind. Why was Little John here? Would he <b>betray</b> him? But Robin pushed the questions away. He knew Little John was <b>faithful and true</b>.',
  [t('Little John is faithful and true.')],
  'He knew that Little John was faithful and true.',
  'Close view: RBUTCHER sits at the feast table, chin on his hand, thinking hard, then smiling with trust. Candlelight.', vocab=['betray'], core=True),
P('e', 41, 'chair-song', 'Robin stands on his chair and sings while the guests pound their cups.',
  'The guests wanted a song! Robin stood on his chair and sang about a butcher of Nottingham. Everyone joined the chorus, pounding their cups on the tables.',
  [s('With a hey and a ho!', 'Robin Hood', x=3)],
  'Then they joined in the chorus, pounding their cups on the tables:',
  'HALL: RBUTCHER stands on his chair singing with his arms spread wide. Around the table, BUTCHERS pound their cups and sing along; SHERIFF laughs.'),
P('e', 41, 'pantry', 'Little John bends close to Robin as if offering more wine.',
  'Little John came back with other servants. He bent close to Robin, as if asking if he wanted more wine, and said softly: &ldquo;Meet me in the <b>pantry</b> tonight.&rdquo;',
  [s('Meet me in the pantry tonight.', 'Little John', x=53)],
  'He came up to Robin and, as if asking him if he would have more wine, said softly: “Meet me in the pantry tonight.”',
  'HALL: JOHN_SERV bends low beside RBUTCHER\'s chair, holding a jug as if offering wine, and whispers. Robin nods slightly. Other guests sing, not noticing.', vocab=['pantry'], core=True),
]
assert all(int(p['img'][:2]) == p['n'] for p in panels)
sections = {'a': 'Trouble in the glade', 'b': 'Robin turns butcher', 'c': 'The jolly butcher', 'd': 'The Sheriff\'s feast', 'e': 'A face at the feast'}

TGV = "Word from the Teacher's Guide, Vocabulary List 1; definition written for this comic"
BK = lambda p: f'The book (p. {p})'
V = {
 'quarterstaff': {'w': 'quarterstaff', 'd': 'A long, strong wooden stick used as a weapon.', 'src': BK(32)},
 'shire': {'w': 'shire', 'd': 'An English county.', 'src': BK(32)},
 'guild': {'w': 'guild', 'd': 'An association formed by merchants or craftsmen to control trade in a product or service.', 'src': BK(37)},
 'cups': {'w': 'deep in their cups', 'd': 'Drunk.', 'src': BK(40)},
 'stag': {'w': 'stag', 'd': 'A male deer.'},
 'uneasy': {'w': 'uneasy', 'd': 'Worried.'},
 'bargain': {'w': 'bargain', 'd': 'A deal to buy or trade something.'},
 'goodwill': {'w': 'goodwill', 'd': 'Friendly feelings toward someone.'},
 'garments': {'w': 'garments', 'd': 'Clothes.'},
 'don': {'w': 'don (donned)', 'd': 'To put on clothes. Robin donned the butcher\'s apron.', 'src': TGV},
 'pomp': {'w': 'pomp', 'd': 'A grand, showy way of doing things, to look important.', 'src': TGV},
 'profit': {'w': 'profit', 'd': 'Money you gain.'},
 'jest': {'w': 'jest (jests)', 'd': 'A joke.', 'src': TGV},
 'grace': {'w': 'grace', 'd': 'A short prayer of thanks before a meal.'},
 'cattle': {'w': 'head of cattle', 'd': 'Cows and oxen; "five hundred head" means five hundred animals.'},
 'greed': {'w': 'greed', 'd': 'Wanting much more money or things than you need.'},
 'betray': {'w': 'betray', 'd': 'To turn against a friend who trusts you.'},
 'pantry': {'w': 'pantry', 'd': 'A small room where food is kept.'},
}
cards = ['don', 'pomp', 'jest', 'quarterstaff', 'shire', 'guild', 'stag', 'bargain', 'garments', 'profit', 'grace', 'greed', 'pantry']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'How many of the Sheriff\'s men appeared at the end of the glade?',
   ['Twenty', 'Five', 'Eighty', 'Three hundred'], 0,
   'Twenty of the Sheriff\'s men appeared at the end of the glade (p. 31).',
   'As he and others had stepped from cover to seize it, twenty of the Sheriff’s men appeared at the end of the glade.'),
 Q('mc-2', 'a', 'What did Will\'s men do when the arrows came?',
   ['They dropped down on all fours', 'They ran away into the forest', 'They climbed up into the trees', 'They hid in the cave'], 0,
   'Will\'s men dropped down on all fours, barely in time (p. 31).',
   'Will’s men dropped down on all fours, barely in time to hear a shower of arrows whistle above their heads.'),
 Q('mc-3', None, 'What did the Sheriff wish for?',
   ['To get Robin Hood within his reach once', 'To make friends with Robin Hood', 'To become the King\'s Forester', 'To leave Nottingham forever'], 0,
   'The Sheriff said, "If only I could get him within my reach once" (p. 32).',
   'If only I could get him within my reach once.'),
 Q('mc-4', None, 'What did Robin fear had happened to Little John?',
   ['The King\'s Foresters had captured him', 'He had gone home to his family', 'He had joined the Sheriff\'s guard', 'He was lost in the forest'], 0,
   'He feared the King\'s Foresters had captured Little John (p. 32).',
   'He feared the King’s Foresters had captured Little John.'),
 Q('mc-5', None, 'Where did Robin tell his men to tarry?',
   ['At the edge of the wood opposite the west gate', 'Inside the Sheriff\'s mansion', 'At the footbridge over the brook', 'In the marketplace of Nottingham'], 0,
   'He told them to tarry in the edge of the wood opposite the west gate of the town (p. 33).',
   '“Nay,” he said, “but tarry in the edge of the wood opposite the west gate of the town, and you may be of service tomorrow night.”'),
 Q('mc-6', 'b', 'Why did the butcher\'s horse walk slowly?',
   ['The cart was heavy with meat', 'The horse was old and lame', 'The road was deep in mud', 'The butcher was asleep'], 0,
   'The horse walked slowly because of the weight of meat loaded in the cart (p. 33).',
   'Back at a bend in the road he heard a rumbling, when up drove a stout butcher, whistling gaily and driving a horse that walked slowly because of the weight of meat loaded in the cart.'),
 Q('mc-7', None, 'How did the butcher feel when he heard the name Robin Hood?',
   ['He was in terror', 'He was very pleased', 'He was bored', 'He was angry'], 0,
   'The saints protect me! said the butcher in terror (p. 34).',
   '“The saints protect me!” said the butcher in terror.'),
 Q('mc-8', 'b', 'What did Robin pay for the meat, the cart, the horse and the goodwill?',
   ['Five gold pieces', 'Twenty silver pennies', 'Two hundred pounds', 'A golden arrow'], 0,
   'He asked, "Could you sell me your meat, your cart, your horse, and your goodwill for five gold pieces?" (p. 34).',
   'Could you sell me your meat, your cart, your horse, and your goodwill for five gold pieces?”'),
 Q('mc-9', None, 'What did Robin wear to drive into town?',
   ['The butcher\'s shirt and apron', 'His suit of Lincoln green', 'A beggar\'s rags and hood', 'A monk\'s long robe'], 0,
   'He donned the butcher\'s shirt and apron and drove to the town (p. 34).',
   'So he donned the butcher’s shirt and apron and drove to the town.'),
 Q('mc-10', 'c', 'Why did people crowd around Robin\'s cart?',
   ['He sold three times as much for one penny', 'He gave the meat away for free', 'He was a famous singer', 'He was handing out gold'], 0,
   'He really did sell three times as much for one penny as the other butchers (p. 35).',
   'People crowded round his cart, for he really did sell three times as much for one penny as was sold by the other butchers.'),
 Q('mc-11', None, 'Why were the other butchers angry?',
   ['He was taking their trade', 'He sang too loudly', 'He would not pay his rent', 'He knocked over their stalls'], 0,
   'The other butchers were angry when they found how he was taking their trade (p. 35).',
   'But the other butchers were angry when they found how he was taking their trade, and so they put their heads together.'),
 Q('mc-12', 'c', 'What did the butchers say Robin must do to sell meat with them?',
   ['Join their guild', 'Pay the Sheriff a pound', 'Leave the market at once', 'Sell his horse to them'], 0,
   'They said he must join their guild and go by the rules of their trade (p. 37).',
   '“Come, brother butcher, if you would sell meat with us you must join our guild and go by the rules of our trade.”'),
 Q('mc-13', 'd', 'Why did the Sheriff like to host the guilds on Fair days?',
   ['He got a profit from their fees', 'He liked to hear them sing', 'The King told him to', 'He wanted to buy cheap meat'], 0,
   'He got a pretty profit out of the fees they paid him for the right to trade (p. 37).',
   'It was the Sheriff’s custom to host guilds of the trades from time to time on Fair days, for he got a pretty profit out of the fees they paid him for the right to trade in the marketplace.'),
 Q('mc-14', None, 'Who came in last of all to say grace?',
   ['The lord Bishop of Hereford', 'The Sheriff\'s wife', 'Little John', 'The friendly innkeeper'], 0,
   'The lord Bishop of Hereford came in, last of all, to say grace (p. 38).',
   'Then the lord Bishop of Hereford came in, last of all, to say grace and take his seat on the other side of the Sheriff.'),
 Q('mc-15', None, 'How many head of cattle did Robin say he would sell?',
   ['Five hundred and ten', 'Fifty', 'Two hundred', 'A thousand'], 0,
   'Robin said, "Five hundred and ten, by actual count" (p. 39).',
   '“Five hundred and ten, by actual count, that I would sell for twenty pieces of gold.'),
 Q('mc-16', 'd', 'How much did Robin ask for the whole herd?',
   ['Twenty pieces of gold', 'Fifty pieces of gold', 'Two silver pennies', 'A hundred pounds'], 0,
   'He would sell them for twenty pieces of gold (p. 39).',
   '“Five hundred and ten, by actual count, that I would sell for twenty pieces of gold.'),
 Q('mc-17', None, 'Where did Robin say his cattle were grazing?',
   ['Over near Gamewell', 'In the Sheriff\'s own fields', 'By the footbridge in Sherwood', 'Inside the town walls'], 0,
   'They were grazing in scattered fashion, over near Gamewell (p. 39).',
   'I cannot easily do that, for they are grazing in scattered fashion, over near Gamewell.'),
 Q('mc-18', 'e', 'Who was the servingman with the tray of spiced wine?',
   ['Little John', 'Will Stutely', 'The butcher', 'The innkeeper'], 0,
   'It was Little John (p. 40).',
   'It was Little John.'),
 Q('mc-19', 'e', 'What did Little John softly say to Robin?',
   ['"Meet me in the pantry tonight."', '"Run, the Sheriff knows you!"', '"Give me the golden arrow."', '"Sing us another song."'], 0,
   'He said softly: "Meet me in the pantry tonight" (p. 41).',
   'He came up to Robin and, as if asking him if he would have more wine, said softly: “Meet me in the pantry tonight.”'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', None, 'After the outlaws shot back, the Sheriff\'s men came closer and closer.', False, 'Fib. The Sheriff\'s men would come no closer (pp. 31-32).',
   'Then from behind the trees they sent back such an answer that the Sheriff’s men would come no closer.'),
 F('tf-2', None, 'One of the men saw Little John talking with a beggar.', True, 'True. One of the men said that he saw him talking with a beggar (p. 32).',
   'One of the men said that he saw him talking with a beggar, but did not know where they had gone.'),
 F('tf-3', 'b', 'Robin let his men come with him to Nottingham.', False, 'Fib. Others asked to go with him, but he would not let them (p. 32).',
   'Others asked to go with him, but he would not let them.'),
 F('tf-4', 'b', 'Robin took the butcher\'s money from him.', False, 'Fib. Robin said he would not take as much as a penny from him (p. 34).',
   'I would not take as much as a penny from you, for I love an honest face and a good name with my neighbors.'),
 F('tf-5', 'c', 'Robin knew just what price to ask for his meat.', False, 'Fib. He had no notion of the price to ask (pp. 34-35).',
   'He had no notion of the price to ask for his meat, but thus he called aloud:'),
 F('tf-6', None, 'The book says the Sheriff was willing to cheat any man.', True, 'True. The Sheriff was willing to cheat any man (p. 38).',
   'The Sheriff was willing to cheat any man, and he was glad to have a guest who promised to enliven the feast.'),
 F('tf-7', 'd', 'Robin said he would pay for all, though it cost five pounds and more.', True, 'True. He said, "I\'ll pay for all before I go my way, though it cost me five pounds and more" (p. 38).',
   'Now, my fine fellows, be merry and drink deep, for I’ll pay for all before I go my way, though it cost me five pounds and more.'),
 F('tf-8', None, 'The Sheriff nudged the Bishop in his fat ribs.', True, 'True. He nudged the Bishop in his fat ribs (p. 39).',
   'Was there ever such an idiot butcher, thought the Sheriff, as he nudged the Bishop in his fat ribs.'),
 F('tf-9', None, 'Robin liked the idea of staying overnight at the Sheriff\'s house.', False, 'Fib. Robin did not like the idea (p. 40).',
   'Robin did not like the idea of staying overnight at the Sheriff’s house.'),
 F('tf-10', 'e', 'Robin believed that Little John would betray him.', False, 'Fib. He knew that Little John was faithful and true (pp. 40-41).',
   'He knew that Little John was faithful and true.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened, in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'The Sheriff\'s men shoot at Will\'s men in the glade.', 'evidence': 'Will’s men dropped down on all fours, barely in time to hear a shower of arrows whistle above their heads.'},
 {'id': 'o2', 'text': 'Little John goes missing.', 'after': 'o1', 'evidence': 'The next day and the one following, Little John was missing.'},
 {'id': 'o3', 'text': 'Robin buys the butcher\'s meat, cart and horse.', 'after': 'o2', 'evidence': 'And he leaped down from the cart and handed Robin the reins in exchange for the purse.'},
 {'id': 'o4', 'text': 'Robin sells all his meat in the marketplace.', 'after': 'o3', 'evidence': 'Then, having sold all his meat, he left his horse and cart in the care of a friendly innkeeper and followed the butchers to the mansion.'},
 {'id': 'o5', 'text': 'The Sheriff agrees to buy Robin\'s herd.', 'after': 'o4', 'evidence': 'And since you cannot find a buyer at this price, I will buy them myself.”'},
 {'id': 'o6', 'text': 'Little John whispers, "Meet me in the pantry tonight."', 'after': 'o5', 'evidence': 'He came up to Robin and, as if asking him if he would have more wine, said softly: “Meet me in the pantry tonight.”'},
]}
cause = [
 {'id': 'c1', 'cause': 'He sold three times as much for one penny.', 'effect': 'People crowded round his cart.', 'effectFirst': True,
  'evidence': 'People crowded round his cart, for he really did sell three times as much for one penny as was sold by the other butchers.'},
 {'id': 'c2', 'cause': 'He was taking their trade.', 'effect': 'The other butchers were angry.', 'effectFirst': True,
  'evidence': 'But the other butchers were angry when they found how he was taking their trade, and so they put their heads together.'},
 {'id': 'c3', 'cause': 'He got a pretty profit from the fees the guilds paid him.', 'effect': 'The Sheriff hosted the guilds on Fair days.', 'effectFirst': True,
  'evidence': 'It was the Sheriff’s custom to host guilds of the trades from time to time on Fair days, for he got a pretty profit out of the fees they paid him for the right to trade in the marketplace.'},
 {'id': 'c4', 'cause': 'Robin said he would gladly sell the whole herd.', 'effect': 'The Sheriff\'s greed began to rise.',
  'evidence': 'But I do not know the trade and would gladly sell the whole herd, if I could find a buyer.” At this the Sheriff’s greed began to rise.'},
]

bookQuotes = [
 {'id': 'quote-simple', 'quote': 'I am but a simple butcher on my way to Nottingham.', 'who': 'the butcher',
  'options': ['the butcher', 'Robin', 'the Sheriff', 'Little John'], 'pg': 33, 'attribution': '“Good day to you,” returned the butcher.'},
 {'id': 'quote-trade', 'quote': 'it’s nothing but a trade', 'who': 'the Sheriff',
  'options': ['the Sheriff', 'the Bishop', 'Robin', 'a butcher'], 'pg': 39, 'attribution': '“Tut, tut,” said the Sheriff, “it’s nothing but a trade.'},
 {'id': 'quote-pantry', 'quote': 'Meet me in the pantry tonight.', 'who': 'Little John',
  'options': ['Little John', 'Robin', 'the Sheriff', 'the innkeeper'], 'pg': 41, 'attribution': 'While the song was at its height, Little John reappeared with other servants.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did the Sheriff agree to buy Robin\'s herd?',
  'premises': [{'text': 'The Sheriff was willing to cheat any man.', 'pg': 38},
               {'text': 'Robin would sell five hundred and ten head for twenty pieces of gold, and the Sheriff\'s greed began to rise.', 'pg': 39}],
  'starter': 'The Sheriff agreed because...',
  'look': [{'point': 'The Sheriff was greedy: his greed began to rise.', 'pg': 39}, {'point': 'He thought Robin was an idiot butcher he could cheat.', 'pg': '38-39'},
           {'point': 'I think the Sheriff saw twenty pieces of gold as a very low price, because he thought Robin was an idiot butcher.', 'pg': 39}],
  'talk': 'Why is a deal that seems "too good to be true" sometimes a trick?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare how Robin treated the butcher with how the Sheriff wanted to treat Robin.',
  'premises': [{'text': 'Robin would not take as much as a penny from the butcher and paid him five gold pieces.', 'pg': 34},
               {'text': 'The Sheriff was willing to cheat any man and thought Robin was an idiot butcher.', 'pg': '38-39'}],
  'starter': 'Robin treated the butcher... but the Sheriff...',
  'look': [{'point': 'You explained whether you think Robin treated the butcher fairly, using his promise not to take a penny and his payment of five gold pieces.', 'pg': 34}, {'point': 'The Sheriff wanted to cheat the "butcher" for his own profit.', 'pg': '38-39'},
           {'point': 'You said what this shows about each man.', 'pg': '34-39'}],
  'talk': 'Who would you rather do business with: Robin or the Sheriff? Why?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if the Sheriff had found out at the feast that the jolly butcher was Robin Hood?',
  'premises': [{'text': 'The Sheriff had wished to get Robin Hood within his reach once.', 'pg': 32},
               {'text': 'Robin sat by the Sheriff\'s right hand at the head of the table.', 'pg': 37}],
  'starter': 'If the Sheriff had found out, maybe...',
  'look': [{'point': 'You remembered the Sheriff wanted Robin within his reach.', 'pg': 32}, {'point': 'You thought about how close Robin sat to the Sheriff.', 'pg': 37},
           {'point': 'You said what Robin might have done to escape.', 'pg': '33-41'}],
  'talk': 'Robin was brave, or maybe a little reckless. Which do you think?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin tricked the Sheriff, who was willing to cheat any man. Was it fair to trick him? Use two facts from the book.',
  'premises': [{'text': 'The Sheriff was willing to cheat any man.', 'pg': 38},
               {'text': 'Robin would sell his herd for twenty pieces of gold, and the Sheriff thought he was an idiot butcher.', 'pg': 39}],
  'starter': 'I think it was / was not fair, because...',
  'look': [{'point': 'You said what you think.', 'pg': 39}, {'point': 'You used one fact, such as the Sheriff being willing to cheat any man.', 'pg': 38},
           {'point': 'You used a second fact, such as the Sheriff\'s greed rising when Robin said he would sell the whole herd.', 'pg': 39},
           {'point': 'You explained how your facts support what you think. Either side can be a good answer.', 'pg': '31-42'}],
  'talk': 'Is it ever all right to trick someone who is trying to cheat you?'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; one word will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are the book\'s own sentences from Chapter 3, and each blank needs the word the book uses.', 'extra': ['market'], 'items': [
    {'id': 'fill-stag', 'src': 'book', 'pg': 31, 'a': ['stag'], 's': 'Three days later one of Will Stutely’s fellows struck down a fine ___.'},
    {'id': 'fill-rage', 'src': 'book', 'pg': 32, 'a': ['rage'], 's': 'When they returned to town the Sheriff turned red with ___.'},
    {'id': 'fill-uneasy', 'src': 'book', 'pg': 32, 'a': ['uneasy'], 's': 'Robin grew ___.'},
    {'id': 'fill-apron', 'src': 'book', 'pg': 34, 'a': ['apron'], 's': 'So he donned the butcher’s shirt and ___ and drove to the town.'},
    {'id': 'fill-cart', 'src': 'book', 'pg': 35, 'a': ['cart'], 's': 'People crowded round his ___, for he really did sell three times as much for one penny as was sold by the other butchers.'},
    {'id': 'fill-guild', 'src': 'book', 'pg': 37, 'a': ['guild'], 's': '“Come, brother butcher, if you would sell meat with us you must join our ___ and go by the rules of our trade.”'},
    {'id': 'fill-grace', 'src': 'book', 'pg': 38, 'a': ['grace'], 's': 'Then the lord Bishop of Hereford came in, last of all, to say ___ and take his seat on the other side of the Sheriff.'},
    {'id': 'fill-greed', 'src': 'book', 'pg': 39, 'a': ['greed'], 's': 'At this the Sheriff’s ___ began to rise.'},
    {'id': 'fill-true', 'src': 'book', 'pg': '40-41', 'a': ['true'], 's': 'He knew that Little John was faithful and ___.'},
    {'id': 'fill-pantry', 'src': 'book', 'pg': 41, 'a': ['pantry'], 's': 'He came up to Robin and, as if asking him if he would have more wine, said softly: “Meet me in the ___ tonight.”'},
    {'id': 'fill-pomp', 'src': 'book', 'pg': 37, 'a': ['pomp'], 's': 'The Sheriff had already come into the banqueting room with great ___ when Robin Hood and three or four butchers entered.'},
    {'id': 'fill-jests', 'src': 'book', 'pg': 38, 'a': ['jests'], 's': 'So he made much of Robin and laughed loudly at his ___, though, to tell the truth, the laugh came easily, for Robin had never been in a merrier mood, and his jests soon put the whole table in a roar.'},
  ]},
 ]}

def QQ(id, tgq, q, model, look, core=False, note=None):
    d = dict(id=id, tgq=tgq, q=q, model=model, modelSrc='sample', look=[dict(point=p, pg=g) for p, g in look])
    if note: d['note'] = note
    if core: d['core'] = True
    return d
QA_INTRO = ('These questions come from the Teacher&rsquo;s Guide (Judy Gardner, 2003). The guide gives no answers, so each sample answer was written for this comic, using only facts from the book. '
            'Write two or three sentences for each question, using facts from the book. Then press &ldquo;Check my answer&rdquo; and tick what you included. Your answers are saved on this computer.')
qa = {'title': 'Answer in your own words', 'intro': QA_INTRO, 'items': [
 QQ('qa-1', 1, 'Why does the Sheriff decide he must capture Robin Hood? What enrages him?',
    'Twenty of the Sheriff’s men sent a shower of arrows at Will Stutely’s fellows in a glade. The outlaws sent back such an answer from behind the trees that the Sheriff’s men would come no closer. Two of them took wounds in their shoulders. The Sheriff turned red with rage: did his men fear to fight Robin Hood face to face? He wished he could get Robin within his reach.',
    [('His men would come no closer to the outlaws', '31-32'), ('He was angry that his men feared to fight Robin face to face', 32), ('He wished to get Robin within his reach', 32)]),
 QQ('qa-2', 2, 'Why does Robin decide to go to Nottingham?',
    'Little John was missing for days, and Robin grew uneasy. He feared the King’s Foresters had captured Little John. He thought the Sheriff might tell him news of "the best quarterstaff in the shire," meaning Little John.',
    [('Little John was missing', 32), ('Robin feared the Foresters had captured him', 32)], core=True),
 QQ('qa-3', 3, 'Why is the butcher afraid of Robin Hood? Why shouldn’t he have been afraid?',
    'The butcher had heard how Robin lightened the purses of the fat priests and knights, and he was only a poor butcher. But Robin said he would not take as much as a penny from him, for he loved an honest face.',
    [('He had heard that Robin took money from fat priests and knights', 34), ('Robin would not take a penny from an honest, poor man', 34)]),
 QQ('qa-4', 4, 'What bargain does Robin make with the butcher?',
    'Robin paid five gold pieces for the butcher’s meat, cart, horse and goodwill, because he wanted to be a butcher for a day and sell meat at Nottingham. They also changed garments, and Robin put on the butcher’s shirt and apron.',
    [('Five gold pieces for the meat, cart, horse and goodwill', 34), ('They changed garments', 34)], core=True),
 QQ('qa-5', 5, 'Why do the townspeople flock to Robin’s cart? Why do the other butchers grow angry?',
    'Robin had no notion of the price to ask, and he really did sell three times as much meat for one penny as the other butchers. The other butchers grew angry because he was taking their trade.',
    [('He sold three times as much for one penny', 35), ('The other butchers were angry he was taking their trade', 35)], core=True),
 QQ('qa-6', 6, 'How does Robin come to dine at the Sheriff’s house?',
    'The butchers told him that if he would sell meat with them, he must join their guild. They said they dined at the Sheriff’s mansion that day and he must be one of them. The Sheriff hosted the guilds on Fair days because he got a profit from their fees.',
    [('The butchers said he must join their guild', 37), ('The guild dined at the Sheriff’s mansion that day', 37)]),
 QQ('qa-7', 7, 'Explain why the Sheriff wants Robin to sit next to him at the feast.',
    'Some butchers whispered to the Sheriff that the fellow was mad, because he sold more meat for one penny than they could sell for three. Others said he did not know the value of goods and might be cheated by a shrewd man. The Sheriff was willing to cheat any man, and he was glad to have a guest who would enliven the feast.',
    [('The butchers said he did not know the value of goods', '37-38'), ('The Sheriff was willing to cheat any man', 38)], core=True),
 QQ('qa-8', 8, 'When Robin describes his herd of “five hundred head,” what do you think he means?',
    'Robin said he and his brothers had five hundred head that they could not sell, grazing near Gamewell. The book does not say what they are yet. My guess is that he does not mean real cattle at all, but perhaps the stags of the forest.',
    [('Robin said his brothers and he had five hundred head they could not sell', '38-39'), ('He said they were grazing near Gamewell', 39), ('You gave your own idea of what he meant', 39)]),
 QQ('qa-9', 9, 'Describe Robin’s reaction when he sees Little John. What does he fear? Why do you think he decides to trust him still?',
    'Robin gave a start of surprise, but he checked it at once. A dozen questions flashed across his mind: what was Little John doing there, was he true to them, and would he betray him? But Robin knew that Little John was faithful and true.',
    [('He gave a start of surprise and hid it', 40), ('He feared Little John might betray him', 40), ('He knew Little John was faithful and true', '40-41')]),
]}
QAE = {
 'qa-1': [[31, 'twenty of the Sheriff’s men appeared at the end of the glade.'], [31, 'Then from behind the trees they sent back such an answer that the'],
          [32, 'Two of them, in truth, took unpleasant wounds in their shoulders from the encounter.'], [32, 'When they returned to town the Sheriff turned red with rage.'],
          [32, 'do my men fear to fight this Robin Hood face to face?'], [32, 'If only I could get him within my reach once.']],
 'qa-2': [[32, 'The next day and the one following, Little John was missing.'], [32, 'Robin grew uneasy.'], [32, 'He feared the King’s Foresters had captured Little John.'],
          [32, 'perhaps he can tell me news of the best quarterstaff in the shire']],
 'qa-3': [[34, 'I heard of you and how you lighten the purses of the fat priests and knights.'], [34, 'But I am only but a poor butcher'],
          [34, 'I would not take as much as a penny from you, for I love an honest face and a good name with my neighbors.']],
 'qa-4': [[34, 'I would like to be a butcher today and sell meat at Nottingham.'], [34, 'Could you sell me your meat, your cart, your horse, and your goodwill for five gold pieces?'],
          [34, 'We must change garments for the time being.'], [34, 'So he donned the butcher’s shirt and apron and drove to the town.']],
 'qa-5': [[35, 'He had no notion of the price to ask for his meat'], [35, 'People crowded round his cart, for he really did sell three times as much for one penny as was sold by the other butchers.'],
          [35, 'But the other butchers were angry when they found how he was taking their trade']],
 'qa-6': [[37, 'if you would sell meat with us you must join our guild and go by the rules of our trade.'], [37, '“We dine at the Sheriff’s mansion today,” said another, “and you must be one of us.”'],
          [37, 'for he got a pretty profit out of the fees they paid him for the right to trade in the marketplace.']],
 'qa-7': [[37, '“That fellow is mad. He sold more meat for one penny than we could sell for three'], [38, '“He does not know the value of goods and may be cheated by a shrewd man.”'],
          [38, 'The Sheriff was willing to cheat any man, and he was glad to have a guest who promised to enliven the feast.']],
 'qa-8': [[38, 'My brothers and I have five hundred head, and none of them have we'], [39, 'been able to sell.'], [39, 'for they are grazing in scattered fashion, over near Gamewell.']],
 'qa-9': [[40, 'At the sight of the fellow’s face Robin gave a start of surprise that he instantly checked.'], [40, 'A dozen questions flashed across Robin’s mind.'],
          [40, 'Was he true to them? Would he betray him?'], [40, 'He knew that Little John was faithful and true.']],
}
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)

data = {
 'meta': {'standard': 2, 'pages': '31 to 42'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 3?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Jolly Butcher'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels ({sum(1 for p in panels if p.get("core"))} core), {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
