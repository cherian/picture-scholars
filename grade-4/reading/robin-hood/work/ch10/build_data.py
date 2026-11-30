#!/usr/bin/env python3
"""Reproducible authoring for Robin Hood Ch10, printed pp. 116–126.

Run with python3 -I build_data.py. Writes only this chapter's data, scenes, keys,
vocabulary exceptions, and Q&A evidence. Sources: read.txt, sr.txt, tg.txt and
the verified unit work/tg-list2.txt. Shared characters.json stays frozen.
The TG supplies questions but no model answers. All models are labeled samples.
"""
import os
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH = HERE.parent.parent / 'ch10-beggar'
SCENES = []
EDGE = (' ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them.'
        ' Full-bleed painting to every edge: no border, frame line, white margin or text. Faces and main action below the upper quarter, with the same continuous scene above.'
        ' No gore, wounds, bruises, cruel contact or visible injuries.')

def t(text, who='Robin Hood', x=3, y=4, w=44):
    return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)

def s(text, who, x=3, y=4, w=44, sx=25):
    return dict(who=who, kind='speech', text=text, x=x, y=y, w=w, sx=sx)

def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    n = len(SCENES) + 1
    img = f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(img)[0], scene + EDGE))
    item = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, caption=caption, bubbles=bubbles, book=book)
    if vocab:
        item['vocab'] = vocab
    if core:
        item['core'] = True
    return item

