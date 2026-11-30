#!/usr/bin/env python3
"""Authoring script for Chapter 2 (How Robin Hood Met Little John, book pp. 22-30). Run: python3 -I build_data.py
Writes ../../ch02-met-little-john/data.js and work/ch02/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch02/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (Judy Gardner, 2003), word for word; the guide has no answers, so the sample answers were written for this comic. Quiz items are "Practice" proved by a book sentence."""
import json, os
LOG = ' The footbridge is ONE single round tree-trunk log lying across the brook: NO planks, NO boards, NO railing, NO posts.'
PICFIX = {
 '07-swollen-brook': ' One single continuous scene with NO line or divider across it.' + LOG,
 '12-cut-staff': LOG,
 '14-other-tunes': LOG,
 '16-nimble': LOG,
 '17-whack': LOG,
 '31-ash-twig': ' Little John has SHORT FAIR (blond) hair and a short FAIR beard, not brown.',
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch02-met-little-john', 'data.js')

def t(text, who='Robin Hood', x=3, y=4, w=44): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(text, who, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)

ROBIN = ('Robin Hood, a nimble, agile young Englishman of about twenty-one with flowing light-brown hair to his shoulders, brown eyes and no beard, '
         'dressed in Lincoln green (a forest-green wool tunic and hood), a leather belt, dark hose and soft leather boots')
JOHN = ('a giant of a stranger, almost a head taller than Robin and very broad and strong, with short fair hair and a short fair beard, '
        'in a plain brown wool tunic, carrying a very long oak staff')
JOHN_G = ('Little John, a giant of a man, almost a head taller than Robin and very broad and strong, with short fair hair and a short fair beard, '
          'in a plain brown wool tunic')
STUTELY = 'Will Stutely, a tall, swarthy, muscular man with dark hair, in Lincoln green (a forest-green wool tunic and hood)'
OUTLAWS = 'outlaws in Lincoln green (forest-green wool tunics and hoods) with longbows'
SHERIFF = 'the Sheriff of Nottingham, a lean, proud man with a thin face, in rich dark robes'
NOGORE = ' No blood, no wounds.'
SUBS = [('JOHN_G', JOHN_G), ('JOHN', JOHN), ('ROBIN', ROBIN), ('STUTELY', STUTELY), ('OUTLAWS', OUTLAWS), ('SHERIFF', SHERIFF)]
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
# ---------- a: The band grows (pp. 22-23)
P('a', 22, 'merry-men', 'Robin Hood and his men in green walk together through Sherwood Forest.',
  'All that summer Robin Hood and his <b>merry men</b> roamed Sherwood Forest. Stories of their deeds spread across the land.',
  [s('What a summer, lads!', 'Robin Hood', x=3)],
  'All that summer Robin Hood and his merry men roamed in Sherwood Forest, and the fame of their deeds spread abroad in the land.',
  'Summer in Sherwood Forest: ROBIN strides along a sunny forest path at the head of a cheerful group of OUTLAWS, laughing and talking.', core=True),
P('a', '22-23', 'sheriff-rages', 'The lean Sheriff shouts angrily at his guards.',
  'The <b>Sheriff of Nottingham</b> raged about the outlaws. But all his traps and searches <b>failed</b> to catch them.',
  [s('Find those outlaws!', 'The Sheriff', x=53)],
  'The Sheriff of Nottingham raged over the outlaws, but all his traps and searches failed to catch them.',
  'In a stone hall, SHERIFF bangs his fist on a table and shouts angrily at three guards with spears, who look at the floor.'),
P('a', 23, 'poor-liking', 'An outlaw in green hands food to a poor family at their cottage door.',
  'At first the poor people were afraid of the outlaws. But the outlaws meant them no harm: they <b>took from the rich and gave to the poor</b>. Soon the poor people liked them very much.',
  [s('Bless you, good outlaw!', 'A poor woman', x=53)],
  'The poor people first feared them, but when they found that Robin Hood’s men meant them no harm, but took from the rich and gave to the poor, they began to have a great liking for them.',
  'At the door of a small, poor cottage at the edge of the forest, one of the OUTLAWS hands a sack of food and a small bag of coins to a poor woman and her two children, who smile gratefully.', core=True),
P('a', 23, 'eighty-men', 'A large band of outlaws in green gathers under a huge oak.',
  'The band grew and grew. By the end of the summer, <b>eighty men</b> had sworn loyalty to Robin.',
  [s('Eighty men, all loyal!', 'Will Stutely', x=53)],
  'The band increased, till by the end of the summer eighty men had sworn loyalty.',
  'A big crowd of OUTLAWS, very many men, gathers under a huge oak tree in a forest glade. ROBIN stands on a fallen log in front of them.'),
P('a', 23, 'restless', 'Robin slings his quiver over his shoulder, ready for adventure.',
  'But quiet days seemed <b>dull</b> to Robin. One morning he slung his <b>quiver</b> over his shoulder. He wanted to see the road to Nottingham. His men had to <b>tarry</b> (wait) near the edge of the forest, close enough to hear his bugle.',
  [s('Stay within earshot of my bugle call.', 'Robin Hood', x=3)],
  'But the quiet days seemed dull to Robin’s adventurous spirit.',
  'Morning at the outlaws\' camp: ROBIN slings a quiver of arrows over his shoulder and picks up his longbow, smiling eagerly. A hunting horn hangs at his belt. Two OUTLAWS watch him.', vocab=['quiver', 'tarry']),
# ---------- b: The footbridge (pp. 23-24)
P('b', 23, 'edge-of-wood', 'Robin stands at the edge of the forest, watching the road.',
  'At the edge of the wood Robin paused. He stood straight and <b>agile</b>, his brown hair flowing, his brown eyes watching the road.',
  [t('The road to Nottingham is clear.')],
  'Thus saying, he strode merrily forward to the edge of the wood and paused there a moment, his agile body erect, his brown locks flowing, and his brown eyes watching the road.',
  'At the edge of the forest, ROBIN stands tall and straight beside a tree, his longbow in hand, looking out at an empty dirt road that winds across open country.', vocab=['agile']),
P('b', 23, 'swollen-brook', 'A brook rushes high and fast under a single log bridge.',
  'He took a shortcut path across a <b>brook</b>. Recent rains had made the stream swell into a <b>torrent</b>: a fast, rushing flood.',
  [t('The rain has made it a torrent!')],
  'As he approached the stream, he saw that it had become swollen by recent rains into quite a torrent.',
  'A woodland brook, swollen high and fast after rain, rushes and foams between grassy banks. A single long log lies across it as a footbridge. ROBIN walks toward it on a path.', vocab=['torrent']),
P('b', '23-24', 'tall-stranger', 'Robin steps onto the log as a tall stranger steps on from the other side.',
  'The log footbridge was still there. But as soon as Robin started across, he saw a <b>tall stranger</b> coming from the other side.',
  [t('Who is that?')],
  'The log footbridge was still there, but he had no sooner started across than he saw a tall stranger coming from the other side.',
  'ROBIN steps onto one end of a long log footbridge over a rushing brook, while JOHN steps onto the other end. They look at each other.'),
P('b', 24, 'middle-of-log', 'Robin and the stranger stand nose to nose in the middle of the log.',
  'Each hurried to cross first. They met in the <b>middle</b> of the log, and neither would <b>yield</b> (give way) an inch!',
  [s('Give way, fellow!', 'Robin Hood', x=3)],
  'They met at the middle of the log, and neither would yield an inch.',
  'In the middle of a narrow log footbridge over a rushing brook, ROBIN and JOHN stand face to face, very close, neither moving. JOHN is almost a head taller.', vocab=['yield'], core=True),
P('b', 24, 'a-head-taller', 'The tall stranger smiles down at Robin.',
  'The stranger smiled. He was almost a <b>head taller</b> than Robin. He said he would give way only to a <b>better man</b> than himself.',
  [s('I give way only to a better man than myself.', 'The stranger', x=53)],
  'He was almost a head taller than Robin.',
  'Close view on the log: JOHN smiles calmly down at ROBIN, who scowls up at him. The rushing water below.'),
P('b', 24, 'better-man', 'The stranger laughs loudly, his hands on his staff.',
  'Robin said he would show him a better man. The stranger only laughed. He said he had looked for this better man his whole life long: so show him!',
  [s('Therefore show him to me!', 'The stranger', x=53)],
  'I have sought this better man my whole life long.',
  'On the log footbridge, JOHN throws back his head and laughs loudly, both hands resting on his long staff. ROBIN glares at him.'),
P('b', 24, 'cut-staff', 'On the bank, Robin cuts a staff from an oak tree.',
  'Robin jumped back to his bank, laid down his longbow and arrows, and cut a stout <b>staff</b> of oak, six feet long. He called it a <b>cudgel</b>.',
  [t('A good oak staff. Now we shall see!')],
  'So saying, he leapt to his own bank again, laid aside his longbow and arrows, and cut a stout staff of oak, a good six feet in length.',
  'On the grassy bank of the brook, ROBIN cuts a long straight branch from a young oak tree with a knife. His longbow and quiver lie on the grass beside him.', vocab=['cudgel'], core=True),
P('b', 24, 'foot-shorter', 'Two long staffs side by side: one is clearly shorter.',
  'Even so, Robin\'s staff was a full <b>foot shorter</b> than the stranger\'s.',
  [t('His staff is longer than mine...')],
  'Still, it was a full foot shorter than his opponent’s.',
  'Back on the log footbridge, ROBIN and JOHN each hold up a long wooden staff side by side; JOHN\'s staff is clearly longer than ROBIN\'s.'),
# ---------- c: The fight (pp. 24-27)
P('c', '24-25', 'other-tunes', 'Robin whirls his staff above his head on the log.',
  'Robin said an archery match would have been easier for him. But there are other tunes in England besides the one an arrow sings! He whirled his staff above his head.',
  [s('Make ready! One! Two!', 'Robin Hood', x=3)],
  'But there are other tunes in England besides those an arrow sings.”',
  'On the log footbridge, ROBIN whirls his oak staff above his head, grinning boldly. JOHN grips his own long staff, ready.'),
P('c', 25, 'three', 'The giant strikes at Robin with his long staff.',
  '&ldquo;Three!&rdquo; roared the giant, and he struck at once!',
  [s('Three!', 'The stranger', x=53)],
  '“Three!” roared the giant, striking at him instantly.',
  'On the log over the rushing brook, JOHN swings his long staff in a big sweeping strike. ROBIN leans back to dodge it.'),
P('c', 25, 'nimble', 'Robin swerves quickly as the staff grazes his shoulder.',
  'Luckily Robin was quick and <b>nimble</b>. The blow that grazed his shoulder would have knocked down an ox!',
  [t('That would have felled an ox!')],
  'Fortunately for Robin he was quick and nimble, for the blow that grazed his shoulder would have felled an ox.',
  'Action on the log footbridge: ROBIN swerves nimbly aside as JOHN\'s staff grazes his shoulder as he swerves aside. Water splashes below.' + NOGORE, vocab=['nimble']),
P('c', 25, 'whack', 'The two men fight with staffs on the log, blows flying.',
  'Whack! Whack! Whack! The fight was fast and furious. It was <b>strength</b> against <b>skill</b>.',
  [s('Whack!', 'The staffs', x=3), s('Whack!', 'The staffs', x=53)],
  'It was strength pitted against skill.',
  'On the log footbridge, ROBIN and JOHN fight hard with their wooden staffs, the staffs crossing with a crack. Spray flies up from the rushing brook below.', core=True),
P('c', 25, 'half-hour', 'The red-faced giant snorts like a bull while Robin keeps dodging.',
  'Neither moved backward or forward a foot for a good <b>half hour</b>! The giant\'s face grew red, and he snorted like a <b>bull</b>.',
  [t('He snorts like a bull!')],
  'Yet each stood firmly in his place, not moving backward or forward a foot for a good half hour.',
  'Still on the log, JOHN, red in the face and puffing hard, swings his staff, while ROBIN ducks under it lightly.'),
P('c', '25-27', 'ribs', 'Robin darts in and strikes the giant on the ribs.',
  'Robin dodged his blows lightly. Then he sprang in quickly and gave the stranger a hard blow on the <b>ribs</b>. The giant reeled and nearly fell.',
  [s('By my life, you can hit hard!', 'The stranger', x=53)],
  'Robin dodged his blows lightly, then sprang in swiftly and unexpectedly and gave the stranger a wicked blow upon the ribs.',
  'On the log, ROBIN springs forward and jabs his staff against JOHN\'s side; JOHN reels and nearly loses his balance.' + NOGORE),
P('c', 27, 'into-the-stream', 'Robin tumbles off the log into the rushing water with a big splash.',
  'Robin\'s stick rested for a moment while he looked to see the giant topple into the water. That was a mistake! A <b>lucky blow</b> came down on his head, and Robin fell neatly into the <b>stream</b>.',
  [s('Splash!', 'The stream', x=3)],
  'His stick had rested a moment while he looked to see the giant topple into the water, when down came a whack on his head that dropped Robin neatly into the stream.',
  'ROBIN tumbles off the log footbridge into the rushing brook with a huge splash of water. JOHN stands on the log above, swaying, his staff in his hands.' + NOGORE, core=True),
P('c', 27, 'lay-hold', 'The giant laughs and holds his staff down to Robin in the water.',
  'Dazed, Robin grabbed at the reeds. The stranger could not help laughing, but he held down his long staff to help.',
  [s('Lay hold of that!', 'The stranger', x=53)],
  'His opponent could not help laughing heartily, but he also thrust down his long staff to Robin, crying: “Lay hold of that!”',
  'JOHN kneels on the bank laughing heartily and holds his long staff down to ROBIN, who stands soaking wet in the stream among the reeds and reaches for it.'),
P('c', 27, 'beehive', 'Robin sits on the bank, dripping wet, rubbing his head.',
  'Robin was hauled to dry land like a <b>fish</b>. He lay on the warm bank, then sat up and rubbed his head.',
  [s('My head hums like a beehive!', 'Robin Hood', x=3)],
  'Robin took hold and was hauled to dry land like a fish.',
  'On the sunny bank, ROBIN sits dripping wet, rubbing his head with a funny dizzy face. JOHN stands beside him, still chuckling.' + NOGORE),
# ---------- d: Friends (pp. 27-29)
P('d', 27, 'three-notes', 'Robin blows his horn on the bank of the stream.',
  'Robin picked up his <b>horn</b> and blew <b>three shrill notes</b> that echoed among the trees.',
  [s('Toot! Toot! Toot!', 'The horn', x=3)],
  'Then he picked up his horn, which lay near, and blew three shrill notes that echoed among the trees.',
  'ROBIN, still wet, stands on the bank and blows a curved hunting horn toward the trees. JOHN watches, curious.', core=True),
P('d', '27-28', 'two-dozen', 'A crowd of outlaws in green bursts out of the trees.',
  'Out of the glade burst <b>two dozen</b> yeomen, all dressed in Lincoln green like Robin. Will Stutely and the widow\'s three sons led them.',
  [s('Good master, how is this?', 'Will Stutely', x=53)],
  'from the glade two dozen yeomen burst, all clad in Lincoln green like Robin, with Will Stutely and the widow’s three sons at their head.',
  'Two dozen OUTLAWS come running out of the trees onto the brook bank, led by STUTELY. ROBIN and JOHN stand by the water.'),
P('d', 28, 'seize-him', 'Will Stutely points at the stranger, and the outlaws move toward him.',
  'There was not a dry thread on Robin! When Will heard what happened, he wanted the stranger to taste some of his own <b>porridge</b> (to get what he gave).',
  [s('Seize him, lads!', 'Will Stutely', x=53)],
  '“Then shall he taste some of his own porridge,” said Will. “Seize him, lads!”',
  'STUTELY points at JOHN, and several OUTLAWS step toward him. JOHN stands calmly with his staff. ROBIN, dripping wet, raises a hand.'),
P('d', 28, 'fair-fight', 'Robin holds up his hand to stop his men.',
  'But Robin said, let him go free. The fight had been a <b>fair</b> one. The stranger said he liked Robin and wanted to know his name.',
  [s('Let him go free. The fight was a fair one.', 'Robin Hood', x=3)],
  '“Nay, let him go free,” said Robin. “The fight was a fair one.',
  'ROBIN holds up his open hand to stop the OUTLAWS. JOHN looks at Robin with a friendly, surprised face.', core=True),
P('d', 28, 'right-sorry', 'The giant puts his hand on his heart, looking sorry.',
  'When he heard the name <b>Robin Hood</b>, the stranger was sorry. He had been on his way to <b>join</b> Robin\'s band! Now he feared Robin would not have him.',
  [s('I was on my way to join your company!', 'The stranger', x=53)],
  '“Then I am right sorry that I beat you,” exclaimed the man, “for I was on my way to join your company.',
  'JOHN puts a big hand on his chest with an embarrassed, sorry face, looking at ROBIN. OUTLAWS behind them grin.'),
P('d', 29, 'clasped-hands', 'Robin and the giant clasp hands as the outlaws laugh.',
  'Robin was glad, &ldquo;though I did all the falling!&rdquo; The others laughed, and the two men clasped hands. A <b>friendship</b> for life began.',
  [s('I did all the falling!', 'Robin Hood', x=3)],
  'As the others laughed, the two men clasped hands, and the strong friendship of a lifetime began.',
  'ROBIN and JOHN clasp hands firmly, both smiling. Around them OUTLAWS laugh.', core=True),
P('d', 29, 'john-little', 'The giant gives Robin his word, hand on heart.',
  'The stranger said, &ldquo;Men call me <b>John Little</b>.&rdquo; Robin asked for his whole mind, body and heart. John gave his <b>bond</b> (his promise), on his life.',
  [s('I give the bond, on my life.', 'John Little', x=53)],
  '“Where I came from, men call me John Little.”',
  'JOHN stands with his right hand on his heart, making a solemn promise to ROBIN, who listens seriously.', vocab=['bond']),
# ---------- e: Little John (pp. 29-30)
P('e', 29, 'christening', 'Will Stutely stands on tiptoe and splashes water on the giant.',
  'Will Stutely made a joke. He said the stranger was so <b>small</b> that his old name did not suit him. (He was a giant!) Will stood on tiptoe, splashed water on him, and said, &ldquo;I christen you <b>Little John</b>.&rdquo;',
  [s('I christen you Little John!', 'Will Stutely', x=53)],
  'Here Will paused long enough to fill a horn in the stream, and then he stood on tiptoe to splash the water on the giant: “I christen you Little John.”',
  'By the brook, STUTELY stands on tiptoe and splashes water from a drinking horn onto the head of JOHN_G, who is much taller. OUTLAWS roar with laughter.', vocab=['christen'], core=True),
P('e', 29, 'ash-twig', 'Robin hands Little John a bow and a sheath of arrows.',
  'Robin gave Little John a bow and a full sheath of arrows. Could he shoot as well as he fought? Little John said he had hit an <b>ash twig</b> at forty yards.',
  [s('I have hit an ash twig at forty yards.', 'Little John', x=53)],
  '“I have hit an ash twig at forty yards,” said Little John.',
  'ROBIN, smiling, hands a longbow and a full sheath of arrows to JOHN_G, who takes them proudly.'),
P('e', 30, 'hideaway', 'A secret path leads to a cave under thick trees and soft moss.',
  'The band went to their <b>hideaway</b>, where the trees were thickest and the moss softest. A secret path led to a <b>cave</b> that was safe and a <b>stronghold</b>.',
  [t('Our secret stronghold.')],
  'Thus chatting pleasantly the band turned back into the woodland and toward their hideaway, where the trees were the thickest, the moss was the softest, and a secret path led to a cave that was both safe and a stronghold.',
  'Deep in thick forest, a narrow secret path winds over soft green moss to the opening of a rocky cave half hidden by trees and ferns. Small figures of OUTLAWS walk along the path.', vocab=['stronghold']),
P('e', 30, 'true-friend', 'Robin sits by the fire between Will Stutely and Little John.',
  'Under a mighty oak they built a fire and feasted. Robin sat in the center, with Will Stutely on one side and Little John on the other. Sore ribs and heads will heal, but a friend as <b>true</b> as Little John is rare!',
  [t('A drubbing, but a true friend!')],
  'Robin was happy with the day’s adventure, even though he had got a drubbing; for sore ribs and heads will heal, and it’s not every day that one can find a friend as true as Little John.',
  'Evening under a mighty oak: a campfire with OUTLAWS around it eating and drinking. In the center sits ROBIN, smiling, with STUTELY on one side and JOHN_G on the other.', vocab=['drubbing'], core=True),
]
assert all(int(p['img'][:2]) == p['n'] for p in panels)
sections = {'a': 'The band grows', 'b': 'The footbridge', 'c': 'The fight', 'd': 'Friends', 'e': 'Little John'}

