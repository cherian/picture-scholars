#!/usr/bin/env python3
"""Authoring script for Chapter 4 (How Little John Entered the Sheriff's Service, book pp. 43-55). Run: python3 -I build_data.py
Writes ../../ch04-little-john-sheriffs-service/data.js and work/ch04/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch04/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (Judy Gardner, 2003), word for word; the guide has no answers, so the sample answers were written for this comic. Quiz items are "Practice" proved by a book sentence."""
import json, os
PICFIX = {
 '30-full-hour': ' The cook\'s apron is CLEAN plain white with no stains or marks at all.',
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch04-little-john-sheriffs-service', 'data.js')

def t(text, who='Little John', x=3, y=4, w=44): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(text, who, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)

JBEGGAR = ('Little John disguised as a beggar: a giant of a man, a full head taller than everyone around him, very broad and strong, '
           'ragged, dirty and unshaven, with short fair hair and fair stubble, in torn, patched brown rags')
JSERV = ('Little John, a giant of a man, a full head taller than everyone around him, very broad and strong, with short fair hair and a short fair beard, '
         'in a good plain servant\'s tunic of dark blue wool')
ERIC = 'Eric of Lincoln, a strutting, boastful, muscular fighter with a black beard, in a red tunic, holding a quarterstaff'
SHERIFF = 'the Sheriff of Nottingham, a lean, proud man with a thin face, in rich dark robes'
STEWARD = 'the fat steward, a very fat man with a grim face, in a long dark-green tunic, with a big ring of iron keys on his belt'
COOK = 'the Sheriff\'s cook, a strong, brave, stocky man with a bald head and thick arms, in a white cook\'s apron over a brown tunic'
RBUTCHER = ('Robin Hood disguised as a butcher: a young man with flowing light-brown hair to his shoulders, brown eyes and no beard, '
            'in a butcher\'s plain off-white shirt and a long white apron')
STAGE = 'a low wooden fighting stage on a busy street corner of medieval Nottingham on a Fair day, with a crowd around it'
NOGORE = ' No blood or visible wounds.'
SUBS = [('JBEGGAR', JBEGGAR), ('JSERV', JSERV), ('ERIC', ERIC), ('SHERIFF', SHERIFF), ('STEWARD', STEWARD), ('COOK', COOK), ('RBUTCHER', RBUTCHER), ('STAGE', STAGE)]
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
# ---------- a: Eric of Lincoln (pp. 43-44)
P('a', 43, 'fair-day', 'A busy Fair day in Nottingham, with colorful booths and fighting stages.',
  'It was a <b>Fair day</b> at Nottingham. There were gaily colored booths, free shows on every corner, and stages for <b>quarterstaff</b> matches, a very popular sport.',
  [s('Come and see!', 'A showman', x=53)],
  'Here and there, stages had been erected for matches at quarterstaff, a highly popular sport.',
  'A crowded street in medieval Nottingham on a Fair day: gaily colored booths with goods, a juggler performing on a corner, and in the middle a low wooden stage where two men spar with long quarterstaffs while people watch.', core=True),
P('a', '43-44', 'eric', 'A boastful fighter in red struts on a stage with his staff.',
  '<b>Eric of Lincoln</b> was thought to be the best man with the staff for miles around. He was a great <b>boaster</b>. He strutted on a stage and offered to crack any man\'s head for a <b>shilling</b>!',
  [s('Who will face me? Only a shilling!', 'Eric of Lincoln', x=53)],
  'One fellow, Eric of Lincoln, was thought to be the finest man with the staff for miles around.',
  'STAGE: ERIC struts proudly across the stage, chest out, swinging his quarterstaff over his head and shouting to the crowd.', vocab=['boaster'], core=True),
P('a', 44, 'spinning', 'Eric sends a challenger spinning while the crowd jeers.',
  'Several men tried their skill against Eric, but he soon sent them <b>spinning</b>, while the crowd jeered.',
  [s('Next!', 'Eric of Lincoln', x=53)],
  'Several had tried their skill with Eric, but he had soon sent them spinning, to the jeers of the onlookers.',
  'STAGE: a challenger in a plain tunic reels and spins on the stage after Eric\'s blow, while ERIC laughs. The crowd jeers and points.' + NOGORE),
P('a', 44, 'grinning-beggar', 'A giant ragged beggar sits near the stage, grinning.',
  'A ragged <b>beggar</b>, dirty and unshaven, sat near the stage and <b>grinned</b> every time a head was whacked. Eric saw him scoffing (making fun) and told him to mend his manners!',
  [s('Mend your manners, you dirty villain!', 'Eric of Lincoln', x=53)],
  'A beggar sat near Eric’s stage and grinned every time a head was whacked.',
  'Beside STAGE, JBEGGAR sits on an upturned barrel, grinning widely. Up on the stage, ERIC points his staff angrily down at him.', vocab=['scoffing']),
P('a', 44, 'braggart', 'The beggar stands up slowly and holds out his hand for a staff.',
  'The beggar said Eric could no more teach him manners than dust his jacket! He would be glad to take a <b>braggart</b> (a boaster) down a notch, if someone would lend him a staff.',
  [s('Will some good man lend me a stout quarterstaff?', 'The beggar', x=3)],
  'It will be a huge pleasure to me to take a braggart down a notch, if some good man will lend me a stout quarterstaff.”',
  'JBEGGAR gets up slowly and with difficulty from his barrel, holding out one big hand toward the crowd for a staff. ERIC glares from the stage.', vocab=['braggart'], core=True),
# ---------- b: The beggar's staff (pp. 45-46)
P('b', 45, 'towered', 'The ragged beggar stands on the stage, a full head taller than Eric.',
  'He took the stoutest, heaviest staff and climbed up <b>awkwardly</b>. But on the stage he <b>towered</b> a full head above Eric! He held his stick so clumsily that the crowd laughed.',
  [s('Look how he holds his stick!', 'The crowd', x=53)],
  'He made a sorry figure as he climbed awkwardly upon the stage, but once there he towered a full head above Eric of Lincoln.',
  'STAGE: JBEGGAR stands on the stage holding a very thick heavy staff clumsily in the middle, towering a full head above ERIC, who looks up at him. The crowd laughs.'),
P('b', 45, 'pretend-pain', 'The beggar hops about as if in pain while Eric raises his staff.',
  'Eric attacked boldly and cracked him on the <b>shoulder</b>. The beggar danced about as if he would drop his staff from the pain. The crowd roared!',
  [s('Ha!', 'Eric of Lincoln', x=3)],
  'The beggar danced about, as though he would drop his staff from the pain, while the crowd roared.',
  'STAGE: JBEGGAR dances about as though he would drop his staff from the pain, while ERIC raises his staff high for another blow. The crowd roars with laughter.' + NOGORE),
P('b', 45, 'backhand', 'Like a flash, the beggar swings his staff and Eric falls to the stage floor.',
  'But then the beggar came to life! Like a flash he gave Eric a <b>backhanded blow</b>. Down went Eric with a heavy thump. The crowd yelled: Eric of Lincoln was eating dust!',
  [s('Down goes Eric!', 'The crowd', x=53)],
  'Like a flash he dealt Eric a backhanded blow, such as he had never before seen.',
  'STAGE: JBEGGAR swings his staff in a fast backhanded sweep, and ERIC falls backward onto the stage floor. The crowd cheers wildly.' + NOGORE, core=True),
P('b', '45-46', 'merriest-game', 'The two men fence with their staffs with great skill.',
  'Eric was up again at once. Then came the merriest game of quarterstaff ever played in Nottingham. Both men fenced with fine <b>skill</b>, and every blow was <b>parried</b> (blocked). Eric tried to be <b>wary</b> (careful).',
  [s('Crack! Crack!', 'The staffs', x=3)],
  'Both men fenced with fine skill. Again and again Eric sought an opening under the other’s guard, and just as often his blows were parried. The beggar stood sturdily beating off the attack. For a long time their blows met with steady cracks and Eric tried to be wary.',
  'STAGE: JBEGGAR and ERIC fence skillfully with their quarterstaffs, the staffs crossing with a crack, both men balanced and watchful.', vocab=['parried', 'wary']),
P('b', 46, 'hailstorm', 'Eric rains down fast, fierce blows, but the beggar blocks every one.',
  'Eric grew mad. His blows came so fierce and fast you would think a <b>hailstorm</b> was pounding the roof! Yet he never broke the tall beggar\'s <b>guard</b>.',
  [t('Block, block, block.', who='The beggar', x=53)],
  'Yet he never broke the tall beggar’s guard.',
  'STAGE: ERIC, red-faced and furious, rains down blow after blow with his staff, while JBEGGAR calmly blocks every one, holding his staff across his body.' + NOGORE),
P('b', 46, 'three-strokes', 'Eric\'s staff whirls through the air as the beggar knocks him off the stage.',
  'Then the beggar changed his style. One upward stroke sent Eric\'s staff <b>whirling</b> through the air. Another tapped Eric on the head. A third knocked him <b>off the stage</b>!',
  [s('Off you go!', 'The beggar', x=3)],
  'With one upward stroke he sent Eric’s staff whirling through the air.',
  'STAGE: Eric\'s quarterstaff spins high through the air while JBEGGAR swings upward; Eric of Lincoln (a strutting, boastful, muscular fighter with a black beard, in a red tunic), empty-handed, stumbles backward toward the edge of the stage. The crowd gasps.' + NOGORE, core=True),
P('b', 46, 'popular', 'Cheering people offer the beggar money, food and drink.',
  'People cheered so loudly that shopkeepers left their stalls! Eric had been a great <b>bully</b>, and many people had suffered his insults. So the beggar found money, food and drink offered everywhere.',
  [s('Well done, beggar!', 'The crowd', x=53)],
  'Eric had been a great bully, and many had suffered insults at his hands.',
  'A happy crowd surrounds JBEGGAR in the street, holding out coins, bread, a meat pie and a jug to him. He laughs and accepts them.', vocab=['bully']),
# ---------- c: Reynold Greenleaf (pp. 46-49)
P('c', '46-48', 'longbow-contest', 'Archers line up in the arena, with the Sheriff watching from his box.',
  'In the afternoon came a <b>longbow contest</b>, in the same arena where Robin had won. Each archer would shoot three times. The best would win a <b>team of oxen</b>!',
  [s('The prize: a team of oxen!', 'The herald', x=53)],
  'each man would shoot three shots, and he who shot best would win the prize of a team of oxen.',
  'An archery arena: a herald with a trumpet announces the rules; a line of about a dozen archers waits, with JBEGGAR towering at the end of the line. SHERIFF watches from a decorated box. Two big oxen stand yoked together at the side.', vocab=['oxen']),
P('c', 48, 'ragged-fellow', 'The Sheriff leans over and asks about the ragged giant.',
  'The Sheriff noticed the tall beggar. &ldquo;Who is that ragged fellow?&rdquo; he asked. The answer: the man who cracked the crown of Eric of Lincoln!',
  [s('Who is that ragged fellow?', 'The Sheriff', x=53)],
  'The Sheriff noted him and asked: “Who is that ragged fellow?”',
  'In his decorated box, SHERIFF leans over to a man beside him and points down at JBEGGAR in the line of archers.'),
P('c', 48, 'sapling', 'The beggar plants a thin peeled sapling upright in the field.',
  'At his turn, the beggar asked to shoot at a mark of his own. He walked down the field and stuck a slender, peeled <b>sapling</b> (a very thin young tree) upright in the ground.',
  [s('There is a right good mark!', 'The beggar', x=3)],
  'And he walked down the field with a slender, peeled sapling, which he stuck upright in the ground.',
  'Far down the archery field, JBEGGAR pushes a very thin, peeled white sapling upright into the grass. The crowd watches from behind a rope.', vocab=['sapling'], core=True),
P('c', 48, 'no-archer', 'The other archers shake their heads and step back.',
  'Would any man try it? No archer would risk his <b>reputation</b> (his good name) on such a small target.',
  [t('Too small. I will not try it.', who='An archer', x=53)],
  'But no archer would risk his reputation on so small a target.',
  'In the line of archers, several bowmen shake their heads and step back, lowering their bows, looking at a tiny thin white stick standing far down the field.', vocab=['reputation']),
P('c', '48-49', 'split', 'The beggar\'s arrow splits the thin sapling in two.',
  'Then the beggar drew his bow, as if he hardly cared, and <b>split the sapling</b> with his arrow! &ldquo;Long live the beggar!&rdquo; yelled the crowd.',
  [s('Long live the beggar!', 'The crowd', x=53)],
  'Shortly, the beggar drew his bow with seeming carelessness and split the sapling with his arrow.',
  'Close view far down the field: a thin peeled white sapling stuck in the grass is split in two from top to bottom by an arrow. In the background, JBEGGAR lowers his longbow and the crowd cheers.', core=True),
P('c', 49, 'reynold-greenleaf', 'The Sheriff talks with the giant beggar, offering him a job.',
  'The Sheriff said he was the best archer he ever saw, and he <b>beckoned</b> to him. The beggar said his name was <b>Reynold Greenleaf</b>, from Holderness. The Sheriff offered him twenty <b>marks</b> a year and three good suits of clothes, and he took the job!',
  [s('Will you enter my service?', 'The Sheriff', x=3), s('Gladly!', 'Reynold Greenleaf', x=56)],
  'He beckoned to him and asked: “Good fellow, what is your name, and where were you born?” “In Holderness, where I was born,” the man replied, “men call me Reynold Greenleaf.”',
  'SHERIFF leans down from his box toward JBEGGAR, who stands below, smiling and bowing slightly, his longbow in hand.', vocab=['marks', 'beckon'], core=True),
P('c', 49, 'steers', 'The crowd throws their caps in the air as the oxen are led away.',
  'Reynold told the crowd that he did not need the oxen (<b>steers</b>) now. They should take them and feast on them! The crowd threw their caps high in the air.',
  [s('Take them for yourselves!', 'Reynold Greenleaf', x=53)],
  '“Hear ye, good people, I have entered the Sheriff’s service and do not need the steers for a prize, so take them for yourselves to feast on.”',
  'A joyful crowd throws caps high into the air and cheers. In the middle, JBEGGAR waves his arms toward two yoked oxen, which happy townspeople lead away.'),
# ---------- d: In the Sheriff's house (p. 50)
P('d', 50, 'really-little-john', 'Little John, now in a servant\'s tunic, winks.',
  'Have you guessed who Reynold Greenleaf really was? <b>Little John</b>!',
  [t('Reynold Greenleaf? It is me, Little John!')],
  'Now, you may have guessed, by this time, who Reynold Greenleaf really was: Little John.',
  'Close view inside a stone corridor of a grand house: JSERV leans toward the viewer and winks with a big sly grin.', core=True),
P('d', 50, 'best-bread', 'Little John eats fine bread and drinks wine at the Sheriff\'s house.',
  'For two days Little John ate the Sheriff\'s <b>best bread</b> and drank his best wine. Still, the Sheriff held him in high <b>esteem</b> (thought very well of him).',
  [t('The Sheriff\'s best bread!')],
  'Still, the Sheriff held him in high esteem and talked of taking him along on the next hunting trip.',
  'In a kitchen corner of the Sheriff\'s house, JSERV sits at a table with a fine white loaf of bread and a cup, eating happily, while other servants bustle past.', vocab=['esteem']),
P('d', 50, 'lie-abed', 'Little John lies in bed while other servants rush about.',
  'On the day of the butchers\' banquet, all the servants were busy, except Little John, who lay in <b>bed</b> most of the day!',
  [s('Hurry, the feast!', 'A servant', x=53)],
  'All the servants were bustling about preparing for the feast, except Little John, who lay in bed the greater part of the day.',
  'In a plain servants\' room with a simple wooden bed, JSERV lies comfortably in bed with his hands behind his head, while through the open door other servants rush by carrying dishes.'),
P('d', 50, 'two-outlaws', 'Little John at the banquet door sees Robin at the Sheriff\'s table.',
  'At last he served wine at the banquet, and whom did he see? Robin Hood himself! They kept their secrets. The proud Sheriff did not know he had the <b>two chief outlaws</b> under his roof!',
  [t('Two outlaws under the Sheriff\'s roof!', x=53)],
  'Meanwhile, the proud Sheriff did not know that he sheltered the two chief outlaws of the whole countryside beneath his roof.',
  'The Sheriff\'s grand banqueting room: at the door, JSERV holds a tray of cups, looking across the room; at the long table sits RBUTCHER beside SHERIFF, who notices nothing.', core=True),
# ---------- e: The pantry (pp. 51-52)
P('e', 51, 'fat-steward', 'A fat steward with keys locks the pantry door.',
  'Late that night Little John felt faint. He had not eaten all day! He went to the <b>pantry</b>, but the fat <b>steward</b> was locking it for the night.',
  [s('Good Sir Steward, give me food, please.', 'Little John', x=3)],
  'But there, locking up for the night, stood the fat steward.',
  'A stone corridor at night lit by a torch: STEWARD turns a big iron key in the lock of a heavy wooden pantry door. JSERV stands nearby, holding his stomach.', vocab=['steward']),
P('e', 51, 'lie-a-bed', 'The steward grimly rattles his keys at Little John.',
  'The steward called him &ldquo;Sir <b>Lie-a-bed</b>&rdquo; and rattled his keys. Since he had waited so long to be hungry, he could take his <b>appetite</b> back to bed!',
  [s('Take your appetite back to bed!', 'The steward', x=53)],
  'Since you have waited this long to be hungry, you can take your appetite back to bed again.”',
  'In the torch-lit corridor, STEWARD smirks grimly and jangles his ring of keys in front of JSERV, who scowls.', vocab=['appetite']),
P('e', 51, 'fist-door', 'Little John punches a hole in the pantry door.',
  'Little John tried the door, but it was <b>locked</b>. Then he was mad! He hammered his huge fist on the door, and it split a hole you could put your hand through.',
  [s('Food it shall have!', 'Little John', x=3)],
  'He hammered his huge fist on the door panel with a blow that split an opening you could put your hand through.',
  'JSERV hammers his huge fist into the panel of the heavy wooden pantry door, splitting a jagged hole in the wood. Splinters fly. STEWARD jumps back in surprise.' + NOGORE, core=True),
P('e', '51-52', 'keys-crown', 'The fat steward rolls across the floor.',
  'As Little John peered through the hole, the steward\'s keys came down crack on his head! Little John turned and gave the steward such a rap that the fat fellow went <b>rolling</b> on the floor.',
  [s('Lie there!', 'Little John', x=3)],
  'Then he turned on the steward and gave him such a rap that the fat fellow went rolling on the floor.',
  'In the corridor, STEWARD tumbles and rolls across the stone floor like a ball, his keys flying, looking comically surprised. JSERV stands over by the broken pantry door.' + NOGORE),
P('e', 52, 'venison-pie', 'Little John eats a venison pie and roast pheasant from a shelf.',
  'He kicked open the pantry door and brought out a <b>venison pie</b> and a cold roast <b>pheasant</b>. Then he ate and drank as much as he wished.',
  [t('Supper at last!')],
  'He kicked open the pantry door and brought out a venison pie and cold roast pheasant.',
  'Beside the open pantry, JSERV sits on a stool eating happily from a big golden-crusted pie and a roast bird set on a shelf. In the background, STEWARD lies curled under a table like a bundle of rags, dazed.'),
# ---------- f: The cook (pp. 52-55)
P('f', 52, 'the-cook', 'A strong cook draws a sword at the kitchen door.',
  'The Sheriff\'s <b>cook</b>, a man strong and brave, heard the noise and came in. He drew the sword that hung at his side.',
  [s('Is this how you ask for your supper?', 'The cook', x=53)],
  'Now the Sheriff had in his kitchen a cook, a man strong and brave, who heard the noise and came in to see what had happened.',
  'At the kitchen doorway, COOK draws a sword from his belt, frowning at JSERV, who looks up from his pie.', core=True),
P('f', 52, 'full-hour', 'Little John and the cook fight with swords in the kitchen.',
  'Little John drew his own sword. Back and forth they <b>clashed</b>. For a <b>full hour</b> neither could touch the other!',
  [s('Clang!', 'The swords', x=3)],
  'But for a full hour neither could touch the other.',
  'In a big stone kitchen with copper pots, JSERV and COOK cross swords, both well balanced, neither touching the other. Pots and pans hang around them.' + NOGORE),
P('f', 54, 'best-swordsman', 'Little John lowers his sword and smiles, inviting the cook to eat.',
  'Little John said the cook was the best <b>swordsman</b> he ever saw. Why not rest, eat and drink, and then fight again? &ldquo;Agreed!&rdquo; said the cook, who loved good food as well as a good fight.',
  [s('Let us rest and eat!', 'Little John', x=3), s('Agreed!', 'The cook', x=56)],
  '“I swear!” cried Little John, “you are the best swordsman that I ever yet saw.',
  'In the kitchen, JSERV lowers his sword and smiles, gesturing toward the pie on the shelf. COOK lowers his sword too, grinning.', vocab=['swordsman']),
P('f', 54, 'best-friends', 'Little John and the cook pat their full stomachs and smile.',
  'They ate the whole venison pie. Then they rested, patted their stomachs and smiled like <b>best friends</b>. As the book says, when a man has eaten he looks out pleasantly on the world.',
  [t('A full stomach and a new friend.')],
  'Then the warriors rested a while, patted their stomachs, and smiled across at each other like best friends, for when a man has eaten he looks out pleasantly upon the world.',
  'JSERV and COOK sit back on stools by the kitchen table, patting their full stomachs and smiling at each other. An empty pie dish lies between them; their swords rest on the table.', core=True),
P('f', 54, 'better-service', 'Little John leans forward to make the cook an offer.',
  'Little John called the cook his friend. He and his <b>master</b> needed him, he said. The cook could use his sword in better service than the Sheriff\'s.',
  [s('Turn your blade to better service!', 'Little John', x=3)],
  'We can settle this bout in good time, but just now my master and I have need of you, and you can turn your blade to better service than that of the Sheriff.”',
  'At the kitchen table, JSERV leans forward with a friendly, serious face, speaking to COOK, who listens with interest.'),
P('f', 55, 'i-am-robin-hood', 'Robin, still dressed as a butcher, steps into the kitchen doorway.',
  '&ldquo;Whose service?&rdquo; asked the cook. Then the &ldquo;butcher&rdquo; walked in: &ldquo;Mine,&rdquo; he said, &ldquo;and I am <b>Robin Hood</b>.&rdquo;',
  [s('Mine, and I am Robin Hood.', 'Robin Hood', x=53)],
  '“Mine,” answered the would-be butcher, entering the room, “and I am Robin Hood.”',
  'RBUTCHER steps grandly into the kitchen doorway, smiling. At the table, COOK stares in amazement and JSERV grins.', core=True),
]
assert all(int(p['img'][:2]) == p['n'] for p in panels)
sections = {'a': 'Eric of Lincoln', 'b': 'The beggar\'s staff', 'c': 'Reynold Greenleaf', 'd': 'In the Sheriff\'s house', 'e': 'The pantry', 'f': 'The cook'}