sections = {
    'a': 'A stranger on the road', 'b': 'Robin retreats', 'c': 'Three against one',
    'd': 'What is in the bag?', 'e': 'Flour everywhere', 'f': 'A secret that spread',
}
panels = [
    P('a', 116, 'quiet-road', 'Robin walks alone beside the forest, watching the quiet road.',
      'Soon after his duel with Guy of Gisborne, Robin walked out alone. Had the Sheriff returned to search Sherwood? The road was quiet.',
      [t('Has the Sheriff returned?')],
      'One morning soon after his duel with Guy of Gisborne, Robin wandered alone down the road to see if the Sheriff had returned to search Sherwood.',
      '{ROBIN} walks alone out of {SHERWOOD} onto a dusty country road, looking along it with alert curiosity. No Sheriff or soldiers are visible.', core=True),
    P('a', 116, 'whistling-beggar', 'A lone beggar whistles and taps a stout staff into the dusty road.',
      'A <b>solitary</b> beggar came toward him. He whistled merrily and beat time by punching holes in the dusty road with his stout staff.',
      [t('He seems merry.', x=53)],
      'He came forward merrily, whistling and beating time by punching holes in the dusty road with the stout staff in his hand.',
      '{BEGGAR} walks alone along a dusty road at the edge of {SHERWOOD}, lips pursed as he whistles, tapping his stout wooden staff into the dust as he walks. Robin is out of view.', vocab=['solitary', 'staff']),
    P('a', 117, 'bulging-bag', 'The beggar carries a heavy, bulging bag over his shoulder.',
      'The stranger was barelegged and bare-armed. Over his shoulder hung a heavy, <b>bulging</b> bag, buckled with a leather strap.',
      [t('What an odd fellow!', x=53)],
      'The fellow was barelegged and bare-armed, and over his shoulder he carried a heavy, bulging bag that was buckled by a leather strap.',
      'A close view of {BEGGAR} walking along the dusty woodland road. Emphasize his bare arms, bare lower legs and heavy bulging bag with its buckled leather shoulder strap. Its contents remain hidden. Robin is out of view.', vocab=['bulging']),
    P('a', 117, 'three-hats', 'Three hats fit tightly together on the beggar’s head.',
      'And on his head? <b>Three hats</b>, all pulled tightly together! His odd look caught Robin’s attention.',
      [t('Three hats!', x=53)],
      'He had three hats upon his head, all tightly pulled together.',
      'A close view of {BEGGAR} from the shoulders up, showing exactly three plain soft medieval hats tightly nested on his head. They sit closely together, not a tall tower of hats. His face is in the lower half of the picture; leafy trees continue above. Robin is out of view.', core=True),
    P('a', 117, 'robin-guesses', 'Robin watches the beggar’s bulging bag with interest.',
      'Robin <b>guessed</b> that this beggar had money. He thought the stranger ought to share it. But Robin did not know what was inside that bag.',
      [t('If any beggar has money, this is the one!')],
      '“This is a lucky beggar for me! If any of them have money, this is the one, and he should share it with us poorer bodies.”',
      '{ROBIN} stands on the left at the woodland edge, studying the closed heavy bag carried by {BEGGAR} as the beggar approaches on the right. Show no coins or view inside the bag.'),
    P('a', '116-117', 'blocking-path', 'Robin stands in the beggar’s path and calls to him.',
      'Robin went to <b>accost</b> the traveler—to stop and speak to him. He flourished his stick and planted himself in the path. “Tarry,” he called. He wanted the man to wait.',
      [s('Tarry! I wish to speak with you!', 'Robin Hood')],
      'So he flourished his own stick and planted himself in the traveler’s path.',
      '{ROBIN} stands on the left across the dusty woodland road, holding his own stout stick out to one side and calling to {BEGGAR}, who approaches on the right with his own staff. No weapon touches anyone.', vocab=['accost', 'tarry'], core=True),
    P('a', 117, 'keeps-walking', 'The beggar keeps walking while Robin calls after him.',
      'The beggar acted as if he had not heard. He kept straight on his way. Robin called again, warning that he could make people obey.',
      [s('Tarry, I say!', 'Robin Hood')],
      'The beggar made as though he had not heard him and kept straight on his way.',
      '{BEGGAR} walks steadily to the right on the woodland road, looking ahead rather than at {ROBIN}, who stands on the left calling after him. Each holds his own staff.'),

    P('b', 117, 'obey-no-man', 'The beggar turns and answers Robin firmly.',
      'The beggar finally answered. He obeyed no man in England, he said—not even the King! He wanted to pass because he still had far to go before supper.',
      [s('I obey no man in all England!', 'The beggar', x=53, sx=76)],
      '“I obey no man in all England, not even the King himself. Let me pass on my way, for ‘tis growing late, and I have still far to go before I can care for my stomach’s good.”',
      '{BEGGAR} stands on the right of the dusty woodland road, answering {ROBIN} on the left with a firm expression. Both hold their wooden staffs upright; the beggar’s bag is still closed.'),
    P('b', '117-118', 'lend-money', 'Robin blocks the traveler again and demands money for food.',
      'Robin stepped in front of him again. He said the beggar looked well fed while he went hungry. The man must lend him money to eat at the nearest tavern!',
      [s('Lend me money so that I may eat!', 'Robin Hood')],
      '“Now, by my faith,” said Robin, once more getting in front of the beggar, “I see that you do not lack for good food, while I go hungry. Therefore you must lend me some of your money till we meet again, so that I may eat at the nearest tavern.”',
      '{ROBIN} stands firmly across the woodland road on the left, one open hand extended toward {BEGGAR} on the right as he demands money. The beggar holds his staff and closed bag. No money or tavern is visible.', core=True),
    P('b', 118, 'earn-supper', 'The beggar refuses Robin’s demand.',
      'The beggar said he had no money to lend. Robin was just as young and just as able to earn his supper, he argued. Each should go his own way.',
      [s('You are as well able to earn a supper!', 'The beggar', x=53, sx=76)],
      '“You are as young a man as I and as well able to earn a supper, so go your way and I’ll go mine.”',
      '{BEGGAR} stands on the right, speaking crossly but without attacking, while {ROBIN} stands on the left with a stubborn expression. Both remain on the dusty woodland road with their staffs.'),
    P('b', 118, 'boast-for-boast', 'Robin and the beggar face each other with their staffs ready.',
      'Robin threatened to use his stick, then his bow. The beggar only smiled. He answered boast with boast: Robin’s staff frightened him no more than a pudding stick!',
      [s('Come on with your staff, fellow!', 'The beggar', x=53, sx=76)],
      'The beggar smiled and answered boast with boast.',
      '{ROBIN} on the left faces {BEGGAR} on the right on the road. Robin holds his staff and longbow; the beggar smiles confidently with his stout staff ready. Show the pause before action, with weapons separated from bodies.', vocab=['boast']),
    P('b', 118, 'bow-knocked-away', 'Robin’s bow flies from his hand as the beggar swings his staff.',
      'The beggar moved with amazing quickness. His staff knocked Robin’s bow clean out of his hand, making Robin’s fingers smart with pain.',
      [t('My bow!')],
      'And, with amazing quickness, he swung his staff around and knocked Robin’s bow clean out of his hand, so that his fingers smarted with pain.',
      '{BEGGAR} on the right has just swept his staff away from {ROBIN} on the left. Robin’s longbow is airborne below shoulder height between them, clearly knocked from his open hand. Show the instant after the bow was struck, with no staff touching a person and no arrow flying.', core=True),
    P('b', '118-119', 'guard-beaten', 'Robin struggles to raise his staff against the beggar’s quick attack.',
      'Robin tried to bring his own staff into action. The beggar gave him no chance: blow after blow beat down his guard.',
      [t('I cannot get my staff ready!')],
      'Robin danced and tried to bring his own staff into action, but the beggar never gave him a chance.',
      '{ROBIN} on the left takes a hurried backward step with his own staff held low; {BEGGAR} on the right stands with his staff extended toward Robin’s staff, the two wooden staffs about to cross below chest height. Robin’s fallen bow lies on the road. No weapon touches a body.'),
    P('b', 119, 'horn-retreat', 'Robin retreats into the trees, blowing his horn.',
      'Robin could stay for more of a <b>drubbing</b>, or make a hasty <b>retreat</b>. He wisely chose to run! He scurried into the wood, blowing his horn.',
      [t('Back to the wood!')],
      'Robin wisely chose the latter and scurried back into the wood, blowing his horn as he went.',
      '{ROBIN} hurries alone from the dusty road into {SHERWOOD}, blowing his small hunting horn as he runs. The beggar is out of view. No extra weapons, bow retrieval or pursuers are shown.', vocab=['drubbing', 'retreat'], core=True),

    P('c', 119, 'catching-breath', 'Robin catches his breath before Much and two of the widow’s sons.',
      'Three men answered the horn: <b>Much and two of the widow’s sons</b>. Out of breath, Robin told them about the beggar and complained that he had not had a fair chance.',
      [s('That beggar has the hardest stick!', 'Robin Hood')],
      'The men—Much and two of the widow’s sons—could scarcely conceal their laughter at the thought of Robin Hood running from a beggar.',
      'Exactly four people in {SHERWOOD}: {ROBIN} on the left, bent forward slightly as he catches his breath, speaks to {MUCH}, {SON_ONE}, and {SON_TWO} grouped on the right. The beggar is absent.'),
    P('c', 119, 'serious-faces', 'The three men try to keep serious faces as they ask whether Robin is hurt.',
      'The men could hardly hide their laughter. Robin Hood, running from a beggar! Still, they kept serious faces and asked whether he was hurt.',
      [s('Are you hurt?', 'Much', x=53, sx=66)],
      'Nonetheless, they kept serious faces and asked their leader if he were hurt.',
      'Exactly four people under the forest trees: {MUCH}, {SON_ONE}, and {SON_TWO} on the right try to keep straight faces, lips pressed together, while {ROBIN} on the left catches his breath. No one laughs openly in this moment.'),
    P('c', 120, 'fetch-beggar', 'Robin asks the three men to fetch the beggar.',
      'Robin said he was not hurt. But he would feel better if they fetched that beggar and gave him a fair chance to fight again.',
      [s('Fetch me that beggar!', 'Robin Hood')],
      '“Nay,” he replied. “But I shall feel better if you will fetch me that beggar and let me have a fair chance at him.”',
      'Exactly four people in {SHERWOOD}: {ROBIN} on the left gestures toward the road as he speaks to {MUCH}, {SON_ONE}, and {SON_TWO} on the right. The three listen; the beggar is out of view.', core=True),
    P('c', 120, 'following-road', 'Much and the two young outlaws follow the beggar along the high road.',
      'The three hurried to the high road. There was the beggar, going smoothly along as if he were at peace with all the world.',
      [t('There he goes.', who='Much')],
      'So the three yeomen hastened to the high road and followed after the beggar, who was going smoothly along his way as though he were at peace with all the world.',
      'Exactly four people: in the foreground {MUCH}, {SON_ONE}, and {SON_TWO} follow along the dusty woodland road; farther ahead {BEGGAR} walks peacefully with his staff and closed bag. Robin is absent.'),
    P('c', 120, 'surprise-plan', 'Much points through a neck of woods while the two brothers listen.',
      'Much had a plan: surprise the beggar. They would cut through a neck of woods and come upon him before he knew they were there.',
      [s('Let us surprise him!', 'Much')],
      '“The easiest way to settle this beggar,” said Much, “is to surprise him. Let us cut through this neck of woods and come upon him before he is aware.”',
      'Exactly three people under the trees: {MUCH} points through a narrow stretch of {SHERWOOD}, speaking quietly to {SON_ONE} and {SON_TWO}. They lean closer to listen. Neither Robin nor the beggar is visible.'),
    P('c', 120, 'unfair-capture', 'The beggar faces three outlaws after they take his staff.',
      'The brothers sprang onto the beggar’s back and took his staff. Much flashed a dagger before his face. The beggar asked for a fair chance—even against all three—but they would not listen.',
      [s('Give me a fair chance!', 'The beggar', x=53, sx=76)],
      '“Give me a fair chance,” said the beggar valiantly, “and I’ll fight you all at once.”',
      'Exactly four people on the woodland road, shown immediately after the surprise capture: {BEGGAR} on the right stands upright, now empty-handed apart from his closed shoulder bag, facing {MUCH} on the left. {SON_ONE} and {SON_TWO} stand close behind the beggar; one brother holds the confiscated staff. Much holds a small dagger low and away from everyone, visibly separated from all bodies and faces. Show a tense pause, not the leap or harmful contact.', vocab=['valiantly'], core=True),

    P('d', 120, 'starts-bargaining', 'The beggar begins to bargain as the three men lead him toward the trees.',
      'The three began marching him toward the forest. The beggar saw that struggling was useless. So he began to <b>bargain</b>.',
      [s('Why use this violence?', 'The beggar', x=53, sx=74)],
      'Seeing that it was useless to struggle, the beggar began to bargain.',
      'Exactly four people at the roadside: {MUCH}, {SON_ONE}, and {SON_TWO} lead {BEGGAR} toward the trees. The beggar turns his head to speak, one hand raised in a bargaining gesture. One brother carries the confiscated staff. Much’s dagger is put away; no grabbing or harmful contact is shown.', vocab=['bargain']),
    P('d', '120-121', 'hundred-pounds', 'The beggar gestures toward his bag as he offers money for freedom.',
      'The beggar claimed he had <b>one hundred pounds</b> in his bag. If they let him go, he promised, they could have all that was inside. The men still had not seen its contents.',
      [s('Let me go, and have all that is in the bag!', 'The beggar', x=53, w=44, sx=75)],
      '“I’ve one hundred pounds in my bag here. Let me go my way and you shall have all that’s in the bag.”',
      'Exactly four people beside the forest road: {BEGGAR} on the right gestures to his heavy closed shoulder bag while {MUCH}, {SON_ONE}, and {SON_TWO} listen closely on the left. No coins, money or open bag is visible.', core=True),
    P('d', 121, 'outlaws-agree', 'The three outlaws consult together and agree to release the beggar.',
      'Much thought Robin would be happier to see the beggar’s wallet than his face. The others agreed. They stopped and let the beggar go.',
      [s('Our master will prefer the wallet!', 'Much')],
      'The other two agreed and the little party came to a halt and let go of the beggar.',
      'Exactly four people on the dusty road: {MUCH}, {SON_ONE}, and {SON_TWO} stand in a small group on the left, agreeing with one another. {BEGGAR} stands free on the right, a clear space between him and the men. His bag remains closed.'),
    P('d', 121, 'facing-wind', 'The beggar turns to face the brisk wind.',
      '“Count out your gold,” Much said. A <b>brisk</b> wind was blowing. As soon as they released him, the beggar turned to face it.',
      [s('Count out your gold, friend!', 'Much')],
      'There was a brisk wind blowing and the beggar turned about to face it as soon as they unhanded him.',
      'Exactly four people on the woodland road: {BEGGAR} turns into a brisk breeze while {MUCH}, {SON_ONE}, and {SON_TWO} watch nearby. A few leaves and the hems of their tunics show the wind. The hats stay tightly on the beggar’s head and the bag is closed.', vocab=['brisk']),
    P('d', 121, 'cloak-on-ground', 'The beggar places his bundle on a cloak spread on the ground.',
      'He asked for a cloak to spread on the ground and put the wealth upon. A cloak was handed over. He placed his bundle on it as if it were very heavy indeed.',
      [s('Lend me a cloak for the wealth.', 'The beggar', x=53, sx=74)],
      'The cloak was handed to him and he placed his bundle upon it as though it were very heavy indeed.',
      'Exactly four people beside the road: {BEGGAR} crouches on the right, placing his closed heavy bag on a plain cloak spread flat on the ground. {MUCH}, {SON_ONE}, and {SON_TWO} stand on the left looking down. The beggar’s shoulder strap is now off his shoulder; no second bag.'),
    P('d', 121, 'watching-bag', 'The outlaws bend over as the beggar works at the bag’s fastenings.',
      'The beggar crouched and fumbled with the leather fastenings. All three outlaws bent over to watch. They wanted to make sure he did not hide any money on himself.',
      [t('Watch closely!', who='Much')],
      'The outlaws also bent over and watched closely, in case he might hide some of the money on his person.',
      'Exactly four people grouped low in the picture: {BEGGAR} crouches beside his single bag on a cloak spread on the roadside ground, working at its leather buckle. {MUCH}, {SON_ONE}, and {SON_TWO} bend forward eagerly around it. The bag’s contents are still hidden; no money is visible.'),
    P('d', '121-123', 'flour-not-gold', 'The beggar throws handfuls of flour toward the three outlaws.',
      'Out came handfuls of <b>flour</b>—not shining gold! He threw it into the eager faces around him. The wind helped spread a blinding cloud.',
      [t('Flour!', who='Much')],
      'From it he drew—not shining gold—but handfuls of fine flour, which he threw into the eager faces of the men around him.',
      'Exactly four people at the roadside: {BEGGAR} crouches on the right beside his open bag on the spread cloak, tossing two handfuls of fine white flour through the air toward {MUCH}, {SON_ONE}, and {SON_TWO} leaning in from the left. His single bag is now on the ground, not on his shoulder; no second bag. Show the cloud just reaching their raised hands and tunics, with no distressed close-up. No gold or coins.', core=True),

    P('e', 123, 'blinding-cloud', 'A cloud of flour surrounds Much and the two brothers.',
      'Flour filled their eyes, noses and mouths. They could scarcely see or breathe. The beggar picked up the cloak by its corners and shook more flour into the air.',
      [t('Where is he?', who='Much')],
      'While they gasped and choked and sputtered and felt around wildly for the beggar, he finished the job by picking up the cloak by its corners and shaking it vigorously in their faces.',
      'Exactly four people on the woodland road: {BEGGAR} on the right holds the corners of the plain cloak and shakes a white flour cloud toward {MUCH}, {SON_ONE}, and {SON_TWO} on the left, whose hands are raised as they try to find their way. Use a wide comic view with flour on clothes, no choking close-up or injury. His single bag is now on the ground near him, not on his shoulder; no second bag.'),
    P('e', 123, 'stick-again', 'The beggar picks up a nearby stick while the flour-covered men turn away.',
      'Then the beggar seized a nearby stick and struck at their heads, shoulders and sides. He danced from one leg to the other, mocking the “hundred pounds” he had promised.',
      [s('Here are the hundred pounds I promised!', 'The beggar', x=53, sx=76)],
      'Then he seized a stick that lay conveniently near and began to rain blows down upon their heads, shoulders, and sides, all the time dancing first on one leg, then on the other, and crying: “Villains! Rascals! Here are the hundred pounds I promised. How do you like them? You’ll get all that’s in the bag.”',
      'Exactly four people on the road: {BEGGAR} on the right bends to pick up a plain stick lying nearby, smiling triumphantly, while flour-covered {MUCH}, {SON_ONE}, and {SON_TWO} on the left begin to turn away. Show the moment of picking up the stick, before any swing or contact. His single bag and the floury cloak are now on the ground nearby, not on his shoulder; no second bag and no extra staff in his hands.'),
    P('e', 123, 'outlaws-flee', 'The three flour-covered outlaws flee down the road.',
      'The men wanted only to escape. They stumbled blindly down the road, with the beggar following a little way to give them some parting knocks.',
      [t('Away from this beggar!', who='Much')],
      'Their one thought was to flee, and they stumbled off blindly down the road, the beggar following them a little way to give them a few parting knocks.',
      'Exactly four people in a wide view of the woodland road: flour-covered {MUCH}, {SON_ONE}, and {SON_TWO} hurry away to the left, stumbling but staying on their feet. Several steps behind them to the right, {BEGGAR} follows with a stick held down by his side. No physical contact or injury is shown; his bag is out of view.'),
    P('e', '123-124', 'beggar-departs', 'The victorious beggar goes whistling on his way.',
      'At last the beggar turned the other way. Next time, he hoped, they would know gold from flour! He departed an easy victor, whistling again.',
      [s('Next time, tell gold from flour!', 'The beggar', x=53, sx=74)],
      'With this he departed, an easy victor, and again went whistling on his way, while the three outlaws rubbed the flour out of their eyes and began to catch their breath again.',
      '{BEGGAR} alone walks away along the dusty woodland road, lips pursed in a whistle, his bag back over one shoulder and a plain stick in his hand. Show confident departure, not a fight. The outlaws are out of view.', core=True),
    P('e', 124, 'robin-smiles', 'Robin leans against a tree and smiles at the flour-covered men.',
      'When the three could see clearly again, they found Robin leaning against a tree and smiling. Seeing their condition had cheered him up.',
      [s('You must have been to the mill!', 'Robin Hood')],
      'As soon as they could look around them clearly, they saw Robin Hood leaning against a tree trunk and watching them smilingly.',
      'Exactly four people at the forest edge: {ROBIN} on the left leans against an oak trunk, smiling gently. On the right flour-covered {MUCH}, {SON_ONE}, and {SON_TWO} stand catching their breath and brushing flour from their clothes. The beggar is absent.'),
    P('e', '124-125', 'much-reports', 'Much tells Robin what the beggar did while the two brothers stand beside him.',
      'Robin asked about the beggar. Much said they had heard more of him than they saw! Even as a miller’s son, he had never seen so much flour in so small a space.',
      [s('We heard more of him than we saw!', 'Much', x=53, sx=65)],
      '“In truth, master,” responded Much, the miller’s son, “we heard more of him than we saw him.”',
      'Exactly four people under the trees: flour-covered {MUCH} on the right speaks to {ROBIN}, who leans against the oak on the left. Flour-covered {SON_ONE} and {SON_TWO} stand beside Much, looking embarrassed. No flour mill or other building is shown.', core=True),

    P('f', 125, 'sneeze', 'Much sneezes while trying to explain the adventure.',
      'Much sneezed violently. Then he explained: they had taken hold of the beggar, and the man had offered to pay for his freedom from his bag.',
      [s('He offered to pay for his freedom.', 'Much', x=53, sx=65)],
      '“Why, when we laid hold of the beggar as you ordered, he offered to pay for his freedom out of the bag he carried upon his back.”',
      'Exactly four people under the trees: flour-covered {MUCH} on the right turns aside with one forearm near his mouth as he sneezes; {ROBIN} on the left watches. Flour-covered {SON_ONE} and {SON_TWO} stand beside Much. Show a forceful, comic sneeze, with no text or bodily fluids.'),
    P('f', 125, 'same-wallet', 'Robin listens as Much describes the sudden cloud of flour.',
      'Robin had wanted that same bag! Much told how it opened and a flour cloud filled the air. He said the beggar vanished “like a wizard”—a comparison, not proof of magic.',
      [s('The same that I wanted!', 'Robin Hood')],
      '“So we agreed,” went on Much, “and spread a cloak down and he opened his bag, and instantly a great cloud of flour filled the air so that we could neither see nor breathe, and in the midst of this cloud he vanished like a wizard.”',
      'Exactly four people under the oak trees: {ROBIN} on the left looks thoughtful as flour-covered {MUCH} on the right gestures with open hands to describe a big cloud. Flour-covered {SON_ONE} and {SON_TWO} listen. Show this conversation only, with no ghost, wizard, magical glow or new flour cloud.'),
    P('f', 125, 'four-outlaws', 'Robin laughs and admits that all four outlaws were put to shame.',
      'Robin laughed outright. <b>Four bold outlaws</b> had been put to shame by one beggar! He could laugh at his men because he was in the same boat: the beggar had defeated him too.',
      [s('I am in the same boat with you!', 'Robin Hood')],
      'Then Robin laughed outright. “Four bold outlaws put to shame by a sorry beggar!” cried he. “I can laugh at you, my men, for I am in the same boat with you.”',
      'Exactly four people in {SHERWOOD}: {ROBIN} on the left laughs openly with a friendly, self-mocking smile; flour-covered {MUCH}, {SON_ONE}, and {SON_TWO} on the right look sheepish. No beggar and no boat: this is a conversation beneath an oak.', core=True),
    P('f', '125-126', 'keep-secret', 'Robin speaks quietly with the three men about keeping their defeat secret.',
      'Robin wanted their little laugh kept among themselves. They had lost with the odds in their favor! The others agreed, and none of the four told the adventure.',
      [s('Let us keep this little laugh to ourselves.', 'Robin Hood')],
      'The others saw the point of this and none of the four ever told of the adventure.',
      'Exactly four people together in {SHERWOOD}: {ROBIN} on the left speaks quietly with one hand raised near his chest; flour-covered {MUCH}, {SON_ONE}, and {SON_TWO} on the right nod in agreement. No hand-over-mouth gag and no writing.'),
    P('f', 126, 'tale-spreads', 'The four outlaws look displeased together under the trees.',
      'Yet the tale got around and became a <b>jesting ballad</b>. The narrator guesses that the beggar boasted at a tavern—or jokes that a little bird sang of it! We are not told for certain how it spread. The four disliked hearing the song.',
      [t('That is a tale we dislike hearing.')],
      'But the beggar must have boasted of it at the next tavern, or a little bird perched among the branches of a neighboring oak must have sung of it, for it got around, as such tales will, and was told about in a jesting ballad, which the four outlaws did not like to hear.',
      'Exactly four people beneath a leafy oak in {SHERWOOD}: {ROBIN}, {MUCH}, {SON_ONE}, and {SON_TWO} stand with rueful, displeased expressions, evoking their dislike of hearing the tale later. Clothes are clean in this later reaction. Do not show who told the story or where it was told: no tavern, singer, listeners, bird messenger, music symbols or text.', vocab=['jesting', 'ballad'], core=True),
]

