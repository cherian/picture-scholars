#!/usr/bin/env python3
"""Authoring script for Chapter 5 (How the Sheriff Lost Three Servants and Found Them Again, book pp. 56-66). Run: python3 -I build_data.py
Writes ../../ch05-three-servants/data.js, work/ch05/scenes.tsv and work/ch05/qa-evidence.json.
Every `book` and `evidence` string is copied from the book (work/ch05/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (Judy Gardner, 2003), word for word; the guide has no answers, so the sample answers were written for this comic. Quiz items are "Practice" proved by a book sentence."""
import json, os
PICFIX = {
 '27-own-silver': ' OUTDOORS in the forest glade under big oak trees, daylight; NOT indoors, no ceiling, no walls.',
 '14-twig': ' The lean brown mare is harnessed in front of the cart, pulling it; Robin sits in the cart.',
 '15-wanted-mare': ' Robin sits ALONE in the cart pulled by the lean mare; the Sheriff rides his OWN horse beside the cart (the Sheriff is NOT in the cart).',
 '23-garland': ' The target is a round green leafy wreath hanging from a thin rope tied to the top of a single bare wooden stake; the stake is ONE straight stick with NOTHING crossing it (no crossbar, no arms, nothing shaped like a cross anywhere).',
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch05-three-servants', 'data.js')

def t(text, who='Robin Hood', x=3, y=4, w=44): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(text, who, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)

RBUTCHER = ('Robin Hood disguised as a butcher: a young man with flowing light-brown hair to his shoulders, brown eyes and no beard, '
            'in a butcher\'s plain off-white shirt and a long white apron')
ROBIN = ('Robin Hood, a young Englishman of about twenty-one with flowing light-brown hair to his shoulders, brown eyes and no beard, '
         'dressed in Lincoln green (a forest-green wool tunic and hood)')
JSERV = ('Little John, a giant of a man, a full head taller than everyone around him, very broad and strong, with short fair hair and a short fair beard, '
         'in a plain servant\'s tunic of dark blue wool')
JOHN = ('Little John, a giant of a man, a full head taller than everyone around him, very broad and strong, with short fair hair and a short fair beard, '
        'in Lincoln green (a forest-green wool tunic and hood)')
MUCH = 'Much the miller\'s son, the cook: a strong, stocky man with a bald head and thick arms, in a white cook\'s apron over a brown tunic'
SHERIFF = 'the Sheriff of Nottingham, a lean, proud man with a thin face, in rich dark robes'
STUTELY = 'Will Stutely, a tall, swarthy, muscular man with dark hair, in Lincoln green'
OUTLAWS = 'outlaws in Lincoln green (forest-green wool tunics and hoods) with longbows and short swords'
CARTR = 'a little butcher\'s cart pulled by a lean brown mare'
NOGORE = ' No blood, no wounds, no one hurt.'
SUBS = [('RBUTCHER', RBUTCHER), ('ROBIN', ROBIN), ('JSERV', JSERV), ('JOHN', JOHN), ('MUCH', MUCH), ('SHERIFF', SHERIFF), ('STUTELY', STUTELY), ('OUTLAWS', OUTLAWS), ('CARTR', CARTR)]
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
# ---------- a: A new friend (pp. 56-57)
P('a', 56, 'cook-amazed', 'The cook stares in amazement at Robin in the kitchen doorway.',
  'The cook gasped in <b>amazement</b>. Robin Hood! Under the Sheriff\'s very roof! He had heard great tales of Robin\'s skill.',
  [s('Robin Hood! Under the Sheriff\'s very roof!', 'The cook', x=53)],
  'The cook gasped in amazement.',
  'In the Sheriff\'s stone kitchen at night, MUCH stares open-mouthed at RBUTCHER, who stands smiling in the doorway. JSERV sits at the table grinning.', core=True),
P('a', '56-57', 'much', 'The cook shakes hands with Robin Hood.',
  'The cook liked Little John, and Robin too. His name was <b>Much, the miller\'s son</b>. If they would take him, he would gladly join Robin\'s service!',
  [s('I\'ll enter your service right gladly!', 'Much', x=53)],
  '“Then Little John, I like you well, on my honor as Much, the miller’s son.',
  'In the kitchen, MUCH happily shakes hands with RBUTCHER. JSERV claps Much on the shoulder.', core=True),
P('a', 57, 'flee-tonight', 'Robin talks quietly with his two friends by candlelight.',
  'Luckily the wine had flowed freely that day, or the noise of their fight would have brought others! Robin told them to <b>flee</b> the house that night. He would join them in the forest tomorrow.',
  [s('Flee the house tonight!', 'Robin Hood', x=3)],
  'Now, flee the house tonight, and I will join you in the forest tomorrow.',
  'In the dim kitchen by a single candle, RBUTCHER leans in and speaks quietly to JSERV and MUCH, who listen closely.', vocab=['flee']),
P('a', 57, 'with-the-sheriff', 'Robin laughs and shakes his head.',
  'Much said Robin should not stay. He knew the <b>warden</b> of the west gate and could get them out safely. But Robin laughed. He would go through the gate <b>with the Sheriff himself</b>!',
  [s('I shall go through with the Sheriff himself!', 'Robin Hood', x=3)],
  '“Nay, I will not,” laughed Robin. “I shall go through with the Sheriff himself.',
  'Close view in the kitchen: RBUTCHER laughs and shakes his head, while MUCH looks worried and points toward the door.', vocab=['warden']),
P('a', 57, 'two-stags', 'Robin points toward the forest, giving his orders.',
  'Robin told them to find his merry men in the edge of the wood. The men must get <b>two fine stags</b> for tomorrow\'s supper, for they would have great company!',
  [s('We shall have great company!', 'Robin Hood', x=3)],
  'Tell them to kill two fine stags for tomorrow’s supper, for we shall have great company.”',
  'In the kitchen, RBUTCHER points out of a small window toward the dark forest beyond the town walls, giving orders, then turns to go. JSERV and MUCH nod.'),
# ---------- b: The silver plate (pp. 57-58)
P('b', '57-58', 'pity', 'Little John looks slyly at shelves of shining silver plates.',
  'When Robin left, Little John had an idea. It seemed a true pity not to take some of the Sheriff\'s <b>silver plate</b> to remember him by! &ldquo;Indeed,&rdquo; said the cook.',
  [s('Something to remember him by!', 'Little John', x=3)],
  'But, before we go, it seems a true pity not to take some of the Sheriff’s silver plate to remember him by.”',
  'In the Sheriff\'s pantry, JSERV looks slyly at shelves of shining silver plates, cups and platters. MUCH grins beside him.', vocab=['plate']),
P('b', 58, 'sack', 'Little John and Much carry a heavy sack between them into the forest.',
  'They filled a big <b>sack</b> with silver plate, taking it so it would not be noticed. They swung the sack between them and went into the friendly shelter of <b>Sherwood Forest</b>.',
  [t('Into Sherwood!', who='Much')],
  'So they got a large sack and filled it with silver plate from the shelves, taken so that it would not be noticed as missing, swung the sack between them, and went into the friendly shelter of Sherwood Forest.',
  'At night under the moon, JSERV and MUCH walk into the dark trees of Sherwood Forest, a big heavy sack swinging between them, both grinning.', core=True),
P('b', 58, 'undiscovered', 'The steward sits holding his head in a whirl.',
  'Next morning the servants woke up late. The steward\'s cracked head was still in such a <b>whirl</b> that no one noticed the <b>theft</b> yet.',
  [t('My head is spinning...', who='The steward')],
  'The steward’s cracked head was still in such a whirl that the theft went undiscovered for the time being.',
  'Morning in the Sheriff\'s kitchen: a very fat steward with a ring of keys on his belt sits dazed on a stool, holding his head with both hands, little circles of dizziness drawn around it. A yawning servant passes. No blood, no wounds.', vocab=['theft']),
# ---------- c: Into the forest (pp. 58-60)
P('c', 58, 'vision', 'At breakfast, the Sheriff dreams of a big herd of cattle.',
  'At breakfast, the Sheriff talked about what he wanted most: that fine herd of cattle near Gamewell! He had been dreaming about it. Robin still seemed so <b>silly</b> that the Sheriff did not hide his thoughts.',
  [t('That fine herd of cattle near Gamewell...', who='The Sheriff', x=53)],
  'It was clear that a vision of them had been in his dreams.',
  'At a breakfast table in the Sheriff\'s house, SHERIFF gazes dreamily into the distance with a greedy smile, while RBUTCHER eats and watches him with a twinkle.', vocab=['vision']),
P('c', 59, 'set-forth', 'Robin drives a little cart and the Sheriff rides a horse into the forest.',
  'So they set out. Robin drove his little <b>butcher\'s cart</b>, pulled by the lean mare. The Sheriff rode a <b>horse</b>. They took the road through Sherwood Forest.',
  [t('Into my forest, Sheriff!')],
  'So they set forth, Robin in his little butcher’s cart, pulled by the lean mare, and the Sheriff mounted on a horse.',
  'A dirt road leading into the deep green trees of Sherwood Forest: RBUTCHER sits in CARTR, and beside him SHERIFF rides a fine horse.', core=True),
P('c', 59, 'uneasy', 'Deep in the forest, Robin whistles while the Sheriff looks around nervously.',
  'Deeper in the forest, Robin whistled and sang. Why so happy? asked the Sheriff. The <b>silence</b> of the woods was making him uneasy.',
  [s('Why are you so happy?', 'The Sheriff', x=53)],
  'To tell the truth, the silence of the woods was making him uneasy.',
  'Deep in a silent, shadowy forest road: RBUTCHER whistles cheerfully in his cart, while SHERIFF on his horse glances nervously at the dark trees.'),
P('c', 59, 'courage', 'Robin grins and puts a finger to his lips as he whistles.',
  'Robin said he was whistling to keep up his <b>courage</b>. The Sheriff asked what he had to fear, with the Sheriff of Nottingham beside him!',
  [s('I am whistling to keep my courage up!', 'Robin Hood', x=3)],
  '“I am whistling to keep my courage up!” replied Robin.',
  'Close view: RBUTCHER in his cart grins slyly as he whistles. SHERIFF, on his horse beside him, puffs out his chest proudly.', vocab=['courage']),
P('c', 59, 'snapped-fingers', 'The Sheriff snaps his fingers angrily.',
  'Robin said people say Robin Hood\'s men care nothing for the Sheriff. &ldquo;Pooh!&rdquo; said the Sheriff, and snapped his fingers. That was what their lives were worth, if he could catch them!',
  [s('Pooh!', 'The Sheriff', x=53)],
  '“I would not give that”—and he snapped his fingers—“for their lives if I could once lay hands upon them.”',
  'On the forest road, SHERIFF snaps his fingers angrily in the air from his horse. RBUTCHER scratches his head, hiding a smile.'),
P('c', '59-60', 'twig', 'The Sheriff jumps in his saddle as a twig cracks under his horse.',
  'Robin said Robin Hood was on this very road the last time he came to town. Just then a <b>twig</b> cracked under the horse\'s feet, and the Sheriff <b>jumped</b>!',
  [s('Did you see him?', 'The Sheriff', x=53)],
  'The Sheriff jumped at the crackling of a twig under his horse’s feet and looked around.',
  'SHERIFF jumps in fright in his saddle and looks around wildly as a twig snaps under his horse\'s hoof. RBUTCHER, in his cart, bites back a laugh.', core=True),
P('c', 60, 'wanted-mare', 'Robin points down the road with a twinkle in his eye.',
  'Yes, Robin had seen him! &ldquo;He wanted the use of this mare and cart,&rdquo; said Robin. &ldquo;He said he would like to be a <b>butcher</b>.&rdquo; (He was talking about himself!)',
  [s('He said he would like to be a butcher!', 'Robin Hood', x=3)],
  '“Aye, that did I! He wanted the use of this mare and cart to drive to Nottingham.',
  'RBUTCHER, in his cart, points ahead to a bend in the forest road with a twinkle in his eye. SHERIFF stares at him, puzzled.'),
# ---------- d: "My herd of cattle" (pp. 60-61)
P('d', 60, 'my-herd', 'A herd of the King\'s deer grazes at a bend in the road.',
  'At a turn in the road stood a herd of the <b>King\'s deer</b>, grazing. Robin pointed: &ldquo;There is my herd of cattle, good Sheriff! Are they not fat?&rdquo;',
  [s('There is my herd of cattle!', 'Robin Hood', x=3)],
  '“There is my herd of cattle, good Sheriff! How do you like them? Are they not fat?”',
  'At a bend in the forest road, a herd of deer grazes in a sunny glade. RBUTCHER, in his cart, points proudly at them. SHERIFF, on his horse, stares in shock.', core=True),
P('d', 60, 'let-me-go', 'The Sheriff pulls his horse back, wanting to leave.',
  'The Sheriff pulled up his horse. He wished he were out of this forest! He told Robin to go his own way and let him go his. But Robin grabbed the Sheriff\'s <b>bridle</b>.',
  [s('Let me go mine!', 'The Sheriff', x=53)],
  'Now go your own way, whoever you are, and let me go mine.”',
  'SHERIFF pulls back hard on his horse\'s reins, wanting to turn around, but RBUTCHER, standing beside the horse, holds its bridle firmly and laughs.', vocab=['bridle']),
P('d', '60-61', 'three-notes', 'Robin blows three notes on his horn as the deer run away.',
  'Robin said the Sheriff must meet his friends and dine with him, since the Sheriff had fed him so well. He blew <b>three notes</b> on his horn. The deer bounded away!',
  [s('Toot! Toot! Toot!', 'The horn', x=3)],
  'So saying he clapped a horn to his lips and blew three notes.',
  'RBUTCHER blows a curved hunting horn, still holding the horse\'s bridle; in the background the deer bound away into the trees. SHERIFF looks around in alarm.', core=True),
P('d', '60-61', 'forty-men', 'Forty men in green come out of the trees and lift their caps to Robin.',
  'Out from the trees came <b>forty men</b> in Lincoln green, with bows and short swords. They lifted their caps to Robin. The Sheriff sat still in amazement.',
  [t('Robin Hood\'s men!', who='The Sheriff', x=53)],
  'The deer bounded away, there came a rustling, and out from behind cover came forty men, clad in Lincoln green and bearing bows in their hands and short swords at their sides.',
  'A crowd of OUTLAWS comes out of the trees on the forest road and lift their caps respectfully to RBUTCHER. SHERIFF sits frozen on his horse, amazed.'),
P('d', 61, 'betrayed', 'Little John bows low before the Sheriff in mock respect.',
  'One man knelt before the Sheriff in <b>mock reverence</b> (pretend respect): &ldquo;Welcome to the greenwood!&rdquo; It was Little John! He said the Sheriff was to blame: he had been <b>denied his dinner</b>!',
  [s('Reynold Greenleaf, you have betrayed me!', 'The Sheriff', x=53)],
  '“Reynold Greenleaf,” he said, “you have betrayed me!”',
  'On the forest road, JOHN bends one knee in a grand pretend bow before SHERIFF on his horse, grinning. The Sheriff glares down at him furiously.', vocab=['reverence'], core=True),
# ---------- e: The greenwood feast (pp. 61-63)
P('e', 61, 'oak-glade', 'A big fire crackles under huge oaks in an open glade.',
  'They twisted and turned through the trees until the Sheriff\'s head was <b>dizzy</b>. They came to an open space under wide-spreading <b>oaks</b>. A fire crackled, and the two stags were ready for cooking.',
  [t('Where are they taking me?', who='The Sheriff', x=53)],
  'Under the largest of these a fire was crackling, and near it two fine stags lay ready for cooking.',
  'An open glade ringed by huge wide-spreading oak trees: a big campfire crackles under the largest oak, with two fine stags lying nearby, ready for cooking (not yet on the fire). Many OUTLAWS spring up to greet ROBIN as he leads SHERIFF on his horse into the glade.'),
P('e', 62, 'beneath-oak', 'Robin sits beside the Sheriff under the largest oak.',
  'Robin said they would have <b>games</b> to honor their guest while the new cook made a feast. Robin sat the Sheriff under the largest oak and sat down by him. The glade smelled of roasting venison.',
  [s('Let us have a few games!', 'Robin Hood', x=3)],
  'Robin Hood placed the Sheriff beneath the largest oak and sat down by him.',
  'Under the largest oak, ROBIN sits beside SHERIFF on a fallen log; the Sheriff looks stiff and nervous. Behind them, MUCH cooks over the fire and pastries warm beside it.'),
P('e', 62, 'garland', 'Archers shoot at a wreath tied to a pole far away.',
  'The best archers tied a <b>wreath</b> to a pole a hundred paces away. Each archer had to shoot through the <b>garland</b> without touching its leaves.',
  [t('Right through the garland!', who='An archer', x=53)],
  'The best archers of the band set up a small pole a hundred paces away and tied a wreath to it.',
  'In the glade, OUTLAWS take turns shooting at a small round wreath of leaves tied to a pole far away. An arrow flies cleanly through the middle of the wreath.', vocab=['garland'], core=True),
P('e', 62, 'rap', 'An archer who missed tumbles over as Little John gives him a rap.',
  'Anyone who missed got a sound <b>rap</b> from Little John! But the men <b>practiced daily</b>, so many arrows sped cleanly through. Now and then an unlucky fellow went spinning, and the glade echoed with laughter.',
  [s('Missed it!', 'Little John', x=53)],
  'The archers began to shoot, and anyone who did not shoot through the garland without touching its leaves was given a good sound rap by Little John.',
  'In the glade, JOHN gives a good sound rap to an archer who missed, sending him spinning onto the grass. OUTLAWS laugh all around.' + ' No blood or visible wounds.', vocab=['lieutenant']),
P('e', 62, 'guffaw', 'The Sheriff laughs heartily at the games.',
  'Even the Sheriff gave a hearty <b>guffaw</b> (a big laugh)! The spirit of Sherwood Forest was upon him.',
  [s('Ha! Ha! Ha!', 'The Sheriff', x=53)],
  'And a hearty guffaw even came from the Sheriff’s own throat, for the spirit of Sherwood Forest was upon him.',
  'Under the big oak, SHERIFF throws back his head and laughs heartily, slapping his knee. ROBIN laughs beside him.', vocab=['guffaw'], core=True),
P('e', '62-63', 'own-cook', 'The Sheriff stares at the cook serving the food.',
  'Then came two more surprises. The cook came to serve the food, and the Sheriff saw his <b>own servant</b>, who should have been in his kitchen at Nottingham!',
  [t('My own cook!', who='The Sheriff', x=53)],
  'The cook came forward to serve the food, and the Sheriff saw his own servant, whom he supposed was at that moment in the kitchen at Nottingham.',
  'In the glade, MUCH comes forward carrying food to serve, grinning. SHERIFF, sitting under the oak, stares at him with his mouth open.'),
P('e', 63, 'own-silver', 'The Sheriff sputters with rage at the silver plates.',
  'Much grinned and served the plates. The Sheriff nearly choked with rage. It was his <b>own silverware</b>! &ldquo;You rascals!&rdquo; he sputtered. He would not touch their food!',
  [s('You rascals! My best silver!', 'The Sheriff', x=53)],
  'It was his own silverware!',
  'Close view: SHERIFF, red-faced and sputtering, holds up a shining silver plate of food, staring at it in fury. MUCH stands beside him grinning.', vocab=['rascals'], core=True),
# ---------- f: Paying the bill (pp. 63-66)
P('f', 63, 'life-granted', 'Robin smiles and raises a hand to calm the Sheriff.',
  '&ldquo;<b>Grammercy!</b>&rdquo; said Robin. The platters were only used to honor him. And as for his life, for the love of Little John, his life was <b>granted</b> (given to him)!',
  [s('For the love of Little John your life is granted you!', 'Robin Hood', x=3)],
  'And as for your life, for the love of Little John your life is granted you!”',
  'Under the oak, ROBIN smiles and raises an open hand to calm SHERIFF, who sits stiffly holding a silver plate.', vocab=['grammercy']),
P('f', 63, 'feasted', 'The Sheriff eats heartily with the outlaws.',
  'So the Sheriff sat down again. Soon the cook\'s dishes disappeared down his throat as fast as anyone\'s! They <b>feasted royally</b> until the sun went low.',
  [t('This is very good...', who='The Sheriff', x=53)],
  'So the Sheriff sat down again, and soon the cook’s dishes were disappearing down his throat as rapidly as the next man’s.',
  'Evening in the glade: SHERIFF eats heartily from a silver plate among the feasting OUTLAWS, everyone clinking cups. Long golden light through the leaves.'),
P('f', '63-64', 'kings-commands', 'The Sheriff stands to thank his hosts.',
  'The Sheriff stood and thanked Robin, once a butcher, Little John, once a beggar, and Much, once a cook. But he made <b>no promises</b> for when they came to Nottingham, for he followed the <b>King\'s commands</b>.',
  [s('I follow the King\'s commands.', 'The Sheriff', x=53)],
  'I make no promises as to how I shall repay you when you come to Nottingham next, for I follow the King’s commands.',
  'In the glade at dusk, SHERIFF stands up stiffly and bows slightly to ROBIN, JOHN and MUCH, who stand together smiling.'),
P('f', 64, 'two-things', 'Robin holds up two fingers, smiling.',
  'Robin said the Sheriff had forgotten <b>two things</b>. He came to buy a herd of cattle. And whoever dines at the <b>Greenwood Inn</b> must pay the <b>landlord</b>!',
  [s('He who dines at the Greenwood Inn must pay the landlord!', 'Robin Hood', x=3)],
  '“You forget that you came with me today to buy a herd of cattle. And he who dines at the Greenwood Inn must pay the landlord.”',
  'ROBIN holds up two fingers with a merry smile. SHERIFF\'s face falls. OUTLAWS grin all around.', vocab=['landlord'], core=True),
P('f', 64, 'wages', 'Little John, Much and Robin each point to themselves.',
  'The Sheriff fidgeted like a boy who had forgotten his lesson. He had only a small sum, he said. Then Little John, Much and Robin each wanted their <b>wages</b> too!',
  [s('And mine!', 'Much', x=3), s('And mine!', 'Robin Hood', x=56)],
  '“What is that sum?” asked Little John, “for my own wages should also come out of it!”',
  'JOHN, MUCH and ROBIN each point at themselves with big grins, while SHERIFF fidgets nervously like a schoolboy.', vocab=['wages']),
P('f', 65, 'back-wages', 'Robin gestures at the pile of silver plates.',
  'The Sheriff asked if the silver dishes were worth anything. Robin said the three &ldquo;rascally servants&rdquo; would take the plates as their <b>back wages</b>. They would keep the herd for their own use, and the King\'s.',
  [s('Those plates will settle our back wages!', 'Robin Hood', x=3)],
  'we three rascally servants will settle our back wages for those plates.',
  'ROBIN gestures cheerfully at a heap of shining silver plates and cups on a cloth on the grass. SHERIFF looks at them gloomily.'),
P('f', 65, 'count-it', 'Little John turns the Sheriff\'s wallet inside out.',
  'The Sheriff said he had twenty pieces of gold, and twenty others. It was good that he told the <b>truth</b>, because Robin said, &ldquo;Count it, Little John.&rdquo; Little John turned the wallet inside out. True enough!',
  [s('\'Tis true enough!', 'Little John', x=53)],
  'Little John turned the Sheriff’s wallet inside out.',
  'JOHN turns a leather wallet inside out over a cloth, and gold coins spill out. SHERIFF watches unhappily. ROBIN looks on.'),
P('f', 65, 'twenty-pieces', 'Robin raises his hand to give his ruling to the outlaws.',
  'Robin <b>decreed</b> (made a rule) that the Sheriff would pay no more than <b>twenty pieces</b> of gold. Was it fair, men of the greenwood? &ldquo;Good!&rdquo; said the others.',
  [s('Is it fair, men of the greenwood?', 'Robin Hood', x=3)],
  '“Then you shall pay no more than twenty pieces for your entertainment,” decreed Robin.',
  'ROBIN stands with one hand raised, speaking to the gathered OUTLAWS, who cheer. SHERIFF sits holding his wallet.', vocab=['decreed'], core=True),
P('f', '65-66', 'st-george', 'The Sheriff swears an oath with his hand raised.',
  'Will Stutely said the Sheriff must swear by his <b>patron saint</b>. &ldquo;I swear by <b>St. George</b> that I will never disturb the outlaws in Sherwood,&rdquo; said the Sheriff. But secretly he thought: let me catch any of you <b>out of</b> Sherwood!',
  [s('I swear by St. George!', 'The Sheriff', x=53), t('But let me catch any of you out of Sherwood!', who='The Sheriff', x=3)],
  '“I swear by St. George,” said the Sheriff vigorously, “that I will never disturb the outlaws in Sherwood.”',
  'In the glade, SHERIFF raises his right hand and swears an oath, with a sly sideways look in his eyes. JOHN stands before him; STUTELY and OUTLAWS watch.', vocab=['patron'], core=True),
P('f', 66, 'farewell', 'Robin slaps the Sheriff\'s horse, sending him off down the road.',
  'Robin led the Sheriff\'s horse to the main road. &ldquo;Farewell, Sheriff,&rdquo; he said. Next time he thought of <b>cheating a poor man</b>, he should remember the cattle he tried to buy at Gamewell! Then Robin slapped the horse, and off went the Sheriff.',
  [s('Remember the cattle you tried to buy at Gamewell!', 'Robin Hood', x=3)],
  '“Now, farewell, Sheriff,” said Robin, “and next time you think of cheating a poor man, remember the cattle you tried to buy at Gamewell.”',
  'At the edge of the forest where it meets the main road, ROBIN waves and laughs as SHERIFF gallops away on his horse toward the distant town of Nottingham.', core=True),
]
assert all(int(p['img'][:2]) == p['n'] for p in panels)
sections = {'a': 'A new friend', 'b': 'The silver plate', 'c': 'Into the forest', 'd': '"My herd of cattle"', 'e': 'The greenwood feast', 'f': 'Paying the bill'}