TGV = "Word from the Teacher's Guide, Vocabulary List 1; definition written for this comic"
BK = lambda p: f'The book (p. {p})'
V = {
 'mettle': {'w': 'mettle', 'd': 'An attitude of courage and endurance.', 'src': BK(22)},
 'stronghold': {'w': 'stronghold', 'd': 'A fort.', 'src': BK(30)},
 'quiver': {'w': 'quiver', 'd': 'A case for carrying arrows.'},
 'tarry': {'w': 'tarry', 'd': 'To stay and wait.', 'src': TGV},
 'agile': {'w': 'agile', 'd': 'Able to move quickly and easily.', 'src': TGV},
 'torrent': {'w': 'torrent', 'd': 'A fast, rushing flood of water.', 'src': TGV},
 'yield': {'w': 'yield', 'd': 'To give way and let someone else go first.'},
 'cudgel': {'w': 'cudgel', 'd': 'A stout wooden stick used for fighting.'},
 'nimble': {'w': 'nimble', 'd': 'Quick and light in moving.'},
 'bond': {'w': 'bond', 'd': 'A promise that you must keep.'},
 'christen': {'w': 'christen', 'd': 'To give someone a name, often by splashing water on them.'},
 'drubbing': {'w': 'drubbing', 'd': 'A beating; losing a fight badly.'},
}
cards = ['mettle', 'stronghold', 'quiver', 'tarry', 'agile', 'torrent', 'yield', 'nimble', 'bond', 'christen', 'drubbing']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'By the end of the summer, how many men had sworn loyalty to Robin?',
   ['Eighty men', 'Forty men', 'Twenty men', 'Two hundred men'], 0,
   'By the end of the summer eighty men had sworn loyalty (p. 23).',
   'The band increased, till by the end of the summer eighty men had sworn loyalty.'),
 Q('mc-2', 'a', 'Why did the poor people begin to like Robin Hood\'s men?',
   ['They took from the rich and gave to the poor', 'They paid the poor to keep them hidden', 'They chased the Sheriff away from the town', 'They gave the poor free lessons in archery'], 0,
   'The outlaws meant them no harm, but took from the rich and gave to the poor (p. 23).',
   'The poor people first feared them, but when they found that Robin Hood’s men meant them no harm, but took from the rich and gave to the poor, they began to have a great liking for them.'),
 Q('mc-3', None, 'What did Robin tell his men to do while he went toward Nottingham?',
   ['Tarry within earshot of his bugle call', 'Follow close behind him on the road', 'Go hunting deep in the forest', 'Wait for him in Nottingham town'], 0,
   'He told them to tarry behind, within earshot of his bugle call (p. 23).',
   '“But you tarry behind in the borders of the forest, within earshot of my bugle call.”'),
 Q('mc-4', None, 'What had turned the brook into a torrent?',
   ['Recent rains', 'Melting snow', 'A broken dam', 'The sea tide'], 0,
   'It had become swollen by recent rains into quite a torrent (p. 23).',
   'As he approached the stream, he saw that it had become swollen by recent rains into quite a torrent.'),
 Q('mc-5', 'b', 'Where did Robin and the stranger meet?',
   ['At the middle of the log', 'At the edge of the wood', 'Inside the Sheriff\'s hall', 'At the door of the cave'], 0,
   'They met at the middle of the log, and neither would yield an inch (p. 24).',
   'They met at the middle of the log, and neither would yield an inch.'),
 Q('mc-6', None, 'How much taller than Robin was the stranger?',
   ['Almost a head taller', 'Twice as tall', 'An inch taller', 'Just as tall'], 0,
   'He was almost a head taller than Robin (p. 24).',
   'He was almost a head taller than Robin.'),
 Q('mc-7', 'b', 'To whom did the stranger say he would give way?',
   ['Only to a better man than himself', 'Only to the King himself', 'To anyone who asked him kindly', 'Only to the Sheriff of Nottingham'], 0,
   'He said, "I give way only to a better man than myself" (p. 24).',
   '“Nay!” he retorted, “I give way only to a better man than myself.”'),
 Q('mc-8', None, 'What did Robin cut to fight with?',
   ['A stout staff of oak', 'A long branch of ash', 'A thin willow switch', 'A sword from the camp'], 0,
   'He cut a stout staff of oak, a good six feet in length (p. 24).',
   'So saying, he leapt to his own bank again, laid aside his longbow and arrows, and cut a stout staff of oak, a good six feet in length.'),
 Q('mc-9', 'c', 'How does the book describe the fight?',
   ['Strength pitted against skill', 'A friendly game of tag', 'A quick fight that ended at once', 'A fight that Robin won easily'], 0,
   'It was strength pitted against skill (p. 25).',
   'It was strength pitted against skill.'),
 Q('mc-10', None, 'For how long did each man stand firm without moving a foot?',
   ['A good half hour', 'Two whole hours', 'Just a minute or two', 'All day long'], 0,
   'Each stood firmly in his place for a good half hour (p. 25).',
   'Yet each stood firmly in his place, not moving backward or forward a foot for a good half hour.'),
 Q('mc-11', 'c', 'Why was Robin caught off his guard by the lucky blow?',
   ['He looked to see the giant topple into the water', 'He slipped on the wet log', 'He turned to call his men', 'His staff broke in two'], 0,
   'His stick had rested a moment while he looked to see the giant topple into the water (p. 27).',
   'His stick had rested a moment while he looked to see the giant topple into the water, when down came a whack on his head that dropped Robin neatly into the stream.'),
 Q('mc-12', None, 'What did the stranger do when Robin was in the stream?',
   ['Thrust down his long staff to Robin', 'Walked away across the bridge', 'Jumped into the water after him', 'Called for the Sheriff\'s men'], 0,
   'He thrust down his long staff to Robin, crying, "Lay hold of that!" (p. 27).',
   'His opponent could not help laughing heartily, but he also thrust down his long staff to Robin, crying: “Lay hold of that!”'),
 Q('mc-13', 'd', 'How did Robin call his men?',
   ['He blew three shrill notes on his horn', 'He shouted their names loudly', 'He shot an arrow into the sky', 'He lit a fire for a signal'], 0,
   'He picked up his horn and blew three shrill notes (p. 27).',
   'Then he picked up his horn, which lay near, and blew three shrill notes that echoed among the trees.'),
 Q('mc-14', None, 'How many yeomen burst out of the glade?',
   ['Two dozen', 'Ten', 'A hundred', 'Eighty'], 0,
   'From the glade two dozen yeomen burst, all clad in Lincoln green (pp. 27-28).',
   'from the glade two dozen yeomen burst, all clad in Lincoln green like Robin, with Will Stutely and the widow’s three sons at their head.'),
 Q('mc-15', 'd', 'Why did Robin tell his men to let the stranger go free?',
   ['The fight was a fair one', 'The stranger was too strong for them', 'The stranger paid him gold', 'The Sheriff was coming'], 0,
   'Robin said, "Let him go free. The fight was a fair one" (p. 28).',
   '“Nay, let him go free,” said Robin. “The fight was a fair one.'),
 Q('mc-16', None, 'Where had the stranger been going when he met Robin?',
   ['To join Robin\'s company', 'To the Fair at Nottingham', 'To the Sheriff\'s house to work', 'Home to his family'], 0,
   'He said he was on his way to join Robin\'s company (p. 28).',
   '“Then I am right sorry that I beat you,” exclaimed the man, “for I was on my way to join your company.'),
 Q('mc-17', None, 'What did men call the stranger where he came from?',
   ['John Little', 'Will Scarlet', 'John the Giant', 'Much the Miller'], 0,
   'He said, "Where I came from, men call me John Little" (p. 29).',
   '“Where I came from, men call me John Little.”'),
 Q('mc-18', 'e', 'Who christened the stranger "Little John"?',
   ['Will Stutely', 'Robin Hood', 'The widow\'s eldest son', 'The Sheriff'], 0,
   'Will Stutely, who loved a good joke, said he would be his godfather and christened him (p. 29).',
   'Then Will Stutely, who loved a good joke, spoke up and said: “The infant in our household must be christened, and I’ll be his godfather.'),
 Q('mc-19', 'e', 'What did Little John say he had hit at forty yards?',
   ['An ash twig', 'A golden ring', 'A running deer', 'A crow in flight'], 0,
   'He said, "I have hit an ash twig at forty yards" (p. 29).',
   '“I have hit an ash twig at forty yards,” said Little John.'),
 Q('mc-20', None, 'Where did the secret path to the hideaway lead?',
   ['To a cave that was safe and a stronghold', 'To a castle on a hill', 'To a tower in Nottingham', 'To a boat on the river'], 0,
   'A secret path led to a cave that was both safe and a stronghold (p. 30).',
   'Thus chatting pleasantly the band turned back into the woodland and toward their hideaway, where the trees were the thickest, the moss was the softest, and a secret path led to a cave that was both safe and a stronghold.'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', 'a', 'The Sheriff\'s traps caught many of the outlaws.', False, 'Fib. All his traps and searches failed to catch them (pp. 22-23).',
   'The Sheriff of Nottingham raged over the outlaws, but all his traps and searches failed to catch them.'),
 F('tf-2', None, 'Robin had brown hair and brown eyes.', True, 'True. The book tells of his brown locks and his brown eyes (p. 23).',
   'Thus saying, he strode merrily forward to the edge of the wood and paused there a moment, his agile body erect, his brown locks flowing, and his brown eyes watching the road.'),
 F('tf-3', 'b', 'The rains had washed the log footbridge away.', False, 'Fib. The log footbridge was still there (pp. 23-24).',
   'The log footbridge was still there, but he had no sooner started across than he saw a tall stranger coming from the other side.'),
 F('tf-4', None, 'Robin\'s staff was a full foot shorter than the stranger\'s.', True, 'True. It was a full foot shorter than his opponent\'s (p. 24).',
   'Still, it was a full foot shorter than his opponent’s.'),
 F('tf-5', 'c', 'The stranger shouted "Three!" and struck at once.', True, 'True. "Three!" roared the giant, striking at him instantly (p. 25).',
   '“Three!” roared the giant, striking at him instantly.'),
 F('tf-6', None, 'Robin knocked the stranger into the stream.', False, 'Fib. A whack on his head dropped Robin into the stream (p. 27).',
   'His stick had rested a moment while he looked to see the giant topple into the water, when down came a whack on his head that dropped Robin neatly into the stream.'),
 F('tf-7', 'd', 'Will Stutely wanted the lads to seize the stranger.', True, 'True. Will said, "Seize him, lads!" (p. 28).',
   '“Then shall he taste some of his own porridge,” said Will. “Seize him, lads!”'),
 F('tf-8', None, 'The stranger was on his way to fight Robin Hood.', False, 'Fib. He was on his way to join Robin\'s company (p. 28).',
   '“Then I am right sorry that I beat you,” exclaimed the man, “for I was on my way to join your company.'),
 F('tf-9', 'e', 'Will Stutely joked that the stranger was small of bone and muscle.', True, 'True. Will loved a good joke: the stranger was a giant (p. 29).',
   'This stranger is so small of bone and muscle that his old name does not suit the purpose.”'),
 F('tf-10', None, 'Under a mighty oak, the band found the rest of the band with two fat does.', True, 'True. Here under a mighty oak they found the rest of the band with two fat does (p. 30).',
   'Here under a mighty oak they found the rest of the band with two fat does.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened, in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'Robin and a tall stranger meet in the middle of the log.', 'evidence': 'They met at the middle of the log, and neither would yield an inch.'},
 {'id': 'o2', 'text': 'Robin cuts a stout staff of oak.', 'after': 'o1', 'evidence': 'So saying, he leapt to his own bank again, laid aside his longbow and arrows, and cut a stout staff of oak, a good six feet in length.'},
 {'id': 'o3', 'text': 'A whack on the head drops Robin into the stream.', 'after': 'o2', 'evidence': 'His stick had rested a moment while he looked to see the giant topple into the water, when down came a whack on his head that dropped Robin neatly into the stream.'},
 {'id': 'o4', 'text': 'Robin blows three shrill notes on his horn.', 'after': 'o3', 'evidence': 'Then he picked up his horn, which lay near, and blew three shrill notes that echoed among the trees.'},
 {'id': 'o5', 'text': 'Will Stutely christens the stranger Little John.', 'after': 'o4', 'evidence': 'Here Will paused long enough to fill a horn in the stream, and then he stood on tiptoe to splash the water on the giant: “I christen you Little John.”'},
 {'id': 'o6', 'text': 'The band feasts under a mighty oak.', 'after': 'o5', 'evidence': 'And here they built a fire and sat down to the meat and ale, Robin Hood in the center, with Will Stutely on the one hand and Little John on the other.'},
]}
cause = [
 {'id': 'c1', 'cause': 'Robin Hood\'s men took from the rich and gave to the poor.', 'effect': 'They began to have a great liking for them.',
  'evidence': 'The poor people first feared them, but when they found that Robin Hood’s men meant them no harm, but took from the rich and gave to the poor, they began to have a great liking for them.'},
 {'id': 'c2', 'cause': 'Robin\'s stick rested while he looked to see the giant topple.', 'effect': 'A whack on his head dropped him into the stream.',
  'evidence': 'His stick had rested a moment while he looked to see the giant topple into the water, when down came a whack on his head that dropped Robin neatly into the stream.'},
 {'id': 'c3', 'cause': 'Robin blew three shrill notes on his horn.', 'effect': 'Two dozen yeomen burst from the glade.',
  'evidence': 'Then he picked up his horn, which lay near, and blew three shrill notes that echoed among the trees. A moment of silence followed, then the rustling of leaves and crackling of twigs could be heard, and from the glade two dozen yeomen burst, all clad in Lincoln green like Robin, with Will Stutely and the widow’s three sons at their head.'},
 {'id': 'c4', 'cause': 'The fight was a fair one.', 'effect': 'Robin said to let the stranger go free.', 'effectFirst': True,
  'evidence': '“Nay, let him go free,” said Robin. “The fight was a fair one.'},
]

