#!/usr/bin/env python3
"""Authoring script for Chapter 6 (How Robin Hood Met Will Scarlet, book pp. 67-77). Run: python3 -I build_data.py
Writes ../../ch06-met-will-scarlet/data.js, work/ch06/scenes.tsv and work/ch06/qa-evidence.json.
Every `book` and `evidence` string is copied from the book (work/ch06/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (Judy Gardner, 2003), word for word; the guide has no answers, so the sample answers were written for this comic. Quiz items are "Practice" proved by a book sentence."""
import json, os
LOG = ' The footbridge is ONE single round tree-trunk log lying across the brook: NO planks, NO boards, NO railing, NO posts.'
PICFIX = {
 '01-to-the-brook': LOG,
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch06-met-will-scarlet', 'data.js')

def t(text, who='Robin Hood', x=3, y=4, w=44): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(text, who, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)

ROBIN = ('Robin Hood, a young Englishman of about twenty-one with flowing light-brown hair to his shoulders, brown eyes and no beard, '
         'dressed in Lincoln green (a forest-green wool tunic and hood)')
JOHN = ('Little John, a giant of a man, a full head taller than everyone around him, very broad and strong, with short fair hair and a short fair beard, '
        'in Lincoln green (a forest-green wool tunic and hood)')
WILL = ('Will Gamewell (later Will Scarlet), a strong, straight-legged young man with long yellow hair hanging in clusters about his shoulders and no beard, '
        'dressed all in scarlet silk from a jaunty scarlet hat with a curling feather down to scarlet silk hose, with a sword in a decorated scabbard at his side')
WILL_DRAWN = WILL.replace('with a sword in a decorated scabbard at his side', 'holding his drawn sword, an empty decorated scabbard at his side')
WILL_BARE = WILL.replace(', with a sword in a decorated scabbard at his side', ' (he has laid his sword and scabbard aside: no sword, no scabbard on him)')
RDIRTY = ('Robin Hood, a young man with flowing light-brown hair to his shoulders and no beard, in Lincoln green clothes now coated with dust and dirt, '
          'one stocking slipped half way down from his knee, one sleeve split, his face streaked with sweat and dirt')
MARIAN = 'Maid Marian, a young woman with long dark hair, dark eyes and fair features, in a fine blue gown'
SQUIRE = 'Squire George of Gamewell, a bluff, hearty, stout old country gentleman with a ruddy face and grey hair, in a brown doublet'
STEWARD = 'the Squire\'s steward, a surly, sly, thin-faced man of middle age in a plain dark-brown tunic, with a ring of keys at his belt'
LODGE = 'the hall of Gamewell Lodge, a country manor house with a timbered ceiling, a big stone fireplace and an open window'
NOGORE = ' No blood, no wounds, no one lying hurt anywhere.'
NOWOUND = ' No blood or visible wounds.'
SUBS = [('WILL_DRAWN', WILL_DRAWN), ('WILL_BARE', WILL_BARE), ('RDIRTY', RDIRTY), ('ROBIN', ROBIN), ('JOHN', JOHN), ('WILL', WILL), ('MARIAN', MARIAN), ('SQUIRE', SQUIRE), ('STEWARD', STEWARD), ('LODGE', LODGE)]
EDGE = ' Full-bleed painting to every edge of the image: no border, no frame line, no white margin, no text. No town, castle, village or other buildings anywhere unless this scene names them; no people other than the ones this scene names (NO extra outlaws or men in green watching in the background).'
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
# ---------- a: By the brook (pp. 67-68)
P('a', 67, 'to-the-brook', 'Robin Hood and Little John walk toward the brook near the log footbridge.',
  'One fine morning, soon after the proud Sheriff had been <b>humbled</b>, Robin Hood and Little John walked to the brook. They passed near the footbridge where they had fought their famous battle. They wanted to <b>quench their thirst</b>.',
  [s('A drink from the brook, John!', 'Robin Hood', x=3)],
  'One fine morning soon after the proud Sheriff had been humbled, Robin Hood and Little John passed not far from the footbridge where they had fought their memorable battle and directed their steps to the brook to quench their thirst.',
  'A sunny morning in the English countryside: ROBIN, carrying a wooden quarterstaff, and JOHN walk side by side along a grassy path toward a clear brook. In the middle distance a single log footbridge crosses the brook.', vocab=['quench'], core=True),
P('a', 67, 'wheat-fields', 'A dusty road runs between green wheat fields toward the forest.',
  'On each side of the dusty <b>highway</b> lay broad fields of tender young <b>wheat</b>. Past the fields rose the sturdy <b>oaks, beeches and ashes</b> of the forest.',
  [t('What a fine morning!', who='Little John', x=53)],
  'On each side of the dusty highway stretched out broad fields of tender young wheat.',
  'A wide view: a dusty dirt road runs between broad fields of fresh young green wheat. On the far side of the fields rises a forest of big oak, beech and ash trees. ROBIN and JOHN walk small in the distance on the road.'),
P('a', '67-68', 'clover', 'Robin and Little John lie on their backs in the clover by the brook.',
  'Violets peeped out shyly at their feet and smelled sweet. At the brook, the two friends lay flat on their backs in the <b>clover</b> and gazed up at the clouds.',
  [t('Clouds... and quiet.', who='Little John', x=53)],
  'Once they reached the bank of the brook, the two friends lay flat on their backs amid some clover blossoms and gazed up at the clouds in silence.',
  'On the grassy bank of a brook, ROBIN and JOHN lie flat on their backs among clover blossoms and small violets, gazing peacefully up at white clouds in a blue sky. Their quarterstaffs lie beside them.'),
P('a', 68, 'cheery-bird', 'Robin rises on his elbow, listening to someone whistling up the road.',
  'Soon they heard someone coming up the road, <b>whistling</b> gaily, as if he owned the whole world! Robin rose up on his elbow. He hoped this fellow\'s <b>purse</b> was not as light as his heart.',
  [s('Here comes a cheery bird!', 'Robin Hood', x=3)],
  '“Here comes a cheery bird!” said Robin, rising up on his elbow.',
  'By the brook, ROBIN rises up on one elbow in the clover, grinning and listening toward the road. JOHN, still lying down, turns his head to listen too.'),
# ---------- b: The scarlet stranger (pp. 68-69)
P('b', 68, 'scarlet', 'A stranger dressed all in scarlet strolls up the dusty road.',
  'Up came a stranger in <b>scarlet</b> and silk. He wore a jaunty hat with a curling feather. Everything he wore was scarlet, from the feather to the silk <b>hose</b> on his legs!',
  [t('All in scarlet!', who='Little John', x=53)],
  'His whole costume was scarlet, from the feather to the silk hose on his legs.',
  'On the dusty road between the wheat fields, WILL strolls along whistling happily, without a care. Nobody else is on the road.', vocab=['hose'], core=True),
P('b', 68, 'scabbard', 'A close view of a sword scabbard decorated with knights and ladies.',
  'A good sword hung at his side. Its <b>scabbard</b> was covered with raised pictures of <b>tilting knights</b> and weeping ladies. His long yellow hair hung in clusters about his shoulders.',
  [t('A fine sword...', x=3)],
  'A good sword hung at his side, its scabbard all embossed with tilting knights and weeping ladies.',
  'Close view of the stranger\'s side as he walks: a sword in a richly decorated scabbard hangs from his belt, the scabbard covered with tiny raised pictures of knights on horseback charging with lances and of ladies weeping. Scarlet silk tunic and hose around it. No letters or words anywhere.', vocab=['scabbard']),
P('b', 68, 'strong-legs', 'Little John points out the stranger\'s strong build to Robin.',
  'Little John clucked at the fancy clothes. But then he looked again. The stranger\'s legs were <b>strong and straight</b>, and his shoulders were full. Little John thought he could use his sword right well!',
  [s('Not so bad a build for all his prettiness!', 'Little John', x=53)],
  'Little John clucked at this sight but then added: “Not so bad a build for all his prettiness,” he said.',
  'By the brook, half hidden in tall grass, JOHN nudges ROBIN and nods toward WILL, who walks along the road in the distance. John looks thoughtful; Robin looks doubtful.'),
P('b', 69, 'bet-longbow', 'Robin laughs and waves his hand, making a bet.',
  'Robin did not agree. He said the stranger was just a <b>ladies\' man from court</b>. He bet his <b>longbow</b> against a <b>shilling</b> that the fellow would run at the sight of a quarterstaff!',
  [s('He would run at the sight of a quarterstaff!', 'Robin Hood', x=3)],
  'I’ll bet my longbow against a shilling that he would run at the sight of a quarterstaff.',
  'By the brook, ROBIN laughs and waves his hand scornfully toward the road, his longbow on his back and a quarterstaff in his hand. JOHN shakes his head.', vocab=['shilling'], core=True),
P('b', 69, 'behind-bush', 'Little John crouches behind a bush while Robin goes to meet the stranger.',
  'Robin told Little John to stay <b>behind a bush</b>. He would get some sport out of this fellow. Maybe his silk purse held more pennies than the law allowed one man in Sherwood!',
  [s('Stay behind this bush!', 'Robin Hood', x=3)],
  'Stay behind this bush, and I will get some sport out of him.',
  'At the roadside, JOHN crouches behind a thick green bush, peeking out with a grin, while ROBIN strides out toward the road holding his quarterstaff.'),
# ---------- c: "Hand over your purse" (pp. 69-71)
P('c', 69, 'planted', 'Robin stands in the middle of the road, blocking the stranger\'s way.',
  'Robin stepped out and <b>planted himself</b> in the stranger\'s way. The stranger did not slow down or speed up. He <b>sauntered</b> straight ahead, looking right and left, but never once at Robin!',
  [s('Stop!', 'Robin Hood', x=3)],
  'So saying, Robin Hood stepped out and planted himself in the way of the scarlet stranger.',
  'On the dusty road, ROBIN stands with his feet planted wide in the middle of the road, quarterstaff in hand, blocking the way. WILL strolls toward him, gazing off to the side as if Robin were not there.', vocab=['saunter'], core=True),
P('c', 69, 'tax-gatherer', 'Robin holds out his hand for the stranger\'s purse.',
  '&ldquo;Who may you be?&rdquo; asked the stranger coolly. Robin said his name did not matter. He was a <b>public tax gatherer</b>! Many worthy people around here had less than enough, so the stranger must hand over his purse.',
  [s('Hand over your purse, that I may judge its weight!', 'Robin Hood', x=3)],
  '“My name does not matter,” said Robin, “but I am a public tax gatherer.',
  'On the road, ROBIN holds out one open hand toward WILL, leaning on his quarterstaff with the other, wearing a mock-serious face. WILL looks at him calmly for the first time.'),
P('c', 71, 'amuses-me', 'The scarlet stranger smiles sweetly at Robin.',
  'The stranger smiled sweetly, as if a lady were paying him a <b>compliment</b>. Robin\'s speech amused him greatly. He was in <b>no hurry</b> this morning, so Robin could go on!',
  [s('Your speech amuses me greatly.', 'The stranger', x=53)],
  '“Your speech amuses me greatly,” he said calmly.',
  'Close view on the road: WILL smiles sweetly and calmly, one hand on his hip. ROBIN, in front of him, is beginning to turn red in the face.'),
P('c', 71, 'every-penny', 'The stranger shrugs and asks Robin to stand aside.',
  'Robin said, &ldquo;Stand and deliver!&rdquo; But the stranger only shrugged. He could not show his purse to every <b>rogue</b> who asked. He needed every penny in it. &ldquo;Pray, stand aside.&rdquo;',
  [s('I need every penny it contains.', 'The stranger', x=53)],
  'I need every penny it contains.',
  'On the road, WILL gives a little shrug of his shoulders and politely waves Robin aside with one hand. ROBIN stands stubbornly in his way, gripping his quarterstaff.', vocab=['rogue']),
P('c', 71, 'swung-staff', 'Robin swings his quarterstaff threateningly while Little John chuckles behind a bush.',
  'Robin grew hot. He knew Little John must be <b>chuckling</b> behind the bushes! &ldquo;Hold, I say!&rdquo; he shouted, and he swung his quarterstaff. &ldquo;Alas!&rdquo; moaned the stranger.',
  [s('Hold, I say!', 'Robin Hood', x=3)],
  'And he swung his quarterstaff threateningly.',
  'On the road, ROBIN, red-faced, swings his quarterstaff over his head threateningly. WILL shakes his head sadly. At the side of the road, JOHN peeks out from behind a bush, chuckling with a hand over his mouth.'),
# ---------- d: Man to man (pp. 72-73)
P('d', 72, 'shining-blade', 'The stranger sighs and draws his shining sword.',
  'The stranger sighed deeply. Now he would have to fight with his <b>sword</b>, and he had hoped to be a <b>peaceable</b> man from now on! He drew his shining blade.',
  [s('And I had hoped to be a peaceable man!', 'The stranger', x=53)],
  'And sighing deeply he drew his shining blade.',
  'On the road, WILL sighs and slowly draws a shining sword from his decorated scabbard. ROBIN, holding his quarterstaff, raises his free hand to stop him.'),
P('d', 72, 'fight-fairly', 'Robin points to the bushes and tells the stranger to get a stick.',
  'Robin said to put the sword away. It was too pretty to get cracked by a common oak <b>cudgel</b>! The stranger should get a stick like Robin\'s, and they would fight <b>fairly, man to man</b>.',
  [s('We will fight fairly, man to man.', 'Robin Hood', x=3)],
  'Get a stick like mine out of the undergrowth, and we will fight fairly, man to man.”',
  'On the road, ROBIN points with his quarterstaff toward a thicket of young oak trees at the roadside. WILL_DRAWN eyes Robin from head to foot.', vocab=['cudgel'], core=True),
P('d', 72, 'laid-aside', 'The stranger lays his sword and scabbard on the grass.',
  'The stranger thought a moment. Then he <b>unbuckled</b> his scabbard and laid it and his sword aside. He walked over to the oak <b>thicket</b>.',
  [t('A stick, then.', who='The stranger', x=53)],
  'Then he unbuckled his scabbard, laid it and the sword aside, and walked deliberately over to the oak thicket.',
  'At the roadside, WILL_BARE kneels on one knee beside his sword and its decorated scabbard, which he has just laid on the grass. Behind him is a thicket of young oak trees. ROBIN watches, leaning on his quarterstaff.'),
P('d', 72, 'root-and-all', 'The stranger pulls a young tree out of the ground, roots and all.',
  'He picked a stout little <b>sapling</b>. He did not even cut it. He just gave a tug, and up it came, <b>root and all</b>, like a stalk of corn! Then he trimmed it quietly, as if pulling up trees were easy.',
  [t('Easy!', who='The stranger', x=53)],
  'Up it came, root and all, as though it were a stalk of corn, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.',
  'In the oak thicket, WILL_BARE pulls a young oak sapling straight out of the ground with both hands, its whole root ball coming up with clumps of earth, as easily as pulling a stalk of corn. He looks calm, not straining.', vocab=['sapling'], core=True),
P('d', 72, 'johns-boots', 'Little John stares wide-eyed from behind his bush.',
  'From his hiding place, Little John saw it. He was glad not to be in Master Robin\'s boots! But Robin did not say a word or <b>budge</b> an inch.',
  [t('I\'m glad not to be in Master Robin\'s boots!', who='Little John', x=3)],
  'From his hiding place, Little John saw the feat.',
  'Close view: JOHN peeks out from behind a thick green bush, his eyes wide and his eyebrows raised in amazement, a hand on his beard.'),
P('d', '72-73', 'dust-cloud', 'Robin and the stranger fight with staffs in a cloud of dust.',
  'Back and forth they fought! Their <b>cudgels</b> pounded, knocking off splinters and bark. They kicked up a <b>cloud of dust</b> and gasped for fresh air.',
  [t('Crack! Crack!', who='The staffs', x=3)],
  'Back and forth they pranced, kicking up a cloud of dust, and gasping for fresh air.',
  'On the dusty road, ROBIN and WILL_BARE fight fiercely with wooden staffs, the staffs crashing together, bits of bark flying, a big cloud of dust rising around their legs.' + NOGORE, core=True),
P('d', 73, 'three-blows', 'Robin lands a hard blow on the stranger, who stays on his feet.',
  'Three times Robin hit the scarlet man with blows that would have knocked over an <b>ordinary</b> man. But the stranger stayed on his feet!',
  [t('Still standing?!', x=3)],
  'Three times Robin struck the scarlet man with blows that would have bowled over an ordinary man.',
  'In the dust of the road, ROBIN lands a strong blow of his staff against WILL_BARE\'s shoulder; WILL_BARE stands firm and unshaken, his own staff ready.' + NOGORE),
P('d', 73, 'knuckles', 'Robin hops in pain, shaking his hurt hand.',
  'The scarlet man hit Robin only twice. The first blow landed on Robin\'s <b>knuckles</b>. It almost broke his fingers, so he could not easily raise his staff again!',
  [s('Ow, my fingers!', 'Robin Hood', x=3)],
  'The first had been delivered over the knuckles, and though it was a glancing stroke, it almost broke Robin’s fingers, so that he could not easily raise his staff again.',
  'In the dusty road, ROBIN hops about in pain, shaking his hand, his staff drooping. WILL_BARE stands ready with his staff raised.' + NOWOUND),
P('d', 73, 'bowling-pin', 'Robin falls flat in the dusty road.',
  'While Robin danced about in pain, the second blow came swinging through the dust&mdash;<b>zip!</b>&mdash;and struck him under the arm. Down went Robin like a <b>bowling pin</b>, flat into the dust!',
  [t('Zip!', who='The staff', x=53)],
  'Down went Robin as though he were a bowling pin—flat down into the dust of the road.',
  'In a cloud of dust on the road, ROBIN tumbles flat onto his back, his staff flying from his hand, in pain and already trying to push himself up from the dusty road. WILL_BARE stands over him, staff lowered.' + NOWOUND, core=True),
P('d', 73, 'hold', 'Little John bursts out of the bushes and grabs the stranger\'s weapons.',
  'Robin was getting up to fight on when Little John burst out of the bushes. &ldquo;Hold!&rdquo; he said, and grabbed the stranger\'s <b>weapons</b>.',
  [s('Hold, I say!', 'Little John', x=53)],
  '“Hold!” said he, bursting out of the bushes and seizing the stranger’s weapons.',
  'On the dusty road, JOHN bursts out of the bushes and grabs hold of WILL_BARE\'s staff. ROBIN, in pain, is getting up from the dust on one knee.' + NOWOUND),
P('d', 73, 'not-while-down', 'The stranger calmly says he would not strike a man who is down.',
  'The stranger said he would never hit a man who was <b>down</b>. But if there were more of them hiding, he would fight them all! &ldquo;Not for all the deer in Sherwood!&rdquo; cried Robin.',
  [s('I would not strike him while he was down.', 'The stranger', x=53)],
  '“I would not strike him while he was down,” answered the stranger quietly.',
  'On the road, WILL_BARE stands calmly and speaks quietly to JOHN, who holds the stranger\'s staff. ROBIN sits in the dust, rubbing his arm, waving his hand to say no more fighting.'),
# ---------- e: Dusted enough (p. 74)
P('e', 74, 'sorry-state', 'Robin stands covered in dirt, with a split sleeve and a fallen stocking.',
  'Robin did not look good! His clothes were coated with dirt. One of his <b>hose</b> had slipped down from his knee, and the sleeve of his <b>jerkin</b> was split. Little John offered to dust his coat.',
  [s('Let me dust your coat for you!', 'Little John', x=53)],
  'His clothes were coated with dirt, one of his hose had slipped half way down from his knee, the sleeve of his jerkin was split, and his face was streaked with sweat and dirt.',
  'On the road, RDIRTY stands looking sorry for himself. JOHN, beside him, grins with amusement and reaches out as if to brush the dust off Robin\'s coat. WILL_BARE stands a little way off.', vocab=['jerkin'], core=True),
P('e', 74, 'made-of-dust', 'Robin kneels at the brook to drink and wash his face.',
  'It had been dusted enough already, said Robin! Now he believed the <b>Scripture</b> saying that all men are made of dust. He went to the brook, drank deep, and washed his face and hands.',
  [s('It has been dusted enough already!', 'Robin Hood', x=3)],
  'And he went to the brook, drank deep, and washed his face and hands.',
  'At the edge of the clear brook, RDIRTY kneels and splashes water on his face with both hands. Behind him on the bank, WILL_BARE watches him closely and thoughtfully.'),
P('e', 74, 'famous-outlaw', 'The stranger studies Robin\'s face and points at him.',
  'All this time the stranger watched Robin and listened to his voice, as if trying to remember it. At last he said: you are the famous outlaw <b>Robin Hood</b>! &ldquo;You are right,&rdquo; said Robin, &ldquo;but my fame has tumbled in the dust today.&rdquo;',
  [s('You are the famous outlaw Robin Hood!', 'The stranger', x=53)],
  '“If I’m not mistaken,” he said at last, “you are the famous outlaw Robin Hood.”',
  'By the brook, WILL_BARE points at ROBIN with a look of sudden recognition. Robin, his face washed but his clothes still dusty, gives a rueful smile. JOHN stands by.'),
# ---------- f: Cousin Will (pp. 75-76)
P('f', 75, 'cousin-will', 'Robin throws his arms around his cousin.',
  'The stranger asked, &ldquo;Do you not know me, Rob? Have you ever been to <b>Gamewell Lodge</b>?&rdquo; It was Robin\'s cousin, <b>Will Gamewell</b>! Robin threw his arms around him.',
  [s('My dear cousin Will Gamewell!', 'Robin Hood', x=3)],
  '“Will Gamewell! My dear cousin Will Gamewell!” shouted Robin, throwing his arms about Will with affection.',
  'By the brook, ROBIN, still a little dusty, joyfully throws his arms around WILL_BARE in a big hug. JOHN watches, surprised and smiling.', core=True),
P('f', 75, 'run-races', 'Robin and Will laugh together, remembering old times.',
  'Robin had not known him because it had been years, and Will\'s <b>schooling</b> had polished him up. Will had not known Robin either! Robin had changed and grown strong since they ran races as boys in Sherwood.',
  [s('We are equal on not knowing our relatives!', 'Will', x=53)],
  '“We are equal on not knowing our relatives,” he said, “for you have changed and strengthened much from the boy I used to run races with in old Sherwood.”',
  'On the grassy bank, WILL_BARE and ROBIN stand facing each other, each holding the other by the shoulders, laughing happily.'),
P('f', 75, 'golden-arrow', 'Maid Marian holds the golden arrow close.',
  'Robin asked about <b>Maid Marian</b>. Will had seen her after the great shooting match at Nottingham, when Robin won her the <b>golden arrow</b>. She treasured it! But it made her an enemy of the Sheriff\'s proud daughter.',
  [t('Robin won it for me.', who='Maid Marian', x=53)],
  'She prizes it among her dearest possessions, though it has made her an enemy of the Sheriff’s proud daughter.',
  'In a quiet room, MARIAN holds a slender golden arrow lovingly in both hands, smiling softly as she looks at it.'),
P('f', '75-76', 'eleanors-court', 'Maid Marian remembers her happy days in Sherwood.',
  'Marian sent a message: she must go back to <b>Queen Eleanor\'s court</b>. But she could never forget the happy days in Sherwood.',
  [t('The happy days in Sherwood...', who='Maid Marian', x=53)],
  'Maid Marian asked me to tell you, if I ever saw you, that she must return to Queen Eleanor’s court, but she can never forget the happy days in Sherwood.',
  'MARIAN looks thoughtful and a little wistful, softly smiling as she remembers happy days in the greenwood; behind her only a soft, plain, blurred background of gentle green and gold light. No specific place or building is shown.'),
P('f', 76, 'secretly-proud', 'The old Squire laughs proudly at his table.',
  'As for Robin\'s uncle, the old <b>Squire</b> was still strong and hearty. He called Robin a sad young dog. But secretly he was <b>proud</b> of Robin\'s skill with the bow, and of the way he pestered the Sheriff!',
  [t('That boy! Pestering the Sheriff!', who='The Squire', x=53)],
  'He speaks of you as a sad young dog, but is secretly proud of your skill with the bow and of the way you are pestering the Sheriff.',
  'In LODGE, SQUIRE sits at a wooden table by the fire, shaking his head but chuckling proudly to himself, a cup in his hand.', core=True),
# ---------- g: Why Will became an outlaw (pp. 76-77)
P('g', 76, 'lorded-it', 'A sly steward struts about the hall while the Squire looks the other way.',
  'Will was an outlaw now too, for his father\'s sake. While Will was away at <b>school</b>, his father\'s <b>steward</b>, a surly fellow, won favor until he lorded it over the whole house.',
  [t('I run this house now.', who='The steward', x=53)],
  'He had a steward, a surly fellow, who, while I was away at school, bootlicked his way into favor until he lorded it over the whole house.',
  'In LODGE, STEWARD struts about with his nose in the air, jingling his keys, while SQUIRE sits by the fire paying him no attention.', vocab=['steward']),
P('g', 76, 'indispensable', 'The Squire waves away a worry, reading estate papers.',
  'The steward grew saucy and <b>defiant</b>, but the Squire ignored it. He thought the fellow was <b>indispensable</b> in running the estate.',
  [t('I could not manage without him.', who='The Squire', x=53)],
  'He thought the fellow indispensable in managing the estate.',
  'In LODGE, SQUIRE sits at a table with a ledger and a quill, waving his hand to dismiss a worry, while STEWARD stands at his elbow with a smug smile.', vocab=['indispensable']),
P('g', 76, 'irked', 'Will frowns as the steward struts about.',
  'When Will came home, it <b>irked</b> him to see the steward strut about as though he owned the place. The steward was sly. He bullied the Squire only when Will was out of <b>earshot</b>.',
  [t('He struts as if he owned the place!', who='Will', x=3)],
  'When I came back it irked me to see the fellow strut about as though he owned the place.',
  'In a doorway of LODGE, WILL stands with his arms folded, frowning, watching STEWARD, who struts across the hall with his nose in the air.', vocab=['irk']),
P('g', 76, 'open-window', 'Will listens outside an open window.',
  'One day Will heard <b>loud voices</b> through an open window. He stopped to listen. The wicked servant called Will\'s father &ldquo;a meddling old fool&rdquo;!',
  [t('A meddling old fool?!', who='Will', x=3)],
  'It happened one day, however, that I heard loud voices through an open window and paused to listen.',
  'Outside the stone wall of the manor house, WILL stands by an open window, listening with an angry face. Through the window we glimpse STEWARD pointing rudely at SQUIRE inside.'),
P('g', 76, 'impudence', 'Will springs through the window toward the startled steward.',
  'Will sprang through the window. &ldquo;Take that for your <b>impudence</b>!&rdquo; he shouted. He hit the steward harder than he meant to. The fellow rolled over and <b>never breathed again</b>.',
  [s('Take that for your impudence!', 'Will', x=3)],
  '‘Take that for your impudence!’',
  'In LODGE, WILL springs in through the open window with an angry face, one hand raised. STEWARD stumbles backward in surprise. SQUIRE half rises from his chair, startled. The moment BEFORE any blow lands: no one is struck, no one falls.' + NOGORE, vocab=['impudent'], core=True),
P('g', 77, 'hound-my-father', 'Will says goodbye to his father at the door of the lodge.',
  'Will knew the <b>Sheriff</b> would use this as a reason to <b>hound</b> his father if he stayed. So he told his father he would go find Robin in Sherwood.',
  [s('I will seek Rob in Sherwood.', 'Will', x=3)],
  'I knew that the Sheriff would use this as a reason to hound my father if I stayed, so I told him I would seek you in Sherwood.”',
  'At the open front door of a country manor house, WILL clasps hands in farewell with SQUIRE, who looks sad but brave. A road leads away toward a distant forest.', core=True),
# ---------- h: Welcome, Will Scarlet (p. 77)
P('h', 77, 'plumage', 'Robin teases Will about his fine scarlet clothes.',
  'Robin laughed. Will took it all as <b>coolly</b> as could be! Coming along in his fine clothes, like a bird in bright feathers, he looked as if he had not a care in the world.',
  [s('Decked out in all your plumage!', 'Robin Hood', x=3)],
  'To see you come along decked out in all your plumage, one would think you had not a care in all the world.',
  'By the brook, ROBIN laughs and gestures at WILL_BARE\'s fine scarlet clothes and feathered hat. WILL_BARE laughs too, and sweeps off his feathered hat in a playful bow.', vocab=['plumage']),
P('h', 77, 'friendly-bout', 'Will and Little John shake hands.',
  'Will shook hands with Little John. He asked John to promise to <b>cross a staff</b> with him in a friendly bout some day. &ldquo;That will I!&rdquo; said Little John heartily.',
  [s('That will I! Here\'s my hand on it.', 'Little John', x=53)],
  '“That will I!” said Little John heartily.',
  'By the brook, WILL_BARE and JOHN shake hands warmly, both smiling. ROBIN stands beside them, pleased.'),
P('h', 77, 'will-scarlet', 'Robin raises his hand and gives Will a new name.',
  'Will\'s last name had to be <b>changed</b>, said Robin, to confuse the men looking for him. &ldquo;In scarlet he came to us, and that shall be his name. Welcome to Sherwood, <b>Will Scarlet</b>!&rdquo;',
  [s('Welcome to Sherwood, Will Scarlet!', 'Robin Hood', x=3)],
  'In scarlet he came to us, and that shall be his name.',
  'By the brook, ROBIN raises one hand grandly as if naming a knight, smiling at WILL_BARE, who grins and puts his hand on his heart. JOHN cheers.', core=True),
P('h', 77, 'true-each', 'Robin, Little John and Will Scarlet clasp hands together.',
  '&ldquo;Aye, welcome, Will Scarlet!&rdquo; said Little John. They all clasped hands again and <b>swore</b> to be true to each other.',
  [s('Aye, welcome, Will Scarlet!', 'Little John', x=53)],
  '“Aye, welcome, Will Scarlet!” said Little John, and they all clasped hands again and swore to be true each to the other.',
  'By the sunny brook, ROBIN, JOHN and WILL_BARE put their hands together in the middle, one on top of another, swearing to be true friends, all three smiling.'),
]
assert all(int(p['img'][:2]) == p['n'] for p in panels)
# Bubble layout set while viewing the composites (layout only; does not change the content review)
LAYOUT = {
 'to-the-brook': [dict(sx=22)], 'cheery-bird': [dict(x=53, sx=65)], 'strong-legs': [dict(x=3)], 'bet-longbow': [dict(sx=40)],
 'behind-bush': [dict(sx=52)], 'planted': [dict(sx=38)], 'tax-gatherer': [dict(sx=33)], 'amuses-me': [dict(sx=82)],
 'every-penny': [dict(sx=60)], 'swung-staff': [dict(sx=55)], 'shining-blade': [dict(x=3, sx=30)], 'fight-fairly': [dict(x=53, sx=75)],
 'root-and-all': [dict(x=3)], 'knuckles': [dict(sx=38)], 'bowling-pin': [dict(x=3)], 'hold': [dict(sx=85)],
 'not-while-down': [dict(x=3, sx=27)], 'sorry-state': [dict(sx=85)], 'made-of-dust': [dict(sx=50)], 'famous-outlaw': [dict(x=3, sx=30)],
 'cousin-will': [dict(sx=18)], 'run-races': [dict(x=3, sx=37)], 'eleanors-court': [dict(x=2, w=30)], 'indispensable': [dict(x=3)],
 'impudence': [dict(sx=33)], 'hound-my-father': [dict(sx=50)], 'plumage': [dict(sx=35)], 'friendly-bout': [dict(sx=50)],
 'will-scarlet': [dict(sx=25)], 'true-each': [dict(sx=45)],
}
for p in panels:
    for b, upd in zip(p['bubbles'], LAYOUT.get(p['img'][3:-4], [])): b.update(upd)