TGV = 'Teacher’s Guide, Vocabulary List 2; used in the Reader’s opening rhyme (p. 116). Meaning written for this comic.'
V = {
    'accost': {'w': 'accost', 'd': 'To approach someone and speak to them, often suddenly or boldly.', 'src': TGV},
    'solitary': {'w': 'solitary', 'd': 'Alone; without other people.'},
    'staff': {'w': 'staff', 'd': 'A long, strong stick used for walking or fighting.'},
    'bulging': {'w': 'bulging', 'd': 'Swelling outward because it is full.'},
    'tarry': {'w': 'tarry', 'd': 'To wait or stay a while.'},
    'boast': {'w': 'boast', 'd': 'To brag about how great someone is.'},
    'drubbing': {'w': 'drubbing', 'd': 'A beating.'},
    'retreat': {'w': 'retreat', 'd': 'To move back or away from danger.'},
    'valiantly': {'w': 'valiantly', 'd': 'Bravely.'},
    'bargain': {'w': 'bargain', 'd': 'To try to agree on what each person will give or do.'},
    'brisk': {'w': 'brisk', 'd': 'Quick and strong, as the wind is in this story.'},
    'jesting': {'w': 'jesting', 'd': 'Joking or making fun.'},
    'ballad': {'w': 'ballad', 'd': 'A song that tells a story.'},
}
cards = list(V)