bookQuotes = [
 {'id': 'quote-better', 'quote': 'I give way only to a better man than myself.', 'who': 'the stranger',
  'options': ['the stranger', 'Robin', 'Will Stutely', 'the Sheriff'], 'pg': 24, 'attribution': 'The stranger smiled.'},
 {'id': 'quote-footbridge', 'quote': 'This fellow would not let me pass the footbridge', 'who': 'Robin',
  'options': ['Robin', 'the stranger', 'Will Stutely', 'a widow\'s son'], 'pg': 28,
  'attribution': '“This fellow would not let me pass the footbridge,” replied Robin, “and when I tickled him in the ribs he answered with a pat on my head that sent me in the stream.”'},
 {'id': 'quote-christen', 'quote': 'I christen you Little John.', 'who': 'Will Stutely',
  'options': ['Will Stutely', 'Robin', 'Little John', 'the widow'], 'pg': 29,
  'attribution': 'Then Will Stutely, who loved a good joke, spoke up and said: “The infant in our household must be christened, and I’ll be his godfather.'},
 {'id': 'quote-ash', 'quote': 'I have hit an ash twig at forty yards', 'who': 'Little John',
  'options': ['Little John', 'Robin', 'Will Stutely', 'the Sheriff'], 'pg': 29, 'attribution': '“I have hit an ash twig at forty yards,” said Little John.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Robin tell his men to let the stranger go free?',
  'premises': [{'text': 'Will Stutely told the lads to seize the stranger.', 'pg': 28},
               {'text': 'Robin said, "Let him go free. The fight was a fair one."', 'pg': 28}],
  'starter': 'Robin let the stranger go free because...',
  'look': [{'point': 'The fight was a fair one.', 'pg': 28}, {'point': 'Will Stutely wanted the stranger to "taste some of his own porridge."', 'pg': 28}],
  'talk': 'What does it mean to lose a fair fight well?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare how Robin and the stranger fought. How were they different?',
  'premises': [{'text': 'It was strength pitted against skill.', 'pg': 25},
               {'text': 'The stranger\'s mighty blows went whistling around Robin\'s ducking head, while Robin dodged his blows lightly.', 'pg': 25}],
  'starter': 'The stranger fought with... but Robin fought with...',
  'look': [{'point': 'The stranger was strong: one blow would have felled an ox.', 'pg': 25}, {'point': 'Robin was quick and nimble and dodged lightly.', 'pg': 25},
           {'point': 'Robin\'s staff was a foot shorter than the stranger\'s.', 'pg': 24}],
  'talk': 'Which would you rather have in a contest: strength or skill? Why?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if Robin had given way and let the stranger cross the log first?',
  'premises': [{'text': 'Neither would yield an inch.', 'pg': 24},
               {'text': 'The stranger was on his way to join Robin\'s company.', 'pg': 28}],
  'starter': 'If Robin had given way, maybe...',
  'look': [{'point': 'You said what might have happened on the bridge.', 'pg': 24}, {'point': 'You remembered the stranger was on his way to join the band anyway.', 'pg': 28},
           {'point': 'You thought about how the two men might have met another way.', 'pg': 29}],
  'talk': 'Can a quarrel ever end in a friendship? Has that happened to you?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin and the stranger fought because neither would give way on the bridge. Was the fight a good idea? Use two facts from the book.',
  'premises': [{'text': 'Robin fell into the stream and said, "My head hums like a beehive."', 'pg': 27},
               {'text': 'After the fight the two men clasped hands, and the strong friendship of a lifetime began.', 'pg': 29}],
  'starter': 'I think the fight was / was not a good idea, because...',
  'look': [{'point': 'You said what you think.', 'pg': 29}, {'point': 'You used one fact, such as Robin falling into the stream.', 'pg': 27},
           {'point': 'You used a second fact, such as the friendship that began.', 'pg': 29},
           {'point': 'You explained how your facts support what you think. Either side can be a good answer.', 'pg': '22-30'}],
  'talk': 'The book says sore ribs and heads will heal. Do you agree that the friend was worth it?'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; one word will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are the book\'s own sentences from Chapter 2, and each blank needs the word the book uses.', 'extra': ['porridge'], 'items': [
    {'id': 'fill-loyalty', 'src': 'book', 'pg': 23, 'a': ['loyalty'], 's': 'The band increased, till by the end of the summer eighty men had sworn ___.'},
    {'id': 'fill-torrent', 'src': 'book', 'pg': 23, 'a': ['torrent'], 's': 'As he approached the stream, he saw that it had become swollen by recent rains into quite a ___.'},
    {'id': 'fill-yield', 'src': 'book', 'pg': 24, 'a': ['yield'], 's': 'They met at the middle of the log, and neither would ___ an inch.'},
    {'id': 'fill-staff', 'src': 'book', 'pg': 24, 'a': ['staff'], 's': 'So saying, he leapt to his own bank again, laid aside his longbow and arrows, and cut a stout ___ of oak, a good six feet in length.'},
    {'id': 'fill-nimble', 'src': 'book', 'pg': 25, 'a': ['nimble'], 's': 'Fortunately for Robin he was quick and ___, for the blow that grazed his shoulder would have felled an ox.'},
    {'id': 'fill-skill', 'src': 'book', 'pg': 25, 'a': ['skill'], 's': 'It was strength pitted against ___.'},
    {'id': 'fill-horn', 'src': 'book', 'pg': 27, 'a': ['horn'], 's': 'Then he picked up his ___, which lay near, and blew three shrill notes that echoed among the trees.'},
    {'id': 'fill-friendship', 'src': 'book', 'pg': 29, 'a': ['friendship'], 's': 'As the others laughed, the two men clasped hands, and the strong ___ of a lifetime began.'},
    {'id': 'fill-stronghold', 'src': 'book', 'pg': 30, 'a': ['stronghold'], 's': 'Thus chatting pleasantly the band turned back into the woodland and toward their hideaway, where the trees were the thickest, the moss was the softest, and a secret path led to a cave that was both safe and a ___.'},
    {'id': 'fill-drubbing', 'src': 'book', 'pg': 30, 'a': ['drubbing'], 's': 'Robin was happy with the day’s adventure, even though he had got a ___; for sore ribs and heads will heal, and it’s not every day that one can find a friend as true as Little John.'},
    {'id': 'fill-tarry', 'src': 'book', 'pg': 23, 'a': ['tarry'], 's': '“But you ___ behind in the borders of the forest, within earshot of my bugle call.”'},
    {'id': 'fill-agile', 'src': 'book', 'pg': 23, 'a': ['agile'], 's': 'Thus saying, he strode merrily forward to the edge of the wood and paused there a moment, his ___ body erect, his brown locks flowing, and his brown eyes watching the road.'},
  ]},
  {'id': 'tg', 'title': 'A sentence from the Teacher\'s Guide', 'note': 'This sentence comes from the Teacher\'s Guide vocabulary exercise for List 1. Which word fits?', 'extra': ['ruddy'], 'items': [
    {'id': 'fill-l1p1-8', 'tg': 'List 1, Part I, item 8', 'src': 'tg', 'tgpg': 43, 'pg': 23, 'a': ['tarry'], 's': 'Robin and his followers knew better than to ___ in Nottingham after the tournament; if they lingered, they might find themselves in prison.'},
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
 QQ('qa-1', 1, 'How do the poor people of Nottingham feel about Robin and his men? Why?',
    'At first the poor people feared them. But when they found that Robin Hood’s men meant them no harm, and took from the rich and gave to the poor, they began to have a great liking for them.',
    [('At first they feared them', 23), ('Then they liked them, because the outlaws took from the rich and gave to the poor', 23)], core=True),
 QQ('qa-2', 2, 'Describe the meeting between Robin and the man on the bridge. What advantage does the stranger have in the fight? What is Robin’s advantage? Who wins?',
    'They met at the middle of the log footbridge, and neither would yield an inch, so they had a fight with staffs. The stranger was almost a head taller, his staff was a foot longer, and he had great strength. Robin was quick and nimble. It was strength pitted against skill. The stranger won: a whack on the head dropped Robin into the stream.',
    [('They met in the middle of the log, and neither would yield', 24), ('The stranger was taller and stronger, with a longer staff', '24-25'), ('Robin was quick and nimble', 25), ('The stranger won: Robin fell into the stream', 27)], core=True),
 QQ('qa-3', 3, 'Why doesn’t Robin allow his men to throw the stranger into the stream for revenge?',
    'Will Stutely wanted the stranger to "taste some of his own porridge." But Robin said, "Nay, let him go free," because "the fight was a fair one."',
    [('Will Stutely wanted to pay the stranger back', 28), ('Robin said the fight was a fair one', 28)], core=True),
 QQ('qa-4', 4, 'How does Little John get his name?',
    'His name was John Little. Will Stutely, who loved a good joke, said the stranger was so small of bone and muscle that his old name did not suit him, but he was a giant. Will splashed water from a horn on him and said, "I christen you Little John."',
    [('His name was John Little', 29), ('Will Stutely made a joke about how small he was', 29), ('Will splashed water on him and christened him Little John', 29)], core=True),
]}
QAE = {
 'qa-1': [[23, 'The poor people first feared them, but when they found that Robin Hood’s men meant them no harm, but took from the rich and gave to the poor, they began to have a great liking for them.']],
 'qa-2': [[24, 'They met at the middle of the log, and neither would yield an inch.'], [24, 'He was almost a head taller than Robin.'],
          [24, 'Still, it was a full foot shorter than his opponent’s.'], [25, 'Fortunately for Robin he was quick and nimble'], [25, 'It was strength pitted against skill.'],
          [27, 'when down came a whack on his head that dropped Robin neatly into the stream.']],
 'qa-3': [[28, '“Then shall he taste some of his own porridge,” said Will. “Seize him, lads!”'], [28, '“Nay, let him go free,” said Robin. “The fight was a fair one.']],
 'qa-4': [[29, '“Where I came from, men call me John Little.”'], [29, 'Then Will Stutely, who loved a good joke, spoke up and said'],
          [29, 'This stranger is so small of bone and muscle that his old name does not suit the purpose.'], [29, '“I christen you Little John.”']],
}
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)

data = {
 'meta': {'standard': 2, 'pages': '22 to 30'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 2?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Footbridge Friend'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels ({sum(1 for p in panels if p.get("core"))} core), {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
