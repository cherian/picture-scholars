#!/usr/bin/env python3
"""Authoring script for Chapter 12 (The Savages Return, book pp. 148-160). Run: python3 -I build_data.py
Writes ../../ch12-the-savages-return/data.js and work/ch12/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch12/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (TG p. 31, answers TG pp. 59-60); every edit to a TG model answer is recorded in tg-edits.md.
Fill-ins: items with "tg" are Teacher's Guide vocabulary exercise items (key in keys.json); the others are the book's own sentences.
Hard material (the fight, pp. 149-157): captions state plainly what the book says, once, without detail; pictures show the moment before,
distant action (smoke, people running) or the rescue and reunion; no killing, bodies, blood or injuries are shown."""
import json, os
# picture-review fixes (Claude, after looking at the generated images): appended to that scene's prompt
PICFIX = {
 '16-do-what-i-do': ' Friday has LONG straight black hair hanging below his shoulders and wears the plain gray fur cap; tawny skin; same face as in the other pictures.',
 '18-which-way': ' NO question marks, NO symbols, NO marks of any kind in the air.',
 '49-kids-raisins': ' The whole picture is the scene, edge to edge: NO words, NO letters, NO caption, NO blank paper area.',
 '15-thicket': ' Exactly TWO people: Crusoe and Friday. Crusoe appears only once.',
 '20-cut-free': ' Exactly TWO people: Crusoe (only once) cutting the ropes, and the Spaniard.',
 '22-fight-now': ' Crusoe HANDS a pistol and a sword to the Spaniard, handle first, in a friendly way; nobody points a weapon at anyone.',
 '32-bread-raisins': ' Friday is a grown man of about twenty-six with long straight black hair, never a boy.',
 '36-rice-straw': ' Simple rice-straw beds on the ground in the shade of trees; NO hut, NO roof, NO thatch.',
 '38-new-subjects': ' NO huts, NO thatched roofs, NO village: only trees and the fence of his home.',
}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch12-the-savages-return', 'data.js')

C = 'Crusoe'; FR = 'Friday'; SP = 'The Spaniard'; FA = "Friday's father"
def t(text, x=3, y=4, w=44, who=C): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
def s(who, text, x=3, y=4, w=44): return dict(who=who, kind='speech', text=text, x=x, y=y, w=w, notail=True)
_n = [0]; SCENES = []
CRUSOE = ('Robinson Crusoe, a sunburned Englishman of about fifty with long brown hair and a long brown beard streaked with gray, wearing a shaggy '
          'goat-skin cap with the fur outside, a loose goat-skin coat and knee-length goat-skin britches with the fur outside, rough leather shoes')
FRIDAY = ('Friday, a tall, well-built, handsome Indigenous Caribbean man of about twenty-six, long straight black hair, round face, '
          'small nose, tawny skin, sparkling eyes, fine white teeth, a gentle manly face, wearing plain linen seaman\'s pants, a goat-skin vest and a plain round close-fitting cap of soft gray fur (NO animal ears, NO animal face on it); always a grown man of about twenty-six with long straight black hair, never a boy')
SPANIARD = ('the Spaniard, a thin, weak European man with a dark beard and dark hair, wearing European clothes '
            '(a linen shirt and breeches)')
FATHER = ('Friday\'s father, an older Indigenous Caribbean man with long black hair streaked with grey, tawny skin and a kind, tired face, '
          'wearing a simple loincloth')