def Q(id, sec, q, o, a, why, ev):
    out = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec:
        out['sec'] = sec
    return out

mc = [
    Q('mc-1', 'a', 'Why did Robin wander alone down the road?',
      ['To see if the Sheriff had returned to search Sherwood', 'To buy flour for Much', 'To enter a tournament', 'To visit a wedding'], 0,
      'Robin went to see if the Sheriff had returned to search Sherwood (p. 116).',
      'One morning soon after his duel with Guy of Gisborne, Robin wandered alone down the road to see if the Sheriff had returned to search Sherwood.'),
    Q('mc-2', 'a', 'What was unusual about the beggar’s hats?',
      ['They were made of gold', 'He wore three hats tightly pulled together', 'He carried them in a basket', 'They belonged to the Sheriff'], 1,
      'He had three hats on his head, all tightly pulled together (p. 117).',
      'He had three hats upon his head, all tightly pulled together.'),
    Q('mc-3', None, 'What did the beggar carry over his shoulder?',
      ['A sheaf of arrows', 'A cloak full of flowers', 'A heavy, bulging bag buckled by a leather strap', 'A small buckler'], 2,
      'Over his shoulder he carried a heavy, bulging bag buckled by a leather strap (p. 117).',
      'The fellow was barelegged and bare-armed, and over his shoulder he carried a heavy, bulging bag that was buckled by a leather strap.'),
    Q('mc-4', 'b', 'Why did Robin say the beggar must lend him money?',
      ['To buy a horse', 'To pay the Sheriff', 'To mend his cloak', 'So that he could eat at the nearest tavern'], 3,
      'Robin said he wanted money so that he could eat at the nearest tavern (p. 118).',
      'Therefore you must lend me some of your money till we meet again, so that I may eat at the nearest tavern.'),
    Q('mc-5', 'b', 'What did the beggar knock out of Robin’s hand?',
      ['His bow', 'His horn', 'His purse', 'His sword'], 0,
      'The beggar knocked Robin’s bow clean out of his hand (p. 118).',
      'And, with amazing quickness, he swung his staff around and knocked Robin’s bow clean out of his hand, so that his fingers smarted with pain.'),
    Q('mc-6', None, 'What did Robin do as he scurried back into the wood?',
      ['Sang a ballad', 'Blew his horn', 'Counted his gold', 'Carried the beggar’s bag'], 1,
      'Robin scurried back into the wood, blowing his horn as he went (p. 119).',
      'Robin wisely chose the latter and scurried back into the wood, blowing his horn as he went.'),
    Q('mc-7', 'c', 'Which men were amused by Robin’s retreat?',
      ['Little John and Will Scarlet', 'The Sheriff and his soldiers', 'Much and two of the widow’s sons', 'Allan-a-Dale and Friar Tuck'], 2,
      'Much and two of the widow’s sons could scarcely conceal their laughter (p. 119).',
      'The men—Much and two of the widow’s sons—could scarcely conceal their laughter at the thought of Robin Hood running from a beggar.'),
    Q('mc-8', 'c', 'How did Much plan to catch the beggar?',
      ['By offering him supper', 'By asking him to join the band', 'By following him to a tavern', 'By surprising him through a neck of woods'], 3,
      'Much said to cut through a neck of woods and surprise him before he was aware (p. 120).',
      '“The easiest way to settle this beggar,” said Much, “is to surprise him. Let us cut through this neck of woods and come upon him before he is aware.”'),
    Q('mc-9', None, 'What did the beggar ask for when the three men captured him?',
      ['A fair chance to fight them all at once', 'A feast with Robin’s band', 'A new bow and arrows', 'A horse to ride away'], 0,
      'The beggar asked for a fair chance and said he would fight them all at once (p. 120).',
      '“Give me a fair chance,” said the beggar valiantly, “and I’ll fight you all at once.”'),
    Q('mc-10', 'd', 'What did the beggar claim was in his bag?',
      ['A pie for his supper', 'One hundred pounds', 'The Sheriff’s sword', 'A scarlet cloak'], 1,
      'He claimed, “I’ve one hundred pounds in my bag here” (p. 121).',
      'I’ve one hundred pounds in my bag here.'),
    Q('mc-11', 'd', 'What did the beggar ask the men to lend him?',
      ['A horse', 'A dagger', 'A cloak', 'A horn'], 2,
      'He asked for a cloak to spread on the ground and put the wealth upon (p. 121).',
      'One of you lend me your cloak and we will spread it upon the ground and put the wealth upon it.'),
    Q('mc-12', None, 'What did the beggar do as soon as the outlaws unhanded him?',
      ['Ran straight to Robin', 'Drew a sword', 'Blew a horn', 'Turned to face the brisk wind'], 3,
      'There was a brisk wind, and he turned to face it as soon as they unhanded him (p. 121).',
      'There was a brisk wind blowing and the beggar turned about to face it as soon as they unhanded him.'),
    Q('mc-13', None, 'What came out of the bag instead of shining gold?',
      ['Handfuls of fine flour', 'Silver arrows', 'Round stones', 'Bright jewels'], 0,
      'He drew handfuls of fine flour and threw them into the men’s faces (pp. 121–123).',
      'From it he drew—not shining gold—but handfuls of fine flour, which he threw into the eager faces of the men around him.'),
    Q('mc-14', 'e', 'What did the three outlaws want to do during the beggar’s attack?',
      ['Count the gold', 'Flee down the road', 'Build a fire', 'Sing to Robin'], 1,
      'Their one thought was to flee, and they stumbled off down the road (p. 123).',
      'Their one thought was to flee, and they stumbled off blindly down the road, the beggar following them a little way to give them a few parting knocks.'),
    Q('mc-15', 'e', 'Where was Robin when the flour-covered men could see clearly again?',
      ['Inside a mill', 'Behind a castle gate', 'Leaning against a tree trunk and watching them smilingly', 'On a bridge with Little John'], 2,
      'They saw Robin leaning against a tree trunk and watching them smilingly (p. 124).',
      'As soon as they could look around them clearly, they saw Robin Hood leaning against a tree trunk and watching them smilingly.'),
    Q('mc-16', None, 'What did Much say they had heard and seen of the beggar?',
      ['They saw him only at a mill', 'They heard a promise to join the band', 'They saw him give Robin gold', 'They heard more of him than they saw him'], 3,
      'Much said, “we heard more of him than we saw him” (pp. 124–125).',
      '“In truth, master,” responded Much, the miller’s son, “we heard more of him than we saw him.”'),
    Q('mc-17', 'f', 'What did Robin say about himself when he laughed at his men?',
      ['He was in the same boat with them', 'He had won the fight', 'He had kept all the gold', 'He had warned them about the flour'], 0,
      'Robin said he could laugh because he was in the same boat with them (p. 125).',
      'I can laugh at you, my men, for I am in the same boat with you.'),
    Q('mc-18', 'f', 'What did Robin suggest they do with their little laugh?',
      ['Tell it to the Sheriff', 'Have this little laugh all to ourselves', 'Sing it in the next town', 'Write it on the road'], 1,
      'Robin wanted them to keep the little laugh all to themselves (p. 126).',
      'So let us have this little laugh all to ourselves and no one else need be the wiser!'),
    Q('mc-19', None, 'How was the adventure told once it got around?',
      ['In the Sheriff’s orders', 'In a wedding speech', 'In a jesting ballad', 'In a church sermon'], 2,
      'It was told about in a jesting ballad, which the outlaws did not like to hear (p. 126).',
      'But the beggar must have boasted of it at the next tavern, or a little bird perched among the branches of a neighboring oak must have sung of it, for it got around, as such tales will, and was told about in a jesting ballad, which the four outlaws did not like to hear.'),
    Q('mc-20', None, 'Why did the beggar begin to bargain?',
      ['He wanted to become the cook', 'He had lost his way', 'He wanted a new hat', 'He saw that it was useless to struggle'], 3,
      'Seeing that it was useless to struggle, the beggar began to bargain (p. 120).',
      'Seeing that it was useless to struggle, the beggar began to bargain.'),
]