BK = lambda p: f'The book (p. {p})'
V = {
 'grammercy': {'w': 'Grammercy', 'd': 'A word once used to express astonishment or gratitude.', 'src': BK(63)},
 'patron': {'w': 'patron saint', 'd': 'A saint one prays to for help and protection.', 'src': BK(65)},
 'flee': {'w': 'flee', 'd': 'To run away from danger.'},
 'warden': {'w': 'warden', 'd': 'A guard in charge of a place, like a town gate.'},
 'plate': {'w': 'silver plate', 'd': 'Plates, dishes and cups made of silver.'},
 'theft': {'w': 'theft', 'd': 'Stealing.'},
 'vision': {'w': 'vision', 'd': 'A picture in your mind, like a dream.'},
 'courage': {'w': 'courage', 'd': 'Being brave.'},
 'bridle': {'w': 'bridle', 'd': 'The straps on a horse\'s head, used to guide it.'},
 'reverence': {'w': 'mock reverence', 'd': 'Pretend respect, done as a joke.'},
 'garland': {'w': 'garland', 'd': 'A ring of leaves or flowers; the book also calls it a wreath.'},
 'lieutenant': {'w': 'lieutenant', 'd': 'The leader\'s right-hand man. The book calls Little John "the tall lieutenant."'},
 'guffaw': {'w': 'guffaw', 'd': 'A loud, hearty laugh.'},
 'rascals': {'w': 'rascals', 'd': 'People who play tricks or behave badly.'},
 'landlord': {'w': 'landlord', 'd': 'The owner of an inn, who charges guests for meals.'},
 'wages': {'w': 'wages', 'd': 'Money paid to a worker for his work.'},
 'decreed': {'w': 'decreed', 'd': 'Made an official ruling.'},
}
cards = ['grammercy', 'patron', 'warden', 'plate', 'bridle', 'reverence', 'garland', 'guffaw', 'lieutenant', 'wages', 'decreed']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'What was the cook\'s name?',
   ['Much, the miller\'s son', 'Will Scarlet', 'Eric of Lincoln', 'Reynold Greenleaf'], 0,
   'He said, "on my honor as Much, the miller\'s son" (p. 56).',
   '“Then Little John, I like you well, on my honor as Much, the miller’s son.'),
 Q('mc-2', None, 'Why did the noise of the fight bring nobody besides Robin?',
   ['Wine flowed freely in the house that day', 'They fought outside in the yard', 'The Sheriff was away hunting', 'The kitchen was underground'], 0,
   'Robin said, "Lucky for us, wine flowed freely in this house today" (p. 57).',
   'Lucky for us, wine flowed freely in this house today, or else the noise of your combat would have brought others besides me.'),
 Q('mc-3', None, 'How did the cook say he could get them out of Nottingham?',
   ['He knew the warden at the west gate', 'He had a key to the town wall', 'He knew a secret tunnel', 'He would hide them in a cart'], 0,
   'He said, "I know the warden at the west gate and can get us through safely" (p. 57).',
   'The Sheriff has set a strict watch on all the gates, but I know the warden at the west gate and can get us through safely.'),
 Q('mc-4', 'a', 'How did Robin say he would leave Nottingham?',
   ['He would go through with the Sheriff himself', 'He would climb over the wall at night', 'He would hide in the butchers\' cart', 'He would swim across the moat'], 0,
   'Robin laughed: "I shall go through with the Sheriff himself" (p. 57).',
   '“Nay, I will not,” laughed Robin. “I shall go through with the Sheriff himself.'),
 Q('mc-5', None, 'What did Robin tell the merry men to get for tomorrow\'s supper?',
   ['Two fine stags', 'A dozen loaves of bread', 'A barrel of fish', 'Five fat geese'], 0,
   'He said, "Tell them to kill two fine stags for tomorrow\'s supper" (p. 57).',
   'Tell them to kill two fine stags for tomorrow’s supper, for we shall have great company.”'),
 Q('mc-6', 'b', 'What did Little John and Much take from the Sheriff\'s shelves?',
   ['Silver plate', 'Gold coins', 'Fine clothes', 'Bows and arrows'], 0,
   'They filled a large sack with silver plate from the shelves (p. 58).',
   'So they got a large sack and filled it with silver plate from the shelves, taken so that it would not be noticed as missing, swung the sack between them, and went into the friendly shelter of Sherwood Forest.'),
 Q('mc-7', 'b', 'Why was the theft not discovered the next morning?',
   ['The steward\'s cracked head was still in a whirl', 'The Sheriff was away from home', 'The silver was put back', 'The servants were in on the plan'], 0,
   'The steward\'s cracked head was still in such a whirl that the theft went undiscovered (p. 58).',
   'The steward’s cracked head was still in such a whirl that the theft went undiscovered for the time being.'),
 Q('mc-8', 'c', 'How did Robin travel into the forest with the Sheriff?',
   ['In his little butcher\'s cart, pulled by the lean mare', 'On a big black horse', 'On foot, carrying his bow', 'In the Sheriff\'s carriage'], 0,
   'Robin was in his little butcher\'s cart, pulled by the lean mare (p. 59).',
   'So they set forth, Robin in his little butcher’s cart, pulled by the lean mare, and the Sheriff mounted on a horse.'),
 Q('mc-9', None, 'What was making the Sheriff uneasy in the forest?',
   ['The silence of the woods', 'The rain and the cold', 'The loud songs of birds', 'A strange smell of smoke'], 0,
   'The silence of the woods was making him uneasy (p. 59).',
   'To tell the truth, the silence of the woods was making him uneasy.'),
 Q('mc-10', None, 'Why did Robin say he was whistling?',
   ['To keep his courage up', 'To call his horse', 'To warn the deer', 'To practice a new tune'], 0,
   'He replied, "I am whistling to keep my courage up!" (p. 59).',
   '“I am whistling to keep my courage up!” replied Robin.'),
 Q('mc-11', 'c', 'What made the Sheriff jump on the forest road?',
   ['The crackling of a twig', 'A wolf howling', 'A sudden clap of thunder', 'An arrow hitting a tree'], 0,
   'The Sheriff jumped at the crackling of a twig under his horse\'s feet (p. 59).',
   'The Sheriff jumped at the crackling of a twig under his horse’s feet and looked around.'),
 Q('mc-12', 'd', 'What was Robin\'s "herd of cattle" really?',
   ['A herd of the King\'s deer', 'Five hundred cows near Gamewell', 'The Sheriff\'s own sheep', 'A flock of geese'], 0,
   'Before them stood a herd of the King\'s deer, grazing, and Robin called them his herd (p. 60).',
   'As he spoke he came to a turn in the road, and before them stood a herd of the King’s deer, grazing.'),
 Q('mc-13', 'd', 'How many men came out when Robin blew his horn?',
   ['Forty men', 'Twelve men', 'Two hundred men', 'Three men'], 0,
   'Out from behind cover came forty men, clad in Lincoln green (pp. 60-61).',
   'The deer bounded away, there came a rustling, and out from behind cover came forty men, clad in Lincoln green and bearing bows in their hands and short swords at their sides.'),
 Q('mc-14', None, 'Why did Little John say the Sheriff was to blame?',
   ['He was denied his dinner at the Sheriff\'s house', 'The Sheriff never paid him', 'The Sheriff hit him', 'The Sheriff made him sleep outside'], 0,
   'Little John said, "I was denied my dinner when I was at your house" (p. 61).',
   'I was denied my dinner when I was at your house.'),
 Q('mc-15', 'e', 'What did the archers shoot through in their game?',
   ['A wreath tied to a pole', 'A golden ring on a string', 'An apple on a stick', 'A hole in a board'], 0,
   'They set up a small pole a hundred paces away and tied a wreath to it (p. 62).',
   'The best archers of the band set up a small pole a hundred paces away and tied a wreath to it.'),
 Q('mc-16', None, 'What happened to an archer who touched the leaves of the garland?',
   ['He got a sound rap from Little John', 'He had to sing a song', 'He lost his supper', 'He had to leave the band'], 0,
   'He was given a good sound rap by Little John (p. 62).',
   'The archers began to shoot, and anyone who did not shoot through the garland without touching its leaves was given a good sound rap by Little John.'),
 Q('mc-17', 'e', 'What was the food served on at the feast in Sherwood?',
   ['The Sheriff\'s own silverware', 'Wooden plates', 'Big green leaves', 'Plates of clay'], 0,
   'It was his own silverware (p. 63).',
   'It was his own silverware!'),
 Q('mc-18', None, 'Whom did the Sheriff see serving the food?',
   ['His own cook', 'His own wife', 'The Bishop', 'The herald'], 0,
   'The Sheriff saw his own servant, whom he supposed was in the kitchen at Nottingham (p. 63).',
   'The cook came forward to serve the food, and the Sheriff saw his own servant, whom he supposed was at that moment in the kitchen at Nottingham.'),
 Q('mc-19', None, 'Robin said that he who dines at the Greenwood Inn must do what?',
   ['Pay the landlord', 'Sing a song', 'Shoot an arrow', 'Wash the plates'], 0,
   'He said, "he who dines at the Greenwood Inn must pay the landlord" (p. 64).',
   'And he who dines at the Greenwood Inn must pay the landlord.”'),
 Q('mc-20', None, 'How much money did the Sheriff say he had with him?',
   ['Twenty pieces of gold, and twenty others', 'Only one silver penny', 'Five hundred pounds', 'Five gold pieces'], 0,
   'He said, "I have only these twenty pieces of gold, and twenty others" (p. 65).',
   '“I have only these twenty pieces of gold, and twenty others,” said the Sheriff; and it was well that he told the truth, for Robin said: “Count it, Little John.”'),
 Q('mc-21', 'f', 'How much did Robin say the Sheriff must pay for his entertainment?',
   ['No more than twenty pieces', 'Every coin he had', 'Five hundred head of cattle', 'Nothing at all'], 0,
   'Robin decreed, "you shall pay no more than twenty pieces for your entertainment" (p. 65).',
   '“Then you shall pay no more than twenty pieces for your entertainment,” decreed Robin.'),
 Q('mc-22', 'f', 'By whom did the Sheriff swear?',
   ['St. George', 'St. Patrick', 'King Harry', 'Maid Marian'], 0,
   'He said, "I swear by St. George" (p. 66).',
   '“I swear by St. George,” said the Sheriff vigorously, “that I will never disturb the outlaws in Sherwood.”'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', None, 'The cook said he would enter Robin\'s service right gladly.', True, 'True. He said, "I\'ll enter your service right gladly" (p. 57).',
   'If you’ll take me, I’ll enter your service right gladly.”'),
 F('tf-2', 'a', 'Robin left Nottingham that same night with Little John and Much.', False, 'Fib. He said, "Nay, I will not," and stayed to go with the Sheriff (p. 57).',
   '“Nay, I will not,” laughed Robin. “I shall go through with the Sheriff himself.'),
 F('tf-3', None, 'The servants in the Sheriff\'s house woke late the next morning.', True, 'True. The servants awoke late (p. 58).',
   'The next morning the servants awoke late in the Sheriff’s house.'),
 F('tf-4', 'c', 'The Sheriff rode into the forest in the butcher\'s cart.', False, 'Fib. Robin rode in the cart; the Sheriff was mounted on a horse (p. 59).',
   'So they set forth, Robin in his little butcher’s cart, pulled by the lean mare, and the Sheriff mounted on a horse.'),
 F('tf-5', None, 'When Robin blew his horn, the deer stayed still.', False, 'Fib. The deer bounded away (pp. 60-61).',
   'The deer bounded away, there came a rustling, and out from behind cover came forty men, clad in Lincoln green and bearing bows in their hands and short swords at their sides.'),
 F('tf-6', 'e', 'Robin placed the Sheriff beneath the largest oak.', True, 'True. Robin Hood placed the Sheriff beneath the largest oak and sat down by him (p. 62).',
   'Robin Hood placed the Sheriff beneath the largest oak and sat down by him.'),
 F('tf-7', None, 'The Sheriff gave a hearty guffaw at the games.', True, 'True. A hearty guffaw came from the Sheriff\'s own throat (p. 62).',
   'And a hearty guffaw even came from the Sheriff’s own throat, for the spirit of Sherwood Forest was upon him.'),
 F('tf-8', None, 'The Sheriff told a lie about how much money he had.', False, 'Fib. It was well that he told the truth (p. 65).',
   '“I have only these twenty pieces of gold, and twenty others,” said the Sheriff; and it was well that he told the truth, for Robin said: “Count it, Little John.”'),
 F('tf-9', 'f', 'The Sheriff swore he would never disturb the outlaws in Sherwood.', True, 'True. He swore by St. George that he would never disturb the outlaws in Sherwood (p. 66).',
   '“I swear by St. George,” said the Sheriff vigorously, “that I will never disturb the outlaws in Sherwood.”'),
 F('tf-10', None, 'Robin led the Sheriff\'s horse through many thickets to the main road.', True, 'True. He led him through many thickets until they reached the main road (p. 66).',
   'And he took the Sheriff’s horse by the bridle and led him through many thickets until they reached the main road.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened, in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'Much, the cook, asks to join Robin\'s service.', 'evidence': 'If you’ll take me, I’ll enter your service right gladly.”'},
 {'id': 'o2', 'text': 'Little John and Much carry the silver plate into Sherwood.', 'after': 'o1', 'evidence': 'So they got a large sack and filled it with silver plate from the shelves, taken so that it would not be noticed as missing, swung the sack between them, and went into the friendly shelter of Sherwood Forest.'},
 {'id': 'o3', 'text': 'Robin and the Sheriff set out for "the herd."', 'after': 'o2', 'evidence': 'So they set forth, Robin in his little butcher’s cart, pulled by the lean mare, and the Sheriff mounted on a horse.'},
 {'id': 'o4', 'text': 'Robin shows the Sheriff a herd of the King\'s deer.', 'after': 'o3', 'evidence': '“There is my herd of cattle, good Sheriff! How do you like them? Are they not fat?”'},
 {'id': 'o5', 'text': 'The archers shoot through the garland.', 'after': 'o4', 'evidence': 'The archers began to shoot, and anyone who did not shoot through the garland without touching its leaves was given a good sound rap by Little John.'},
 {'id': 'o6', 'text': 'The Sheriff pays twenty pieces of gold.', 'after': 'o5', 'evidence': 'Then the twenty pieces of gold were paid, and the Sheriff prepared to depart.'},
]}
cause = [
 {'id': 'c1', 'cause': 'Wine flowed freely in the house that day.', 'effect': 'The noise of the combat brought no one besides Robin.',
  'evidence': 'Lucky for us, wine flowed freely in this house today, or else the noise of your combat would have brought others besides me.'},
 {'id': 'c2', 'cause': 'The steward\'s cracked head was still in a whirl.', 'effect': 'The theft went undiscovered for the time being.',
  'evidence': 'The steward’s cracked head was still in such a whirl that the theft went undiscovered for the time being.'},
 {'id': 'c3', 'cause': 'The men practiced daily.', 'effect': 'The shooting was expert.', 'effectFirst': True,
  'evidence': 'But the shooting was expert, for the men practiced daily, and many shafts sped cleanly through the circle.'},
 {'id': 'c4', 'cause': 'The spirit of Sherwood Forest was upon him.', 'effect': 'A hearty guffaw came from the Sheriff\'s throat.', 'effectFirst': True,
  'evidence': 'And a hearty guffaw even came from the Sheriff’s own throat, for the spirit of Sherwood Forest was upon him.'},
]