VISITORS = ('Indigenous Caribbean men in simple loincloths, shown respectfully as real people, never menacing, no war paint')
ARMED = ' He has a sword and two pistols at his belt.'
def P(sec, pg, img, alt, caption, bubbles, book, scene, vocab=None, core=False):
    _n[0] += 1
    d = dict(n=_n[0], sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if core: d['core'] = True
    sc = scene
    for k, v in (('CRUSOE', CRUSOE), ('FRIDAY', FRIDAY), ('SPANIARD', SPANIARD), ('FATHER', FATHER), ('VISITORS', VISITORS)): sc = sc.replace(k, v)
    SCENES.append((os.path.splitext(img)[0], (sc + ' No blood, no wounds, no bodies, no one lying hurt on the ground.') + PICFIX.get(os.path.splitext(img)[0], '')))
    return d

panels = [
# ---------- a: Three canoes! (pp. 148-150)
P('a', 148, '01-turtle-eggs.webp', 'In the rainy season Crusoe packs food for a voyage while Friday sets off toward the shore.',
  'It is the rainy season. Crusoe is getting <b>provisions</b> (food and supplies) ready for the voyage he and Friday plan. One morning he sends Friday to the shore to find <b>turtle eggs</b>.',
  [t('Turtle eggs would be good for our voyage.')],
  'During the season when the rain kept me indoors, I prepared provisions for our voyage. I was busy with such things one morning when I sent Friday to the shore to find turtle eggs.',
  'Indoors, just inside the dry mouth of his rock cave home, CRUSOE kneels packing dried food into baskets beside sacks of grain. Through the cave mouth, FRIDAY walks '
  'out toward the beach, looking back and waving. Grey rainy-season clouds and rain outside.', vocab=['provisions']),
P('a', 148, '02-three-canoes.webp', 'Friday leaps over the fence, running back in alarm and pointing behind him.',
  'Friday is not gone long. He comes running back so fast that he flies over the fence, as if his feet do not touch the ground!',
  [s(FR, 'Three canoes! Over there!')],
  'He had not been long gone when he came running back and flew over the fence as if he could not feel the ground.',
  'FRIDAY leaps over a fence of tall wooden stakes in mid-air, his face alarmed, one arm pointing back toward the sea. CRUSOE looks up in surprise '
  'from his work inside the yard.', core=True),
P('a', 149, '03-terribly-scared.webp', 'Friday trembles while Crusoe puts a calming hand on his shoulder.',
  'Crusoe tells him not to be frightened, but Friday is terribly scared. He thinks the visitors have come to look for him and eat him. He trembles all over.',
  [s(C, 'Friday, do not be frightened.')],
  'However, I saw the fellow was terribly scared. He thought the savages had come to look for him and eat him.',
  'Close view inside the fenced yard: FRIDAY stands trembling with fear, arms wrapped around himself, while CRUSOE puts a calm hand on his shoulder '
  'and speaks to him gently.'),
P('a', 149, '04-we-must-fight.webp', 'Crusoe and Friday face each other seriously, deciding to fight.',
  'Crusoe tells Friday they are both in danger, so they <b>must fight</b>. He asks if Friday can fight. Friday says he can shoot, but there are so many of them.',
  [s(FR, 'I can shoot. But there are so many of them.')],
  'I told him I was in as much danger as he was and that we must fight.',
  'CRUSOE and FRIDAY stand face to face inside the fenced yard, talking seriously. Friday holds up one hand with fingers spread, as if to say "many". '
  'Crusoe looks determined.'),
P('a', 149, '05-stand-by-me.webp', 'Friday puts his hand on his heart and promises to stand by Crusoe.',
  'Crusoe asks if Friday will stand by him and do just as he says. Friday answers in his own words: "Me die when you say die, master." He means he will obey Crusoe completely, even if it costs his life.',
  [s(FR, 'I will stand by you.')],
  'I asked him if he would stand by me and do just as I told him. He said, “Me die when you say die, master.”',
  'FRIDAY stands tall with his right hand on his heart, looking loyally at CRUSOE, who nods. Serious, brave faces.', core=True),
P('a', 149, '06-weapons.webp', 'Crusoe and Friday load up with guns, pistols, a sword and a hatchet.',
  'They get ready. Friday takes two <b>fowling pieces</b> (bird guns) loaded with large shot. Crusoe takes four muskets, two pistols and his sword. Friday has his hatchet.',
  [t('Now we are ready.')],
  'I made him take two fowling pieces, loaded with large shot, and I took four muskets loaded with five bullets each. I took two pistols and hung my naked sword at my side. Friday had his hatchet.',
  'Inside the fenced yard, CRUSOE slings long muskets over his shoulders and hangs a bare sword at his side, two pistols in his belt. FRIDAY holds two '
  'long fowling guns and has a small hatchet in his belt. No one is aiming.', vocab=['fowling piece']),
P('a', 149, '07-spyglass-hill.webp', 'From a hilltop, Crusoe looks through his spyglass at canoes and a crowd far below on the beach.',
  'Crusoe takes his <b>spyglass</b> up the hill. He sees 21 visitors, three prisoners and three canoes.',
  [t('Twenty-one of them, and three prisoners.')],
  'Thus prepared, I took my spyglass up the hill to see what I could see. I saw 21 savages, three prisoners, and three canoes.',
  'Seen from behind: CRUSOE lies on a grassy hilltop looking through a brass spyglass.' + ARMED + ' Far below and far away, a beach with exactly three canoes '
  'pulled up on the sand, a thin column of smoke from a fire and a crowd of tiny distant figures (VISITORS). Too far to see any detail.', vocab=['spyglass'], core=True),
P('a', 149, '08-near-the-creek.webp', 'A wide view of a beach beside a creek and a thick wood, with three canoes and smoke.',
  'They have landed near Crusoe\'s <b>creek</b>, next to a <b>thick wood</b>, not where they landed when Friday escaped.',
  [t('They have landed close to my creek.')],
  'They had landed, not where they came when Friday made his escape, but nearer to my creek next to a thick woods.',
  'A wide, quiet landscape: a sandy beach where a small creek meets the sea, with a thick dark wood beside it. Three canoes are pulled up on the sand. '
  'Smoke rises from a small fire far away. Only tiny, distant figures; no detail.'),
P('a', '149-150', '09-anger.webp', 'Crusoe grips his musket, his face full of anger, as Friday stands beside him.',
  'Crusoe hates what they have come to do. He is so angry that he tells Friday he means to kill them all.',
  [t('I cannot let this happen.')],
  'Despising the business they came on, I was filled with such anger that I told Friday I intended to kill them all.',
  'On the hilltop, CRUSOE stands with a furious, determined face, gripping a musket.' + ARMED + ' FRIDAY stands beside him, calm and loyal, holding a '
  'fowling gun pointing at the ground.'),
# ---------- b: Creeping through the woods (pp. 150-151)
P('b', 150, '10-orders.webp', 'Friday shoulders a big bag while Crusoe holds up a hand, giving orders.',
  'Crusoe puts a small bottle of rum in his pocket. Friday carries a big bag of powder and bullets. Crusoe orders Friday to stay close, and not to shoot or speak until he is told.',
  [s(C, 'Stay close beside me. Do nothing until I tell you.')],
  'I ordered him to stay close beside me and not to shoot or speak or do anything until I told him.',
  'At the edge of the woods, FRIDAY carries a large cloth bag over his shoulder and a fowling gun. CRUSOE, muskets slung on his back, holds up one '
  'finger to his lips and the other hand flat, giving quiet orders.' + ARMED),
P('b', '150-151', '11-wariness.webp', 'Crusoe and Friday creep silently through a thick wood.',
  'They go a long way around so no one sees them. Crusoe enters the woods with great <b>wariness</b> (care) and silence.',
  [t('Quietly now. Not a sound.')],
  'We traveled a long way around to get within range of them without being discovered. I entered the woods with all possible wariness and silence.',
  'In a thick, shadowy tropical wood, CRUSOE creeps forward bent low, stepping carefully, a musket in his hands.' + ARMED + ' FRIDAY follows close at his '
  'heels, also crouching, carrying a fowling gun and the bag. Dappled light.', vocab=['wariness'], core=True),
P('b', 151, '12-great-tree.webp', 'Friday peeks around the trunk of a great tree while Crusoe waits in the bushes.',
  'Friday follows close at his heels. When only one corner of the wood is left between them and the visitors, Crusoe points to a <b>great tree</b>. He sends Friday to look from it and come back with news.',
  [s(C, 'Go to that tree. Tell me what you see.')],
  'Here I pointed out a great tree to Friday and told him to go to it and bring me word of what he could see.',
  'In the wood, FRIDAY presses himself against the trunk of a huge old tree and carefully peeks around it toward the light beyond. CRUSOE crouches '
  'in the bushes a few steps behind, watching him.'),
P('b', 151, '13-bearded-man.webp', 'Friday hurries back to Crusoe and whispers urgent news.',
  'Friday comes back at once. He reports that the visitors are around their fire, eating one of the prisoners. Another prisoner lies tied up on the sand, the one they will kill next. Friday says this prisoner is one of the <b>"bearded men"</b>!',
  [s(FR, 'The prisoner on the sand is one of the bearded men!')],
  'This fired my soul, for he told me this prisoner was one of the bearded men.',
  'In the wood, FRIDAY crouches beside CRUSOE and whispers urgently, pointing back toward the beach. Crusoe listens with wide, shocked eyes.', core=True),
P('b', 151, '14-european.webp', 'Crusoe, hidden by a tree, looks through his spyglass with a horrified face.',
  'Crusoe is filled with horror. Through his spyglass he sees a white man on the beach with his hands and feet tied. He is a <b>European</b> and has clothes on.',
  [t('A European, tied up on the beach!')],
  'I saw plainly in my spyglass a white man on the beach, with his hands and feet tied. He was a European and had clothes on.',
  'Close view: CRUSOE stands pressed against a great tree trunk, looking through his brass spyglass with a horrified face. Leaves frame him. '
  'We do not see what he is looking at.'),
P('b', 151, '15-thicket.webp', 'Crusoe and Friday slip through bushes to a small thicket closer to the beach.',
  'There is a little <b>thicket</b> (a clump of bushes and small trees) 50 yards nearer. Crusoe slips behind some bushes, reaches it without being seen, and hides behind another tree.',
  [t('Closer, without being seen.')],
  'There was a little thicket 50 yards nearer them than the place I was. Going behind some bushes, I reached it unseen and got behind another tree.',
  'CRUSOE and FRIDAY move bent low behind a line of bushes toward a small, dense thicket of shrubs and young trees, carrying their guns.'
  + ARMED + ' Bright beach light shows through the leaves ahead.', vocab=['thicket']),
P('b', 151, '16-do-what-i-do.webp', 'Hidden behind a tree, Crusoe and Friday raise their guns, about to fire.',
  'There is not a moment to lose. Two men go to the prisoner and stoop to untie the vines at his feet. Crusoe whispers to Friday. This will be an <b>ambush</b>: a surprise attack from hiding.',
  [s(C, 'Do exactly what you see me do.')],
  'As they stooped to untie the vines at his feet, I said to Friday, “Do exactly what you see me do.”',
  'Seen from behind and to the side: CRUSOE and FRIDAY kneel side by side behind a tree at the edge of a thicket, each lifting a long gun to his '
  'shoulder, ready to fire. Beyond the leaves, far away, only a bright blurry beach. Tense, quiet moment before anything happens.', vocab=['ambush'], core=True),
# ---------- c: The rescue (pp. 151-154)
P('c', '151-152', '17-fire.webp', 'Two puffs of gun smoke burst from the edge of the woods.',
  'Crusoe and Friday fire at the same moment. Friday\'s aim is much better than Crusoe\'s. The book says some of the visitors are killed and others are hurt.',
  [t('Now!')],
  'I put down one musket and a fowling piece and took aim with the other musket. I fired and at the same moment Friday fired also.',
  'A wide view of the edge of a thick wood beside a beach: two white puffs of gun smoke burst out from among the leaves. The beach is far away and '
  'mostly hidden by the smoke. No people are visible.', core=True),
P('c', 152, '18-which-way.webp', 'Far away on the beach, small figures jump up in confusion.',
  'The visitors who are not hurt jump to their feet. They do not know which way to run, or where the shots are coming from.',
  [t('They do not know where we are.')],
  'The savages who were not hurt jumped to their feet, but did not know which way to run or from which direction their destruction came.',
  'Seen from inside the woods through leaves and drifting gun smoke: very far away on the beach, small standing figures (VISITORS) look around in confusion '
  'near a fire and three canoes. Everyone shown is standing.'),
P('c', 152, '19-follow-me.webp', 'Crusoe charges out of the woods shouting, with Friday close behind.',
  'Crusoe grabs a loaded musket and rushes out of the woods. Friday, full of <b>courage</b>, comes close behind. They both shout as loud as they can.',
  [s(C, 'Now, Friday, follow me!')],
  '“Now, Friday,” I said, “follow me.” I picked up the other musket, which was still loaded, and rushed out of the woods. Friday, with a great deal of courage, came close behind me.',
  'CRUSOE bursts out of the trees onto the sand at a run, musket in hand, mouth open in a shout.' + ARMED + ' FRIDAY runs close behind him, also shouting, '
  'with a fowling gun. Smoke drifts from the woods behind them.'),
P('c', 152, '20-cut-free.webp', 'Crusoe kneels on the sand and cuts the vines from a bearded European man.',
  'Crusoe runs as fast as he can to the prisoner. The two men beside him run off to a canoe. Crusoe takes his knife and <b>cuts the prisoner free</b>.',
  [t('Hold still. You are free.')],
  'While Friday fired, I took my knife and cut the bonds from the poor victim.',
  'On the open beach, CRUSOE kneels beside SPANIARD, who lies on the sand with his wrists tied with twisted vines. Crusoe cuts the vines with a knife. '
  'The man looks up, weak and amazed.', core=True),
P('c', 153, '21-spanish.webp', 'Crusoe helps the man sit up and gives him a drink from a small bottle.',
  'Crusoe lifts him up and asks him in <b>Portuguese</b> who he is. The man answers faintly that he is <b>Spanish</b>. Crusoe gives him a drink from the bottle in his pocket.',
  [s(SP, 'I am Spanish.')],
  'He answered, faintly, that he was Spanish. I took the bottle out of my pocket and gave him a drink.',
  'On the beach, CRUSOE supports SPANIARD, who sits up weakly, and holds a small glass bottle to his lips. The cut vines lie on the sand beside them.'),
P('c', 153, '22-fight-now.webp', 'Crusoe hands a pistol and a sword to the Spaniard, who gets up to help.',
  'The Spaniard makes signs to say thank you for saving him. Crusoe uses what Spanish he knows. Then the Spaniard takes a pistol and a sword and bravely joins the fight, though he is weak.',
  [s(C, 'We will talk later. We must fight now.')],
  'He made signs that he was in my debt for saving him. I said, with as much Spanish as I knew, “We will talk later. We must fight now.”',
  'On the beach, CRUSOE hands a pistol and a sword to SPANIARD, who is getting to his feet with a brave, determined face. No one is being attacked.'),
P('c', 153, '23-reload.webp', 'Crusoe sits reloading his musket while Friday runs up carrying guns.',
  'Crusoe sends Friday back to the tree to fetch the guns they left there. Friday is very quick. Crusoe sits down to <b>reload</b>. Meanwhile the brave Spaniard, though weak, wins a fierce fight with a strong man.',
  [t('Quick, reload!')],
  'I sent Friday back to the tree we had first fired from to fetch our weapons. He did it with swiftness. Then I sat down to reload.',
  'At the edge of the woods, CRUSOE sits on the sand pushing a ramrod down the barrel of a musket. FRIDAY runs toward him carrying several guns in his arms. '
  'Calm view; no fighting visible.'),
P('c', '153-154', '24-nimble.webp', 'Far out in the water, a man swims toward a canoe while Friday watches from the shore.',
  'Some of the visitors run. One is too <b>nimble</b> (quick) for Friday: he reaches the shore and swims out to the canoe.',
  [t('One got away to the canoe.')],
  'Friday pursued them there and killed one, but the other, who was too nimble, reached the shore and swam out to the canoe.',
  'From the beach: FRIDAY stands at the water\'s edge looking out to sea. Some way out, one swimmer (from VISITORS) swims toward a canoe where three '
  'other men wait. Calm turquoise sea.', vocab=['nimble']),
P('c', 154, '25-chase.webp', 'Crusoe runs to a canoe on the sand as another canoe paddles far away.',
  'Four men paddle hard away in a canoe. Crusoe is worried: they might bring back two or three hundred more! So he decides to <b>chase them by sea</b>.',
  [t('If they escape, they may bring hundreds more!')],
  'I was very anxious about their escape, lest they bring back two or three hundred more upon us. So I decided to pursue them by sea.',
  'On the beach, CRUSOE runs toward a canoe pulled up on the sand, seen from the side so its inside is hidden by its high wall. Far out on the sea, a canoe with four small figures paddles away fast.', core=True),
# ---------- d: Friday's father (pp. 154-156)
P('d', 154, '26-another-prisoner.webp', 'Crusoe kneels in a canoe and cuts vines from a frightened older man lying in it.',
  'Crusoe jumps into one of the canoes and is surprised: another prisoner lies there, tied hand and foot and almost dead with fear. Crusoe cuts the twisted <b>vines</b> at once.',
  [t('Another prisoner!')],
  'I immediately cut the twisted vines that bound him.',
  'A canoe pulled up at the water\'s edge: CRUSOE kneels inside it, cutting twisted vines from the wrists of FATHER, who lies in the bottom of the canoe, '
  'frightened, unable to sit up.'),
P('d', 154, '27-tell-him.webp', 'Friday leans into the canoe to speak to the frightened man.',
  'The man cannot speak or stand. He seems to believe he is about to be killed. Friday comes up, and Crusoe asks him to tell the man he is <b>safe</b>.',
  [s(C, 'Friday, tell him he is safe.')],
  'He seemed to believe he was about to be killed. Friday came up and I asked him to tell the prisoner he was safe.',
  'FRIDAY arrives at the canoe and leans over the side toward FATHER, who lies frightened in the bottom of the canoe. CRUSOE stands beside the canoe, '
  'pointing gently to the man.'),
P('d', 154, '28-joy.webp', 'Friday hugs the older man in the canoe, laughing and crying with joy.',
  'When Friday looks in the man\'s face, he kisses him, hugs him, cries, laughs, hollers, sings, dances and jumps! Crusoe says it would have moved anyone to tears.',
  [t('What is happening to Friday?')],
  'When Friday looked in his face it would have moved anyone to tears to see how he kissed him, hugged him, cried, laughed, hollered, sang, danced, and jumped like a crazy creature.',
  'FRIDAY kneels in the canoe hugging FATHER tightly, laughing and crying with joy, tears on his cheeks. CRUSOE watches from beside the canoe, amazed.', core=True),
P('d', 154, '29-my-father.webp', 'Friday, calmer, holds the older man\'s hand and tells Crusoe who he is.',
  'It is a while before Friday can speak. When he calms down, he tells Crusoe: this man is his <b>father</b>!',
  [s(FR, 'This is my father!')],
  'It was a while before he could speak to me. When he calmed himself, he told me this was his father.',
  'FRIDAY, beaming, holds the hand of FATHER, who sits up weakly in the canoe, and turns to CRUSOE to tell him. Crusoe looks deeply surprised and glad.', core=True),
P('d', 154, '30-moved.webp', 'Crusoe stands by the canoe, deeply moved, watching Friday with his father.',
  'Crusoe is deeply moved to see Friday\'s love for his father, who has been saved from death. He says it is hard to put into words.',
  [t('I can hardly find words for how this moves me.')],
  'It is not easy for me to put in words how moved I was by how affection worked in this poor savage at the sight of his father and his being delivered from death.',
  'CRUSOE stands a little apart from the canoe with one hand on his chest and wet eyes, watching FRIDAY and FATHER embrace. Soft light, quiet beach.'),
P('d', '154-156', '31-rubs-his-arms.webp', 'In the canoe, Friday holds his father\'s head and rubs his numb arms.',
  'Friday sits in the boat, holds his father\'s head close and rubs his numb arms and ankles. Crusoe does not have the heart to call him away, so they stop the chase. The other canoe is almost out of sight.',
  [t('The chase is over. Friday must stay with his father.')],
  'He went in the boat and held his father’s head next to him and rubbed his numbed arms and ankles. This put an end to our pursuit of the canoe, which was almost out of sight.',
  'FRIDAY sits in the canoe cradling the head of FATHER against him and gently rubbing his arm. Far out on the sea, a tiny canoe is almost at the horizon.'),
P('d', 156, '32-bread-raisins.webp', 'Crusoe hands Friday a small pouch of bread and raisins.',
  'Crusoe asks if Friday has bread for his father. Friday shakes his head: he ate it all himself. So Crusoe gives him <b>bread and raisins</b> from a little pouch.',
  [s(FR, 'I have none. I ate it all myself.')],
  'So I gave him some bread and raisins I carried in a little pouch.',
  'Beside the canoe, CRUSOE hands a small leather pouch to FRIDAY, who takes out a piece of bread and some raisins for FATHER, sitting in the canoe.'),
P('d', 156, '33-earthen-jug.webp', 'Friday runs back along the beach carrying a clay jug and cakes of bread.',
  'Friday is the fastest runner Crusoe has ever seen. He dashes home and comes back with an <b>earthen</b> jug of fresh water for his father, and more cakes of bread.',
  [t('He is the swiftest fellow I ever saw.')],
  'He had been home for an earthen jug to bring his father fresh water. He also brought more cakes of bread.',
  'FRIDAY runs along the sand carrying a round brown clay jug in one arm and a few flat round cakes of bread in the other hand. The canoe is ahead of him.', vocab=['earthen']),
P('d', 156, '34-shade.webp', 'The Spaniard sits in the shade of a tree and drinks from the jug Friday holds out.',
  'Friday gives water to the Spaniard too, who needs it just as much. The Spaniard sits in the shade of a tree, eats bread and raisins, and looks at Crusoe <b>thankfully</b>. He is too weak to stand.',
  [s(SP, 'Thank you.')],
  'The Spaniard, who sat in the shade of a tree, took bread and raisins, too. He looked at me thankfully.',
  'SPANIARD sits on the sand in the shade of a tree, drinking from a clay jug that FRIDAY holds out to him. CRUSOE stands nearby. The Spaniard looks at '
  'Crusoe with thankful eyes.'),
P('d', '156-157', '35-paddle-home.webp', 'Friday paddles a canoe along the shore with the two rescued men in it.',
  'Friday carries the Spaniard down to the boat where his father is. Then he paddles them both along the shore toward home, faster than Crusoe can walk.',
  [t('He paddles faster than I can walk!')],
  'He launched the boat off and paddled it along the shore toward home faster than I could walk.',
  'FRIDAY paddles a canoe along the shore. Sitting in the canoe are FATHER and SPANIARD. On the beach behind, CRUSOE walks empty-handed, '
  'falling behind.'),
# ---------- e: Safe at home (pp. 157-158)
P('e', 157, '36-rice-straw.webp', 'The two rescued men rest on beds of straw while Friday stirs a pot over a fire.',
  'At home, Crusoe gives the two weak men <b>shelter</b> and beds of rice straw. Friday makes a stew of goat meat with rice and barley.',
  [t('Now, how shall I provide for them?')],
  'As soon as I had given my weak, rescued prisoners shelter and beds of rice straw, I began to think of how to provide for them.',
  'In the shade inside the fenced yard, FATHER and SPANIARD (two grown men) rest on beds of golden rice straw. FRIDAY stirs an earthen pot over a '
  'small fire. CRUSOE stands thinking, hand on chin.'),
P('e', 157, '37-clean-beach.webp', 'Crusoe looks around a quiet, empty beach that has been cleaned up.',
  'Friday fetches the guns from the place of the fight. The next day Crusoe orders him to bury the dead and what is left of the feast. He does it so well that Crusoe hardly knows the place afterward.',
  [t('I hardly know this place.')],
  'He performed this so well that I hardly knew the place the next time I came to it.',
  'A quiet, empty beach beside a thick wood, smooth clean sand, gentle waves, nothing at all on the sand. CRUSOE walks along it, looking around in surprise. Peaceful morning light.'),
P('e', 157, '38-new-subjects.webp', 'Crusoe, Friday, the Spaniard and Friday\'s father sit together talking.',
  'Crusoe calls the two men his <b>"new subjects."</b> Friday acts as <b>interpreter</b>: the Spaniard speaks the visitors\' language well, so Friday passes the words between them and Crusoe.',
  [s(C, 'Friday, ask them what they think.')],
  'I entered into a conversation with my new subjects, with Friday acting as interpreter, for the Spaniard spoke the language of the savages pretty well.',
  'Inside the fenced yard, four men sit together in a circle talking: CRUSOE, FRIDAY, SPANIARD and FATHER. Friday turns from one to another, explaining.', vocab=['interpreter', 'subjects'], core=True),
P('e', 157, '39-thunder.webp', 'Friday\'s father explains something while the others listen.',
  'Will the four who escaped come back with more men? Friday\'s father thinks not. They were so frightened by the noise and the fire that they will say it was <b>thunder and lightning</b>, not men. They do not think men can kill from far away.',
  [s(FA, 'They will say it was thunder and lightning.')],
  'His opinion was that they were so frightened by the manner of the attack, the noise and the fire, that they would tell their people the others had been killed by thunder and lightning, not by men.',
  'FATHER, sitting up, speaks and gestures toward the sky with one hand. FRIDAY listens beside him; CRUSOE and SPANIARD listen too. Calm evening light.'),
P('e', '157-158', '40-enchanted.webp', 'A lone canoe paddles across the sea toward a distant coast at dusk.',
  'He was right. Years later, Crusoe learns that the four men lived. They told their people the island was <b>enchanted</b>, and that fire from the gods would destroy anyone who went there.',
  [t('They thought my island was enchanted!')],
  'Years later, I learned that the four men had survived. They told their people the island was enchanted and that whoever went there would be destroyed by fire from the gods.',
  'At dusk, a single canoe with four small figures paddles across a wide sea toward a distant, dark coastline. Seen from far away; golden sky.', vocab=['enchanted']),
P('e', 158, '41-on-guard.webp', 'Crusoe watches the empty sea from his hill with his spyglass.',
  'But Crusoe does not know this yet, so he always stays on guard. No canoes come, and he starts to think again about sailing to the <b>mainland</b>.',
  [t('No canoes. Maybe we can sail to the mainland after all.')],
  'But I did not know this then and always kept up my guard. In time, however, since no canoes appeared, I returned to my former thoughts of voyaging to the mainland.',
  'CRUSOE stands on his hilltop looking out over an empty sea through his spyglass. No boats anywhere. A faint line of distant land on the horizon.'),
# ---------- f: A plan to rescue the Spaniards (pp. 158-160)
P('f', 158, '42-sixteen.webp', 'Crusoe and the Spaniard sit on a log having a serious talk.',
  'Then Crusoe has a serious talk with the Spaniard. Sixteen of his countrymen live on the mainland with Friday\'s people. They are at peace, but they lack so many <b>necessities</b> that they are barely alive.',
  [s(SP, 'My countrymen are barely alive.')],
  'But these thoughts cooled when I had a serious talk with the Spaniard. The sixteen of his countrymen were indeed at peace with the savages, but lacked so many necessities that they were barely alive.',
  'CRUSOE and SPANIARD (now rested) sit on a log outside the fenced yard, talking seriously. The Spaniard counts on his fingers; Crusoe listens closely.', vocab=['necessities'], core=True),
P('f', 158, '43-spanish-ship.webp', 'A memory: a Spanish sailing ship on the open sea.',
  'Their ship had been sailing from <b>Rio de la Plata</b> to <b>Havana</b>, carrying mostly <b>hides</b> (animal skins) and silver. Five men drowned in the wreck, and the rest almost starved before they reached the coast where Friday\'s people lived.',
  [s(SP, 'We carried hides and silver.')],
  'Their ship had been bound from Rio de la Plata to Havana, carrying chiefly hides and silver.',
  'A memory scene in warm faded sepia-and-gold tones: a Spanish sailing ship of the 1600s sailing on the open sea under a cloudy sky. Seen from a distance; no people visible.', vocab=['hides']),
P('f', 158, '44-despair.webp', 'A memory: thin, ragged men sit on a beach looking hopeless.',
  'They often talk of escaping. But they have no ship and no tools to make one, so their talks always end in <b>despair</b>.',
  [s(SP, 'We have no ship and no tools.')],
  'He told me they often talked of escape, but because they had no vessel and no tools to make one, their talks always ended in despair.',
  'A memory scene in warm faded sepia-and-gold tones: a group of thin, ragged, bearded European men sit on a beach with their heads in their hands, '
  'looking hopeless, gazing at an empty sea. No boats.', vocab=['despair']),
P('f', '158-159', '45-commander.webp', 'The Spaniard raises his right hand as if making a promise to Crusoe.',
  'Would they join Crusoe\'s plan? The Spaniard says they are so miserable they would welcome anyone who helps. He offers to go with Friday\'s father and bring them back, with a <b>solemn vow</b> (a serious promise) to accept Crusoe as their <b>commander</b>.',
  [s(SP, 'I will be the first to swear it.')],
  'He offered to go to his men with Friday’s father and bring them to me with their solemn vow that they accepted me as their commander.',
  'SPANIARD stands and raises his right hand as if making a solemn promise to CRUSOE, who stands facing him and listens. FATHER and FRIDAY watch nearby.', vocab=['commander'], core=True),
P('f', 159, '46-half-a-year.webp', 'The Spaniard points at a small heap of grain, explaining.',
  'The Spaniard gives good advice: wait <b>half a year</b> and grow more food first. Crusoe\'s grain would not be enough for all of them on a voyage to the American colonies.',
  [s(SP, 'Let us wait half a year and grow more food.')],
  'The Spaniard advised that we delay half a year in order to grow more food. My stock of grain would not be enough for the four of us as well as all his countrymen to make a voyage to the American colonies.',
  'Beside a few baskets of grain, SPANIARD points at the small store of grain and explains. CRUSOE nods, agreeing.', core=True),
P('f', 159, '47-planting.webp', 'Four men dig and sow a large field together.',
  'All four of them start digging. In a month they plant 22 <b>bushels</b> of barley and sixteen of rice.',
  [t('Four of us dig much faster than one.')],
  'His advice was so good that all four of us fell to digging and in a month we planted 22 bushels of barley and sixteen of rice.',
  'A large field being dug: exactly four grown men, CRUSOE, FRIDAY, SPANIARD and FATHER, all fall to digging together; two loosen the earth with sharpened wooden digging sticks and two break up the soil by hand and scatter seed. NO spades, NO shovels. Sunny day.', vocab=['bushels']),
P('f', 159, '48-ship-trees.webp', 'Friday and his father chop down a tall tree with axes.',
  'While the crop grows, they go freely all over the island, no longer afraid. Crusoe finds trees good for building a ship, and Friday and his father cut them down.',
  [t('These trees will do for our ship.')],
  'During the six months we waited for our crop, we went freely all over the island, no longer fearing the savages. I found several trees fit for our shipbuilding, which I set Friday and his father to cutting down.',
  'In a forest, FRIDAY and FATHER chop at the trunk of a tall straight tree with iron axes. CRUSOE stands nearby, pointing up at the tree.'),
P('f', 159, '49-kids-raisins.webp', 'Crusoe stands among many young goats beside bunches of drying grapes.',
  'They hunt every day and add about twenty <b>kids</b> (young goats) to the tame flock. Crusoe also dries enough raisins to fill, he believes, 80 barrels.',
  [t('More goats, and plenty of raisins!', x=33, w=32)],
  'By hunting every day, we added about twenty kids. I also had enough raisins dried to have filled, I believe, 80 barrels.',
  'Inside a goat pen with a wooden fence, CRUSOE (one grown man, alone) stands among many young goats. Outside the pen, bunches of grapes hang drying on tree branches.'),
P('f', '159-160', '50-set-off.webp', 'Two men paddle a canoe away from the beach while Crusoe and Friday wave.',
  'When the crop is stored safely in baskets, the Spaniard and Friday\'s father set off for the mainland, in one of the canoes they came in as prisoners. Each has a musket, some ammunition, and bread and grapes.',
  [t('Good luck, and come back safely.')],
  'He and Friday’s father left in one of the canoes that they came in as prisoners. I gave each of them a musket, about eight rounds of ammunition, and provisions of bread and grapes sufficient for many days.',
  'SPANIARD and FATHER paddle a canoe away from the beach out to sea, each with a musket beside him. CRUSOE and FRIDAY stand on the sand waving goodbye. Morning light.', core=True),
P('f', 160, '51-strange-accident.webp', 'Crusoe and Friday stand on the hill watching the sea.',
  'They agree on a <b>signal</b> to hang out when they come back, so Crusoe will know them before they land. Crusoe waits eight days. Then something strange happens...',
  [t('Eight days, and no sign of them yet.')],
  'We agreed on a signal they would hang out on their return, so that I would know them before they came ashore. I waited for them eight days when a strange accident happened.',
  'CRUSOE and FRIDAY stand on the hilltop looking out to sea, Crusoe with his spyglass raised. The sea is wide and empty, the sky full of drifting clouds. A feeling that something is about to happen.'),
]

sections = {'a': 'Three canoes!', 'b': 'Creeping through the woods', 'c': 'The rescue', 'd': "Friday's father", 'e': 'Safe at home', 'f': 'A plan to rescue the Spaniards'}

asides = [{'id': 'savages', 'after': 1, 'title': 'What Crusoe thinks, and what we know',
  'text': '<p>This story is told by Crusoe himself, in a book written long ago. He calls the people who come to the island &ldquo;savages.&rdquo; People used that '
          'word then to look down on others, and we do not use it today. The visitors were Indigenous people of the Caribbean, and the book tells only Crusoe&rsquo;s '
          'side of the story. As you read, ask: what does Crusoe think, and how might the other people see it?</p>'}]

V = {
 'wariness': {'w': 'wariness', 'd': 'caution; being careful', 'src': "Teacher's Guide, Vocabulary List 4"},
 'nimble': {'w': 'nimble', 'd': 'able to move quickly and well, agile', 'src': "Teacher's Guide, Vocabulary List 4"},
 'provisions': {'w': 'provisions', 'd': 'Food and other supplies you get ready for a trip.'},
 'fowling piece': {'w': 'fowling piece', 'd': 'A long gun for shooting birds.'},
 'spyglass': {'w': 'spyglass', 'd': 'A small telescope you hold up to your eye to see things far away.'},
 'thicket': {'w': 'thicket', 'd': 'A thick clump of bushes and small trees growing close together.'},
 'earthen': {'w': 'earthen', 'd': 'Made of baked clay.'},
 'interpreter': {'w': 'interpreter', 'd': 'A person who helps people who speak different languages understand each other.'},
 'subjects': {'w': 'subjects', 'd': 'People who are ruled by a king or another leader.'},
 'enchanted': {'w': 'enchanted', 'd': 'Under a magic spell.'},
 'necessities': {'w': 'necessities', 'd': 'Things people need to live, like food and clothes.'},
 'despair': {'w': 'despair', 'd': 'The feeling that there is no hope at all.'},
 'commander': {'w': 'commander', 'd': 'The leader who gives the orders.'},
 'bushels': {'w': 'bushels', 'd': 'A bushel is a large basket-sized measure for grain.'},
 'ambush': {'w': 'ambush', 'd': 'a surprise attack', 'src': "Teacher's Guide, Vocabulary List 4"},
 'hides': {'w': 'hides', 'd': 'Animal skins.'},
}
cards = ['wariness', 'nimble', 'ambush', 'provisions', 'fowling piece', 'spyglass', 'thicket', 'earthen', 'interpreter', 'subjects', 'enchanted', 'necessities', 'despair', 'commander']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', None, 'What did Crusoe send Friday to the shore to find?',
   ['Turtle eggs', 'Fresh water', 'Firewood', 'Sea shells'], 0,
   'He sent Friday to the shore to find turtle eggs (p. 148).',
   'I was busy with such things one morning when I sent Friday to the shore to find turtle eggs.'),
 Q('mc-2', 'a', 'Why was Friday so terribly scared when he saw the canoes?',
   ['He thought they had come to look for him and eat him', 'He thought a great storm was coming', 'He had hurt his foot on the fence', 'He had dropped all the turtle eggs'], 0,
   'He thought they had come to look for him and eat him (p. 149).',
   'He thought the savages had come to look for him and eat him.'),
 Q('mc-3', 'a', 'What did Crusoe tell Friday about the danger they were in?',
   ['He was in as much danger as Friday, and they must fight', 'They should hide in the cave until night', 'They should sail away in the big boat', 'Friday should run into the woods alone'], 0,
   'He told Friday he was in as much danger as Friday was, and that they must fight (p. 149).',
   'I told him I was in as much danger as he was and that we must fight.'),
 Q('mc-4', None, 'Through his spyglass, how many canoes did Crusoe see?',
   ['Three canoes', 'Five canoes', 'Two canoes', 'Eight canoes'], 0,
   'He saw 21 of them, three prisoners and three canoes (p. 149).',
   'I saw 21 savages, three prisoners, and three canoes.'),
 Q('mc-5', 'b', 'How did Crusoe enter the woods?',
   ['With all possible wariness and silence', 'Running and shouting loudly', 'Singing to keep up his courage', 'Along the open beach in plain sight'], 0,
   'He entered the woods with all possible wariness and silence (pp. 150-151).',
   'I entered the woods with all possible wariness and silence.'),
 Q('mc-6', None, 'What did Friday tell Crusoe about the prisoner lying on the sand?',
   ['He was one of the bearded men', 'He was Friday\'s brother', 'He was a sailor from England', 'He was fast asleep'], 0,
   'Friday told him this prisoner was one of the bearded men (p. 151).',
   'This fired my soul, for he told me this prisoner was one of the bearded men.'),
 Q('mc-7', 'b', 'What did Crusoe see plainly in his spyglass?',
   ['A white man on the beach with his hands and feet tied', 'A tall ship with its sails up, close to the shore', 'A herd of wild goats running along the hill', 'A woman and a child sitting in a canoe'], 0,
   'He saw a white man on the beach, with his hands and feet tied (p. 151).',
   'I saw plainly in my spyglass a white man on the beach, with his hands and feet tied.'),
 Q('mc-8', None, 'How much nearer was the little thicket?',
   ['50 yards nearer', 'Ten yards nearer', 'Two hundred yards nearer', 'A thousand yards nearer'], 0,
   'The little thicket was 50 yards nearer them (p. 151).',
   'There was a little thicket 50 yards nearer them than the place I was.'),
 Q('mc-9', 'c', 'What did Crusoe say to Friday just before they fired?',
   ['“Do exactly what you see me do.”', '“Run home and hide in the cave.”', '“Wait here until dark.”', '“Go and fetch the canoe.”'], 0,
   'He said to Friday, "Do exactly what you see me do" (p. 151).',
   'As they stooped to untie the vines at his feet, I said to Friday, “Do exactly what you see me do.”'),
 Q('mc-10', None, 'In what language did Crusoe first ask the freed prisoner who he was?',
   ['Portuguese', 'English', 'Spanish', 'Friday\'s language'], 0,
   'He lifted him up and asked him in Portuguese who he was (pp. 152-153).',
   'I lifted him up and asked him in Portuguese who he was.'),
 Q('mc-11', 'c', 'What did Crusoe give the Spaniard right after he cut him free?',
   ['A drink from the bottle in his pocket', 'A hat to keep off the hot sun', 'His goat-skin cap to wear', 'A ride home on his back'], 0,
   'He took the bottle out of his pocket and gave him a drink (p. 153).',
   'I took the bottle out of my pocket and gave him a drink.'),
 Q('mc-12', None, 'Why did Crusoe decide to chase the canoe by sea?',
   ['He was anxious they would bring back two or three hundred more', 'He wanted the canoe for himself', 'He wanted to go to the mainland that day', 'Friday asked him to'], 0,
   'He was afraid they would bring back two or three hundred more upon them (p. 154).',
   'I was very anxious about their escape, lest they bring back two or three hundred more upon us.'),
 Q('mc-13', 'd', 'What did Crusoe do right away for the prisoner he found in the canoe?',
   ['He cut the twisted vines that bound him', 'He gave him a gun', 'He paddled him out to sea', 'He carried him to the cave'], 0,
   'He immediately cut the twisted vines that bound him (p. 154).',
   'I immediately cut the twisted vines that bound him.'),
 Q('mc-14', None, 'Who was the prisoner in the canoe?',
   ['Friday\'s father', 'Friday\'s brother', 'The Spaniard\'s son', 'A sailor from a wreck'], 0,
   'When Friday calmed himself, he told Crusoe this was his father (p. 154).',
   'When he calmed himself, he told me this was his father.'),
 Q('mc-15', 'd', 'What did Friday run home to get for his father?',
   ['An earthen jug of fresh water', 'His hatchet from the woods', 'A warm blanket for the night', 'More bullets for the guns'], 0,
   'He had been home for an earthen jug to bring his father fresh water (p. 156).',
   'He had been home for an earthen jug to bring his father fresh water.'),
 Q('mc-16', 'e', 'What did Crusoe give his two weak, rescued prisoners at home?',
   ['Shelter and beds of rice straw', 'A hammock in the trees', 'A room in the big boat', 'Blankets on the beach'], 0,
   'He gave them shelter and beds of rice straw (p. 157).',
   'As soon as I had given my weak, rescued prisoners shelter and beds of rice straw, I began to think of how to provide for them.'),
 Q('mc-17', None, 'How did Crusoe talk with the men he called his "new subjects"?',
   ['With Friday acting as interpreter', 'With drawings in the sand', 'With his own Spanish only', 'By writing notes to each other'], 0,
   'Friday acted as interpreter, because the Spaniard spoke the language of Friday\'s people pretty well (p. 157).',
   'I entered into a conversation with my new subjects, with Friday acting as interpreter, for the Spaniard spoke the language of the savages pretty well.'),
 Q('mc-18', 'e', 'Years later, what did Crusoe learn the four escaped men told their people?',
   ['That the island was enchanted', 'That the island had many goats', 'That Crusoe was their friend', 'That a ship was coming'], 0,
   'They told their people the island was enchanted, and that fire from the gods would destroy anyone who went there (pp. 157-158).',
   'They told their people the island was enchanted and that whoever went there would be destroyed by fire from the gods.'),
 Q('mc-19', 'f', 'How many of the Spaniard\'s countrymen were living at peace on the mainland?',
   ['Sixteen', 'Five', 'Twenty', 'Two'], 0,
   'Sixteen of his countrymen were at peace there, but barely alive (p. 158).',
   'The sixteen of his countrymen were indeed at peace with the savages, but lacked so many necessities that they were barely alive.'),
 Q('mc-20', None, 'What was the Spaniards\' ship carrying?',
   ['Chiefly hides and silver', 'Sugar and tobacco', 'Gold and spices', 'Guns and gunpowder'], 0,
   'Their ship was carrying chiefly hides and silver (p. 158).',
   'Their ship had been bound from Rio de la Plata to Havana, carrying chiefly hides and silver.'),
 Q('mc-21', 'f', 'Why did the Spaniard advise waiting half a year?',
   ['To grow more food', 'To wait for the rains to stop', 'To build a stronger fence', 'To learn to sail the big boat'], 0,
   'He advised that they delay half a year in order to grow more food (p. 159).',
   'The Spaniard advised that we delay half a year in order to grow more food.'),
 Q('mc-22', None, 'Why did they agree on a signal?',
   ['So Crusoe would know them before they came ashore', 'So they could call for help in a storm', 'So Friday could find his way home', 'So the Spaniards could find the island'], 0,
   'They agreed on a signal so that Crusoe would know them before they came ashore (p. 160).',
   'We agreed on a signal they would hang out on their return, so that I would know them before they came ashore.'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', 'a', 'Crusoe saw five canoes on the beach.', False, 'Fib. He saw three canoes, with 21 men and three prisoners (p. 149).',
   'I saw 21 savages, three prisoners, and three canoes.'),
 F('tf-2', 'b', 'Friday followed close at Crusoe\'s heels in the woods.', True, 'Fact. Friday followed close at his heels (p. 151).',
   'Friday followed close at my heels.'),
 F('tf-3', 'c', 'The prisoner Crusoe cut free on the beach was English.', False, 'Fib. He answered, faintly, that he was Spanish (p. 153).',
   'He answered, faintly, that he was Spanish.'),
 F('tf-4', None, 'Friday came close behind Crusoe with a great deal of courage.', True, 'Fact. Friday, with a great deal of courage, came close behind him (p. 152).',
   'Friday, with a great deal of courage, came close behind me.'),
 F('tf-5', 'd', 'When Friday saw his father, he kissed him, hugged him, laughed and danced.', True, 'Fact. He kissed him, hugged him, cried, laughed, hollered, sang, danced, and jumped (p. 154).',
   'When Friday looked in his face it would have moved anyone to tears to see how he kissed him, hugged him, cried, laughed, hollered, sang, danced, and jumped like a crazy creature.'),
 F('tf-6', None, 'Friday brought his father goat\'s milk in an earthen jug.', False, 'Fib. He brought an earthen jug of fresh water, and more cakes of bread (p. 156).',
   'He had been home for an earthen jug to bring his father fresh water.'),
 F('tf-7', 'e', 'Friday did his work at the place of the fight so well that Crusoe hardly knew the place.', True, 'Fact. He performed it so well that Crusoe hardly knew the place the next time he came to it (p. 157).',
   'He performed this so well that I hardly knew the place the next time I came to it.'),
 F('tf-8', None, 'Friday\'s father thought the four who escaped would soon come back with a great army.', False, 'Fib. He thought they were so frightened they would say the others had been killed by thunder and lightning, not by men (p. 157).',
   'His opinion was that they were so frightened by the manner of the attack, the noise and the fire, that they would tell their people the others had been killed by thunder and lightning, not by men.'),
 F('tf-9', 'f', 'In a month, the four of them planted 22 bushels of barley.', True, 'Fact. In a month they planted 22 bushels of barley and sixteen of rice (p. 159).',
   'His advice was so good that all four of us fell to digging and in a month we planted 22 bushels of barley and sixteen of rice.'),
 F('tf-10', None, 'Crusoe gave the Spaniard and Friday\'s father a musket each.', True, 'Fact. He gave each of them a musket, ammunition, and bread and grapes (p. 160).',
   'I gave each of them a musket, about eight rounds of ammunition, and provisions of bread and grapes sufficient for many days.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'Friday comes running back over the fence.', 'evidence': 'He had not been long gone when he came running back and flew over the fence as if he could not feel the ground.'},
 {'id': 'o2', 'text': 'Crusoe looks from the hill with his spyglass.', 'after': 'o1', 'evidence': 'Thus prepared, I took my spyglass up the hill to see what I could see.'},
 {'id': 'o3', 'text': 'Crusoe and Friday creep through the woods.', 'after': 'o2', 'evidence': 'I entered the woods with all possible wariness and silence.'},
 {'id': 'o4', 'text': 'Crusoe cuts the Spaniard free.', 'after': 'o3', 'evidence': 'While Friday fired, I took my knife and cut the bonds from the poor victim.'},
 {'id': 'o5', 'text': 'Friday recognizes his father in a canoe.', 'after': 'o4', 'evidence': 'When he calmed himself, he told me this was his father.'},
 {'id': 'o6', 'text': 'The Spaniard and Friday\'s father leave for the mainland.', 'after': 'o5', 'evidence': 'He and Friday’s father left in one of the canoes that they came in as prisoners.'},
]}
cause = [
 {'id': 'c1', 'cause': 'Crusoe was anxious the men in the canoe would bring back hundreds more.', 'effect': 'He decided to pursue them by sea.',
  'evidence': 'I was very anxious about their escape, lest they bring back two or three hundred more upon us. So I decided to pursue them by sea.'},
 {'id': 'c2', 'cause': 'Friday was so busy with his father.', 'effect': 'Crusoe did not have the heart to call him.',
  'evidence': 'Friday was so busy with his father that I did not have the heart to call him.'},
 {'id': 'c3', 'cause': 'In the opinion of Friday\'s father, the four who escaped were so frightened by the noise and the fire...', 'effect': '...that they would say it was thunder and lightning, not men.',
  'evidence': 'His opinion was that they were so frightened by the manner of the attack, the noise and the fire, that they would tell their people the others had been killed by thunder and lightning, not by men.'},
 {'id': 'c4', 'cause': 'His stock of grain would not be enough for everyone.', 'effect': 'The Spaniard advised they delay half a year to grow more food.', 'effectFirst': True,
  'evidence': 'The Spaniard advised that we delay half a year in order to grow more food. My stock of grain would not be enough for the four of us as well as all his countrymen to make a voyage to the American colonies.'},
]
bookQuotes = [
 {'id': 'quote-die', 'quote': 'Me die when you say die, master.', 'who': 'Friday', 'options': ['Friday', 'Crusoe', 'The Spaniard', "Friday's father"], 'pg': 149,
  'attribution': '“Can you fight, Friday?” I asked. “ Me shoot,” he said, “but there many great number.” “No matter,” I said. “Our guns will frighten the ones we do not kill.” I asked him if he would stand by me and do just as I told him. He said, “Me die when you say die, master.”'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Crusoe stop chasing the canoe that got away?',
  'premises': [{'text': 'Crusoe was anxious the four in the canoe would bring back two or three hundred more (p. 154).', 'pg': 154},
               {'text': 'In one of the canoes he found another prisoner, and Friday found that it was his father (p. 154).', 'pg': 154}],
  'starter': 'Crusoe stopped chasing the canoe because...',
  'look': [{'point': 'He found a prisoner tied up in the canoe he jumped into.', 'pg': 154}, {'point': 'The prisoner was Friday\'s father. Friday was so busy caring for him that Crusoe did not have the heart to call him.', 'pg': '154-156'},
           {'point': 'By then the other canoe was almost out of sight.', 'pg': 156}],
  'talk': 'Was it right to let the canoe go and care for Friday\'s father? What would you have done?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare how Friday acted in the fight with how he acted when he found his father.',
  'premises': [{'text': 'In the fight, Friday did just as Crusoe told him and came close behind him with a great deal of courage (pp. 149-152).', 'pg': '149-152'},
               {'text': 'When he saw his father, he kissed him, hugged him, cried, laughed, sang and danced (p. 154).', 'pg': 154}],
  'starter': 'In the fight Friday was..., but with his father he was...',
  'look': [{'point': 'In the fight he was brave and obeyed Crusoe exactly.', 'pg': '149-152'}, {'point': 'With his father he was full of joy and love.', 'pg': 154},
           {'point': 'He took care of his father: he rubbed his arms and ran home for water.', 'pg': 156}],
  'talk': 'Which side of Friday did you like reading about more? Why?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What might have happened if the four men who escaped had understood that men with guns, not thunder and lightning, had attacked them?',
  'premises': [{'text': 'They told their people the island was enchanted and that fire from the gods would destroy anyone who went there (pp. 157-158).', 'pg': '157-158'},
               {'text': 'Crusoe was anxious they would bring back two or three hundred more (p. 154).', 'pg': 154}],
  'starter': 'If they had understood what really happened, then maybe...',
  'look': [{'point': 'Maybe many more men would have come back to the island.', 'pg': 154}, {'point': 'Crusoe and the others might not have felt safe enough to go freely all over the island.', 'pg': 159},
           {'point': 'The plan to send for the Spaniards might have been harder.', 'pg': '158-160'}],
  'talk': 'These are only examples: what else might have happened? Why do you think the men believed it was thunder and lightning?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Crusoe and Friday attacked the visitors to save their prisoners. Do you think Crusoe made the right choice? Use two facts from the book.',
  'premises': [{'text': 'Crusoe saw a European tied up on the beach, about to be killed next (p. 151).', 'pg': 151},
               {'text': 'In his anger, Crusoe told Friday he intended to kill them all (pp. 149-150).', 'pg': '149-150'}],
  'starter': 'I think Crusoe was / was not right, because...',
  'look': [{'point': 'You said what you think.', 'pg': '148-160'}, {'point': 'You used one fact, such as the two prisoners whose lives they saved.', 'pg': '152-154'},
           {'point': 'You used a second fact, such as Crusoe\'s anger: he said he intended to "kill them all."', 'pg': '149-150'}, {'point': 'You explained how your two facts support what you think. Either side can be a good answer.', 'pg': '148-160'}],
  'talk': 'Can you think of a better way the prisoners could have been saved?'},
]

