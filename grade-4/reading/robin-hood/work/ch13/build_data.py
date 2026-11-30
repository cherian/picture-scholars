#!/usr/bin/env python3
"""Author Chapter 13 reproducibly from read.txt, sr.txt, and tg.txt.

Printed pages 161–176; PDF pages 175–190. Writes only Chapter 13 assets.
All Teacher Guide study questions are verbatim; all model answers are samples.
"""
import os
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH = HERE.parent.parent / 'ch13-tinker'
SCENES = []
EDGE = (' ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them.'
        ' Full-bleed painting to every edge: no border, frame line, white margin or text. Faces and action below upper quarter; same scene continues above.'
        ' No gore, blood, wounds, bruises, bodies, cruel contact or visible injuries.')
ROAD_ROBIN = '{ROBIN}, with curling brown hair, carrying his light cloak over his arm because of the heat, with only a light sword at his side and no visible bow or arrows'
NO_COAT = '{TINKER}, but now without his leather coat, tool bag or hammer because they were left with the innkeeper; he wears a plain work tunic and carries his hardened crabtree staff'

def t(text, who='Robin Hood', x=3, y=4, w=44):
    return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)

def s(text, who, x=3, y=4, w=44, sx=25):
    return dict(who=who, kind='speech', text=text, x=x, y=y, w=w, sx=sx)

def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    n = len(SCENES) + 1
    img = f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(img)[0], scene + EDGE))
    out = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, caption=caption, bubbles=bubbles, book=book)
    if vocab:
        out['vocab'] = vocab
    if core:
        out['core'] = True
    return out

sections = {'a': 'A new plan to catch Robin', 'b': 'A boast on the hot road', 'c': 'Back to the Blue Boar',
            'd': 'A missing warrant and a bill', 'e': 'Steel against wood', 'f': 'An unexpected recruit'}