def F(id, sec, stmt, val, why, ev):
    meta = dict(id=id, evidence=ev)
    if sec:
        meta['sec'] = sec
    return [stmt, val, why, meta]

tf = [
    F('tf-1', 'a', 'The beggar came forward merrily, whistling.', True,
      'True. He came forward merrily, whistling and beating time with his staff (p. 116).',
      'He came forward merrily, whistling and beating time by punching holes in the dusty road with the stout staff in his hand.'),
    F('tf-2', None, 'The beggar carried his bag in a cart.', False,
      'Fib. He carried the heavy, bulging bag over his shoulder (p. 117).',
      'The fellow was barelegged and bare-armed, and over his shoulder he carried a heavy, bulging bag that was buckled by a leather strap.'),
    F('tf-3', 'b', 'Robin stayed on the road until he defeated the beggar.', False,
      'Fib. Robin scurried back into the wood, blowing his horn (p. 119).',
      'Robin wisely chose the latter and scurried back into the wood, blowing his horn as he went.'),
    F('tf-4', 'c', 'Much and the widow’s sons kept serious faces and asked if Robin was hurt.', True,
      'True. They kept serious faces and asked their leader if he were hurt (p. 119).',
      'Nonetheless, they kept serious faces and asked their leader if he were hurt.'),
    F('tf-5', 'd', 'The beggar turned to face a brisk wind.', True,
      'True. He turned to face the brisk wind as soon as they unhanded him (p. 121).',
      'There was a brisk wind blowing and the beggar turned about to face it as soon as they unhanded him.'),
    F('tf-6', None, 'The men watched the bag closely in case the beggar hid money on himself.', True,
      'True. They bent over and watched closely in case he hid some money on his person (p. 121).',
      'The outlaws also bent over and watched closely, in case he might hide some of the money on his person.'),
    F('tf-7', 'e', 'The beggar departed whistling after he defeated the three men.', True,
      'True. He departed an easy victor and again went whistling on his way (p. 124).',
      'With this he departed, an easy victor, and again went whistling on his way, while the three outlaws rubbed the flour out of their eyes and began to catch their breath again.'),
    F('tf-8', None, 'Much said he had smelled flowers from his first birthday.', False,
      'Fib. Much said he was born in a mill and had smelled flour from his first birthday (p. 125).',
      'I was born in a mill and had the smell of flour in my nostrils from my first birthday, and yet never before did I see such a quantity of the stuff in so small a space.'),
    F('tf-9', 'f', 'Robin wanted the four outlaws to tell everyone about their defeat.', False,
      'Fib. He wanted them to have the little laugh all to themselves (p. 126).',
      'So let us have this little laugh all to ourselves and no one else need be the wiser!'),
    F('tf-10', None, 'The four outlaws enjoyed hearing the jesting ballad about themselves.', False,
      'Fib. The four outlaws did not like to hear the ballad (p. 126).',
      'But the beggar must have boasted of it at the next tavern, or a little bird perched among the branches of a neighboring oak must have sung of it, for it got around, as such tales will, and was told about in a jesting ballad, which the four outlaws did not like to hear.'),
]