# ---- reading extras ----
fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; some words will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are Crusoe\'s own words from Chapter 12, and each blank needs the word the book uses.', 'extra': ['bushels'], 'items': [
    {'id': 'fill-l4e3-2', 'tg': 'List 4, Exercise 3, item 2', 'src': 'book', 'pg': '150-151', 'a': ['wariness'], 's': 'I entered the woods with all possible ___ and silence.'},
    {'id': 'fill-l4e3-3', 'tg': 'List 4, Exercise 3, item 3', 'src': 'book', 'pg': '153-154', 'a': ['nimble'], 's': '...the other, who was too ___, reached the shore and swam out to the canoe.'},
    {'id': 'fill-b-provisions', 'src': 'book', 'pg': 148, 'a': ['provisions'], 's': 'During the season when the rain kept me indoors, I prepared ___ for our voyage.'},
    {'id': 'fill-b-spyglass', 'src': 'book', 'pg': 149, 'a': ['spyglass'], 's': 'Thus prepared, I took my ___ up the hill to see what I could see.'},
    {'id': 'fill-b-thicket', 'src': 'book', 'pg': 151, 'a': ['thicket'], 's': 'There was a little ___ 50 yards nearer them than the place I was.'},
    {'id': 'fill-b-earthen', 'src': 'book', 'pg': 156, 'a': ['earthen'], 's': 'He had been home for an ___ jug to bring his father fresh water.'},
    {'id': 'fill-b-interpreter', 'src': 'book', 'pg': 157, 'a': ['interpreter'], 's': 'I entered into a conversation with my new subjects, with Friday acting as ___, for the Spaniard spoke the language of the savages pretty well.'},
    {'id': 'fill-b-enchanted', 'src': 'book', 'pg': '157-158', 'a': ['enchanted'], 's': 'They told their people the island was ___ and that whoever went there would be destroyed by fire from the gods.'},
    {'id': 'fill-b-necessities', 'src': 'book', 'pg': 158, 'a': ['necessities'], 's': 'The sixteen of his countrymen were indeed at peace with the savages, but lacked so many ___ that they were barely alive.'},
    {'id': 'fill-b-despair', 'src': 'book', 'pg': 158, 'a': ['despair'], 's': 'He told me they often talked of escape, but because they had no vessel and no tools to make one, their talks always ended in ___.'},
  ]},
  {'id': 'today', 'title': 'Use the words today', 'note': 'Two sentences from the Teacher\'s Guide about life today. Which word fits?', 'extra': ['despair', 'enchanted'], 'items': [
    {'id': 'fill-l4e2-1', 'tg': 'List 4, Exercise 2, item 1', 'src': 'tg', 'tgpg': 88, 'pg': '150-151', 'a': ['wariness'], 's': 'By nature full of ___, Rachel tested the water for 15 minutes before she was convinced it was warm enough to jump in.'},
    {'id': 'fill-l4e2-12', 'tg': 'List 4, Exercise 2, item 12', 'src': 'tg', 'tgpg': 89, 'pg': '153-154', 'a': ['nimble'], 's': 'Mountain goats are so ___ they can jump from rock to rock on steep mountain slopes.'},
  ]},
 ]}