panels = [
    P('a', 161, 'king-keeps-word', 'Marian watches sadly as Robin prepares to leave London.',
      'King Harry kept his word. Robin and his men left London safely, though Marian was sad to part. For forty days, no hand was raised against them.',
      [t('It is hard to part.', who='Maid Marian', x=53)],
      'King Harry kept his word. Robin Hood and his men were allowed to depart from London—the parting bringing keen sorrow to Marian—and for forty days no hand was raised against them.',
      'Exactly two people at a plain rounded palace doorway in London: {ROBIN_TOURNEY} says farewell to {MARIAN} in her blue gown. Marian looks sorrowful as Robin turns to depart. No other people are visible in this close view.', core=True),
    P('a', 161, 'new-orders', 'King Henry decides the Sheriff must capture the outlaws.',
      'When those days ended, the King sent a new order. The Sheriff must capture the outlaws without delay if he wanted to keep his office.',
      [s('Capture the outlaws without further delay.', 'King Henry')],
      'But at the end of that time the King sent word to the Sheriff at Nottingham that he must capture the outlaws without further delay if he valued his office.',
      '{HENRY} stands alone in a plain palace chamber, speaking firmly with a commanding expression and one hand raised. No Sheriff is physically present and no written order is shown.'),
    P('a', 162, 'fruitless-search', 'The Sheriff leads soldiers through the trees but finds no outlaws.',
      'The Sheriff led three new searches, each with three hundred men. Yet he never found an outlaw. Robin’s band stayed hidden, and the soldiers could not find their main hiding-place.',
      [t('Where are they?', who='The Sheriff')],
      'The Sheriff planned three new expeditions into the greenwood and was even brave enough to lead them, since he had three hundred men at his beck and call each time. But he never saw the shadow of an outlaw, for Robin’s men lay close, and the Sheriff’s men could not find their chief hiding-place.',
      'A close view of {SHERIFF} leading several of his soldiers through {SHERWOOD}, searching with puzzled expressions. Only the front of one large expedition is shown, no attempt to depict the full count. No outlaws or cave visible.'),
    P('a', 162, 'daughters-grudge', 'The Sheriff’s daughter thinks bitterly of Robin’s earlier refusal.',
      'The Sheriff’s daughter still hated Robin. He had refused to give her the golden arrow and had shamed her publicly. His tricks on her father made her angrier.',
      [t('There must be a way to catch him.', who='Sheriff’s daughter')],
      'Now the Sheriff’s daughter had hated Robin Hood bitterly ever since the day he refused to bestow the golden arrow upon her and so shamed her before all the people.',
      '{SHERIFF_DAUGHTER} stands alone in a room of the Sheriff’s Mansion House, frowning thoughtfully. Do not show a golden arrow in her possession, a flashback, or Robin.'),
    P('a', '162-163', 'tricks-for-tricks', 'The Sheriff’s daughter proposes answering Robin’s tricks with tricks.',
      'She told her father there was no need to use force against Robin. They must meet Robin’s tricks with tricks of their own. The worried Sheriff agreed to let her plan.',
      [s('We must meet his tricks with tricks of our own.', 'Sheriff’s daughter', x=52, w=45, sx=75)],
      '“There is no need to go against this man with force of arms,” she said to her father. “We must meet his tricks with tricks of our own.”',
      'Exactly two people in the Mansion House: {SHERIFF_DAUGHTER} stands on the right explaining her plan, while seated {SHERIFF} on the left looks weary and worried. No Robin or soldiers.', core=True),
    P('a', 163, 'bragging-tinker', 'Middle repairs pots and pans while boasting in the kitchen.',
      'A <b>tinker</b> named Middle came to mend pots and pans. He was a gossip and a <b>braggart</b>. As he worked, he loudly boasted about what he could do to Robin.',
      [s('If Robin came within my reach!', 'Middle')],
      'Now on that same day, while the Sheriff’s daughter was racking her brains for a scheme, a tinker named Middle, a great gossip and braggart, came to the Mansion House. And as he pounded away upon some pots and pans in the kitchen, he talked loudly about what he would do if he once came within reach of Robin Hood.',
      '{TINKER} works alone at a sturdy table in the Mansion House kitchen, repairing a metal pot with a small hand hammer among several pots and pans. He speaks boastfully while working. No fire, molten metal or other people.', vocab=['tinker', 'braggart']),
    P('a', 163, 'warrant-for-middle', 'The Sheriff’s daughter gives Middle a warrant to capture Robin.',
      'The Sheriff’s daughter heard him. She offered to add to the reward if he succeeded, then gave him the Sheriff’s <b>warrant</b>. Middle eagerly accepted the task.',
      [s('Keep this warrant safely.', 'Sheriff’s daughter'), s('Yes, your ladyship!', 'Middle', x=53, sx=75)],
      '“Then here is a warrant made out this morning by the Sheriff himself. See that you keep it safely and use it to good advantage.”',
      'Exactly two people in the Mansion House: {SHERIFF_DAUGHTER} on the left hands a rolled parchment warrant to {TINKER} on the right. Middle grins proudly. The parchment shows no lettering or legible marks.', vocab=['warrant', 'commission'], core=True),
    P('b', 164, 'proud-departure', 'Middle swings his staff proudly on the road toward Barnesdale.',
      'Proud of his <b>commission</b>, Middle swung his crabtree staff and boasted that he could beat Robin. He left town and headed toward Barnesdale.',
      [t('I am especially commissioned!', who='Middle')],
      'Middle departed mightily pleased with himself and proud of his commission. He swung his crabtree staff recklessly in his glee and vowed he’d crack the ribs of Robin Hood with it even if he was surrounded by every outlaw in Sherwood Forest.',
      '{TINKER} walks alone on a hot dusty country road toward Barnesdale, holding his sturdy crabtree staff confidently clear of his own body. His leather coat, tool bag and pouch are present. No town or other traveler in view.', vocab=['commission']),
    P('b', 164, 'noon-at-inn', 'Middle rests at the Blue Boar after eating and drinking.',
      'At noon, Middle stopped at the Blue Boar Inn. The road was hot and dusty. After eating and drinking, he began to doze.',
      [t('A rest in the shade.', who='Middle')],
      'The day was hot and dusty and at noon he paused at an inn to refresh himself. He began by eating and drinking and then dozing.',
      '{TINKER} rests alone at a table in {BLUE_BOAR}, eyelids drooping after his meal. A plate and one plain cup sit on the table; his staff leans safely nearby. No drinking action or other people in this crop.'),
    P('b', 164, 'innkeepers-doubt', 'The innkeeper doubts that a tinker can succeed where others failed.',
      'The innkeeper was discussing Robin with a cattle driver. When Middle spoke up, the host doubted him. Could a tinker succeed where the Sheriff and Guy had failed?',
      [s('No mere tinker will succeed.', 'Innkeeper', x=53, sx=75)],
      '“Where our Sheriff has failed, and Guy of Gisborne and many more besides, no mere tinker will succeed.”',
      'Exactly three people in {BLUE_BOAR}: {TINKER} stands at left, looking offended; {INNKEEPER} speaks skeptically at right beside one adult cattle driver in plain medieval travel clothes. No cattle or additional customers.'),
    P('b', 165, 'bold-farewell', 'Middle leaves his payment on the table and boasts to the innkeeper.',
      'Middle paid his <b>reckoning</b>, or bill, and prepared to leave. He told the innkeeper not to be surprised if he next returned with Robin Hood himself!',
      [s('Next time I may bring Robin Hood himself!', 'Middle')],
      'But do not be surprised if the next time you see me, I have with me Robin Hood himself!',
      'Exactly two people near a table in {BLUE_BOAR}: {TINKER} stands on the left, speaking proudly to {INNKEEPER} on the right. A few plain coins lie on the table as payment. Middle carries his staff and wears his leather coat, with his tools still in his bag.', vocab=['reckoning'], core=True),
    P('b', 165, 'merry-stranger', 'Middle meets a young stranger with brown hair and a cloak over his arm.',
      'Soon he met a friendly young man with curling brown hair and merry eyes. The stranger carried his cloak over his arm and wore only a light sword.',
      [s('Good day to you!', 'The stranger'), s('And a morrow less hot!', 'Middle', x=53, sx=75)],
      'He had not gone a quarter of a mile when he met a young man with curling brown hair and merry eyes. The young man carried his light cloak over his arm because of the heat, and was unarmed save for a light sword at his side.',
      'Exactly two people on a hot dusty road: ' + ROAD_ROBIN + ' at left greets {TINKER} at right. Middle wears his leather coat, carries his staff and has his pouch and tools. No inn or other building visible.'),
    P('b', 166, 'special-commission', 'Middle boasts about his warrant to the stranger.',
      'Middle said he was “especially commissioned” to find Robin Hood. His warrant bore the King’s seal. He promised to reward the stranger if he helped.',
      [s('I have a warrant sealed with the King’s own seal!', 'Middle', x=51, w=46, sx=75)],
      '“I have a warrant from the Sheriff, sealed with the King’s own seal, to take him where I can, and if you can tell me where he is, I will make a man of you.”',
      'Exactly two people on the dusty road: {TINKER} on the right boasts and pats his closed pouch, while ' + ROAD_ROBIN + ' on the left listens with an amused expression. The warrant remains hidden inside the pouch; no readable seal or text.', core=True),
    P('b', 166, 'warrant-kept-hidden', 'Middle refuses to let the stranger inspect the warrant.',
      'The stranger offered help and asked to see the warrant. Middle refused: he trusted no one with it. He said he would have to catch Robin by himself if the stranger would not help.',
      [s('Let me see the warrant.', 'The stranger'), s('I trust none with it.', 'Middle', x=53, sx=75)],
      '“That I will not,” replied the tinker. “I trust none with it. And if you’ll not help me, then I must catch him by myself.”',
      'Exactly two people on the dusty road: ' + ROAD_ROBIN + ' at left holds an open hand in a request, while {TINKER} at right keeps one hand over his closed pouch and holds his staff clear of everyone. No warrant visible.'),
    P('c', '166-168', 'invitation-back', 'The stranger invites Middle back to the inn to talk in the shade.',
      'The stranger suggested a cooler place to talk: the inn just beyond the bend. Middle happily turned back with him to the Blue Boar.',
      [s('Let us cool our heads for thinking.', 'The stranger')],
      'So back he turned with the stranger and proceeded to the Blue Boar Inn.',
      'Exactly two people walking back along the dusty road: ' + ROAD_ROBIN + ' at left gestures toward the bend, while {TINKER} follows at right in his leather coat with staff and tool bag. No other people or buildings visible.'),
    P('c', 168, 'expensive-wine', 'Middle and Robin sit at the inn with their chosen drinks.',
      'Middle asked for wine; Robin asked for ale. Middle chose wine because it was expensive and the stranger had invited him. The book says it was not the most cooling or clearest-headed choice.',
      [t('He invited me, so I will choose the expensive drink.', who='Middle', x=51, w=46)],
      'The tinker asked for wine and Robin for ale. Wine was not the most cooling drink in the cellars nor the clearest-headed. Nonetheless, the tinker asked for it, since it was expensive and the other man had invited him to drink.',
      'Exactly three adults in {BLUE_BOAR}: {TINKER} sits at right, {ROBIN} sits at left with his light cloak folded over his arm and sword sheathed, and {INNKEEPER} places plain cups on the table. No toast, celebration or drinking action. Middle retains his leather coat and pouch.', core=True),
    P('c', 168, 'talk-and-cups', 'Robin talks about capturing himself while Middle lingers over his drink.',
      'Robin talked at length about plans for catching Robin Hood. Middle kept emptying cups. The man he hoped to capture was sitting right beside him!',
      [s('Now, about the best plan for catching Robin...', 'Robin Hood', w=48)],
      'They lingered long over their cups, Master Middle emptying one after another, while the stranger talked at great length on the best plans for capturing Robin Hood.',
      'Exactly two adults at a table in {BLUE_BOAR}: {ROBIN}, cloak folded beside him and sword sheathed, talks with a knowing expression to {TINKER}, who looks drowsy beside several empty plain cups. No active drinking, celebratory pose or other people.'),
    P('c', 168, 'middle-asleep', 'Middle falls asleep at the table while Robin watches.',
      'At last Middle fell sound asleep, even as he tried to lift a tankard. Now he could not guard his pouch.',
      [t('He is sound asleep.')],
      'In the end the tinker fell sound asleep while in the act of trying to get a tankard to his lips.',
      'Exactly two adults at a table in {BLUE_BOAR}: {TINKER} sleeps sitting safely with his head lowered on his arms, one plain tankard standing beside his hand; {ROBIN} watches from the other side. Middle’s closed pouch is visible at his belt. No fallen body or spill.'),
    P('c', 168, 'stolen-warrant', 'Robin takes the warrant from the sleeping tinker’s pouch.',
      'Robin opened the sleeping man’s pouch, took out the warrant, and read it. Then he put it in his own wallet.',
      [t('So this warrant is for my arrest.')],
      'Then the stranger deftly opened the snoring man’s pouch, took out the warrant, read it, and put it in his own wallet.',
      'Exactly two adults in {BLUE_BOAR}: {TINKER} sleeps at the table in his leather coat while {ROBIN} quietly takes a folded parchment from Middle’s opened belt pouch. No readable writing on the parchment and no display of other stolen items.', core=True),
    P('c', '168-169', 'bill-for-middle', 'Robin tells the innkeeper to charge the whole bill to Middle.',
      'Robin told the host that Middle would pay the whole bill when he woke. The tinker was left in the lurch: left with the trouble.',
      [s('He will pay the whole bill when he wakes.', 'Robin Hood', w=47)],
      'Calling the host to him, he winked at him with a half smile and told him that the tinker would pay the whole bill when he awoke. Thus Middle was left in the lurch.',
      'Exactly three adults in {BLUE_BOAR}: {ROBIN} quietly speaks to {INNKEEPER} near the doorway while {TINKER} remains asleep at his table in the background. Robin gives a small knowing smile; no written bill or visible lettering.'),
    P('c', 169, 'behind-shutter', 'Robin hides behind an outside window shutter to watch Middle wake.',
      'Robin had a <b>whim</b> to stay and see what happened next. He hid outside behind a window shutter and waited for Middle to wake.',
      [t('What will he do when he wakes?')],
      'He had the whim to stay awhile and see what the tinker might do when he awoke. So he hid outside behind a window shutter and waited.',
      '{ROBIN} alone outside the plain wall of the Blue Boar Inn, partly hidden behind one open wooden window shutter. He waits quietly, with his cloak over an arm and sword sheathed. The window has no writing, and no one inside is visible.', vocab=['whim']),
    P('d', 169, 'empty-place', 'Middle wakes and sees that the stranger’s place is empty.',
      'Middle woke with a great yawn. He began speaking to his companion—then saw an empty place. Where was the man who was to pay?',
      [s('Where has he gone?', 'Middle')],
      'He could see no one with him at the table and looked round.',
      '{TINKER} wakes alone at a table in {BLUE_BOAR}, looking in surprise at the empty seat opposite him. Plain cups remain on the table, his staff leans nearby, and he still wears his leather coat.'),
    P('d', '169-170', 'opened-pouch', 'Middle looks in his pouch and cries that he has been robbed.',
      'The host suggested looking in his purse. Middle found his pouch opened and cried that he had been robbed. He angrily said he was on the King’s business.',
      [s('I have been robbed!', 'Middle')],
      '“No, he didn’t!” roared Middle, looking there. “Help! Help! I’ve been robbed!',
      'Exactly two adults in {BLUE_BOAR}: {TINKER} at left peers into his open pouch with a shocked expression; {INNKEEPER} at right watches impatiently. The contents of the pouch are hidden from view. No violence or raised weapons.'),
    P('d', 170, 'list-of-losses', 'Middle counts through his missing possessions while the innkeeper listens.',
      'Middle listed his losses: the warrant, bread, <b>solder</b>, twine, keys, and twelve silver pennies earned that week. His grand list mixed state business with everyday belongings.',
      [s('My warrant—and my crust of bread—and my pennies!', 'Middle', w=48)],
      'Item, one crust of bread. Item, one lump—hic!—of solder. Item, three pieces of twine. Item, six single keys—hic! Item, twelve silver pennies, which I earned this week—hic!—in fair labor.',
      'Exactly two adults in {BLUE_BOAR}: {TINKER} counts on his fingers while complaining to {INNKEEPER}. The tinker’s open empty-looking pouch sits on the table, but no recovered belongings are shown yet. No labels, numbered list or floating objects.', vocab=['solder']),
    P('d', '170-171', 'name-revealed', 'The innkeeper reveals that Middle’s companion was Robin Hood.',
      'The innkeeper named the stranger: Robin Hood! Hadn’t Middle said he might return with Robin himself? Middle finally understood the trick.',
      [s('Your friend Robin Hood was with you.', 'Innkeeper', x=53, sx=75), s('Robin Hood?', 'Middle')],
      '“What? Robin Hood?” gasped Middle, with staring eyes. “Why did you not tell me?”',
      'Exactly two adults in {BLUE_BOAR}: {INNKEEPER} on the right explains calmly, while {TINKER} on the left stares at him in astonishment. Robin is hidden outside and must not appear in this view.', core=True),
    P('d', 171, 'ten-shillings', 'The innkeeper demands payment for both men’s bill.',
      'The host still wanted payment for both men: ten shillings. Middle had no money. The innkeeper would not wait for him to collect it from Robin.',
      [s('The bill is ten shillings.', 'Innkeeper', x=53, sx=75), s('But I have no money!', 'Middle')],
      '“What is the account?” asked Middle, discouraged. “Ten shillings.”',
      'Exactly two adults at a table in {BLUE_BOAR}: {INNKEEPER} on the right holds out an empty hand for payment, while {TINKER} on the left shows his empty palms in discouragement. No coins, written bill or visible numbers.'),
    P('d', '171-172', 'coat-and-tools', 'Middle leaves his tool bag, hammer, and leather coat to settle the bill.',
      'Middle offered his bag and hammer. The host demanded his leather coat too. Furious, Middle left his things and hurried after Robin.',
      [t('I will find him and get my things back.', who='Middle')],
      '“Then take my bag and my good hammer too, and if I find that knave I will soon come back after them.” “Give me your leather coat as well,” said the host.',
      'Exactly two adults in {BLUE_BOAR}: {TINKER}, now in his plain tunic, hands his removed leather coat to {INNKEEPER}. Middle’s tool bag and hand hammer lie on the table with the host. Middle keeps only his crabtree staff for the road; no coat or tools remain on his body.', core=True),
    P('e', 172, 'caught-up', 'Middle catches up with Robin and demands his warrant and money.',
      'Less than half a mile away, Middle spotted Robin walking calmly ahead and shouted for him to stop. Robin turned around with a surprised face. Middle rushed up and demanded his warrant and the money for drink.',
      [s('I want that warrant and the money for drink!', 'Middle', x=51, w=46, sx=75)],
      'Before he had gone half a mile he saw Robin Hood walking calmly a little ahead of him.',
      'Exactly two people on a road beside the greenwood: {ROBIN}, cloak over his arm and sword sheathed, turns at left with a show of surprise as ' + NO_COAT + ' approaches angrily from the right. No inn or other people.'),
    P('e', '172-173', 'first-blows', 'Middle advances with his cudgel while Robin struggles to draw his sword.',
      'Middle rushed in with his <b>cudgel</b>. Robin dodged, trying to draw his sword, but received three thwacks first. Once his blade was out, he drove Middle back.',
      [t('I must get my sword out!')],
      'Robin tried to draw his sword, but could not do it for a moment while he dodged the other’s furious blows. Before he did get it in hand, the tinker had reached him three times with resounding thwacks.',
      'Exactly two people beside a wooded road: ' + NO_COAT + ' advances on the right with his staff raised clear of Robin, while {ROBIN} on the left steps away and begins drawing his light sword. Freeze before contact; no staff touching any body, no injuries. Robin’s light cloak lies out of the way at the road edge.', vocab=['cudgel']),
    P('e', 173, 'steel-and-wood', 'Robin’s steel blade meets Middle’s wooden staff.',
      'The greenwood rang with the <b>fray</b>. Steel clattered against wood. Robin thought his fine sword, a gift from the Queen, could chop the staff to pieces.',
      [t('This fine steel should cut that wood.')],
      'The greenwood rang with the noise of the fray. It was steel against wood, and they made a terrible clattering when they came together. Robin thought at first that he could hack the cudgel to pieces, for his blade was one of finely tempered steel—which the Queen had given him.',
      'Exactly two people beside the wooded road: {ROBIN} at left crosses his shining light steel sword against the wooden staff held by ' + NO_COAT + ' at right. Only the weapons touch; both faces look determined. No injury, sparks or broken weapon.', vocab=['fray']),
    P('e', 173, 'hardened-staff', 'Middle’s specially hardened staff holds against Robin’s blade.',
      'But Middle had fired, hardened, and seasoned the crabtree staff with his craft. It was like a bar of iron. Robin’s sword did not easily break it.',
      [t('That is a very tough stick!')],
      'But the crabtree staff had been fired and hardened and seasoned by the tinker’s arts until it was like a bar of iron—no pleasant neighbor for one’s ribs.',
      'A close view of the strong wooden crabtree staff firmly held in the hands of ' + NO_COAT + ', meeting {ROBIN}’s steel sword safely away from both bodies. The staff remains visibly wood and unbroken, not a metal rod. Include only these two men; no fire or workshop flashback.', core=True),
    P('e', 173, 'long-reach', 'Middle keeps Robin at a distance with his long staff.',
      'Middle’s long reach and long staff gave him an advantage. Robin could not reach his <b>antagonist</b>, or opponent, while the blows made Robin’s sides ache.',
      [t('I cannot get close enough.')],
      'The long reach and long stick got to him when it was impossible for him to touch his antagonist, so his sides began to ache sorely.',
      'Exactly two people beside the wooded road: ' + NO_COAT + ' on the right holds the long staff across the gap between him and {ROBIN} at left. Robin’s shorter sword cannot reach Middle from this distance. Depict spacing and defensive posture only, no strike touching anyone.', vocab=['antagonist']),
    P('e', '173-174', 'three-horn-blasts', 'Robin takes a brief chance to blow three blasts on his horn.',
      'Robin asked Middle to stop for a favor. As the tinker answered, Robin seized the moment. He grasped his horn and blew three familiar blasts.',
      [s('Hold your hand, tinker!', 'Robin Hood')],
      'But as he spoke, Robin found the moment’s grace for which he longed and immediately grasped his horn and blew the three well-known blasts.',
      'Exactly two people beside the wooded road: {ROBIN} on the left raises his small horn to his mouth with one hand, keeping his sword safely lowered in the other. ' + NO_COAT + ' at right pauses with his staff raised but clear of Robin. No musical symbols, text or extra horns.', core=True),
    P('e', 174, 'help-arrives', 'Little John and Will Scarlet arrive, and Middle is held while Robin rests.',
      'Little John and Will Scarlet arrived with a score of yeomen. They seized Middle. Robin sat by the road to catch his breath.',
      [s('What is the matter?', 'Little John', x=53, sx=75)],
      'But Robin was quite able to hold his own and they had not exchanged many strokes when up came Little John and Will Scarlet and a score of yeomen at their heels. Middle was seized instantly, while Robin sat down to breathe.',
      'A close view of exactly four people beside a wooded road: {ROBIN} sits at left catching his breath, sword sheathed; {JOHN} and {WILL} stand on either side of ' + NO_COAT + ' at right, containing him calmly with open hands. Middle’s staff rests safely on the ground. Other yeomen remain outside the crop. No ropes, squeezing or painful restraint.'),
    P('f', 174, 'another-challenge', 'Little John and Will Scarlet offer to fight the tinker too.',
      'Robin joked that Middle had paid the bill on his hide. Little John and Will Scarlet offered to fight the tinker next. Robin would not allow it.',
      [s('Can he do as much for me?', 'Little John'), s('Or me?', 'Will Scarlet', x=53, sx=75)],
      '“That tinker, then,” said Little John, “must be itching for more work. Can he do as much for me?” “Or me,” said Will Scarlet, who, like Little John, was always willing to swing a cudgel.',
      'Exactly four people beside the wooded road: {JOHN} and {WILL} gesture eagerly toward ' + NO_COAT + ', who stands between them without his coat or tools. {ROBIN} sits nearby and raises a hand to stop further fighting. All weapons are safely lowered or sheathed.'),
    P('f', 174, 'good-quarrel', 'Robin admits that Middle had a good reason to be angry.',
      'Robin said he hated to spoil the Queen’s blade on that tough stick. He also admitted Middle had a good quarrel with him: Robin had stolen his warrant.',
      [s('He had a good quarrel with me. I stole his warrant.', 'Robin Hood', w=48)],
      'Besides, he had a good quarrel with me. He had a warrant for my arrest, which I stole from him.',
      'Exactly four people beside the wooded road: seated {ROBIN} speaks candidly with an open hand to {JOHN}, {WILL}, and ' + NO_COAT + '. The listeners’ expressions soften. No fighting, money or magic yet.', core=True),
    P('f', 175, 'returned-belongings', 'Robin returns Middle’s belongings and gives gold in place of the silver pennies.',
      'Middle reminded him of the other losses. Robin returned them, with gold in place of the twelve silver pennies. He joked that the pennies had turned to gold “by magic.”',
      [s('Here are your things again—and gold for silver!', 'Robin Hood', w=47)],
      'Here they are again and the twelve silver pennies are turned by magic into gold.',
      'Exactly two people beside the wooded road: {ROBIN} hands a small pouch of ordinary gold-colored coins and Middle’s recovered small belongings to ' + NO_COAT + '. The goods include a bread crust, a small dull lump of solder, short pieces of twine and plain keys, grouped naturally rather than in a labeled display. No glow, spell, transformation, floating object or silver-to-gold animation.', core=True),
    P('f', 175, 'offered-hand', 'Middle gladly takes Robin’s offered hand.',
      'Robin offered his hand too. Middle gladly accepted. Now, he said, he could get his leather coat and tools back from the host.',
      [s('I take your hand gladly!', 'Middle', x=53, sx=75)],
      '“I take it gladly, with the pennies!” cried Middle. “And so shall I have my leather coat and tools presently from that sly host.',
      'Exactly two people beside the wooded road: {ROBIN} at left and ' + NO_COAT + ' at right shake hands warmly. Middle holds the returned pouch in his other hand, but still has no leather coat or tool bag; their retrieval has not been shown.'),
    P('f', 175, 'useful-tinker', 'Middle offers to mend the band’s swords, pots, and pans.',
      'Middle asked to join the band and promised honest service. He could mend and grind swords, repair pots and pans, and fight when needed. Would they take a tinker?',
      [s('Do you want a tinker?', 'Middle', x=53, sx=75)],
      'If you and your men here will take me, I swear I’ll serve you honestly. Do you want a tinker? Verily you must! Who else can mend and grind your swords and fight, too, when need be? And mend your pots and mend your pans!',
      'Exactly four people beside the wooded road: ' + NO_COAT + ' explains his useful skills to {ROBIN}, {JOHN}, and {WILL}. Middle uses his hands to gesture but has no new tools or workshop equipment; the others listen with friendly interest.', vocab=['recruit']),
    P('f', '175-176', 'oath-and-welcome', 'The outlaws welcome Middle, who takes an oath of loyalty.',
      'Will Scarlet welcomed the idea. The outlaws shook Middle’s hand, and he took an <b>oath of loyalty</b>. The man sent to capture Robin had joined his band!',
      [s('He will be a good recruit!', 'Will Scarlet', x=53, sx=75)],
      'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.',
      'Exactly four people beside the wooded road: {ROBIN}, {JOHN}, and {WILL} warmly welcome ' + NO_COAT + '. Will Scarlet shakes Middle’s hand while Robin and Little John smile. Middle still has no coat or tool bag; no later trip to the inn is invented. All weapons remain lowered or sheathed.', vocab=['oath', 'loyalty'], core=True),
]