bookQuotes = [
 {'id': 'quote-courage', 'quote': 'I am whistling to keep my courage up!', 'who': 'Robin',
  'options': ['Robin', 'the Sheriff', 'Little John', 'Much'], 'pg': 59, 'attribution': '“I am whistling to keep my courage up!” replied Robin.'},
 {'id': 'quote-betrayed', 'quote': 'you have betrayed me!', 'who': 'the Sheriff',
  'options': ['the Sheriff', 'Robin', 'Much', 'Will Stutely'], 'pg': 61, 'attribution': 'The Sheriff glared.'},
 {'id': 'quote-dinner', 'quote': 'I was denied my dinner when I was at your house.', 'who': 'Little John',
  'options': ['Little John', 'Much', 'Robin', 'the Sheriff'], 'pg': 61, 'attribution': '“I swear,” said Little John, “that you are to blame, master.'},
 {'id': 'quote-patron', 'quote': 'The Sheriff should swear by his patron saint that he will not molest us', 'who': 'Will Stutely',
  'options': ['Will Stutely', 'Little John', 'Much', 'Robin'], 'pg': 65,
  'attribution': '“The Sheriff should swear by his patron saint that he will not molest us,” said Will Stutely.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Robin tell the Sheriff to "remember the cattle you tried to buy at Gamewell"?',
  'premises': [{'text': 'Robin said, "next time you think of cheating a poor man, remember the cattle you tried to buy at Gamewell."', 'pg': 66},
               {'text': 'Robin\'s "herd of cattle" turned out to be the King\'s deer.', 'pg': 60}],
  'starter': 'Robin said this because...',
  'look': [{'point': 'Robin connected the cattle trick with a warning about cheating a poor man.', 'pg': 66},
           {'point': 'The "herd" was really the King\'s deer, so the trick was on the Sheriff.', 'pg': 60},
           {'point': 'Robin wanted the Sheriff to learn a lesson about cheating.', 'pg': 66}],
  'talk': 'What lesson do you think the Sheriff learned, if any?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare how the Sheriff felt on the forest road with how he felt during the archery games.',
  'premises': [{'text': 'The silence of the woods was making him uneasy, and he jumped at the crackling of a twig.', 'pg': 59},
               {'text': 'A hearty guffaw came from the Sheriff\'s own throat, for the spirit of Sherwood Forest was upon him.', 'pg': 62}],
  'starter': 'On the road the Sheriff felt... but at the games he felt...',
  'look': [{'point': 'On the road he was uneasy and jumped at a twig.', 'pg': 59}, {'point': 'At the games he laughed heartily.', 'pg': 62},
           {'point': 'You said why his feelings changed: the spirit of Sherwood.', 'pg': 62}],
  'talk': 'Has a place ever changed your mood? What was it about the place?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if the Sheriff had lied about how much money he had?',
  'premises': [{'text': 'It was well that he told the truth, for Robin said, "Count it, Little John."', 'pg': 65},
               {'text': 'Robin said the Sheriff should pay no more than twenty pieces.', 'pg': 65}],
  'starter': 'If the Sheriff had lied, maybe...',
  'look': [{'point': 'You remembered Little John counted the money in the wallet.', 'pg': 65},
           {'point': 'You thought about whether Robin would still let him pay only twenty pieces.', 'pg': 65},
           {'point': 'You said why telling the truth helped the Sheriff.', 'pg': 65}],
  'talk': 'Why do you think Robin cared whether the Sheriff told the truth?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Little John and Much took the Sheriff\'s silver plate, and Robin called it their "back wages." Was taking it fair? Use two facts from the book.',
  'premises': [{'text': 'They filled a sack with silver plate so that it would not be noticed as missing.', 'pg': 58},
               {'text': 'Robin said the three rascally servants would settle their back wages for those plates.', 'pg': 65}],
  'starter': 'I think taking the silver was / was not fair, because...',
  'look': [{'point': 'You said what you think.', 'pg': 65}, {'point': 'You used one fact, such as how they took the silver from the shelves.', 'pg': 58},
           {'point': 'You used a second fact, such as Robin calling it their back wages.', 'pg': 65},
           {'point': 'You explained how your facts support what you think. Either side can be a good answer.', 'pg': '56-66'}],
  'talk': 'Is taking something ever fair if you were not paid for your work?'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; one word will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are the book\'s own sentences from Chapter 5, and each blank needs the word the book uses.', 'extra': ['bridle'], 'items': [
    {'id': 'fill-amazement', 'src': 'book', 'pg': 56, 'a': ['amazement'], 's': 'The cook gasped in ___.'},
    {'id': 'fill-watch', 'src': 'book', 'pg': 57, 'a': ['watch'], 's': 'The Sheriff has set a strict ___ on all the gates, but I know the warden at the west gate and can get us through safely.'},
    {'id': 'fill-sack', 'src': 'book', 'pg': 58, 'a': ['sack'], 's': 'So they got a large ___ and filled it with silver plate from the shelves, taken so that it would not be noticed as missing, swung the sack between them, and went into the friendly shelter of Sherwood Forest.'},
    {'id': 'fill-uneasy', 'src': 'book', 'pg': 59, 'a': ['uneasy'], 's': 'To tell the truth, the silence of the woods was making him ___.'},
    {'id': 'fill-courage', 'src': 'book', 'pg': 59, 'a': ['courage'], 's': '“I am whistling to keep my ___ up!” replied Robin.'},
    {'id': 'fill-twig', 'src': 'book', 'pg': 59, 'a': ['twig'], 's': 'The Sheriff jumped at the crackling of a ___ under his horse’s feet and looked around.'},
    {'id': 'fill-wreath', 'src': 'book', 'pg': 62, 'a': ['wreath'], 's': 'The best archers of the band set up a small pole a hundred paces away and tied a ___ to it.'},
    {'id': 'fill-silverware', 'src': 'book', 'pg': 63, 'a': ['silverware'], 's': 'It was his own ___!'},
    {'id': 'fill-fidgeted', 'src': 'book', 'pg': 64, 'a': ['fidgeted'], 's': 'The Sheriff ___ like a boy who has forgotten his lesson.'},
    {'id': 'fill-wallet', 'src': 'book', 'pg': 65, 'a': ['wallet'], 's': 'Little John turned the Sheriff’s ___ inside out.'},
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
 QQ('qa-1', 1, 'What instructions does Robin give Little John and Much, the miller’s son?',
    'Robin told them to flee the house tonight, and he would join them in the forest tomorrow. They should find his merry men in the borders of the wood and tell them to kill two fine stags for tomorrow’s supper, for they would have great company.',
    [('Flee the house tonight', 57), ('Find the merry men in the borders of the wood', 57), ('Tell them to kill two fine stags for supper', 57)]),
 QQ('qa-2', 2, 'What do Little John and Much take with them to remember the Sheriff?',
    'They filled a large sack with the Sheriff’s silver plate from the shelves, swung it between them, and went into Sherwood Forest.',
    [('A large sack of the Sheriff’s silver plate', 58), ('They took it into Sherwood Forest', 58)]),
 QQ('qa-3', 3, 'What turns out to be Robin’s “herd of cattle”?',
    'At a turn in the road there was a herd of the King’s deer, grazing. Robin pointed to them and said, "There is my herd of cattle, good Sheriff!"',
    [('A herd of the King’s deer', 60), ('Robin called them his herd of cattle', 60)], core=True),
 QQ('qa-4', 4, 'Explain what happens when Robin blows three notes on his horn.',
    'The deer bounded away. Then forty men came out from behind cover, clad in Lincoln green, with bows in their hands and short swords at their sides. They lifted their caps to Robin Hood, while the Sheriff sat still from amazement.',
    [('The deer bounded away', '60-61'), ('Forty men in Lincoln green came out', '60-61'), ('They lifted their caps to Robin, and the Sheriff sat amazed', 61)], core=True),
 QQ('qa-5', 5, 'Describe the games held in the Sheriff’s honor.',
    'The best archers set up a small pole a hundred paces away and tied a wreath to it. Anyone who did not shoot through the garland without touching its leaves was given a good sound rap by Little John. The men practiced daily, so many shafts sped through, and the glade echoed with laughter. Even the Sheriff gave a hearty guffaw.',
    [('A wreath on a pole a hundred paces away', 62), ('Anyone who missed got a rap from Little John', 62), ('Even the Sheriff laughed', 62)]),
 QQ('qa-6', 6, 'What two things does the Sheriff notice which spoil the feast for him?',
    'The cook who came to serve the food was his own servant, whom he supposed was in his kitchen at Nottingham. And the food was served on his own silverware! He nearly choked with rage.',
    [('The cook was his own servant', 63), ('The food was on his own silverware', 63)], core=True),
 QQ('qa-7', 7, 'How much money does the Sheriff have in his purse? How much does Robin take from him?',
    'The Sheriff said, "I have only these twenty pieces of gold, and twenty others," and it was true. Robin said he should pay no more than twenty pieces for his entertainment, so the Sheriff still had the other twenty.',
    [('Twenty pieces of gold, and twenty others', 65), ('Robin took twenty pieces', 66)]),
 QQ('qa-8', 8, 'What promise does the Sheriff make at the end of the chapter? What does he think as he makes it?',
    'He swore by St. George that he would never disturb the outlaws in Sherwood. But he thought to himself, "But let me catch any of you out of Sherwood!"',
    [('He swore by St. George not to disturb the outlaws in Sherwood', 66), ('He thought he would catch them out of Sherwood', 66)], core=True),
]}
QAE = {
 'qa-1': [[57, 'Now, flee the house tonight, and I will join you in the forest tomorrow.'], [57, 'In the borders of the wood you will find my merry men.'],
          [57, 'Tell them to kill two fine stags for tomorrow’s supper, for we shall have great company.”']],
 'qa-2': [[58, 'So they got a large sack and filled it with silver plate from the shelves'], [58, 'swung the sack between them, and went into the friendly shelter of Sherwood Forest.']],
 'qa-3': [[60, 'before them stood a herd of the King’s deer, grazing.'], [60, '“There is my herd of cattle, good Sheriff!']],
 'qa-4': [[60, 'So saying he clapped a horn to his lips and blew three notes.'], [60, 'The deer bounded away, there came a rustling, and out from behind cover came forty men, clad in Lincoln green and bearing bows in their hands and short'],
          [61, 'They ran up to Robin Hood and lifted their caps to him respectfully, while the Sheriff sat still from amazement.']],
 'qa-5': [[62, 'The best archers of the band set up a small pole a hundred paces away and tied a wreath to it.'],
          [62, 'anyone who did not shoot through the garland without touching its leaves was given a good sound rap by Little John.'],
          [62, 'for the men practiced daily, and many shafts sped cleanly through the circle.'], [62, 'while the glade echoed with laughter.'], [62, 'And a hearty guffaw even came from the Sheriff’s own throat']],
 'qa-6': [[63, 'The cook came forward to serve the food, and the Sheriff saw his own servant, whom he supposed was at that moment in the kitchen at Nottingham.'],
          [63, 'It was his own silverware!'], [63, 'Then the Sheriff gasped and nearly choked with rage.']],
 'qa-7': [[65, '“I have only these twenty pieces of gold, and twenty others,” said the Sheriff; and it was well that he told the truth'],
          [65, '“Then you shall pay no more than twenty pieces for your entertainment,” decreed Robin.'], [66, 'Then the twenty pieces of gold were paid, and the Sheriff prepared to depart.']],
 'qa-8': [[66, '“I swear by St. George,” said the Sheriff vigorously, “that I will never disturb the outlaws in Sherwood.”'], [66, 'But let me catch any of you out of Sherwood! he thought to himself.']],
}
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)

data = {
 'meta': {'standard': 2, 'pages': '56 to 66'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 5?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Greenwood Host'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels ({sum(1 for p in panels if p.get("core"))} core), {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