order = {'title': 'Put it in order', 'prompt': 'Follow the adventure from Robin’s demand to the outlaws’ secret.', 'steps': [
    {'id': 'o1', 'text': 'Robin plants himself in the traveler’s path.', 'evidence': 'So he flourished his own stick and planted himself in the traveler’s path.'},
    {'id': 'o2', 'text': 'The beggar knocks Robin’s bow out of his hand.', 'after': 'o1', 'evidence': 'And, with amazing quickness, he swung his staff around and knocked Robin’s bow clean out of his hand, so that his fingers smarted with pain.'},
    {'id': 'o3', 'text': 'Robin retreats and blows his horn.', 'after': 'o2', 'evidence': 'Robin wisely chose the latter and scurried back into the wood, blowing his horn as he went.'},
    {'id': 'o4', 'text': 'Three yeomen follow the beggar along the road.', 'after': 'o3', 'evidence': 'So the three yeomen hastened to the high road and followed after the beggar, who was going smoothly along his way as though he were at peace with all the world.'},
    {'id': 'o5', 'text': 'The outlaws let go of the beggar after his offer.', 'after': 'o4', 'evidence': 'The other two agreed and the little party came to a halt and let go of the beggar.'},
    {'id': 'o6', 'text': 'The beggar throws flour from his bag.', 'after': 'o5', 'evidence': 'From it he drew—not shining gold—but handfuls of fine flour, which he threw into the eager faces of the men around him.'},
    {'id': 'o7', 'text': 'Robin asks the men to keep their little laugh to themselves.', 'after': 'o6', 'evidence': 'So let us have this little laugh all to ourselves and no one else need be the wiser!'},
]}
cause = [
    {'id': 'c1', 'cause': 'The fellow’s odd look arrested Robin’s attention.', 'effect': 'Robin decided to talk with him.',
     'evidence': 'The odd look of the fellow arrested Robin’s attention and he decided to talk with him.'},
    {'id': 'c2', 'cause': 'The beggar saw that it was useless to struggle.', 'effect': 'He began to bargain.',
     'evidence': 'Seeing that it was useless to struggle, the beggar began to bargain.'},
    {'id': 'c3', 'cause': 'Robin saw their condition.', 'effect': 'He recovered his own spirits.', 'effectFirst': True,
     'evidence': 'He had recovered his own spirits on seeing their condition.'},
]
bookQuotes = [
    {'id': 'quote-beggar', 'quote': 'Give me a fair chance', 'who': 'The beggar',
     'options': ['The beggar', 'Robin Hood', 'Much', 'One of the widow’s sons'], 'pg': 120,
     'attribution': '“Give me a fair chance,” said the beggar valiantly, “and I’ll fight you all at once.”'},
    {'id': 'quote-much', 'quote': 'Count out your gold, friend', 'who': 'Much',
     'options': ['The beggar', 'Robin Hood', 'Much', 'One of the widow’s sons'], 'pg': 121,
     'attribution': '“Count out your gold, friend,” said Much.'},
    {'id': 'quote-robin', 'quote': 'I can laugh at you, my men, for I am in the same boat with you.', 'who': 'Robin Hood',
     'options': ['The beggar', 'Robin Hood', 'Much', 'One of the widow’s sons'], 'pg': 125,
     'attribution': 'Then Robin laughed outright.'},
]