sections = {'a': 'By the brook', 'b': 'The scarlet stranger', 'c': '"Hand over your purse"', 'd': 'Man to man', 'e': 'Dusted enough',
            'f': 'Cousin Will', 'g': 'Why Will became an outlaw', 'h': 'Welcome, Will Scarlet'}

TGV = "Word from the Teacher's Guide, Vocabulary List 1; definition written for this comic"
BK = lambda p: f'The book (p. {p})'
V = {
 'roundelay': {'w': 'roundelay', 'd': 'A simple song with a line that repeats often.', 'src': BK(67)},
 'hose': {'w': 'hose', 'd': 'Close-fitting leggings, like stockings, that attached at the waist to a jacket.', 'src': BK(68)},
 'jerkin': {'w': 'jerkin', 'd': 'A leather vest that covered the hips.', 'src': BK(74)},
 'indispensable': {'w': 'indispensable', 'd': 'So needed that you cannot do without it.', 'src': TGV},
 'irk': {'w': 'irk (irked)', 'd': 'To annoy or bother someone.', 'src': TGV},
 'impudent': {'w': 'impudent (impudence)', 'd': 'Rude and disrespectful. Impudence is rude, cheeky talk or behavior.', 'src': TGV},
 'quench': {'w': 'quench', 'd': 'To stop your thirst by drinking.'},
 'scabbard': {'w': 'scabbard', 'd': 'A case that holds a sword.'},
 'shilling': {'w': 'shilling', 'd': 'An old English coin.'},
 'saunter': {'w': 'saunter (sauntered)', 'd': 'To walk in a slow, relaxed way.'},
 'rogue': {'w': 'rogue', 'd': 'A dishonest person; a rascal.'},
 'cudgel': {'w': 'cudgel', 'd': 'A short, thick stick used as a weapon.'},
 'sapling': {'w': 'sapling', 'd': 'A very young, thin tree.'},
 'steward': {'w': 'steward', 'd': 'A servant who runs a big house for its owner.'},
 'plumage': {'w': 'plumage', 'd': 'A bird\'s feathers.'},
}
cards = ['indispensable', 'irk', 'impudent', 'roundelay', 'hose', 'jerkin', 'quench', 'scabbard', 'shilling', 'saunter', 'rogue', 'cudgel', 'sapling', 'plumage']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'Why did Robin and Little John go to the brook?',
   ['To quench their thirst', 'To catch fish for supper', 'To wash their clothes', 'To meet the Sheriff'], 0,
   'They directed their steps to the brook to quench their thirst (p. 67).',
   'One fine morning soon after the proud Sheriff had been humbled, Robin Hood and Little John passed not far from the footbridge where they had fought their memorable battle and directed their steps to the brook to quench their thirst.'),
 Q('mc-2', None, 'What grew in the broad fields on each side of the highway?',
   ['Tender young wheat', 'Tall green corn', 'Rows of apple trees', 'Red roses'], 0,
   'Broad fields of tender young wheat stretched out on each side (p. 67).',
   'On each side of the dusty highway stretched out broad fields of tender young wheat.'),
 Q('mc-3', 'b', 'What color was the stranger\'s whole costume?',
   ['Scarlet', 'Lincoln green', 'Black', 'Sky blue'], 0,
   'His whole costume was scarlet, from the feather to the silk hose on his legs (p. 68).',
   'His whole costume was scarlet, from the feather to the silk hose on his legs.'),
 Q('mc-4', None, 'What pictures were embossed on the stranger\'s scabbard?',
   ['Tilting knights and weeping ladies', 'Deer and hunting dogs', 'Kings and queens on thrones', 'Ships on the sea'], 0,
   'The scabbard was all embossed with tilting knights and weeping ladies (p. 68).',
   'A good sword hung at his side, its scabbard all embossed with tilting knights and weeping ladies.'),
 Q('mc-5', 'b', 'What did Robin bet against a shilling?',
   ['His longbow', 'His golden arrow', 'His hunting horn', 'His sword'], 0,
   'Robin said, "I\'ll bet my longbow against a shilling" (p. 69).',
   'I’ll bet my longbow against a shilling that he would run at the sight of a quarterstaff.'),
 Q('mc-6', None, 'Where did Robin tell Little John to stay?',
   ['Behind a bush', 'Up in a tree', 'On the footbridge', 'Back at the camp'], 0,
   'Robin said, "Stay behind this bush" (p. 69).',
   'Stay behind this bush, and I will get some sport out of him.'),
 Q('mc-7', 'c', 'What did Robin tell the stranger he was?',
   ['A public tax gatherer', 'The Sheriff\'s man', 'A poor beggar', 'A forester of the King'], 0,
   'Robin said, "I am a public tax gatherer" (p. 69).',
   '“My name does not matter,” said Robin, “but I am a public tax gatherer.'),
 Q('mc-8', 'c', 'Why did the stranger say he could not show Robin his purse?',
   ['He needed every penny it contains', 'It was empty', 'He had lost it on the road', 'It belonged to the Queen'], 0,
   'He said, "I need every penny it contains" (p. 71).',
   'I need every penny it contains.'),
 Q('mc-9', 'd', 'How did the stranger get a stick to fight with?',
   ['He pulled up a little tree, root and all', 'He cut one with his sword', 'He borrowed one from Little John', 'He picked one up from the road'], 0,
   'Up it came, root and all, as though it were a stalk of corn (p. 72).',
   'Up it came, root and all, as though it were a stalk of corn, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.'),
 Q('mc-10', None, 'How many times did Robin strike the scarlet man?',
   ['Three times', 'Once', 'Twice', 'Ten times'], 0,
   'Three times Robin struck the scarlet man (p. 73).',
   'Three times Robin struck the scarlet man with blows that would have bowled over an ordinary man.'),
 Q('mc-11', 'd', 'Where did the stranger\'s second blow strike Robin?',
   ['Under the arm', 'On the head', 'On the knee', 'On the back'], 0,
   'The other\'s staff came swinging through the dust cloud and struck him under the arm (p. 73).',
   'And while he was dancing about in pain, the other’s staff came swinging through the dust cloud—zip!—and struck him under the arm.'),
 Q('mc-12', None, 'Who stopped the fight?',
   ['Little John, bursting out of the bushes', 'Will Stutely, with his bow', 'The Sheriff\'s men', 'Maid Marian'], 0,
   '"Hold!" said Little John, bursting out of the bushes and seizing the stranger\'s weapons (p. 73).',
   '“Hold!” said he, bursting out of the bushes and seizing the stranger’s weapons.'),
 Q('mc-13', 'e', 'What did Robin do at the brook after the fight?',
   ['He drank deep and washed his face and hands', 'He caught a fish', 'He mended his split sleeve', 'He fell asleep in the clover'], 0,
   'He went to the brook, drank deep, and washed his face and hands (p. 74).',
   'And he went to the brook, drank deep, and washed his face and hands.'),
 Q('mc-14', 'f', 'Who did the stranger turn out to be?',
   ['Robin\'s cousin, Will Gamewell', 'The Sheriff\'s son', 'A knight from the King\'s court', 'Much, the miller\'s son'], 0,
   'Robin shouted, "Will Gamewell! My dear cousin Will Gamewell!" (p. 75).',
   '“Will Gamewell! My dear cousin Will Gamewell!” shouted Robin, throwing his arms about Will with affection.'),
 Q('mc-15', None, 'What did Robin win for Maid Marian at the great shooting match?',
   ['The golden arrow', 'A silver cup', 'A fine white horse', 'A purse of gold'], 0,
   'Will saw Marian after the great shooting match at Nottingham, when Robin won her the golden arrow (p. 75).',
   'I saw Maid Marian not long after the great shooting match at Nottingham, when you won her the golden arrow.'),
 Q('mc-16', 'f', 'Where did Maid Marian say she must return?',
   ['To Queen Eleanor\'s court', 'To Sherwood Forest', 'To Gamewell Lodge', 'To the Sheriff\'s house'], 0,
   'Marian said she must return to Queen Eleanor\'s court (pp. 75-76).',
   'Maid Marian asked me to tell you, if I ever saw you, that she must return to Queen Eleanor’s court, but she can never forget the happy days in Sherwood.'),
 Q('mc-17', 'g', 'What did the steward call Will\'s father?',
   ['A meddling old fool', 'A brave old knight', 'A greedy old miser', 'A lazy old dog'], 0,
   'That wicked servant called Will\'s father "a meddling old fool" (p. 76).',
   'That wicked servant called my father ‘a meddling old fool.’'),
 Q('mc-18', 'g', 'Why did Will leave home and seek Robin in Sherwood?',
   ['The Sheriff would use what happened to hound his father', 'His father sent him away in anger', 'He wanted to win the golden arrow', 'The Queen sent him with a message'], 0,
   'Will knew the Sheriff would use this as a reason to hound his father if he stayed (p. 77).',
   'I knew that the Sheriff would use this as a reason to hound my father if I stayed, so I told him I would seek you in Sherwood.”'),
 Q('mc-19', 'h', 'Why did Robin call his cousin Will Scarlet?',
   ['In scarlet he came to them', 'Scarlet was his mother\'s name', 'He had a scarlet face from the fight', 'He liked scarlet roses'], 0,
   'Robin said, "In scarlet he came to us, and that shall be his name" (p. 77).',
   'In scarlet he came to us, and that shall be his name.'),
 Q('mc-20', None, 'What did Will ask Little John to promise?',
   ['To cross a staff with him in a friendly bout some day', 'To teach him to shoot a longbow', 'To keep his secret from Robin', 'To carry a message to Marian'], 0,
   'Will said, "promise me to cross a staff with me in friendly bout some day!" (p. 77).',
   'Shake hands with me, if you will, and promise me to cross a staff with me in friendly bout some day!”'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', 'a', 'Robin and Little John lay on their backs amid some clover blossoms.', True, 'True. They lay flat on their backs amid some clover blossoms and gazed up at the clouds (p. 68).',
   'Once they reached the bank of the brook, the two friends lay flat on their backs amid some clover blossoms and gazed up at the clouds in silence.'),
 F('tf-2', None, 'Little John said the stranger\'s legs were weak and thin.', False, 'Fib. Little John said, "those legs are strong and straight" (p. 68).',
   'Look, those legs are strong and straight.'),
 F('tf-3', 'b', 'The stranger had long yellow hair.', True, 'True. His hair was long and yellow and hung in clusters about his shoulders (p. 68).',
   'His hair was long and yellow and hung in clusters about his shoulders.'),
 F('tf-4', 'c', 'The stranger said he was in a great hurry that morning.', False, 'Fib. He said, "I am in no hurry this morning" (p. 71).',
   'Pray continue, if you are not done, for I am in no hurry this morning.”'),
 F('tf-5', None, 'The scarlet stranger smiled sweetly at Robin\'s speech.', True, 'True. The scarlet stranger smiled sweetly, as though a lady were paying him a compliment (p. 71).',
   'The scarlet stranger smiled sweetly, as though a lady were paying him a compliment.'),
 F('tf-6', 'd', 'The scarlet man hit Robin only twice.', True, 'True. Only twice did the scarlet man hit Robin, but the second blow was enough (p. 73).',
   'Only twice did the scarlet man hit Robin, but the second blow was enough to finish him.'),
 F('tf-7', 'd', 'The book compares the uprooted tree to a stalk of wheat.', False, 'Fib. Up it came, root and all, as though it were a stalk of corn (p. 72).',
   'Up it came, root and all, as though it were a stalk of corn, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.'),
 F('tf-8', 'e', 'After the fight, the sleeve of Robin\'s jerkin was split.', True, 'True. The sleeve of his jerkin was split (p. 74).',
   'His clothes were coated with dirt, one of his hose had slipped half way down from his knee, the sleeve of his jerkin was split, and his face was streaked with sweat and dirt.'),
 F('tf-9', 'e', 'Robin said his fame had tumbled sadly about in the dust today.', True, 'True. Robin said, "my fame has tumbled sadly about in the dust today" (p. 74).',
   '“But my fame has tumbled sadly about in the dust today.”'),
 F('tf-10', 'f', 'Will said the old Squire was weak and sickly.', False, 'Fib. Will said, "he is still strong and hearty" (p. 76).',
   'As for the old Squire, he is still strong and hearty.'),
 F('tf-11', None, 'The steward won favor in the house while Will was away at school.', True, 'True. While Will was away at school, the steward bootlicked his way into favor (p. 76).',
   'He had a steward, a surly fellow, who, while I was away at school, bootlicked his way into favor until he lorded it over the whole house.'),
 F('tf-12', 'h', 'Robin, Little John and Will all swore to be true each to the other.', True, 'True. They all clasped hands again and swore to be true each to the other (p. 77).',
   '“Aye, welcome, Will Scarlet!” said Little John, and they all clasped hands again and swore to be true each to the other.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened, in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'Robin and Little John lie in the clover by the brook.', 'evidence': 'Once they reached the bank of the brook, the two friends lay flat on their backs amid some clover blossoms and gazed up at the clouds in silence.'},
 {'id': 'o2', 'text': 'Robin plants himself in the scarlet stranger\'s way.', 'after': 'o1', 'evidence': 'So saying, Robin Hood stepped out and planted himself in the way of the scarlet stranger.'},
 {'id': 'o3', 'text': 'The stranger pulls up a little tree, root and all.', 'after': 'o2', 'evidence': 'Up it came, root and all, as though it were a stalk of corn, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.'},
 {'id': 'o4', 'text': 'Down goes Robin into the dust of the road.', 'after': 'o3', 'evidence': 'Down went Robin as though he were a bowling pin—flat down into the dust of the road.'},
 {'id': 'o5', 'text': 'Robin hugs his cousin, Will Gamewell.', 'after': 'o4', 'evidence': '“Will Gamewell! My dear cousin Will Gamewell!” shouted Robin, throwing his arms about Will with affection.'},
 {'id': 'o6', 'text': 'Robin gives Will his new name, Will Scarlet.', 'after': 'o5', 'evidence': 'In scarlet he came to us, and that shall be his name.'},
]}
cause = [
 {'id': 'c1', 'cause': 'Little John must be chuckling from behind the bushes.', 'effect': 'Robin said "Hold, I say!" hotly.', 'effectFirst': True,
  'evidence': '“Hold, I say!” said Robin hotly, for he knew Little John must be chuckling at this from behind the bushes.'},
 {'id': 'c2', 'cause': 'The first blow almost broke Robin\'s fingers.', 'effect': 'Robin could not easily raise his staff again.',
  'evidence': 'The first had been delivered over the knuckles, and though it was a glancing stroke, it almost broke Robin’s fingers, so that he could not easily raise his staff again.'},
 {'id': 'c3', 'cause': 'The Sheriff would use this as a reason to hound Will\'s father.', 'effect': 'Will said he would seek Robin in Sherwood.',
  'evidence': 'I knew that the Sheriff would use this as a reason to hound my father if I stayed, so I told him I would seek you in Sherwood.”'},
 {'id': 'c4', 'cause': 'Robin wanted to confuse the men looking for Will.', 'effect': 'Will\'s last name was to be changed.', 'effectFirst': True,
  'evidence': '“‘Tis to be changed,” interjected Robin, “to confuse the men looking for him.'},
]