TGV = "Word from the Teacher's Guide, Vocabulary List 1; definition written for this comic"
BK = lambda p: f'The book (p. {p})'
V = {
 'lady': {'w': 'by our Lady', 'd': 'A reference to the Virgin Mary, used as a prayer or promise.', 'src': BK(44)},
 'boaster': {'w': 'boaster', 'd': 'Someone who brags about how great he is.'},
 'scoffing': {'w': 'scoffing', 'd': 'Making fun of someone.'},
 'braggart': {'w': 'braggart', 'd': 'A person who brags a lot; a boaster.'},
 'parried': {'w': 'parried', 'd': 'Blocked a blow.'},
 'bully': {'w': 'bully', 'd': 'Someone who hurts or frightens people who are weaker.'},
 'oxen': {'w': 'oxen', 'd': 'Cattle; the book also calls them steers.'},
 'sapling': {'w': 'sapling', 'd': 'A very young, thin tree.'},
 'reputation': {'w': 'reputation', 'd': 'What people think of you; your good name.'},
 'marks': {'w': 'marks', 'd': 'Old English money.'},
 'esteem': {'w': 'esteem', 'd': 'Respect; a good opinion of someone.', 'src': TGV},
 'wary': {'w': 'wary', 'd': 'Careful and watchful, on the lookout for danger.', 'src': TGV},
 'beckon': {'w': 'beckon (beckoned)', 'd': 'To wave or nod to someone to come to you.', 'src': TGV},
 'steward': {'w': 'steward', 'd': 'A servant in charge; in this chapter, the one who locks up the pantry.'},
 'appetite': {'w': 'appetite', 'd': 'Wanting to eat; hunger.'},
 'swordsman': {'w': 'swordsman', 'd': 'A man who fights with a sword.'},
}
cards = ['wary', 'beckon', 'lady', 'boaster', 'braggart', 'parried', 'bully', 'oxen', 'sapling', 'reputation', 'esteem', 'steward', 'appetite']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', None, 'What was a highly popular sport at the Nottingham Fair?',
   ['Quarterstaff', 'Sword fighting', 'Horse racing', 'Wrestling'], 0,
   'Stages had been erected for matches at quarterstaff, a highly popular sport (p. 43).',
   'Here and there, stages had been erected for matches at quarterstaff, a highly popular sport.'),
 Q('mc-2', 'a', 'Who was thought to be the finest man with the staff for miles around?',
   ['Eric of Lincoln', 'Little John', 'The Sheriff\'s cook', 'Will Stutely'], 0,
   'Eric of Lincoln was thought to be the finest man with the staff for miles around (p. 43).',
   'One fellow, Eric of Lincoln, was thought to be the finest man with the staff for miles around.'),
 Q('mc-3', None, 'What did Eric offer to do for a shilling?',
   ['Crack any man\'s head', 'Sing a ballad', 'Teach archery', 'Carry a heavy load'], 0,
   'He offered to crack any man\'s head for a shilling (pp. 43-44).',
   'He was a great boaster, and today he strutted about on one of these corner stages and offered to crack any man’s head for a shilling.'),
 Q('mc-4', None, 'What did the beggar do every time a head was whacked?',
   ['He grinned', 'He cried', 'He ran away', 'He clapped and cheered'], 0,
   'A beggar sat near Eric\'s stage and grinned every time a head was whacked (p. 44).',
   'A beggar sat near Eric’s stage and grinned every time a head was whacked.'),
 Q('mc-5', 'a', 'Before fighting Eric, what did the beggar say would be a huge pleasure?',
   ['Take a braggart down a notch', 'Buy a stout quarterstaff', 'Win a golden arrow', 'Join the Sheriff\'s men'], 0,
   'He said it would be a huge pleasure to take a braggart down a notch (p. 44).',
   'It will be a huge pleasure to me to take a braggart down a notch, if some good man will lend me a stout quarterstaff.”'),
 Q('mc-6', None, 'On the stage, how much taller was the beggar than Eric?',
   ['A full head', 'Just an inch', 'Twice as tall', 'He was shorter'], 0,
   'Once there he towered a full head above Eric of Lincoln (p. 45).',
   'He made a sorry figure as he climbed awkwardly upon the stage, but once there he towered a full head above Eric of Lincoln.'),
 Q('mc-7', 'b', 'How did the beggar first knock Eric down?',
   ['With a backhanded blow', 'With a kick', 'By tripping him with a rope', 'By pushing him off the stage'], 0,
   'Like a flash he dealt Eric a backhanded blow (p. 45).',
   'Like a flash he dealt Eric a backhanded blow, such as he had never before seen.'),
 Q('mc-8', None, 'What did Eric\'s fast, fierce blows sound like?',
   ['A hailstorm pounding the roof', 'A drum in a parade', 'Thunder far away', 'A horse galloping'], 0,
   'You would have sworn a hailstorm was pounding the roof over your head (p. 46).',
   'But he grew mad at last and began to send down blows so fierce and fast that you would have sworn a hailstorm was pounding the roof over your head.'),
 Q('mc-9', 'b', 'Why did the beggar\'s victory make him so popular?',
   ['Eric had been a great bully', 'The beggar gave away gold', 'The beggar sang a song', 'The Sheriff told them to cheer'], 0,
   'Eric had been a great bully, and many had suffered insults at his hands (p. 46).',
   'Eric had been a great bully, and many had suffered insults at his hands.'),
 Q('mc-10', None, 'What was the prize in the longbow contest?',
   ['A team of oxen', 'A golden arrow', 'A silver horn', 'Three good suits'], 0,
   'He who shot best would win the prize of a team of oxen (p. 48).',
   'each man would shoot three shots, and he who shot best would win the prize of a team of oxen.'),
 Q('mc-11', 'c', 'What did the beggar use as his own mark?',
   ['A slender, peeled sapling', 'A round straw target', 'An apple on a post', 'A ring hung from a tree'], 0,
   'He walked down the field with a slender, peeled sapling and stuck it upright (p. 48).',
   'And he walked down the field with a slender, peeled sapling, which he stuck upright in the ground.'),
 Q('mc-12', None, 'Why would no archer shoot at the beggar\'s mark?',
   ['They would not risk their reputation on so small a target', 'The Sheriff told them not to', 'They had used all their arrows', 'It was too far away to see'], 0,
   'No archer would risk his reputation on so small a target (p. 48).',
   'But no archer would risk his reputation on so small a target.'),
 Q('mc-13', 'c', 'What name did the beggar give the Sheriff?',
   ['Reynold Greenleaf', 'Rob the Stroller', 'John Little', 'Eric of Lincoln'], 0,
   'He said, "Men call me Reynold Greenleaf" (p. 49).',
   '“In Holderness, where I was born,” the man replied, “men call me Reynold Greenleaf.”'),
 Q('mc-14', None, 'What did the Sheriff offer the beggar to enter his service?',
   ['Twenty marks a year and three good suits of clothes', 'A golden arrow and a horse', 'A team of oxen and a farm', 'Two hundred pounds'], 0,
   'He offered twenty marks a year, above his living, and three good suits of clothes (p. 49).',
   'I will give you twenty marks a year, above your living, and three good suits of clothes.”'),
 Q('mc-15', None, 'What did Reynold Greenleaf do with the prize steers?',
   ['Gave them to the people to feast on', 'Sold them in the market', 'Gave them to the Sheriff', 'Drove them to Sherwood'], 0,
   'He told the people to take them for themselves to feast on (p. 49).',
   '“Hear ye, good people, I have entered the Sheriff’s service and do not need the steers for a prize, so take them for yourselves to feast on.”'),
 Q('mc-16', 'd', 'Who was Reynold Greenleaf really?',
   ['Little John', 'Robin Hood', 'Will Stutely', 'The Sheriff\'s cook'], 0,
   'Reynold Greenleaf really was Little John (p. 50).',
   'Now, you may have guessed, by this time, who Reynold Greenleaf really was: Little John.'),
 Q('mc-17', 'd', 'Whom did Little John see when he went into the banqueting hall?',
   ['Robin Hood himself', 'Eric of Lincoln', 'Maid Marian', 'The King'], 0,
   'When he entered the banqueting hall, he saw Robin Hood himself (p. 50).',
   'When he entered the banqueting hall, whom should he see but Robin Hood himself.'),
 Q('mc-18', 'e', 'Who was locking up the pantry for the night?',
   ['The fat steward', 'The Sheriff', 'The cook', 'Robin Hood'], 0,
   'There, locking up for the night, stood the fat steward (p. 51).',
   'But there, locking up for the night, stood the fat steward.'),
 Q('mc-19', 'e', 'What did Little John bring out of the pantry?',
   ['A venison pie and cold roast pheasant', 'Bread and cheese', 'A bowl of porridge', 'Apples and nuts'], 0,
   'He brought out a venison pie and cold roast pheasant (p. 52).',
   'He kicked open the pantry door and brought out a venison pie and cold roast pheasant.'),
 Q('mc-20', 'f', 'How long did Little John and the cook fight?',
   ['A full hour', 'A few minutes', 'All night long', 'Three whole days'], 0,
   'For a full hour neither could touch the other (p. 52).',
   'But for a full hour neither could touch the other.'),
 Q('mc-21', 'f', 'Why did the cook agree to stop and eat?',
   ['He loved good food as well as a good fight', 'He was afraid of Little John', 'The Sheriff called him', 'His sword was broken'], 0,
   'The cook loved good food as well as a good fight (p. 54).',
   '“Agreed!” said the cook, who loved good food as well as a good fight, and they both laid down their swords and began eating heartily.'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', None, 'The book says Eric of Lincoln was a great boaster.', True, 'True. He was a great boaster (pp. 43-44).',
   'He was a great boaster, and today he strutted about on one of these corner stages and offered to crack any man’s head for a shilling.'),
 F('tf-2', 'a', 'The beggar was clean and well dressed.', False, 'Fib. He was a ragged fellow, dirty and unshaven (p. 44).',
   'He was a ragged fellow, dirty and unshaven.'),
 F('tf-3', None, 'The beggar held his stick so clumsily that the crowd laughed.', True, 'True. He held his stick so clumsily that the crowd laughed with glee (p. 45).',
   'Still, he held his stick so clumsily that the crowd laughed with glee.'),
 F('tf-4', 'b', 'After the first blow, Eric stayed down on the floor.', False, 'Fib. He was up again almost as soon as he had fallen (p. 45).',
   'But he was up again almost as soon as he had fallen, and he quickly retreated to his own ringside to gather his wits and watch for an opening.'),
 F('tf-5', None, 'A dozen bowmen were at the longbow contest.', True, 'True. A dozen bowmen were there (p. 48).',
   'A dozen bowmen were there, and among them some of the best fellows in the Forester’s and Sheriff’s companies.'),
 F('tf-6', 'c', 'The Sheriff said the beggar was the best archer he ever yet saw.', True, 'True. He said, "This man is the best archer that I ever yet saw" (p. 49).',
   'The Sheriff swore a curse and said: “This man is the best archer that I ever yet saw.”'),
 F('tf-7', None, 'Reynold Greenleaf said he was born in Nottingham.', False, 'Fib. He said he was born in Holderness (p. 49).',
   '“In Holderness, where I was born,” the man replied, “men call me Reynold Greenleaf.”'),
 F('tf-8', 'd', 'On the day of the banquet, Little John lay in bed the greater part of the day.', True, 'True. All the servants were bustling about, except Little John, who lay in bed (p. 50).',
   'All the servants were bustling about preparing for the feast, except Little John, who lay in bed the greater part of the day.'),
 F('tf-9', 'e', 'The steward kindly gave Little John his supper.', False, 'Fib. He told Little John to take his appetite back to bed (p. 51).',
   'Since you have waited this long to be hungry, you can take your appetite back to bed again.”'),
 F('tf-10', None, 'The cook drew a sword that hung at his side.', True, 'True. The cook drew a sword that hung at his side (p. 52).',
   '“Is this how you ask for your supper?” said the cook, as he drew a sword that hung at his side.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap Little John\'s adventures in the order they happened.', 'steps': [
 {'id': 'o1', 'text': 'The beggar knocks Eric of Lincoln off the stage.', 'evidence': 'With another he tapped Eric on the head, and with a third broad swing, before Eric could recover, knocked him off the stage.'},
 {'id': 'o2', 'text': 'He splits the peeled sapling with an arrow.', 'after': 'o1', 'evidence': 'Shortly, the beggar drew his bow with seeming carelessness and split the sapling with his arrow.'},
 {'id': 'o3', 'text': 'He enters the Sheriff\'s service as Reynold Greenleaf.', 'after': 'o2', 'evidence': '“Three good suits, you say? Then I will enter your service gladly, for my back has been bare many long days.”'},
 {'id': 'o4', 'text': 'At the banquet he sees Robin Hood.', 'after': 'o3', 'evidence': 'When he entered the banqueting hall, whom should he see but Robin Hood himself.'},
 {'id': 'o5', 'text': 'He fights the cook for a full hour.', 'after': 'o4', 'evidence': 'But for a full hour neither could touch the other.'},
 {'id': 'o6', 'text': 'Robin walks in: "I am Robin Hood."', 'after': 'o5', 'evidence': '“Mine,” answered the would-be butcher, entering the room, “and I am Robin Hood.”'},
]}
cause = [
 {'id': 'c1', 'cause': 'Eric had been a great bully.', 'effect': 'The beggar\'s victory made him immensely popular.', 'effectFirst': True,
  'evidence': 'The victory of the beggar made him immensely popular. Eric had been a great bully, and many had suffered insults at his hands.'},
 {'id': 'c2', 'cause': 'He had not eaten at all that day.', 'effect': 'Little John felt faint.', 'effectFirst': True,
  'evidence': 'After the feast was over and the hour grew late, Little John felt faint and remembered that he had not eaten at all that day.'},
 {'id': 'c3', 'cause': 'The pantry door was locked.', 'effect': 'Little John hammered his fist on the door panel.',
  'evidence': 'Saying this, he brushed past the steward and tried the door, but it was locked. The fat steward chuckled and jangled his keys again. Then Little John was mad. He hammered his huge fist on the door panel with a blow that split an opening you could put your hand through.'},
 {'id': 'c4', 'cause': 'The cook heard the noise.', 'effect': 'He came in to see what had happened.',
  'evidence': 'Now the Sheriff had in his kitchen a cook, a man strong and brave, who heard the noise and came in to see what had happened.'},
]