A = 'Meaning written for this comic from the Reader’s context.'
TG = 'Teacher’s Guide, Vocabulary List 2 (Judy Gardner, 2003); word occurs in this chapter. Meaning written for this comic.'
V = {
    'tinker': {'w': 'tinker', 'd': 'Someone who repaired metal household utensils.', 'src': 'Reader sidebar, p. 163.'},
    'braggart': {'w': 'braggart', 'd': 'A person who boasts about what they can do.', 'src': A},
    'warrant': {'w': 'warrant', 'd': 'An official document giving authority to do something, such as make an arrest.', 'src': A},
    'commission': {'w': 'commission', 'd': 'A task or duty officially given to someone.', 'src': A},
    'reckoning': {'w': 'reckoning', 'd': 'A bill showing what must be paid.', 'src': A},
    'whim': {'w': 'whim', 'd': 'A sudden wish to do something.', 'src': TG},
    'solder': {'w': 'solder', 'd': 'A mixture of tin and lead that is melted to bond two pieces of metal together.', 'src': 'Reader sidebar, p. 170.'},
    'cudgel': {'w': 'cudgel', 'd': 'A stout stick used as a club.', 'src': A},
    'fray': {'w': 'fray', 'd': 'A noisy fight.', 'src': TG},
    'antagonist': {'w': 'antagonist', 'd': 'An opponent; someone fighting against another person.', 'src': TG},
    'recruit': {'w': 'recruit', 'd': 'A new member of a group.', 'src': A},
    'oath': {'w': 'oath', 'd': 'A serious promise.', 'src': A},
    'loyalty': {'w': 'loyalty', 'd': 'Faithfulness to a person or group.', 'src': A},
}