def QQ(id, tgq, q, model, look, core=False, src='tg', note=None):
    d = dict(id=id, tgq=tgq, q=q, model=model, modelSrc=src, look=[dict(point=p, pg=g) for p, g in look])
    if note: d['note'] = note
    if core: d['core'] = True
    return d
qa = {'title': 'Answer in your own words', 'items': [
 QQ('qa-2', 2, 'What does Friday say before the fight that proves his loyalty to Crusoe?',
    'He said, "I die when you say die," meaning that he would follow Crusoe\'s orders absolutely.',
    [('Friday said, "I die when you say die" (or "Me die when you say die, master")', '149-150'), ('It means he would do whatever Crusoe told him', 149)], core=True),
 QQ('qa-4', 4, 'Describe Friday’s role in the ambush of the cannibals.',
    'He did just what Crusoe did when they fired their guns, just as Crusoe told him to. His aim was much better than Crusoe\'s, so on the first shot he hit more of the men than Crusoe did. He also looked out from the great tree, ran back to fetch the guns, and chased the men who ran. The plan was Crusoe\'s, but Friday did at least as much of the work.',
    [('He did just what Crusoe did when they fired', 151), ('His aim was much better than Crusoe\'s', 152), ('He looked out from the great tree, fetched the guns, or chased the men who ran', '151-153')], core=True),
 QQ('qa-7', 7, 'Who does the prisoner in the boat turn out to be?',
    'He was Friday\'s father.',
    [('The prisoner was Friday\'s father', 154), ('Also good: Friday kissed him, hugged him, laughed and danced for joy', 154)], core=True),
 QQ('qa-12', 12, 'How does this information change Crusoe’s plans for the future?',
    'His thoughts of sailing to the mainland cooled. Instead, he decided to help the Spaniards: the Spaniard and Friday\'s father would go to the mainland and bring them to Crusoe\'s island, if they would make a solemn vow to accept him as their commander. The Spaniard was sure they would agree because they were so out of hope.',
    [('He became less eager to sail to the mainland himself, and decided to send for the Spaniards instead', 158), ('The Spaniard and Friday\'s father would bring them to him', '158-159'), ('They had to vow to accept him as their commander', '158-159')], core=True,
    note='"This information" is what the Spaniard told Crusoe: his sixteen countrymen on the mainland were barely alive and had no ship to escape in (p. 158).'),
 QQ('qa-1', 1, 'Why is Friday afraid at the sight of the canoes?',
    'He thought they had come to look for him and eat him.',
    [('He thought they had come to look for him', 149), ('He was afraid they would eat him', 149)]),
 QQ('qa-3', 3, 'What is different about the prisoner who is bound and next to be eaten?',
    'He was a European, a white man with clothes on, one of the "bearded men." This made Crusoe even more determined to attack and save him.',
    [('He was a European, a white man with clothes on', 151), ('Also good: this made Crusoe even more determined to save him', 151)]),
 QQ('qa-5', 5, 'What does Friday’s behavior reveal about his personality?',
    'He was very brave, loyal and obedient, doing whatever Crusoe asked without questioning.',
    [('He was brave: he came close behind Crusoe "with a great deal of courage"', 152), ('He was loyal and obedient: he did just as Crusoe told him', '149-151')]),
 QQ('qa-6', 6, 'Why does Crusoe want to chase the cannibals by boat?',
    'He was afraid that if any of them made it back home, they would bring back larger numbers, "two or three hundred more," to destroy Crusoe and Friday.',
    [('Also good: Four men got away in a canoe', 154), ('They might bring back two or three hundred more', 154)]),
 QQ('qa-8', 8, 'What is the physical condition of the Spaniard? How do they try to help him?',
    'He was weak and very thirsty, and he could not stand because his ankles were so swollen from the vines he had been tied with. They gave him water, bread and raisins. Then Friday carried the Spaniard to the canoe and paddled both rescued men home, where Crusoe gave them shelter and beds of rice straw to rest on.',
    [('He was weak and thirsty and could not stand: his ankles were swollen from the vines', 156), ('They gave him water, bread and raisins', 156), ('Friday took him home in the boat, and Crusoe gave them shelter and beds of rice straw', '156-157')]),
 QQ('qa-9', 9, 'Crusoe refers to the two men as his “new subjects.” What does this reveal about Crusoe’s attitudes?',
    'It showed that Crusoe saw himself as the commander of the island, with control over the people on it, even over another European.',
    [('Calling them "subjects" is how a king talks, so Crusoe saw himself as having control of the island', 157), ('He said this even about the Spaniard, another European', 157)]),
 QQ('qa-10', 10, 'Why do the savages never return for revenge?',
    'Crusoe learned years later that the four who escaped told their people the island was enchanted and that fire from the gods would destroy anyone who went there.',
    [('They said the island was enchanted', '157-158'), ('They said fire from the gods would destroy anyone who went there', 158)]),
 QQ('qa-11', 11, 'What does the Spaniard tell Crusoe about his fellow Europeans’ situation with Friday’s tribe?',
    'He said they were at peace with Friday\'s people but miserable and barely alive, because they lacked things they needed, and that they still expected to be eaten every minute. They often talked of escape, but they had no ship and no tools to make one.',
    [('They were at peace, but barely alive because they lacked things they needed', 158), ('They had no ship and no tools to make one', 158), ('They still expected to be eaten every minute', 158)]),
 QQ('qa-13', 13, 'Why does the Spaniard suggest that they wait six months to send for the other Spaniards?',
    'That would give them time to grow enough grain to feed more people. Crusoe\'s grain would not be enough for the four of them and all the Spaniards on a voyage to the American colonies. It also gave them time for other preparations, like cutting down trees for building a ship.',
    [('To grow more food', 159), ('Crusoe\'s grain was not enough for so many people', 159), ('Also good: they also used the time to cut trees for a ship', 159)]),
]}

data = {
 'meta': {'standard': 2, 'pages': '148 to 160'},
 'sections': sections, 'panels': panels, 'asides': asides, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 12?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Brave Rescuer'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, sc in SCENES: f.write(f'{k}\t{sc}\n')
print(f'wrote {OUT}: {len(panels)} panels, {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