deep = [
    {'id': 'deep-why', 'level': 'why', 'q': 'Why does the beggar change from asking for a fight to bargaining with the three men?',
     'premises': [{'text': 'The beggar asked for a fair chance to fight them all at once, but they would not listen.', 'pg': 120},
                  {'text': 'Seeing that it was useless to struggle, the beggar began to bargain.', 'pg': 120}],
     'starter': 'The beggar begins to bargain because...',
     'look': [{'point': 'You used the fact that the three men would not give him a fair chance.', 'pg': 120},
              {'point': 'You explained that he saw struggling was useless.', 'pg': 120}],
     'talk': 'What does changing his plan show about the beggar?'},
    {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare the beggar’s defeat of Robin with his defeat of Much and the widow’s sons.',
     'premises': [{'text': 'He knocked Robin’s bow out of his hand and beat down his guard.', 'pg': '118-119'},
                  {'text': 'He threw flour into the faces of the three outlaws, then seized a stick and struck them.', 'pg': '121-123'}],
     'starter': 'Against Robin, the beggar... Against the three men, he...',
     'look': [{'point': 'You compared his quick use of a staff against Robin with his flour trick against the three men.', 'pg': '118-123'},
              {'point': 'You noticed that both Robin and the three men fled.', 'pg': '119-123'}],
     'talk': 'Which victory surprised you more? Support your idea with the story.'},
    {'id': 'deep-whatif', 'level': 'whatif', 'q': 'If you were writing a book of Robin Hood adventures yourself, would you include this story or leave it out because the beggar makes a fool of Robin? Explain your answer.',
     'source': 'Teacher’s Guide, Chapter 10, Questions for Further Discussion 2; question copied word for word.',
     'premises': [{'text': 'Robin scurried back into the wood, blowing his horn as he went.', 'pg': 119},
                  {'text': 'Robin laughed and said he was in the same boat with his men.', 'pg': 125}],
     'starter': 'If I were writing the book, I might include / leave out this story because...',
     'look': [{'point': 'You said how this story might change what a reader thinks of Robin.', 'pg': '119-125'},
              {'point': 'You used facts such as his retreat or his laugh at his own defeat. Either choice may be supported.', 'pg': '119-125'}],
     'talk': 'Why might a writer show a hero making mistakes?'},
    {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin Hood is tricked and defeated in this story, as are three of his men. Does this make him less of a hero to you? Why or why not?',
     'source': 'Teacher’s Guide, Chapter 10, Questions for Further Discussion 1; question copied word for word.',
     'premises': [{'text': 'Robin said the beggar must lend him money and threatened him with a stick and a broad arrow.', 'pg': 118},
                  {'text': 'Robin said, “I can laugh at you, my men, for I am in the same boat with you.”', 'pg': 125}],
     'starter': 'To me, Robin seems more / less / just as much a hero because...',
     'look': [{'point': 'You gave your opinion and used two facts from the story.', 'pg': '116-126'},
              {'point': 'You explained how Robin’s demands, defeat, or laugh support your view. Either side can make a strong answer.', 'pg': '118-125'}],
     'talk': 'Can someone be a hero and still behave badly or make a mistake?'},
]

fill = {'title': 'Fill in the blanks',
        'intro': 'Tap a word in the bank, then the blank where it belongs. Each blank needs one word. One word in each bank will not be used.',
        'banks': [
    {'id': 'book', 'title': 'Sentences from the book', 'note': 'Use the exact word the Reader uses in Chapter 10.', 'extra': ['gold'], 'items': [
        {'id': 'fill-hats', 'src': 'book', 'pg': 117, 'a': ['hats'], 's': 'He had three ___ upon his head, all tightly pulled together.'},
        {'id': 'fill-path', 'src': 'book', 'pg': 117, 'a': ['path'], 's': 'So he flourished his own stick and planted himself in the traveler’s ___.'},
        {'id': 'fill-horn', 'src': 'book', 'pg': 119, 'a': ['horn'], 's': 'Robin wisely chose the latter and scurried back into the wood, blowing his ___ as he went.'},
        {'id': 'fill-bargain', 'src': 'book', 'pg': 120, 'a': ['bargain'], 's': 'Seeing that it was useless to struggle, the beggar began to ___.'},
        {'id': 'fill-wind', 'src': 'book', 'pg': 121, 'a': ['wind'], 's': 'There was a brisk ___ blowing and the beggar turned about to face it as soon as they unhanded him.'},
        {'id': 'fill-cloak', 'src': 'book', 'pg': 121, 'a': ['cloak'], 's': 'The ___ was handed to him and he placed his bundle upon it as though it were very heavy indeed.'},
        {'id': 'fill-spirits', 'src': 'book', 'pg': 124, 'a': ['spirits'], 's': 'He had recovered his own ___ on seeing their condition.'},
        {'id': 'fill-adventure', 'src': 'book', 'pg': 126, 'a': ['adventure'], 's': 'The others saw the point of this and none of the four ever told of the ___.'},
    ]},
]}

def QQ(id, tgq, q, model, look, core=False, note=None):
    out = dict(id=id, tgq=tgq, q=q, model=model, modelSrc='sample', look=[dict(point=p, pg=g) for p, g in look])
    if core:
        out['core'] = True
    if note:
        out['note'] = note
    return out

qa = {'title': 'Answer in your own words',
      'intro': 'These questions come word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide gives no answers, so the sample answers were written for this comic. Its two Questions for Further Discussion also appear word for word in Think deep. Write two or three sentences, then check your answer against the book facts. Opinion questions can have different good answers.',
      'items': [
    QQ('qa-1', 1, 'Describe the beggar Robin meets. What does he look like? How does he behave?',
       'He is barelegged and bare-armed, with a heavy, bulging bag over his shoulder and three hats pulled tightly together on his head. He comes forward merrily, whistling and beating time with his staff. At first he makes as though he has not heard Robin; then he says he obeys no man in England.',
       [('Barelegged and bare-armed, with a heavy bag and three hats', 117), ('He whistles and beats time with his staff', 116), ('He makes as though he has not heard Robin, then says he obeys no man', 117)], core=True),
    QQ('qa-2', 2, 'Describe the fight with the beggar. How is Robin Hood embarrassed?',
       'The beggar quickly knocks Robin’s bow out of his hand. Robin tries to use his staff, but the beggar beats down his guard. Robin has to run into the wood, blowing his horn, and his men can hardly keep from laughing at him for running from a beggar.',
       [('The beggar knocks away Robin’s bow and beats down his guard', '118-119'), ('Robin retreats and blows his horn', 119), ('His men can hardly hide their laughter', 119)], core=True),
    QQ('qa-3', 3, 'How do Much and the widow’s sons react when Robin tells them why he is out of breath?',
       'They can scarcely hide their laughter at the thought of Robin running from a beggar. Even so, they keep serious faces and ask whether their leader is hurt.',
       [('They can hardly hide their laughter', 119), ('They keep serious faces and ask if Robin is hurt', 119)]),
    QQ('qa-4', 4, 'What does Robin Hood ask them to do? Do you think this is fair to the beggar?',
       'Robin wants them to fetch the beggar so he can have a fair chance at him. I think this is unfair to the beggar because Robin was the one who said he must lend him money and threatened him. The three men then surprise the beggar and take away his staff instead of giving him the fair chance he wants.',
       [('Robin wants them to fetch the beggar so he can fight again', 120), ('You said what you think and why, with Robin’s words or the three men’s surprise as an example', '118-120')],
       note='The fairness judgment is an opinion. A different view is welcome when it uses facts from the book.'),
    QQ('qa-5', 5, 'How does the beggar trick these three men?',
       'He said he had one hundred pounds in his bag and offered it for his freedom. When they let him go, he turned to face the wind and put his bag on a cloak handed to him. As they leaned close to watch, he threw flour into their faces; the wind aided him and a blinding cloud filled the air. He then seized a stick and began to rain blows as they fled.',
       [('He offers the bag’s contents for his freedom', '120-121'), ('He turns toward the wind and puts the bag on a cloak', 121), ('The bag has flour, which blinds the men', '121-123'), ('He seizes a stick and rains blows, and they flee', 123)], core=True),
    QQ('qa-6', 6, 'What does Robin Hood suggest when he hears the story of the beggar his men tell? How do you think the story comes to be known just the same?',
       'Robin suggests that they keep their little laugh to themselves, and none of the four tells the adventure. The book suggests that the beggar must have boasted at the next tavern, or jokes that a little bird must have sung of it. I think the beggar may have told it, but the book does not say for certain how the tale spread. It was told in a jesting ballad that the four did not like to hear.',
       [('Robin wants them to keep it to themselves, and the four do not tell it', 126), ('You said that we are not told for certain how the tale got around', 126), ('The tale is told in a jesting ballad', 126)], core=True,
       note='How the tale spread is uncertain. The narrator offers a guess and a joke; your answer should keep that uncertainty.'),
]}