def Q(id, sec, q, o, a, why, evidence):
    out = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=evidence)
    if sec:
        out['sec'] = sec
    return out

mc = [
    Q('mc-1', 'a', 'How long are Robin and his men left unharmed after leaving London?',
      ['Forty days', 'Until the next sunrise', 'All winter', 'For the rest of their lives'], 0,
      'For forty days, no hand was raised against them (p. 161).',
      'Robin Hood and his men were allowed to depart from London—the parting bringing keen sorrow to Marian—and for forty days no hand was raised against them.'),
    Q('mc-2', 'a', 'What earlier action made the Sheriff’s daughter hate Robin?',
      ['He broke her window', 'He refused to bestow the golden arrow upon her', 'He took her new gown', 'He hid her horse'], 1,
      'He refused to give her the golden arrow and shamed her before the people (p. 162).',
      'Now the Sheriff’s daughter had hated Robin Hood bitterly ever since the day he refused to bestow the golden arrow upon her and so shamed her before all the people.'),
    Q('mc-3', None, 'What trade does Middle follow?',
      ['He is a cattle driver', 'He is a minstrel', 'He is a tinker', 'He is a bishop'], 2,
      'Middle says he is a tinker by trade and comes from near Banbury (p. 165).',
      'I am a tinker by trade, Middle by name, and come from over near Banbury.'),
    Q('mc-4', 'b', 'What does Middle boast that his warrant carries?',
      ['The Queen’s ring', 'A drawing of the forest', 'A list of his tools', 'The King’s own seal'], 3,
      'He says the Sheriff’s warrant is sealed with the King’s own seal (p. 166).',
      'I have a warrant from the Sheriff, sealed with the King’s own seal, to take him where I can, and if you can tell me where he is, I will make a man of you.'),
    Q('mc-5', 'b', 'What does Middle say when the stranger wants to see the warrant?',
      ['I trust none with it.', 'Please keep it for me.', 'I left it in London.', 'The Sheriff lost it.'], 0,
      'Middle says he trusts none with it and refuses to show it (p. 166).',
      'I trust none with it.'),
    Q('mc-6', None, 'Where does Middle say he comes from?',
      ['Near London', 'Over near Banbury', 'Finsbury Field', 'Plympton Church'], 1,
      'Middle says he comes from over near Banbury (p. 165).',
      'I am a tinker by trade, Middle by name, and come from over near Banbury.'),
    Q('mc-7', 'c', 'Why does Middle choose wine?',
      ['It is the cheapest drink', 'The innkeeper orders him to', 'It is expensive and the other man invited him', 'He needs it for mending pots'], 2,
      'The book says he chooses it because it is expensive and the other man invited him (p. 168).',
      'Nonetheless, the tinker asked for it, since it was expensive and the other man had invited him to drink.'),
    Q('mc-8', 'c', 'What happens to Middle while he tries to lift his tankard?',
      ['He draws a sword', 'He finds the warrant', 'He leaves the inn', 'He falls sound asleep'], 3,
      'He falls sound asleep while trying to get the tankard to his lips (p. 168).',
      'In the end the tinker fell sound asleep while in the act of trying to get a tankard to his lips.'),
    Q('mc-9', None, 'What does Robin take from the sleeping tinker’s pouch and put in his own wallet?',
      ['The warrant', 'The leather coat', 'The hammer', 'The staff'], 0,
      'He opens the pouch, takes out the warrant, reads it, and puts it in his own wallet (p. 168).',
      'Then the stranger deftly opened the snoring man’s pouch, took out the warrant, read it, and put it in his own wallet.'),
    Q('mc-10', 'd', 'Where does Robin hide to watch Middle wake?',
      ['Under the kitchen table', 'Outside behind a window shutter', 'At the Sheriff’s gate', 'Inside a barrel'], 1,
      'Robin hides outside behind a window shutter and waits (p. 169).',
      'So he hid outside behind a window shutter and waited.'),
    Q('mc-11', 'd', 'What does the host demand as well as Middle’s bag and hammer?',
      ['His crabtree staff', 'His boots', 'His leather coat', 'His horse'], 2,
      'The host says to give him the leather coat as well (p. 171).',
      '“Give me your leather coat as well,” said the host.'),
    Q('mc-12', None, 'Who tells Middle the stranger was Robin Hood?',
      ['The Sheriff’s daughter', 'Little John', 'Will Scarlet', 'The host'], 3,
      'The host speaks of Middle’s friend Robin Hood, who was just with him (p. 170).',
      '“Enough of your ‘items’!” said the host. “I marvel greatly to hear you speak in such fashion of your friend Robin Hood.'),
    Q('mc-13', 'e', 'Who gave Robin his finely tempered steel blade?',
      ['The Queen', 'The innkeeper', 'The tinker', 'The Sheriff’s daughter'], 0,
      'The Queen had given Robin the finely tempered steel blade (p. 173).',
      'Robin thought at first that he could hack the cudgel to pieces, for his blade was one of finely tempered steel—which the Queen had given him.'),
    Q('mc-14', 'e', 'Why is Middle’s staff so tough?',
      ['It is covered with gold', 'It has been fired, hardened, and seasoned by the tinker’s arts', 'It is the Queen’s steel blade', 'It was made by the Sheriff'], 1,
      'The tinker had fired, hardened, and seasoned the crabtree staff until it was like iron (p. 173).',
      'But the crabtree staff had been fired and hardened and seasoned by the tinker’s arts until it was like a bar of iron—no pleasant neighbor for one’s ribs.'),
    Q('mc-15', None, 'What does Robin do when he finds a moment’s grace?',
      ['Counts his pennies', 'Runs back to London', 'Grasps his horn and blows three well-known blasts', 'Hands over his sword'], 2,
      'He grasps his horn and blows the three well-known blasts (pp. 173–174).',
      'But as he spoke, Robin found the moment’s grace for which he longed and immediately grasped his horn and blew the three well-known blasts.'),
    Q('mc-16', 'f', 'What good reason does Robin admit Middle has for quarreling with him?',
      ['Robin spoiled all his pans', 'Robin broke his staff', 'Robin sent him to London', 'Robin stole his warrant for the arrest'], 3,
      'Robin says Middle has a good quarrel because Robin stole his warrant for the arrest (p. 174).',
      'Besides, he had a good quarrel with me. He had a warrant for my arrest, which I stole from him.'),
    Q('mc-17', 'f', 'What does Robin give in place of the twelve silver pennies?',
      ['Gold', 'A feather', 'A horse', 'A new pot'], 0,
      'Robin returns the losses with gold in place of the twelve silver pennies (p. 175).',
      'Here they are again and the twelve silver pennies are turned by magic into gold.'),
    Q('mc-18', None, 'What does Middle ask the outlaws to do at the end?',
      ['Arrest the Sheriff’s daughter', 'Take him as a tinker who will serve honestly', 'Pay the King a reward', 'Send him back to Banbury'], 1,
      'Middle said he would serve them honestly if they took him (p. 175).',
      'If you and your men here will take me, I swear I’ll serve you honestly. Do you want a tinker?'),
]