bookQuotes = [
 {'id': 'quote-bird', 'quote': 'Here comes a cheery bird!', 'who': 'Robin',
  'options': ['Robin', 'Little John', 'the stranger', 'the Squire'], 'pg': 68, 'attribution': '“Here comes a cheery bird!” said Robin, rising up on his elbow.'},
 {'id': 'quote-build', 'quote': 'Not so bad a build for all his prettiness', 'who': 'Little John',
  'options': ['Little John', 'Robin', 'the stranger', 'Maid Marian'], 'pg': 68,
  'attribution': 'Little John clucked at this sight but then added: “Not so bad a build for all his prettiness,” he said.'},
 {'id': 'quote-down', 'quote': 'I would not strike him while he was down', 'who': 'the stranger',
  'options': ['the stranger', 'Robin', 'Little John', 'the steward'], 'pg': 73,
  'attribution': '“I would not strike him while he was down,” answered the stranger quietly.'},
 {'id': 'quote-deer', 'quote': 'Not for all the deer in Sherwood!', 'who': 'Robin',
  'options': ['Robin', 'Little John', 'the stranger', 'the Squire'], 'pg': 73, 'attribution': '“Not for all the deer in Sherwood!” cried Robin.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Will Gamewell come to Sherwood to find Robin?',
  'premises': [{'text': 'Will struck his father\'s steward, and the fellow rolled over and never breathed again.', 'pg': 76},
               {'text': 'Will knew the Sheriff would use this as a reason to hound his father if he stayed.', 'pg': 77}],
  'starter': 'Will came to Sherwood because...',
  'look': [{'point': 'You said what Will did to the steward.', 'pg': 76},
           {'point': 'You explained that the Sheriff would hound Will\'s father if Will stayed.', 'pg': 77},
           {'point': 'You said Will left to protect his father.', 'pg': 77}],
  'talk': 'Will struck the steward harder than he intended, and the steward never breathed again. Do you think Will acted wrongly? Explain your opinion using the book.'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare what Robin thought of the stranger with what Little John thought.',
  'premises': [{'text': 'Robin said he was nothing but a ladies\' man from court who would run at the sight of a quarterstaff.', 'pg': 69},
               {'text': 'Little John said his legs were strong and straight, and he could use his sword right well.', 'pg': 68}],
  'starter': 'Robin thought... but Little John thought...',
  'look': [{'point': 'Robin judged him by his fancy clothes.', 'pg': 69}, {'point': 'Little John looked at his strong build.', 'pg': 68},
           {'point': 'You said who was right, and how the fight showed it.', 'pg': 73}],
  'talk': 'Have you ever judged someone by how they looked and been wrong?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if Little John had not burst out of the bushes?',
  'premises': [{'text': 'Despite the pain, Robin was getting up again to fight on.', 'pg': 73},
               {'text': 'The stranger said he would not strike Robin while he was down.', 'pg': 73}],
  'starter': 'If Little John had stayed hidden, maybe...',
  'look': [{'point': 'You remembered Robin was getting up to fight on.', 'pg': 73},
           {'point': 'You thought about how hurt Robin might have been after the blows to his knuckles and under his arm.', 'pg': 73},
           {'point': 'You thought about whether the stranger might have waited until Robin stood up.', 'pg': 73}],
  'talk': 'When is it smart to stop a fight, even if you want to keep going?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin tried to take the stranger\'s purse, saying many worthy people had less than the just amount. Was that fair? Use two facts from the book.',
  'premises': [{'text': 'Robin said, "If your purse has more than a just number of shillings, I must lighten it some, for there are many worthy people around here who have less than the just amount."', 'pg': 69},
               {'text': 'The stranger said, "I need every penny it contains."', 'pg': 71}],
  'starter': 'I think Robin was / was not fair, because...',
  'look': [{'point': 'You said what you think.', 'pg': 69}, {'point': 'You used one fact, such as Robin\'s reason about worthy people who have less.', 'pg': 69},
           {'point': 'You used a second fact, such as the stranger needing every penny.', 'pg': 71},
           {'point': 'You explained how your facts support what you think. Either side can be a good answer.', 'pg': '69-71'}],
  'talk': 'Is it ever fair to take from someone who has more, to help someone who has less?'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; one word will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are the book\'s own sentences from Chapter 6, and each blank needs the word the book uses.', 'extra': ['quarterstaff'], 'items': [
    {'id': 'fill-wheat', 'src': 'book', 'pg': 67, 'a': ['wheat'], 's': 'On each side of the dusty highway stretched out broad fields of tender young ___.'},
    {'id': 'fill-clouds', 'src': 'book', 'pg': 68, 'a': ['clouds'], 's': 'Once they reached the bank of the brook, the two friends lay flat on their backs amid some clover blossoms and gazed up at the ___ in silence.'},
    {'id': 'fill-feather', 'src': 'book', 'pg': 68, 'a': ['feather'], 's': 'His whole costume was scarlet, from the ___ to the silk hose on his legs.'},
    {'id': 'fill-shilling', 'src': 'book', 'pg': 69, 'a': ['shilling'], 's': 'I’ll bet my longbow against a ___ that he would run at the sight of a quarterstaff.'},
    {'id': 'fill-penny', 'src': 'book', 'pg': 71, 'a': ['penny'], 's': 'I need every ___ it contains.'},
    {'id': 'fill-corn', 'src': 'book', 'pg': 72, 'a': ['corn'], 's': 'Up it came, root and all, as though it were a stalk of ___, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.'},
    {'id': 'fill-dust', 'src': 'book', 'pg': 73, 'a': ['dust'], 's': 'Back and forth they pranced, kicking up a cloud of ___, and gasping for fresh air.'},
    {'id': 'fill-indispensable', 'src': 'book', 'pg': 76, 'a': ['indispensable'], 's': 'He thought the fellow ___ in managing the estate.'},
    {'id': 'fill-irked', 'src': 'book', 'pg': 76, 'a': ['irked'], 's': 'When I came back it ___ me to see the fellow strut about as though he owned the place.'},
    {'id': 'fill-scarlet', 'src': 'book', 'pg': 77, 'a': ['scarlet'], 's': 'In ___ he came to us, and that shall be his name.'},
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
 QQ('qa-1', 1, 'What is the setting of the story? List three details the author includes that help you picture the setting.',
    'The story happens one fine morning by the brook, not far from the footbridge. On each side of the dusty highway were broad fields of tender young wheat, and on the far side of the fields rose the oaks and beeches and ashes of the forest. Violets peeped out at their feet, and the two friends lay amid clover blossoms by the brook.',
    [('A fine morning by the brook, not far from the footbridge', 67), ('Fields of tender young wheat by the dusty highway', 67), ('Oaks, beeches and ashes of the forest', 67), ('Violets and clover blossoms', '67-68')]),
 QQ('qa-2', 2, 'Describe the man Robin Hood and Little John see coming up the road.',
    'He was dressed all in scarlet and silk, from the curling feather in his jaunty hat to the silk hose on his legs. A good sword hung at his side, its scabbard embossed with tilting knights and weeping ladies. His hair was long and yellow, and Little John saw that his legs were strong and straight.',
    [('All in scarlet, from the feather to the silk hose', 68), ('A sword with an embossed scabbard', 68), ('Long yellow hair', 68), ('Strong, straight legs and full shoulders', 68)]),
 QQ('qa-3', 3, 'What assumption does Robin make about the stranger? Is he correct in this assumption?',
    'Robin said he was nothing but a ladies’ man from court who would run at the sight of a quarterstaff. Robin was wrong. The stranger pulled up a tree to make a staff, and he knocked Robin down into the dust of the road.',
    [('Robin thought he was a ladies’ man who would run', 69), ('Robin was wrong', 72), ('The stranger knocked Robin down', 73)], core=True),
 QQ('qa-4', 4, 'Why does the stranger not use his sword to fight Robin? How does he get another weapon? What does this suggest about him?',
    'Robin told him to put away his weapon, because it was too pretty a piece of steel to get cracked with an oak cudgel, and to get a stick so they could fight fairly, man to man. The stranger pulled up a stout little tree, root and all, as though it were a stalk of corn. This suggests he is very strong, and willing to fight fairly.',
    [('Robin asked him to put away his sword and fight fairly', 72), ('He pulled up a little tree, root and all', 72), ('He is very strong and fair', 72)]),
 QQ('qa-5', 5, 'Describe the fight.',
    'They fought back and forth with their cudgels pounding, kicking up a cloud of dust. Three times Robin struck the scarlet man, but only twice did the scarlet man hit Robin. The first blow almost broke Robin’s fingers, and the second struck him under the arm, and down went Robin into the dust. Then Little John burst out of the bushes and stopped the fight.',
    [('Back and forth in a cloud of dust', 73), ('Robin struck three times; the stranger only twice', 73), ('Robin went down into the dust', 73), ('Little John stopped the fight', 73)]),
 QQ('qa-6', 6, 'Who does the stranger turn out to be? What is his message from Maid Marian? What news does he relay about Robin Hood’s uncle?',
    'The stranger is Robin’s cousin, Will Gamewell. Maid Marian asked him to tell Robin that she must return to Queen Eleanor’s court, but she can never forget the happy days in Sherwood. The old Squire is still strong and hearty, and he is secretly proud of Robin’s skill with the bow.',
    [('Will Gamewell, Robin’s cousin', 75), ('Marian must return to Queen Eleanor’s court but cannot forget Sherwood', '75-76'), ('The Squire is strong and hearty and secretly proud', 76)], core=True),
 QQ('qa-7', 7, 'Why has Will come to lead the life of an outlaw? What crime did he commit?',
    'His father’s steward lorded it over the house and called the Squire “a meddling old fool.” Springing through the window, Will struck him a heavier blow than he intended, and the fellow rolled over and never breathed again. Will knew the Sheriff would use this to hound his father, so he went to seek Robin in Sherwood.',
    [('The steward called the Squire a meddling old fool', 76), ('Will struck him, and he never breathed again', 76), ('The Sheriff would hound Will’s father', 77)], core=True),
 QQ('qa-8', 8, 'Why is Will’s last name changed to Scarlet?',
    'Robin said his name was to be changed to confuse the men looking for him. He came to them in scarlet, so Robin said, “that shall be his name.”',
    [('To confuse the men looking for him', 77), ('He came dressed in scarlet', 77)], core=True),
]}
QAE = {
 'qa-1': [[67, 'Robin Hood and Little John passed not far from the footbridge where they had fought their memorable battle and directed their steps to the brook to quench their thirst.'],
          [67, 'On each side of the dusty highway stretched out broad fields of tender young wheat.'], [67, 'On the far side of the fields rose the sturdy oaks and beeches and ashes of the forest.'],
          [68, 'their feet violets peeped out shyly'], [68, 'the two friends lay flat on their backs amid some clover blossoms']],
 'qa-2': [[68, 'soon up came a stranger dressed in scarlet and silk and wearing a jaunty hat with a curling feather in it.'], [68, 'His whole costume was scarlet, from the feather to the silk hose on his legs.'],
          [68, 'A good sword hung at his side, its scabbard all embossed with tilting knights and weeping ladies.'], [68, 'His hair was long and yellow and hung in clusters about his shoulders.'],
          [68, 'Look, those legs are strong and straight.']],
 'qa-3': [[69, '“He is nothing but a ladies’ man from court.'], [69, 'I’ll bet my longbow against a shilling that he would run at the sight of a quarterstaff.'],
          [72, 'Up it came, root and all, as though it were a stalk of corn'], [73, 'Down went Robin as though he were a bowling pin—flat down into the dust of the road.']],
 'qa-4': [[72, '“Put away your weapon,” said Robin. “‘Tis too pretty a piece of steel to get cracked with a common oak cudgel'],
          [72, 'Get a stick like mine out of the undergrowth, and we will fight fairly, man to man.”'],
          [72, 'Choosing from among the saplings, he found a stout little tree to his liking.'],
          [72, 'Up it came, root and all, as though it were a stalk of corn, and the stranger walked back, trimming it quietly, as if pulling up trees were the easiest thing in the world.']],
 'qa-5': [[72, 'Then back and forth the fighters swayed, their'], [73, 'cudgels pounding, knocking off splinters and bark'], [73, 'Back and forth they pranced, kicking up a cloud of dust, and gasping for fresh air.'],
          [73, 'Three times Robin struck the scarlet man with blows that would have bowled over an ordinary man.'], [73, 'Only twice did the scarlet man hit Robin, but the second blow was enough to finish him.'],
          [73, 'it almost broke Robin’s fingers'], [73, 'and struck him under the arm.'], [73, 'Down went Robin as though he were a bowling pin—flat down into the dust of the road.'],
          [73, '“Hold!” said he, bursting out of the bushes and seizing the stranger’s weapons.']],
 'qa-6': [[75, '“Will Gamewell! My dear cousin Will Gamewell!” shouted Robin'], [76, 'that she must return to Queen Eleanor’s court, but she can never forget the happy days in Sherwood.'],
          [76, 'As for the old Squire, he is still strong and hearty.'], [76, 'but is secretly proud of your skill with the bow']],
 'qa-7': [[76, 'until he lorded it over the whole house.'], [76, 'That wicked servant called my father ‘a meddling old fool.’'],
          [76, 'I shouted, springing through the window.'], [76, 'And I struck him a heavier blow than I intended'], [76, 'The fellow rolled over and never breathed again.'],
          [77, 'I knew that the Sheriff would use this as a reason to hound my father if I stayed, so I told him I would seek you in Sherwood.”']],
 'qa-8': [[77, 'to confuse the men looking for him.'], [77, 'In scarlet he came to us, and that shall be his name.']],
}

data = {
 'meta': {'standard': 2, 'pages': '67 to 77'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 6?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Scarlet Cousin'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels ({sum(1 for p in panels if p.get("core"))} core), {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