QAE = {
    'qa-1': [
        [116, 'He came forward merrily, whistling and beating time by punching holes in the dusty road with the stout staff in his hand.'],
        [117, 'The fellow was barelegged and bare-armed, and over his shoulder he carried a heavy, bulging bag that was buckled by a leather strap.'],
        [117, 'He had three hats upon his head, all tightly pulled together.'],
        [117, 'The beggar made as though he had not heard him and kept straight on his way.'],
        [117, 'I obey no man in all England, not even the King himself.'],
    ],
    'qa-2': [
        [118, 'And, with amazing quickness, he swung his staff around and knocked Robin’s bow clean out of his hand, so that his fingers smarted with pain.'],
        [118, 'Robin danced and tried to bring his own staff into action, but the beggar never gave him a chance.'],
        [119, 'the staff, hitting him soundly and beating down his guard.'],
        [119, 'Robin wisely chose the latter and scurried back into the wood, blowing his horn as he went.'],
        [119, 'The men—Much and two of the widow’s sons—could scarcely conceal their laughter at the thought of Robin Hood running from a beggar.'],
    ],
    'qa-3': [
        [119, 'The men—Much and two of the widow’s sons—could scarcely conceal their laughter at the thought of Robin Hood running from a beggar.'],
        [119, 'Nonetheless, they kept serious faces and asked their leader if he were hurt.'],
    ],
    'qa-4': [
        [120, 'But I shall feel better if you will fetch me that beggar and let me have a fair chance at him.'],
        [118, 'Therefore you must lend me some of your money till we meet again, so that I may eat at the nearest tavern.'],
        [118, 'Stand and deliver, I say, or I’ll dust your shirt for you.'],
        [120, 'The other two sprang quickly upon the beggar’s back and wrested his staff from his hand.'],
        [120, '“Give me a fair chance,” said the beggar valiantly, “and I’ll fight you all at once.”'],
        [120, 'But they would not listen to him.'],
    ],
    'qa-5': [
        [121, 'I’ve one hundred pounds in my bag here. Let me go my way and you shall have all that’s in the bag.'],
        [121, 'There was a brisk wind blowing and the beggar turned about to face it as soon as they unhanded him.'],
        [121, 'The cloak was handed to him and he placed his bundle upon it as though it were very heavy indeed.'],
        [121, 'The outlaws also bent over and watched closely, in case he might hide some of the money on his person.'],
        [121, 'From it he drew—not shining gold—but handfuls of fine flour, which he threw into the eager faces of the'],
        [123, 'The wind aided him in this and soon there arose a blinding cloud that filled the eyes, noses, and mouths of the three outlaws till they could scarcely see or breathe.'],
        [123, 'Then he seized a stick that lay conveniently near and began to rain blows down upon their heads, shoulders, and sides'],
        [123, 'Their one thought was to flee, and they stumbled off blindly down the road, the beggar following them a little way to give them a few parting knocks.'],
    ],
    'qa-6': [
        [126, 'So let us have this little laugh all to ourselves and no one else need be the wiser!'],
        [126, 'The others saw the point of this and none of the four ever told of the adventure.'],
        [126, 'But the beggar must have boasted of it at the next tavern, or a little bird perched among the branches of a neighboring oak must have sung of it, for it got around, as such tales will, and was told about in a jesting ballad, which the four outlaws did not like to hear.'],
    ],
}

KEYS = {
    'source': 'Teacher’s Guide to the Core Classics Edition of Robin Hood (Judy Gardner, 2003), Chapter 10 study questions and Vocabulary List 2 word accost (PDF p. 46), checked in verified work/tg-list2.txt and the Reader’s p. 116 opening rhyme. No official exercise or answer key is used: List 2 Part I item 4 gives Robin a different reason for wandering than this chapter does. The guide gives no answers to the chapter study questions. All Q&A models are samples written for this comic; all quiz and Fact or Fib items are Practice with Reader evidence.',
    'answers': {},
    'vocab': ['accost'],
}
EXCEPTIONS = '''# Definitions written for this comic; each word and context checked in read.txt/sr.txt.
vocab|accost|Teacher Guide List 2 word, defined for a child; the Reader opening rhyme on p. 116 says “Good Robin accost him in his way.” No definition is supplied in the Reader or TG.
vocab|solitary|Child-level definition; p. 116 has “a solitary beggar” and says no one else was in sight.
vocab|staff|Child-level definition; p. 116 calls it a stout staff, p. 118 shows it used in fighting.
vocab|bulging|Child-level definition; p. 117 describes the heavy, bulging bag without defining the word.
vocab|tarry|Child-level definition; p. 117 Robin tells the beggar to tarry because he wishes to speak to him. Also a TG List 1 word, but no List 1 key is used.
vocab|boast|Child-level definition; p. 118 says the beggar answered boast with boast.
vocab|drubbing|Child-level definition; p. 119 contrasts taking a sound drubbing with a hasty retreat.
vocab|retreat|Child-level definition; p. 119 immediately shows Robin scurrying back into the wood.
vocab|valiantly|Child-level definition; p. 120 the captured beggar bravely offers to fight all three at once.
vocab|bargain|Child-level definition; pp. 120–121 the beggar offers his bag’s contents in exchange for freedom.
vocab|brisk|Child-level definition for the wind on p. 121, which helps spread the flour on p. 123.
vocab|jesting|Child-level definition; p. 126 the tale is a jesting ballad that the outlaws dislike hearing.
vocab|ballad|Child-level definition; p. 126 the adventure is told about in a jesting ballad.
neg|mc-13|The evidence contrasts “not shining gold” with the positive answer “handfuls of fine flour.” The answer preserves that contrast exactly.
neg|mc-18|The positive answer gives Robin’s request to keep the laugh to themselves; the evidence adds that no one else need be wiser.
neg|mc-19|The answer names the jesting ballad; the evidence’s “did not like to hear” describes the outlaws’ reaction and does not negate the answer.
'''

data = {
    'meta': {'standard': 2, 'pages': '116 to 126'},
    'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
    'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 10?', 'items': mc},
    'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Choose fact or fib, then check what the book says.', 'items': tf},
    'order': order, 'cause': cause, 'comicSays': {'panels': [6, 8, 16, 19, 20, 24, 36]},
    'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
    'badge': {'name': 'Sharp-eyed Story Reader'},
}

layout = json.loads((HERE / 'layout-fixes.json').read_text())
for panel in data['panels']:
    for bubble_index, placement in layout.get(Path(panel['img']).stem, {}).items():
        assert set(placement) <= {'x', 'y', 'w', 'sx', 'notail'}
        panel['bubbles'][int(bubble_index)].update(placement)

CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
(HERE / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in SCENES))
(HERE / 'qa-evidence.json').write_text(json.dumps(QAE, ensure_ascii=False, indent=1) + '\n')
(HERE / 'keys.json').write_text(json.dumps(KEYS, ensure_ascii=False, indent=1) + '\n')
(HERE / 'align-exceptions.txt').write_text(EXCEPTIONS)
print(f'Wrote Ch10: {len(panels)} panels, {sum(bool(p.get("core")) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fact or Fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A, {len(deep)} deep.')