def F(id, sec, statement, answer, why, evidence):
    meta = dict(id=id, evidence=evidence)
    if sec:
        meta['sec'] = sec
    return [statement, answer, why, meta]

tf = [
    F('tf-1', 'a', 'The Sheriff’s daughter wants to meet Robin’s tricks with tricks of her own.', True,
      'True. She says they must meet his tricks with tricks of their own (p. 162).',
      'We must meet his tricks with tricks of our own.'),
    F('tf-2', None, 'The Sheriff easily finds the outlaws’ chief hiding-place.', False,
      'Fib. His men could not find their chief hiding-place (p. 162).',
      'But he never saw the shadow of an outlaw, for Robin’s men lay close, and the Sheriff’s men could not find their chief hiding-place.'),
    F('tf-3', 'b', 'The young stranger carries his cloak over his arm because of the heat.', True,
      'True. He carries his light cloak over his arm because of the heat (p. 165).',
      'The young man carried his light cloak over his arm because of the heat, and was unarmed save for a light sword at his side.'),
    F('tf-4', None, 'Middle gladly gives the stranger his warrant to inspect.', False,
      'Fib. Middle refuses and says he trusts none with it (p. 166).',
      '“That I will not,” replied the tinker. “I trust none with it.'),
    F('tf-5', 'c', 'Robin says the tinker will pay the whole bill when he wakes.', True,
      'True. Robin tells the host that the tinker will pay the whole bill (pp. 168–169).',
      'Calling the host to him, he winked at him with a half smile and told him that the tinker would pay the whole bill when he awoke.'),
    F('tf-6', 'd', 'Middle pays the bill with a bag of gold that he has kept hidden.', False,
      'Fib. He has no money and left his bag, hammer, and leather coat (pp. 171–172).',
      '“Then take my bag and my good hammer too, and if I find that knave I will soon come back after them.” “Give me your leather coat as well,” said the host.'),
    F('tf-7', 'e', 'The fight is steel against wood.', True,
      'True. Robin has a steel blade and Middle has a hardened wooden staff (p. 173).',
      'It was steel against wood, and they made a terrible clattering when they came together.'),
    F('tf-8', None, 'The Queen gave Middle his crabtree staff.', False,
      'Fib. The Queen gave Robin his steel blade (p. 173).',
      'Robin thought at first that he could hack the cudgel to pieces, for his blade was one of finely tempered steel—which the Queen had given him.'),
    F('tf-9', 'f', 'Robin admits he stole Middle’s warrant.', True,
      'True. Robin says he stole the warrant for his arrest (p. 174).',
      'He had a warrant for my arrest, which I stole from him.'),
    F('tf-10', None, 'Middle takes an oath of loyalty and never thinks more of the Sheriff’s daughter.', True,
      'True. He took the oath of loyalty amid good fellowship with the outlaws (p. 176).',
      'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.'),
]