bookQuotes = [
 {'id': 'quote-manners', 'quote': 'I am always ready to mend my manners to my betters', 'who': 'the beggar',
  'options': ['the beggar', 'Eric of Lincoln', 'the Sheriff', 'the cook'], 'pg': 44, 'attribution': 'The beggar still grinned.'},
 {'id': 'quote-archer', 'quote': 'This man is the best archer that I ever yet saw.', 'who': 'the Sheriff',
  'options': ['the Sheriff', 'the herald', 'Eric of Lincoln', 'Robin'], 'pg': 49, 'attribution': 'The Sheriff swore a curse and said: “This man is the best archer that I ever yet saw.”'},
 {'id': 'quote-paunch', 'quote': 'Your own paunch of fat would be enough for any bear to sleep on through the winter.', 'who': 'Little John',
  'options': ['Little John', 'the steward', 'the cook', 'the Sheriff'], 'pg': 51, 'attribution': '“Now, that I will not do,” cried Little John.'},
 {'id': 'quote-supper', 'quote': 'Is this how you ask for your supper?', 'who': 'the cook',
  'options': ['the cook', 'the steward', 'the Sheriff', 'Robin'], 'pg': 52, 'attribution': '“Is this how you ask for your supper?” said the cook, as he drew a sword that hung at his side.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did the crowd love the beggar after he beat Eric of Lincoln?',
  'premises': [{'text': 'Eric had been a great bully, and many had suffered insults at his hands.', 'pg': 46},
               {'text': 'The ragged stranger found money and food and drink offered everywhere.', 'pg': 46}],
  'starter': 'The crowd loved the beggar because...',
  'look': [{'point': 'Eric was a great bully who insulted many people.', 'pg': 46}, {'point': 'Eric was a great boaster who cracked heads for a shilling.', 'pg': '43-44'},
           {'point': 'It was a new sight to see Eric of Lincoln beaten.', 'pg': 45}],
  'talk': 'Why do people cheer when someone stands up to a bully?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare Little John\'s fight with the steward and his fight with the cook. How did each one end?',
  'premises': [{'text': 'The steward would not give him food, and Little John gave him such a rap that he went rolling on the floor.', 'pg': '51-52'},
               {'text': 'Little John and the cook fought for a full hour, then ate the venison pie and smiled like best friends.', 'pg': '52-54'}],
  'starter': 'The fight with the steward ended... but the fight with the cook ended...',
  'look': [{'point': 'The steward was grim and would not share food.', 'pg': 51}, {'point': 'The cook was strong and brave, and a good swordsman.', 'pg': '52-54'},
           {'point': 'Little John and the cook became friends.', 'pg': 54}],
  'talk': 'Why do you think Little John made friends with the cook but not the steward?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if the steward had given Little John some food when he asked?',
  'premises': [{'text': 'Little John said, "Good Sir Steward, give me food, please."', 'pg': 51},
               {'text': 'The steward told him to take his appetite back to bed.', 'pg': 51}],
  'starter': 'If the steward had given him food, maybe...',
  'look': [{'point': 'You said what Little John might have done instead.', 'pg': 51}, {'point': 'You thought about the pantry door and the fight.', 'pg': '51-52'},
           {'point': 'You thought about whether Little John would have met the cook.', 'pg': 52}],
  'talk': 'Little John asked politely first. Does how you ask matter?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Little John ate the Sheriff\'s best bread, lay in bed, and broke the pantry door. Was he a good servant to the Sheriff? Use two facts from the book.',
  'premises': [{'text': 'Little John insisted on eating the Sheriff\'s best bread and drinking his best wine.', 'pg': 50},
               {'text': 'He lay in bed the greater part of the day while the others prepared the feast.', 'pg': 50}],
  'starter': 'I think Little John was / was not a good servant, because...',
  'look': [{'point': 'You said what you think.', 'pg': 50}, {'point': 'You used one fact, such as his eating the Sheriff\'s best bread.', 'pg': 50},
           {'point': 'You used a second fact, such as his lying in bed or breaking the pantry door.', 'pg': '50-51'},
           {'point': 'You explained how your facts support what you think. Either side can be a good answer.', 'pg': '43-55'}],
  'talk': 'Little John was really one of Robin\'s outlaws. Does that change what you think?'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; one word will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are the book\'s own sentences from Chapter 4, and each blank needs the word the book uses.', 'extra': ['sapling'], 'items': [
    {'id': 'fill-quarterstaff', 'src': 'book', 'pg': 43, 'a': ['quarterstaff'], 's': 'Here and there, stages had been erected for matches at ___, a highly popular sport.'},
    {'id': 'fill-boaster', 'src': 'book', 'pg': '43-44', 'a': ['boaster'], 's': 'He was a great ___, and today he strutted about on one of these corner stages and offered to crack any man’s head for a shilling.'},
    {'id': 'fill-beggar', 'src': 'book', 'pg': 44, 'a': ['beggar'], 's': 'A ___ sat near Eric’s stage and grinned every time a head was whacked.'},
    {'id': 'fill-braggart', 'src': 'book', 'pg': 44, 'a': ['braggart'], 's': 'It will be a huge pleasure to me to take a ___ down a notch, if some good man will lend me a stout quarterstaff.'},
    {'id': 'fill-parried', 'src': 'book', 'pg': 46, 'a': ['parried'], 's': 'Again and again Eric sought an opening under the other’s guard, and just as often his blows were ___.'},
    {'id': 'fill-bully', 'src': 'book', 'pg': 46, 'a': ['bully'], 's': 'Eric had been a great ___, and many had suffered insults at his hands.'},
    {'id': 'fill-reputation', 'src': 'book', 'pg': 48, 'a': ['reputation'], 's': 'But no archer would risk his ___ on so small a target.'},
    {'id': 'fill-esteem', 'src': 'book', 'pg': 50, 'a': ['esteem'], 's': 'Still, the Sheriff held him in high ___ and talked of taking him along on the next hunting trip.'},
    {'id': 'fill-steward', 'src': 'book', 'pg': 51, 'a': ['steward'], 's': 'But there, locking up for the night, stood the fat ___.'},
    {'id': 'fill-clashed', 'src': 'book', 'pg': 52, 'a': ['clashed'], 's': 'Back and forth they ___.'},
    {'id': 'fill-wary', 'src': 'book', 'pg': 46, 'a': ['wary'], 's': 'For a long time their blows met with steady cracks and Eric tried to be ___.'},
    {'id': 'fill-beckoned', 'src': 'book', 'pg': 49, 'a': ['beckoned'], 's': 'He ___ to him and asked: “Good fellow, what is your name, and where were you born?”'},
  ]},
  {'id': 'tg', 'title': 'Sentences from the Teacher\'s Guide', 'note': 'These sentences come from the Teacher\'s Guide vocabulary exercise for List 1. Which word fits? You may need to add an ending, like -ed.', 'extra': ['esteem'], 'items': [
    {'id': 'fill-l1p1-1', 'tg': 'List 1, Part I, item 1', 'src': 'tg', 'tgpg': 43, 'pg': 46, 'a': ['wary'], 's': 'Because Robin Hood and his men were outlaws, they had to be ___ when they approached a stranger on the road.'},
    {'id': 'fill-l1p1-5', 'tg': 'List 1, Part I, item 5', 'src': 'tg', 'tgpg': 43, 'pg': 44, 'a': ['donned'], 's': 'Little John ___ the clothing of a beggar and entered the village in disguise.'},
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
 QQ('qa-1', 1, 'Who is Eric Lincoln? Describe him and his behavior.',
    'Eric of Lincoln was thought to be the finest man with the staff for miles around, and ballads were sung about him. He was a great boaster. He strutted about on a stage and offered to crack any man’s head for a shilling, and he called the beggar a "dirty villain."',
    [('He was thought the finest man with the staff for miles around', 43), ('He was a great boaster', '43-44'), ('He offered to crack any man’s head for a shilling', 44)],
    note='The guide writes "Eric Lincoln"; the book calls him Eric of Lincoln.'),
 QQ('qa-2', 2, 'Describe the beggar. Why does the crowd laugh when he first faces Eric of Lincoln?',
    'He was a ragged fellow, dirty and unshaven, and he towered a full head above Eric. He made a sorry figure as he climbed awkwardly upon the stage, and he held his stick so clumsily that the crowd laughed with glee.',
    [('Ragged, dirty and unshaven, and towering over Eric', '44-45'), ('He climbed up awkwardly and held his stick clumsily', 45)]),
 QQ('qa-3', 3, 'Describe their match. Who attacks first? What happens? Who wins? How?',
    'Eric attacked first and cracked the beggar on the shoulder. Then like a flash the beggar dealt Eric a backhanded blow, and down Eric went. Eric was up again, and they fenced with fine skill, but his fierce blows never broke the beggar’s guard. At last, one upward stroke sent Eric’s staff whirling through the air. Another tapped Eric on the head, and a third knocked him off the stage. The beggar won.',
    [('Eric attacked first', 45), ('A backhanded blow knocked Eric down', 45), ('Eric never broke his guard', 46), ('Three strokes knocked Eric off the stage', 46)], core=True),
 QQ('qa-4', 4, 'Why is the crowd so pleased with the result of the fight?',
    'Eric had been a great bully, and many people had suffered insults at his hands. So the beggar found money and food and drink offered everywhere.',
    [('Eric had been a great bully', 46), ('Many had suffered insults at his hands', 46)]),
 QQ('qa-5', 5, 'What new contest does the beggar suggest when the time for archery comes?',
    'He said he would like to shoot with any man at a mark of his own placing. He stuck a slender, peeled sapling upright in the ground. No archer would risk his reputation on so small a target, and the beggar split the sapling with his arrow.',
    [('A mark of his own placing: a slender, peeled sapling', 48), ('No other archer would try it', 48), ('He split the sapling', '48-49')], core=True),
 QQ('qa-6', 6, 'What does the beggar do with the steers he wins in the contest?',
    'He said he had entered the Sheriff’s service and did not need the steers, so he gave them to the people to feast on. The crowd shouted merrily and threw their caps into the air.',
    [('He had entered the Sheriff’s service and did not need them', 49), ('He told the people to take them to feast on', 49)], core=True),
 QQ('qa-7', 7, 'The day of the butcher’s banquet, Little John “lay in bed the greater part of the day.” What might this suggest about how he is feeling? Why might this be?',
    'All the other servants were bustling about, but Little John lay in bed. Perhaps he did not care to serve the Sheriff well, because he was really one of Robin’s outlaws. He also insisted on eating the Sheriff’s best bread and drinking his best wine.',
    [('The other servants were bustling about, but he lay in bed', 50), ('He was really one of Robin’s outlaws', 50), ('You said what you think he felt', 50)]),
 QQ('qa-8', 8, 'How do you think Little John feels when he sees Robin Hood at the feast?',
    'The book says to imagine the surprise each of them felt on seeing the other. Perhaps Little John was surprised and glad, but he kept his secret and arranged to meet Robin that night.',
    [('He was surprised to see Robin there', 50), ('They kept their secrets and arranged to meet', 50)]),
 QQ('qa-9', 9, 'Describe the encounter between Little John and the steward. Whose side would you have been on? Why? Do you feel any sympathy for the other side?',
    'Little John had not eaten all day, but the fat steward was locking the pantry and told him to take his appetite back to bed. Little John hammered his fist on the door and split it, the steward’s keys came down on his crown, and Little John gave him such a rap that he went rolling on the floor. I would side with Little John because he had not eaten all day, but I would still feel sorry for the steward, because Little John gave him such a rap that he went rolling on the floor.',
    [('The steward would not give him food', 51), ('Little John split the door, and they fought', '51-52'), ('You said whose side you are on and why', '51-52'), ('You said if you feel any sympathy for the other side', '51-52')]),
 QQ('qa-10', 10, 'Describe the fight between Little John and the cook. Why does Little John hope the cook will join the band?',
    'The cook drew his sword, and they fought for a full hour, but neither could touch the other. Little John said the cook was the best swordsman that he ever yet saw. After they ate the venison pie, Little John said that his master and he had need of him, and that the cook could turn his blade to better service than the Sheriff’s.',
    [('They fought for a full hour and neither could touch the other', 52), ('Little John called him the best swordsman he ever saw', 54), ('He could turn his blade to better service than the Sheriff’s', 54)], core=True),
]}
QAE = {
 'qa-1': [[43, 'One fellow, Eric of Lincoln, was thought to be the finest man with the staff for miles around.'], [43, 'His feats were sung about in ballads through all the shire.'],
          [44, 'a great boaster, and today he strutted about on one of these corner stages and offered to crack any man’s head for a shilling.'], [44, '“How now, you dirty villain!” said he.']],
 'qa-2': [[44, 'He was a ragged fellow, dirty and unshaven.'], [45, 'He made a sorry figure as he climbed awkwardly upon the stage, but once there he towered a full head above Eric of Lincoln.'],
          [45, 'Still, he held his stick so clumsily that the crowd laughed with glee.']],
 'qa-3': [[45, 'Eric, intent on sweeping this rash beggar speedily off the stage, attacked boldly and gave him a sounding crack on the shoulder.'],
          [45, 'Like a flash he dealt Eric a backhanded blow, such as he had never before seen.'], [46, 'Yet he never broke the tall beggar’s guard.'],
          [46, 'With one upward stroke he sent Eric’s staff whirling through the air.'], [46, 'With another he tapped Eric on the head, and with a third broad swing, before Eric could recover, knocked him off the stage.']],
 'qa-4': [[46, 'Eric had been a great bully, and many had suffered insults at his hands.'], [46, 'So the ragged stranger found money and food and drink offered everywhere']],
 'qa-5': [[48, 'I’d like to shoot with any man here at a mark of my own placing.'], [48, 'And he walked down the field with a slender, peeled sapling, which he stuck upright in the ground.'],
          [48, 'But no archer would risk his reputation on so small a target.'], [48, 'Shortly, the beggar drew his bow with']],
 'qa-6': [[49, 'I have entered the Sheriff’s service and do not need the steers for a prize, so take them for yourselves to feast on.'],
          [49, 'At this the crowd shouted more merrily than ever and threw their caps high into the air.']],
 'qa-7': [[50, 'All the servants were bustling about preparing for the feast, except Little John, who lay in bed the greater part of the day.'],
          [50, 'Little John insisted on eating the Sheriff’s best bread and drinking his best wine.'], [50, 'who Reynold Greenleaf really was: Little John.']],
 'qa-8': [[50, 'Imagine the surprise felt by each of these bold fellows upon seeing the other in such unexpected company.'], [50, 'But they kept their secrets and arranged to meet each other that same night.']],
 'qa-9': [[51, 'Little John felt faint and remembered that he had not eaten at all that day.'], [51, 'But there, locking up for the night, stood the fat steward.'],
          [51, 'you can take your appetite back to bed again.'], [51, 'He hammered his huge fist on the door panel with a blow that split an opening you could put your hand through.'],
          [52, 'when the steward’s keys went crack upon his crown.'], [52, 'Then he turned on the steward and gave him such a rap that the fat fellow went rolling on the floor.']],
 'qa-10': [[52, 'said the cook, as he drew a sword that hung at his side.'], [52, 'But for a full hour neither could touch the other.'], [54, 'you are the best swordsman that I ever yet saw.'],
           [54, 'but just now my master and I have need of you, and you can turn your blade to better service than that of the Sheriff.']],
}

data = {
 'meta': {'standard': 2, 'pages': '43 to 55'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 4?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Reynold Greenleaf'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
json.dump(QAE, open(os.path.join(HERE, 'qa-evidence.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels ({sum(1 for p in panels if p.get("core"))} core), {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