order = {'title': 'Put it in order', 'prompt': 'Follow Middle from his commission to his new companions.', 'steps': [
    {'id': 'o1', 'text': 'The Sheriff’s daughter gives Middle the warrant.',
     'evidence': 'Then here is a warrant made out this morning by the Sheriff himself.'},
    {'id': 'o2', 'text': 'Middle meets the young stranger on the road.', 'after': 'o1',
     'evidence': 'He had not gone a quarter of a mile when he met a young man with curling brown hair and merry eyes.'},
    {'id': 'o3', 'text': 'The tinker falls sound asleep at the inn.', 'after': 'o2',
     'evidence': 'In the end the tinker fell sound asleep while in the act of trying to get a tankard to his lips.'},
    {'id': 'o4', 'text': 'Robin takes the warrant from the pouch.', 'after': 'o3',
     'evidence': 'Then the stranger deftly opened the snoring man’s pouch, took out the warrant, read it, and put it in his own wallet.'},
    {'id': 'o5', 'text': 'Middle leaves the Blue Boar in a black mood.', 'after': 'o4',
     'evidence': 'Middle thought this was good advice, so he left the Blue Boar in a black mood.'},
    {'id': 'o6', 'text': 'Robin blows the three well-known blasts.', 'after': 'o5',
     'evidence': 'But as he spoke, Robin found the moment’s grace for which he longed and immediately grasped his horn and blew the three well-known blasts.'},
    {'id': 'o7', 'text': 'Middle takes an oath of loyalty.', 'after': 'o6',
     'evidence': 'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.'},
]}
cause = [
    {'id': 'c1', 'cause': 'Thoughts of his bravery spurred Middle on.', 'effect': 'He left town and proceeded towards Barnesdale.',
     'evidence': 'Spurred on by thoughts of his bravery, he left the town and proceeded towards Barnesdale.'},
    {'id': 'c2', 'cause': 'The wine was expensive and the other man had invited him.', 'effect': 'The tinker asked for it.', 'effectFirst': True,
     'evidence': 'Nonetheless, the tinker asked for it, since it was expensive and the other man had invited him to drink.'},
    {'id': 'c3', 'cause': 'Robin had a whim to see what the tinker might do when he awoke.', 'effect': 'He hid outside behind a window shutter and waited.',
     'evidence': 'He had the whim to stay awhile and see what the tinker might do when he awoke. So he hid outside behind a window shutter and waited.'},
]
bookQuotes = [
    {'id': 'quote-robin', 'quote': 'Would not this tinker be a good recruit?', 'who': 'Robin Hood', 'pg': 175,
     'options': ['Robin Hood', 'Middle', 'Little John', 'Will Scarlet'],
     'attribution': '“What do say you, fellows?” asked Robin. “Would not this tinker be a good recruit?”'},
    {'id': 'quote-middle', 'quote': 'I take it gladly, with the pennies!', 'who': 'Middle', 'pg': 175,
     'options': ['Robin Hood', 'Middle', 'Little John', 'Will Scarlet'],
     'attribution': '“I take it gladly, with the pennies!” cried Middle.'},
    {'id': 'quote-will', 'quote': 'That he would', 'who': 'Will Scarlet', 'pg': 175,
     'options': ['Robin Hood', 'Middle', 'Little John', 'Will Scarlet'],
     'attribution': '“That he would,” answered Will Scarlet, clapping the new man on the back.'},
]
deep = [
    {'id': 'deep-why', 'level': 'why', 'q': 'Why is Middle’s wooden staff harder for Robin to defeat than Robin expects?',
     'premises': [{'text': 'Robin thought his finely tempered steel blade could hack the cudgel to pieces.', 'pg': 173},
                  {'text': 'The staff had been fired, hardened, and seasoned by the tinker’s arts until it was like a bar of iron.', 'pg': 173},
                  {'text': 'The long reach and long stick reached Robin when he could not touch his antagonist.', 'pg': 173}],
     'starter': 'Robin expects... But Middle’s staff...',
     'look': [{'point': 'You explained how the tinker’s craft made the staff tough.', 'pg': 173},
              {'point': 'You also considered the long reach and long stick.', 'pg': 173}],
     'talk': 'What does this scene show about Middle’s skill as well as his strength?'},
    {'id': 'deep-compare', 'level': 'compare', 'q': 'Irony of situation refers to a situation in which the opposite of what is expected occurs. Explain one example of irony of situation from this chapter.',
     'source': 'Teacher’s Guide, Chapter 13, Questions for Further Discussion 1; copied word for word.',
     'premises': [{'text': 'Middle had a warrant to capture Robin Hood.', 'pg': 166},
                  {'text': 'Robin took the warrant while Middle was sound asleep.', 'pg': 168},
                  {'text': 'Middle took the oath of loyalty with the outlaws.', 'pg': 176}],
     'starter': 'Middle expects... The opposite happens when...',
     'look': [{'point': 'You named what someone expected and compared it with what happened.', 'pg': '166-176'},
              {'point': 'You used a specific example, such as the search for Robin ending in joining his band.', 'pg': '166-176'}],
     'talk': 'How does the innkeeper’s reply about Middle returning with Robin add to the irony?'},
    {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What might happen if Robin lets Little John and Will Scarlet fight Middle instead of stopping them?',
     'premises': [{'text': 'Little John and Will Scarlet offered to fight the tinker.', 'pg': 174},
                  {'text': 'Robin said Middle had a good quarrel because Robin stole his warrant.', 'pg': 174},
                  {'text': 'Middle took Robin’s hand and asked to serve him honestly.', 'pg': 175}],
     'starter': 'If the fighting continues, Middle might...',
     'look': [{'point': 'You predicted how Middle might feel after more fighting.', 'pg': 174},
              {'point': 'You explained how his choice about joining the band might change. This is your prediction.', 'pg': 175}],
     'talk': 'Which of Robin’s actions helps turn this quarrel into friendship?'},
    {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin sometimes robs or steals from others and is sometimes surprisingly generous, as he is in this story. Can you figure out what rules seem to govern his behavior?',
     'source': 'Teacher’s Guide, Chapter 13, Questions for Further Discussion 2; copied word for word.',
     'premises': [{'text': 'Robin took Middle’s warrant and left him to pay the whole bill.', 'pg': '168-169'},
                  {'text': 'Robin said that Middle had a good quarrel because he stole the warrant.', 'pg': 174},
                  {'text': 'Robin returned Middle’s losses with gold in place of the silver pennies and offered his hand.', 'pg': 175}],
     'starter': 'One rule Robin seems to follow is... I think this because...',
     'look': [{'point': 'You supported your idea with both his theft and his later generosity.', 'pg': '168-175'},
              {'point': 'You treated your rule as an interpretation, not a rule the narrator directly states.', 'pg': '174-175'}],
     'talk': 'Does returning more than he took make the earlier theft fair? Give reasons for your view.'},
]

fill = {'title': 'Fill in the blanks', 'intro': 'Use each Reader word in its exact sentence. One word in each bank will not be used.', 'banks': [
    {'id': 'inn', 'title': 'The tinker’s errand', 'note': 'These are exact Reader sentences.', 'extra': ['crown'], 'items': [
        {'id': 'fill-word', 'src': 'book', 'pg': 161, 'a': ['word'], 's': 'King Harry kept his ___.'},
        {'id': 'fill-trade', 'src': 'book', 'pg': 165, 'a': ['trade'], 's': 'I am a tinker by ___, Middle by name, and come from over near Banbury.'},
        {'id': 'fill-warrant', 'src': 'book', 'pg': 166, 'a': ['warrant'], 's': 'I have a ___ from the Sheriff, sealed with the King’s own seal, to take him where I can, and if you can tell me where he is, I will make a man of you.'},
        {'id': 'fill-whim', 'src': 'book', 'pg': 169, 'a': ['whim'], 's': 'He had the ___ to stay awhile and see what the tinker might do when he awoke.'},
        {'id': 'fill-shutter', 'src': 'book', 'pg': 169, 'a': ['shutter'], 's': 'So he hid outside behind a window ___ and waited.'},
    ]},
    {'id': 'fight', 'title': 'A quarrel and a new friend', 'note': 'These are exact Reader sentences.', 'extra': ['arrow'], 'items': [
        {'id': 'fill-coat', 'src': 'book', 'pg': 171, 'a': ['coat'], 's': '“Give me your leather ___ as well,” said the host.'},
        {'id': 'fill-fray', 'src': 'book', 'pg': 173, 'a': ['fray'], 's': 'The greenwood rang with the noise of the ___.'},
        {'id': 'fill-antagonist', 'src': 'book', 'pg': 173, 'a': ['antagonist'], 's': 'The long reach and long stick got to him when it was impossible for him to touch his ___, so his sides began to ache sorely.'},
        {'id': 'fill-gold', 'src': 'book', 'pg': 175, 'a': ['gold'], 's': 'Here they are again and the twelve silver pennies are turned by magic into ___.'},
        {'id': 'fill-loyalty', 'src': 'book', 'pg': 176, 'a': ['loyalty'], 's': 'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of ___ and never thought more of the Sheriff’s daughter.'},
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
      'intro': 'All ten questions come word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide gives no answers, so these sample answers were written for this comic. Its two Questions for Further Discussion appear word for word in Think deep. Support your answer with facts from the Reader; an opinion can have more than one good answer.',
      'items': [
    QQ('qa-1', 1, 'Does the King keep his word to the Queen about the outlaws?',
       'Yes. Robin and his men were allowed to depart from London, and no hand was raised against them for forty days. After that time, the King sent word to the Sheriff to capture them without further delay.',
       [('For forty days no hand was raised against the outlaws', 161), ('After that time, the King sent word to the Sheriff to capture them', 161)]),
    QQ('qa-2', 2, 'Why does the Sheriff’s daughter hate Robin Hood?',
       'Robin had refused to give her the golden arrow and shamed her before all the people. His tricks on her father did not lessen her hatred. She wanted the Sheriff to catch him.',
       [('Robin refused to bestow the golden arrow on her', 162), ('His public refusal and his tricks on her father made her hate him', 162)]),
    QQ('qa-3', 3, 'Who is Middle and what does he brag he can do?',
       'Middle is a tinker, a man who repairs metal household utensils. He is also a gossip and braggart. He boasted about catching Robin Hood and vowed to crack Robin’s ribs with his staff, even if every outlaw in Sherwood surrounded him.',
       [('Middle repairs pots and pans and is a gossip and braggart', 163), ('He boasted about catching Robin and vowed to use his staff against him', '163-164')]),
    QQ('qa-4', 4, 'What boast does the tinker make to the stranger with the curling brown hair?',
       'Middle says he is especially commissioned to seek Robin Hood. He has the Sheriff’s warrant, sealed with the King’s own seal. He says he will make a man of the stranger if the stranger can tell him where Robin is.',
       [('He boasts about being especially commissioned to seek Robin', 166), ('His warrant is sealed with the King’s seal; he says he will reward the stranger for help', 166)]),
    QQ('qa-5', 5, 'Why does the tinker ask for wine? Why is drinking wine not a good idea?',
       'Middle asked for wine because it was expensive and the other man had invited him to drink. The book says it was not the most cooling drink or the clearest-headed choice. He emptied one cup after another and fell sound asleep, so Robin could take his warrant.',
       [('He chooses expensive wine because the other man invited him', 168), ('Wine is not the most cooling or clearest-headed choice', 168), ('Middle emptied one cup after another and fell asleep; Robin took the warrant', 168)], core=True),
    QQ('qa-6', 6, 'What does the stranger do after the tinker falls asleep?',
       'Robin opened Middle’s pouch, took out the warrant, read it, and put it in his own wallet. He told the host that Middle would pay the whole bill. Then he hid outside behind a window shutter to see what Middle would do when he awoke.',
       [('Robin took and read the warrant, then put it in his wallet', 168), ('He left the whole bill to Middle', '168-169'), ('He hid behind a window shutter to see what happened', 169)], core=True),
    QQ('qa-7', 7, 'How does the tinker have to pay his bill after Robin has taken all of his money?',
       'The host wanted ten shillings for both men’s bill. Middle said to take his bag and good hammer, and the host said to give him the leather coat as well. Middle left his things at the inn, then left the Blue Boar in a black mood.',
       [('The bill is ten shillings', 171), ('Middle left his bag, hammer, and leather coat', '171-172')]),
    QQ('qa-8', 8, 'Why doesn’t Robin allow his men to fight the tinker?',
       'Robin says the tinker had a good quarrel with him because Robin stole the warrant for his arrest. He also says he hated to spoil the Queen’s blade on Middle’s tough stick.',
       [('Middle had a good quarrel because Robin stole his warrant', 174), ('Robin also said he hated to spoil the Queen’s blade', 174)], core=True),
    QQ('qa-9', 9, 'What does Robin Hood give the tinker at the end of the story? Why do you suppose he does this?',
       'Robin returned Middle’s losses, with gold in place of the twelve silver pennies, and said, “Here also, if you will, is my hand.” I think he wanted good fellowship after his trick. The book shows these generous actions, but it does not state a reason for them.',
       [('Robin returns the losses and gives gold in place of silver', 175), ('Middle took Robin’s hand gladly', 175), ('You said why you think he gave gold and his hand', 175)],
       note='The reason for the gift is your interpretation. Robin’s “magic” line describes his playful words; the lesson does not claim a supernatural event.'),
    QQ('qa-10', 10, 'What does the tinker ask at the end of the chapter?',
       'Middle asked Robin and his men to take him into their band and said he would serve honestly. He said he could mend and grind swords, fight when needed, and mend pots and pans. The outlaws shook him by the hand, and he took the oath of loyalty.',
       [('Middle asked the band to take him and said he would serve honestly', 175), ('He can mend swords, pots, and pans as well as fight', 175), ('The outlaws shook his hand and he took the oath of loyalty', 176)], core=True),
]}

QAE = {
    'qa-1': [[161, 'Robin Hood and his men were allowed to depart from London—the parting bringing keen sorrow to Marian—and for forty days no hand was raised against them.'],
             [161, 'But at the end of that time the King sent word to the Sheriff at Nottingham that he must capture the outlaws without further delay if he valued his office.']],
    'qa-2': [[162, 'Now the Sheriff’s daughter had hated Robin Hood bitterly ever since the day he refused to bestow the golden arrow upon her and so shamed her before all the people.'],
             [162, 'His tricks, also, upon her father did not lessen her hatred, and so she sought ways for the Sheriff to catch the outlaw.']],
    'qa-3': [[163, 'Now on that same day, while the Sheriff’s daughter was racking her brains for a scheme, a tinker named Middle, a great gossip and braggart, came to the Mansion House.'],
             [163, 'And as he pounded away upon some pots and pans in the kitchen, he talked loudly about what he would do if he once came within reach of Robin Hood.'],
             [163, '“I am minded to try your skill at outlaw catching,” she said, “and will add generously to the stated reward if you succeed. Do you wish to make good your boasts?”'],
             [164, 'He swung his crabtree staff recklessly in his glee and vowed he’d crack the ribs of Robin Hood with it even if he was surrounded by every outlaw in Sherwood Forest.']],
    'qa-4': [[166, '“All I have to tell,” said the other, “is that I am especially commissioned”—he felt mightily proud of these words—“especially commissioned to seek the outlaw they call Robin Hood.”'],
             [166, 'I have a warrant from the Sheriff, sealed with the King’s own seal, to take him where I can, and if you can tell me where he is, I will make a man of you.']],
    'qa-5': [[168, 'Wine was not the most cooling drink in the cellars nor the clearest-headed.'],
             [168, 'Nonetheless, the tinker asked for it, since it was expensive and the other man had invited him to drink.'],
             [168, 'They lingered long over their cups, Master Middle emptying one after another, while the stranger talked at great length on the best plans for capturing Robin Hood.'],
             [168, 'In the end the tinker fell sound asleep while in the act of trying to get a tankard to his lips.'],
             [168, 'Then the stranger deftly opened the snoring man’s pouch, took out the warrant, read it, and put it in his own wallet.']],
    'qa-6': [[168, 'Then the stranger deftly opened the snoring man’s pouch, took out the warrant, read it, and put it in his own wallet.'],
             [168, 'Calling the host to him, he winked at him with a half smile and told him that the tinker would pay the whole bill when he awoke.'],
             [169, 'He had the whim to stay awhile and see what the tinker might do when he awoke. So he hid outside behind a window shutter and waited.']],
    'qa-7': [[171, '“What is the account?” asked Middle, discouraged. “Ten shillings.”'],
             [171, '“Then take my bag and my good hammer too, and if I find that knave I will soon come back after them.”'],
             [171, '“Give me your leather coat as well,” said the host.'],
             [172, '“You are wasting your breath and my time,” retorted the landlord. “Give me your things and get gone after your man speedily.” Middle thought this was good advice, so he left the Blue Boar in a black mood.']],
    'qa-8': [[174, 'but I hated to spoil the Queen’s blade upon his tough stick.'],
             [174, 'Besides, he had a good quarrel with me. He had a warrant for my arrest, which I stole from him.']],
    'qa-9': [[175, 'Here they are again and the twelve silver pennies are turned by magic into gold. Here also, if you will, is my hand.'],
             [175, '“I take it gladly, with the pennies!” cried Middle.']],
    'qa-10': [[175, 'If you and your men here will take me, I swear I’ll serve you honestly. Do you want a tinker? Verily you must! Who else can mend and grind your swords and fight, too, when need be? And mend your pots and mend your pans!'],
              [176, 'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.']],
}
KEYS = {
    'source': 'Teacher’s Guide to the Core Classics Edition of Robin Hood (Judy Gardner, 2003), Chapter 13 study questions and Vocabulary List 2 (PDF p. 46). Fray, antagonist, and whim occur in this chapter. Definitions are authored. No official exercise is used: all fill-ins are exact Reader sentences. The official List II key is present in tg.txt (PDF p. 60) but supplies no key for the chapter study questions. All Q&A models are samples; Boss and Fact-or-Fib answers are practice with Reader evidence.',
    'answers': {}, 'vocab': ['fray', 'antagonist', 'whim'],
}
EXCEPTIONS = '''# Authored definitions, each checked against the Reader context; no factual evidence waived.
vocab|braggart|Child-level definition; Reader p. 163 calls Middle a braggart and describes his loud boasts.
vocab|warrant|Child-level definition; Reader p. 166 says the Sheriff’s warrant permits Middle to take Robin where he can.
vocab|commission|Child-level definition; Reader pp. 163–164 describes the task given to Middle by the Sheriff’s daughter.
vocab|reckoning|Child-level definition; Reader pp. 165 and 169 uses reckoning for the inn bill.
vocab|whim|TG List 2 word; Reader p. 169 says Robin has the whim to stay and watch. Definition authored for this comic.
vocab|cudgel|Child-level definition; Reader pp. 172–173 calls Middle’s wooden staff a cudgel.
vocab|fray|TG List 2 word; Reader p. 173 uses fray for the noisy fight between Robin and Middle. Definition authored for this comic.
vocab|antagonist|TG List 2 word; Reader p. 173 calls Middle Robin’s antagonist during their fight. Definition authored for this comic.
vocab|recruit|Child-level definition; Reader p. 175 asks whether Middle would be a good recruit for the band.
vocab|oath|Child-level definition; Reader p. 176 says Middle takes the oath of loyalty.
vocab|loyalty|Child-level definition; Reader pp. 175–176 gives Middle’s promise of honest service and his oath.
neg|mc-1|The evidence’s no hand was raised against them states the protected condition; the answer gives the forty-day duration.
neg|mc-14|The evidence’s no pleasant neighbor describes the stick’s painful effect, not how the stick was hardened.
'''
data = {
    'meta': {'standard': 2, 'pages': '161 to 176'}, 'sections': sections, 'panels': panels,
    'vocab': V, 'cards': list(V), 'matchWords': True,
    'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 13?', 'items': mc},
    'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Choose fact or fib, then check the Reader’s evidence.', 'items': tf},
    'order': order, 'cause': cause, 'comicSays': {'panels': [7, 11, 14, 17, 25, 35, 39], 'alias': {'The stranger': 'Robin Hood'}},
    'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
    'badge': {'name': 'Twists and Tricks Reader'},
}
layout_path = HERE / 'layout-fixes.json'
if layout_path.exists():
    layout = json.loads(layout_path.read_text())
    for panel in data['panels']:
        for index, placement in layout.get(Path(panel['img']).stem, {}).items():
            assert set(placement) <= {'x', 'y', 'w', 'sx', 'notail'}
            panel['bubbles'][int(index)].update(placement)
CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
(HERE / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in SCENES))
(HERE / 'qa-evidence.json').write_text(json.dumps(QAE, ensure_ascii=False, indent=1) + '\n')
(HERE / 'keys.json').write_text(json.dumps(KEYS, ensure_ascii=False, indent=1) + '\n')
(HERE / 'align-exceptions.txt').write_text(EXCEPTIONS)
counts = Counter(p['sec'] for p in panels)
plan = '# Chapter 13 panel plan\n\nHow Robin Hood Was Sought by a Tinker; printed pp. 161–176 / PDF pp. 175–190.\n\n'
plan += '| Section | Panels | Count | Reader pages |\n|---|---|---|---|\n'
for sec, title in sections.items():
    group = [p for p in panels if p['sec'] == sec]
    plan += f'| {title} | {group[0]["n"]}–{group[-1]["n"]} | {len(group)} | {group[0]["pg"]} to {group[-1]["pg"]} |\n'
plan += f'\nTotal: **{len(panels)} panels**, **{sum(bool(p.get("core")) for p in panels)} Quick-path panels**. '
plan += '18 Boss questions, 10 Fact or Fib, 10 exact Reader fill-ins, all 10 TG study questions (4 core), and 4 Think deep including both exact TG further-discussion questions. Three checkpoint items per section.\n\n'
plan += 'Images keep adult inn drinking as a story fact without celebratory drinking poses. Theft is shown plainly, without teaching a technique. Fight scenes show spacing or crossed weapons without bodily contact or injury. Middle’s leather coat, bag and tools stay with the innkeeper after panel 27; their later retrieval is not invented. Robin’s gold-for-silver joke is not shown as magic. Only the parent generates pictures after content review.\n'
(HERE / 'PANEL-PLAN.md').write_text(plan)
print(f'Wrote Ch13: {len(panels)} panels, {sum(bool(p.get("core")) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fib, 10 fill-ins, {len(qa["items"])} Q&A, {len(deep)} deep; sections {dict(counts)}.')
