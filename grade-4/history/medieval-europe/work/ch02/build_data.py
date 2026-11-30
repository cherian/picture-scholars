"""Build Chapter 2's source-grounded lesson data; picture generation is separate."""
from pathlib import Path
import base64
import io
import json
import re
from PIL import Image, ImageDraw

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch02-the-not-so-dark-ages'
CH.mkdir(exist_ok=True)
(W / 'assets').mkdir(exist_ok=True)

SUFFIX = ' Keep all faces and action below the upper quarter, with sky or the same room continuing naturally to every edge. No frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
panels, scenes = [], []


def p(sec, slug, pg, cap, book, scene, bubble, vocab=(), core=False, mapkey=None):
    n = len(panels) + 1
    img = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=img + ('.svg' if mapkey else '.webp'),
               alt=cap, caption=cap, book=book,
               bubbles=[dict(who='Guide', kind='speech', text=bubble,
                             x=6, y=5, w=88, notail=True)], vocab=list(vocab))
    if core:
        row['core'] = True
    if mapkey:
        row['map'] = mapkey
    else:
        scenes.append((img, scene + SUFFIX))
    panels.append(row)


# A. Life as Usual: 7 panels, printed pages 10–11.
p('a', 'a-date-in-history', 10,
  'We usually date the start of the Middle Ages to 476, when the western half of Rome’s empire collapsed.',
  'Today, we usually say that the Middle Ages began in 476, when the western half of the Roman Empire collapsed.',
  'A quiet view of {ROMAN_ROAD} leading through open countryside toward distant {ROME_LATE}. Empty road and calm daylight. No people, animals, abandoned weapons or signs of an overnight disaster.',
  'A date marks a change. Daily life may change slowly.', core=True)
p('a', 'daily-life-continues', 10,
  'For most people, day-to-day life went on as before.',
  'Even though the Roman government ceased to exist, day-to-day life went on as before for most people.',
  'Exactly two ordinary late-antique adults in plain wool tunics tend a small vegetable plot beside one low plaster-and-stone farmhouse with a clay-tile roof. Everyday work in gentle daylight; no soldiers or destruction.',
  'Most people kept doing familiar things.')
p('a', 'far-from-rome', 10,
  'People far from Rome probably did not even hear about its fall.',
  'People living far from Rome probably did not even hear about the barbarians or the fall of Rome.',
  'One ordinary late-antique farmer in a plain gray wool tunic works quietly in an open field far from any city. Exactly one person. No messenger, soldiers, houses or distant town.',
  'They probably never heard about Rome’s fall.')
p('a', 'roman-ways', 10,
  'Many people the Romans called barbarians respected Roman ways.',
  'Many of the barbarians respected Roman ways. As a result, the language and the structure of society remained the same.',
  'One ordinary non-Roman adult in a simple wool tunic, trousers and cloak and one Roman adult in a plain tunic converse beside a low Roman stone portico with round arches. Both are dignified and relaxed. Exactly two people; no weapons or writing.',
  'Many newcomers respected Roman ways.', core=True)
p('a', 'customs-continue', 10,
  'Religions, customs, and laws did not all change at once.',
  'Religions, customs, and laws did not change all at once, either. People kept doing the things they had always done.',
  'Inside one modest late-antique plaster-and-stone home, exactly one adult in a plain wool tunic sets a familiar clay bowl on a wooden table. A quiet ordinary routine, no religious symbols, manuscripts or other people.',
  'Change did not happen all at once.')
p('a', 'families-and-order', 10,
  'Most people wanted law and order and enough food for their families.',
  'For most people, their main concern was that law and order be preserved, and that they were able to feed themselves and their families.',
  'Exactly two late-antique adults and one child in plain wool clothing sit at a simple wooden table with a loaf and a bowl of vegetables in a modest stone farmhouse. Peaceful family meal; no luxury feast or extra diners.',
  'Keeping order and feeding the family mattered most.', core=True)
p('a', 'roman-culture', 11,
  'Roman culture was still admired after the empire’s collapse.',
  'Even after the collapse of the Roman Empire, Roman culture was much admired.',
  'An empty late-Roman room with a geometric mosaic floor made of small red, cream and dark stone tiles. Simple repeating shapes, no human figures, letters or numbers in the mosaic. Low stone walls, no people or furniture.',
  'Roman culture still had admirers.')

# B. Gradual Change: 12 panels, printed pages 12–14.
p('b', 'roads-wear-down', 12,
  'Little by little, many Roman roads and aqueducts began to fall apart.',
  'Little by little, however, things did begin to change. Many Roman roads and aqueducts that were used to carry people, goods, and water began to fall apart.',
  'A close view of {ROMAN_ROAD} in open countryside, with some loosened paving stones and weeds in cracks. A modest Roman aqueduct with round arches is visible far behind, with a few weathered stones. No people, animals or other structures; no dramatic collapse.',
  'The changes came little by little.')
p('b', 'local-rulers-remain', 12,
  'Local governments remained, but there was no central government with money to fix the roads.',
  'Although there were many local governments, there was no longer a central government with money to fix the roads.',
  'Exactly one early-medieval local ruler in a plain wool tunic and muted cloak stands thoughtfully beside a worn stretch of {ROMAN_ROAD} in open countryside. No crown, throne, attendants, town or castle.',
  'Many local governments; no central road fund.', core=True)
p('b', 'neighboring-roads', 12,
  'A ruler could repair his own roads without knowing whether neighboring roads would be fixed.',
  'Even if a ruler in one region decided to repair the roads that crossed his land, there was no guarantee that the roads in the neighboring regions would be fixed, too.',
  'A continuous natural view down a Roman stone road: one plain-clothed worker repairs a small patch in the near foreground while the road farther away remains worn. Exactly one worker. Open countryside; no border marker, map, arrows, buildings or other people.',
  'One repaired stretch did not guarantee the next.')
p('b', 'water-over-arches', 12,
  'An aqueduct carries water. The Roman aqueduct over the River Gard in France still stands.',
  'The Romans were skilled builders. This aqueduct still stands over the River Gard in France.',
  'A respectful illustrative view of the Roman aqueduct over the River Gard in France, with tiers of rounded stone arches crossing a river valley: smaller closely spaced arches run along the top, and much larger arches stand below. Stone piers reach down to the river. No people, boats, road traffic, Gothic arches or other buildings.',
  'An aqueduct is a raised canal that carries water.', ['aqueduct'])
p('b', 'earlier-trade', 13,
  'Under Rome, lively trade linked northern Europe with northern Africa and the eastern Mediterranean.',
  'During the time of the Roman Empire, there had been lively trade among the northern outposts in Europe and northern Africa, as well as the eastern Mediterranean regions.',
  'An illustrative Roman-era trading shore with exactly two merchants in simple wool tunics carrying two sacks of goods toward one small wooden merchant boat at the water’s edge. No city, harbor buildings, passengers, map, labels or extra vessels.',
  'Trade connected distant regions.', ['trade'])
p('b', 'networks-decline', 13,
  'Over time, trade declined in northern Europe.',
  'Over time, trade declined in northern Europe.',
  'One early-medieval merchant in a plain wool tunic sits beside two closed sacks on a quiet northern European shore. Open water, no boats arriving, no market crowd or buildings. Exactly one person; this is a quiet illustration of declining trade, not a literal map.',
  'Those trade networks gradually stopped working.', core=True)
p('b', 'trade-nearly-stops', 13,
  'From around 600, selling goods from these northern regions to northern Africa or the eastern Mediterranean was nearly impossible.',
  'From around 600, it was nearly impossible for these regions to sell goods to northern Africa or to the eastern Mediterranean.',
  'Inside one modest early-medieval timber storage shed, one merchant in a plain brown wool tunic stands beside several closed sacks of unsold goods. Exactly one person. No written accounts, map, signs, coins, ships or extra buildings.',
  'Nearly impossible is not the same as impossible.', ['merchant'])
p('b', 'cities-shrink', 13,
  'As trade declined, cities began to shrink.',
  'With the decline of trade, cities also began to shrink. Merchants sought new items closer to home to trade.',
  'A quiet early-medieval street of low stone-and-plaster houses and a small closed timber market stall. Exactly one merchant in a plain tunic stands beside a basket. Calm thinning city life, no ruined skyline, abandoned bodies or crowd.',
  'Merchants looked closer to home for items to trade.')
p('b', 'fewer-city-jobs', 13,
  'Roman governors were gone. Without stores and government offices, there were fewer city jobs.',
  'The governors who had once carried out Roman laws were gone. Without stores and government offices, there were fewer jobs in the cities.',
  'An empty modest late-Roman administrative room with a plain wooden table and an unused stool. Low plaster walls and a round-arched doorway; no documents, inscriptions, people, throne or signs of violent destruction.',
  'Fewer stores and offices meant fewer city jobs.')
p('b', 'farming-and-soldiering', 13,
  'Most people survived by farming or soldiering.',
  'Most people survived by farming or soldiering.',
  'Exactly one early-medieval farmer in a simple wool tunic works a field while exactly one early-medieval soldier in a plain tunic and simple mail walks along a nearby dirt path, carrying a plain round shield and lowered spear. Peaceful countryside, no combat, houses, extra people or animals.',
  'Farming and soldiering supported most people.', core=True)
p('b', 'artisans-lose-work', 13,
  'Without central funding for big buildings or ships, artisans could not practice their skills.',
  'Without a central government to pay for big public buildings or ships, artisans couldn’t practice their skills.',
  'One early-medieval artisan in a plain wool tunic sits at a quiet timber workbench with an unused wooden mallet and chisel. Modest simple workshop, exactly one person. No finished large building, boat, written plans or elaborate machinery.',
  'Skilled workers needed work to keep using their skills.', ['artisan'])
p('b', 'skills-can-be-lost', 14,
  'When skills stopped being used and passed on, people often forgot them.',
  'When the skills were no longer used and passed on, people often forgot them.',
  'A close view of an unused early-medieval artisan’s workbench with a simple wooden mallet and iron chisel resting on it. Modest timber workshop, no people, written manual, labels or modern tools. Quiet rather than destroyed.',
  'A skill can be lost when no one passes it on.', core=True)

# C. The Dark Ages: 7 panels, printed page 14.
p('c', 'a-name-for-the-period', 14,
  'The period from about 500 to 800 was once called the Dark Ages because some older skills were forgotten or unused.',
  'Because people forgot, or no longer used certain skills that were known by the Greeks and Romans, this period from about 500 to 800 was once called the Dark Ages.',
  'A thoughtful close view of old simple hand tools on a bare wooden workbench in an early-medieval workshop. Warm natural daylight, no people, writing, symbolic darkness, clocks or labels. The image represents skills, not a claim that all learning disappeared.',
  'Does that old name tell the whole story?', core=True)
p('c', 'later-writers', 14,
  'Writers and scholars of the Renaissance introduced the term after the Middle Ages.',
  'The term was introduced by writers and scholars during the period in history that followed the Middle Ages. This period is known as the Renaissance.',
  'Exactly one Renaissance scholar in a plain dark robe sits thoughtfully at a wooden desk with a closed book in a simple plaster room. This scene explicitly shows the later Renaissance, not the Middle Ages. No visible writing, printed titles or other people.',
  'The name came from people looking back.', ['scholar'])
p('c', 'their-point-of-view', 14,
  'Those writers looked down on the Middle Ages as a time with no learning.',
  'They looked down on the Middle Ages as a time when there was no learning, so they called these years the Dark Ages. For a long time, people accepted what the Renaissance writers said about the Middle Ages.',
  'Exactly one Renaissance writer wearing a muted brown robe studies a closed plain book with a doubtful expression at a simple wooden desk. Daylight from a round-arched window, no readable text, other people or medieval scene inside the book.',
  'That was their judgment about the earlier period.')
p('c', 'a-balanced-view', 14,
  'Today, historians look at both the shortcomings and the strengths of the Middle Ages.',
  'Today, historians present a more balanced view, admitting the shortcomings of the Middle Ages but also noting its strengths.',
  'An illustrative still life of two closed plain history books side by side on a simple wooden table in an unadorned study, suggesting careful study of more than one account. No people, writing, diagrams, modern equipment, scales, symbols or historical reenactment.',
  'Look for strengths as well as problems.', core=True)
p('c', 'staying-near-home', 14,
  'Difficult, sometimes dangerous travel kept most people in their own areas.',
  'Because travel was difficult and sometimes dangerous, most people stayed in their own areas.',
  'Exactly one early-medieval traveler in a simple wool tunic and cloak pauses beside a rough winding country path. Uneven stones and hills suggest difficult travel. No attacking people, weapons, wild animals, cliff-edge peril or buildings.',
  'Travel could be difficult and dangerous.')
p('c', 'violence-in-context', 14,
  'Historians think the Middle Ages was probably no more violent than Roman times or the Renaissance.',
  'The Middle Ages also had its fair share of violence. However, today historians agree that the Middle Ages was probably not any more violent than the time of the Roman Empire, or the Renaissance.',
  'A neutral illustrative still life of one closed plain history book on a wooden reading desk in a quiet room, suggesting the study of history. No people, weapons, fighting, historical montage, writing, symbols or modern equipment.',
  'Keep the word probably in that comparison.')
p('c', 'change-and-growth', 14,
  'Modern historians also see a time of change and growth that helped shape Western civilization.',
  'Modern historians see these years as a time of change and growth, contributing to the rise of Western civilization in many ways.',
  'Exactly two ordinary early-medieval adults in simple wool tunics work together in a field beside one modest low stone farmhouse. Quiet constructive daily life in daylight, no impressive new inventions, armies, castles or extra people.',
  'There was change and growth, too.', core=True)

# D. Spreading Out: 8 panels, printed page 15.
p('d', 'nations-take-shape', 15,
  'After Rome fell, nations that would influence Europe were slowly being created.',
  'In the years following the fall of Rome, nations that would greatly influence a changing Europe were slowly being created.',
  'Exactly three ordinary early-medieval travelers in simple wool tunics, trousers and muted cloaks walk along a broad path in open European countryside. No flags, crowns, maps, border signs, buildings, weapons or extra people.',
  'A different Europe was taking shape slowly.')
p('d', 'visigoths-westward', 15,
  'The Visigoths continued westward into present-day France.',
  'Remember the destructive Visigoths who sacked Rome? They continued to move westward, into present-day France.',
  'Exactly three Visigoth travelers in ordinary late-antique wool tunics, trousers and cloaks walk through open countryside in what is now France. Peaceful movement, no battle, banners, labeled map, buildings or extra people.',
  'The Visigoths kept moving westward.')
p('d', 'across-the-pyrenees', 15,
  'They crossed the Pyrenees and settled into farming in Spain and Portugal.',
  'Then they crossed the Pyrenees Mountains and moved into Spain and Portugal, where they settled into a life of farming.',
  'Exactly two Visigoth settlers in plain wool tunics tend a small field on the Iberian side of a distant mountain range. Illustrative of farming after their move across the Pyrenees. No route arrows, border lines, signs, houses, animals or extra people.',
  'Their journey led to a life of farming.', core=True)
p('d', 'ostrogoths-locations', 15,
  'The Ostrogoths moved into an area of central Europe now in the Czech Republic and Hungary.',
  'The Ostrogoths moved into the area of central Europe that is now the Czech Republic and Hungary.',
  '', 'Find the two modern places named by the Reader.', core=True, mapkey='ostrogoths')
p('d', 'huns-join-groups', 15,
  'The Huns were absorbed by other ethnic groups.',
  'The Huns were absorbed by other ethnic groups.',
  'An illustrative gathering of exactly one person in plain Hun-style wool riding clothes and two other early-medieval adults in simple wool tunics and trousers. They stand peacefully together in open countryside. No flags, labels, weapons, buildings or claim of one specific recorded meeting.',
  'The Huns became part of other groups.')
p('d', 'across-the-sea', 15,
  'The Angles and Saxons crossed the sea to England.',
  'The Angles and Saxons moved across the sea to England, whose name comes from the Angles—“Angle-land.”',
  'Exactly three early Angles and Saxons in plain wool tunics and trousers sit in one simple wooden boat near a grassy English coast. Peaceful sea crossing, no shields raised, sails with symbols, flags, harbor buildings or extra passengers.',
  'The Angles and Saxons moved across the sea.', core=True)
p('d', 'angle-land', 15,
  'The name England comes from the Angles—“Angle-land.”',
  'The Angles and Saxons moved across the sea to England, whose name comes from the Angles—“Angle-land.”',
  'Exactly two early Anglian settlers in plain wool tunics and trousers stand on a grassy English shore looking inland. No boat, flags, signs, written place names, buildings or extra people.',
  'The Angles gave England its name.')
p('d', 'many-ingredients', 15,
  'Like ingredients in a cake, different groups helped create a new Europe.',
  'History is a little bit like a cake. Many ingredients go into it—and something very different comes out. In these years, the groups of people who brought down the Roman Empire began the process of creating a new and different Europe.',
  'A simple visual metaphor on a wooden table: separate bowls of flour and other plain baking ingredients beside one unadorned round cake. No people, historical kitchen setting, labels, letters, numbers or map. This is a clearly illustrative cake metaphor, not a claim about medieval baking.',
  'Many ingredients; something different comes out.')

# Keep the Roman arches, merchant sail and ingredient pitcher unobscured.
for panel_number, bubble_width in {4: 44, 12: 52, 34: 60}.items():
    panels[panel_number - 1]['bubbles'][0]['w'] = bubble_width

vocab = {k: dict(w=k, d=d) for k, d in [
    ('aqueduct', 'a raised canal that carries water from one place to another'),
    ('trade', 'buying and selling goods among different peoples'),
    ('merchant', 'a person who buys and sells goods to earn money'),
    ('artisan', 'a person with a certain skill in making things'),
    ('scholar', 'a person with special knowledge about a subject'),
]}

mc = []


def q(i, sec, pg, question, opts, answer, evidence, why):
    mc.append(dict(id=f'mc-{i}', sec=sec, pg=pg, q=question, o=opts,
                   a=answer, src='Practice', evidence=evidence, why=why))


q('daily-life', 'a', 10, 'What happened to day-to-day life for most people after the Roman government ceased to exist?',
  ['It went on as before.', 'Everyone moved into Rome.', 'All farming stopped.', 'Everyone became a merchant.'], 0,
  panels[1]['book'], 'For most people, day-to-day life went on as before. (p. 10)')
q('roman-ways', 'a', 10, 'What did many people the Romans called barbarians respect?',
  ['Only their own new laws', 'Roman ways', 'The end of farming', 'A life of travel for everyone'], 1,
  'Many of the barbarians respected Roman ways.', 'Many respected Roman ways. (p. 10)')
q('customs', 'a', 10, 'What does the Reader say about religions, customs, and laws?',
  ['They all disappeared.', 'They all changed at once.', 'They did not change all at once.', 'They were forgotten by every family.'], 2,
  'Religions, customs, and laws did not change all at once, either.', 'Change did not happen all at once. (p. 10)')
q('main-concern', 'a', 10, 'What was the main concern of most people?',
  ['Writing histories of Rome', 'Building bigger ships', 'Moving to the eastern Mediterranean', 'Preserving law and order and feeding their families'], 3,
  panels[5]['book'], 'Their main concern was preserving law and order and feeding their families. (p. 10)')
q('road-funding', 'b', 12, 'What was missing when roads needed repairs?',
  ['There was no longer a central government with money to fix the roads.', 'There were no local rulers anywhere.', 'There were no roads outside Rome.', 'There were no skilled Roman builders in the past.'], 0,
  panels[8]['book'], 'Local governments remained, but the central government with road money was gone. (p. 12)')
q('trade-region', 'b', 13, 'Where does the Reader say trade declined over time?',
  ['Only within Rome', 'Northern Europe', 'Only in the Pyrenees Mountains', 'Only in the Czech Republic'], 1,
  panels[12]['book'], 'Trade declined in northern Europe. (p. 13)')
q('trade-difficulty', 'b', 13, 'From around 600, what was nearly impossible for those northern regions?',
  ['To grow food for families', 'To repair a road within one region', 'To sell goods to northern Africa or the eastern Mediterranean', 'To keep any Roman custom'], 2,
  panels[13]['book'], 'It was nearly impossible to sell goods to those distant regions. (p. 13)')
q('cities', 'b', 13, 'What happened to cities as trade declined?',
  ['They grew without stopping.', 'They all became Roman capitals.', 'They moved across the sea.', 'They began to shrink.'], 3,
  'With the decline of trade, cities also began to shrink.', 'Cities began to shrink as trade declined. (p. 13)')
q('governors', 'b', 13, 'Who had once carried out Roman laws?',
  ['The governors', 'Renaissance writers', 'The Angles alone', 'Every younger worker'], 0,
  'The governors who had once carried out Roman laws were gone.', 'The Roman governors had once carried out Roman laws. (p. 13)')
q('survival', 'b', 13, 'How did most people survive?',
  ['By writing history books', 'By farming or soldiering', 'By building aqueducts alone', 'By selling goods to every distant region'], 1,
  panels[16]['book'], 'Most people survived by farming or soldiering. (p. 13)')
q('old-name', 'c', 14, 'What was the period from about 500 to 800 once called?',
  ['The Roman Empire', 'The Renaissance', 'The Dark Ages', 'The Pyrenees'], 2,
  panels[19]['book'], 'Some skills were forgotten or no longer used, so this period was once called the Dark Ages. (p. 14)')
q('later-writers', 'c', 14, 'Who introduced the term Dark Ages?',
  ['The Roman governors', 'The Visigoth farmers', 'The Angles crossing the sea', 'Writers and scholars of the Renaissance'], 3,
  panels[20]['book'], 'Writers and scholars of the Renaissance introduced the term. (p. 14)')
q('balanced-view', 'c', 14, 'What do today’s historians include in a balanced view of the Middle Ages?',
  ['Its shortcomings and its strengths', 'Only its shortcomings', 'Only stories about the Roman capital', 'Only the views of Renaissance writers'], 0,
  panels[22]['book'], 'Historians admit the shortcomings and also note the strengths. (p. 14)')
q('travel', 'c', 14, 'Because travel was difficult and sometimes dangerous, what did most people do?',
  ['They crossed the sea every day.', 'They stayed in their own areas.', 'They moved to the Roman capital.', 'They became Renaissance writers.'], 1,
  panels[23]['book'], 'Most people stayed in their own areas. (p. 14)')
q('visigoth-farming', 'd', 15, 'Where did the Visigoths settle into a life of farming?',
  ['England', 'The eastern Mediterranean', 'Spain and Portugal', 'Northern Africa'], 2,
  panels[28]['book'], 'After crossing the Pyrenees, they moved into Spain and Portugal. (p. 15)')
q('ostrogoth-area', 'd', 15, 'Which modern places help locate the area where the Ostrogoths moved?',
  ['Spain and Portugal', 'England and France', 'Northern Africa and Rome', 'The Czech Republic and Hungary'], 3,
  panels[29]['book'], 'The Reader names the Czech Republic and Hungary in central Europe. (p. 15)')
q('huns', 'd', 15, 'What happened to the Huns?',
  ['They were absorbed by other ethnic groups.', 'They became the new central Roman government.', 'They all settled in Portugal.', 'They gave England its name.'], 0,
  panels[30]['book'], 'The Huns became part of other ethnic groups. (p. 15)')
q('angles-saxons', 'd', 15, 'Where did the Angles and Saxons move across the sea?',
  ['France', 'England', 'Spain', 'Hungary'], 1,
  panels[31]['book'], 'The Angles and Saxons crossed the sea to England. (p. 15)')
q('england-name', 'd', 15, 'Which group gave England its name?',
  ['The Huns', 'The Ostrogoths', 'The Angles', 'The Visigoths'], 2,
  panels[32]['book'], 'England’s name comes from the Angles—Angle-land. (p. 15)')
q('growth', 'c', 14, 'How do modern historians also describe these years?',
  ['As a period of endless Roman victories', 'As a return to one central Roman government', 'As a time when every skill was lost', 'As a time of change and growth'], 3,
  panels[25]['book'], 'Modern historians see change and growth contributing to Western civilization. (p. 14)')

tf = []


def fib(i, sec, statement, truth, pg, why, evidence):
    tf.append([statement, truth, ('True. ' if truth else 'Fib. ') + why + f' (p. {pg})',
               dict(id=f'tf-{i}', sec=sec, evidence=evidence)])


fib('roman-ways', 'a', 'Many people the Romans called barbarians respected Roman ways.', True, 10,
    'Many respected Roman ways.', 'Many of the barbarians respected Roman ways.')
fib('all-at-once', 'a', 'Religions, customs, and laws all changed at once.', False, 10,
    'They did not change all at once.', 'Religions, customs, and laws did not change all at once, either.')
fib('local-government', 'b', 'After the Roman government collapsed, all local governments disappeared.', False, 12,
    'Many local governments remained; the central government was gone.', panels[8]['book'])
fib('survival', 'b', 'Most people survived by farming or soldiering.', True, 13,
    'These were the ways most people survived.', panels[16]['book'])
fib('renaissance-view', 'c', 'Renaissance writers praised the Middle Ages as a time full of learning.', False, 14,
    'Those writers looked down on it as a time when there was no learning.',
    'They looked down on the Middle Ages as a time when there was no learning, so they called these years the Dark Ages.')
fib('violence', 'c', 'Historians agree that the Middle Ages was probably not any more violent than Roman times or the Renaissance.', True, 14,
    'The Reader says probably when describing violence in these periods.',
    'However, today historians agree that the Middle Ages was probably not any more violent than the time of the Roman Empire, or the Renaissance.')
fib('farming', 'd', 'The Visigoths settled into farming in Spain and Portugal.', True, 15,
    'They settled there after crossing the Pyrenees Mountains.', panels[28]['book'])
fib('england-name', 'd', 'England’s name comes from the Saxons.', False, 15,
    'Its name comes from the Angles—Angle-land.', panels[32]['book'])

# Each checkpoint selects three items from the full Boss and Fact/Fib banks.
checkpoint_ids = {
    'mc-daily-life', 'mc-main-concern', 'tf-all-at-once',
    'mc-road-funding', 'mc-cities', 'tf-survival',
    'mc-later-writers', 'mc-balanced-view', 'tf-violence',
    'mc-visigoth-farming', 'mc-ostrogoth-area', 'tf-england-name',
}
for item in mc:
    if item['id'] not in checkpoint_ids:
        item.pop('sec')
for item in tf:
    if item[3]['id'] not in checkpoint_ids:
        item[3].pop('sec')

qa = [
    dict(id='qa-government', core=True,
         q='List the things the Roman government had once done that were no longer done after 476.',
         model='Many roads and aqueducts began to fall apart. There was no longer a central Roman government with money to fix the roads. The governors who had carried out Roman laws were gone. Without stores and government offices, cities had fewer jobs. There was no central government to pay for big public buildings or ships. Local governments still existed, and a local ruler could decide to repair roads in his own region.',
         modelSrc='sample', look=[
             dict(point='Central support for roads, big public buildings, and ships was gone.', pg='12-13'),
             dict(point='Roman governors were gone, but many local governments remained.', pg='12-13')]),
    dict(id='qa-dark-name', core=True,
         q='Why was the term Dark Ages first used?',
         model='Renaissance writers and scholars looked down on the Middle Ages. They thought of it as a time when there was no learning, so they called it the Dark Ages. That was the Renaissance writers’ view of the period.',
         modelSrc='sample', look=[
             dict(point='Writers and scholars of the Renaissance introduced the term.', pg=14),
             dict(point='They looked down on the Middle Ages as a time when there was no learning.', pg=14)]),
    dict(id='qa-accurate', core=True,
         q='In what ways is the term Dark Ages an accurate description of this time? In what ways is it inaccurate?',
         model='The name points to real problems: some valuable skills were forgotten, and travel was difficult and sometimes dangerous. The period also had strengths. Historians say it was probably not any more violent than Roman times or the Renaissance. They also see it as a time of change and growth.',
         modelSrc='sample', look=[
             dict(point='Use forgotten skills or difficult travel to explain a real problem.', pg=14),
             dict(point='Include change and growth, and keep probably in what historians say about violence.', pg=14)]),
    dict(id='qa-spreading-out', core=True,
         q='Why was this section included in the text? What additional information does it include?',
         model='The Spreading Out section shows how groups helped begin a new and different Europe. Its additional information includes where the groups went: the Visigoths moved through France into Spain and Portugal, the Ostrogoths moved into an area now in the Czech Republic and Hungary, and the Angles and Saxons crossed to England. It also says that the Huns were absorbed by other groups. Nations were being created slowly.',
         modelSrc='sample', look=[
             dict(point='Explain that the section connects groups on the move with a new Europe.', pg=15),
             dict(point='Give examples of where groups moved or what happened to them.', pg=15)]),
]

# These TG guided-reading prompts are unnumbered. Do not invent tgq numbers:
# align.py would use them to extract unrelated numbered activity instructions.
# Verify the full words here while allowing the PDF's collapsed spaces.
tg_normalized = re.sub(r'[^a-z0-9]', '', (W / 'tg.txt').read_text().lower())
for item in qa:
    assert re.sub(r'[^a-z0-9]', '', item['q'].lower()) in tg_normalized, item['id']

qa_ev = {
    'qa-government': [
        [12, panels[7]['book']], [12, panels[8]['book']], [12, panels[9]['book']],
        [13, panels[15]['book']], [13, panels[17]['book']]],
    'qa-dark-name': [
        [14, panels[20]['book']],
        [14, 'They looked down on the Middle Ages as a time when there was no learning, so they called these years the Dark Ages.']],
    'qa-accurate': [
        [14, 'It is true that some valuable skills were forgotten during this time.'],
        [14, panels[23]['book']], [14, panels[24]['book']], [14, panels[25]['book']]],
    'qa-spreading-out': [
        [15, panels[26]['book']], [15, panels[27]['book']], [15, panels[28]['book']],
        [15, panels[29]['book']], [15, panels[30]['book']], [15, panels[31]['book']],
        [15, 'In these years, the groups of people who brought down the Roman Empire began the process of creating a new and different Europe.']],
}

fill_specs = [
    ('order', 10, 'For most people, their main concern was that law and order be preserved, and that they were able to feed themselves and their families.', 'order'),
    ('culture', 11, 'Even after the collapse of the Roman Empire, Roman culture was much admired.', 'culture'),
    ('trade', 13, 'Over time, trade declined in northern Europe.', 'trade'),
    ('merchants', 13, 'Merchants sought new items closer to home to trade.', 'Merchants'),
    ('farming', 13, 'Most people survived by farming or soldiering.', 'farming'),
    ('skills', 14, 'When the skills were no longer used and passed on, people often forgot them.', 'skills'),
    ('huns', 15, 'The Huns were absorbed by other ethnic groups.', 'Huns'),
    ('cake', 15, 'History is a little bit like a cake.', 'cake'),
]
fills = [dict(id='fill-' + key, s=sent.replace(word, '____', 1), a=[word], src='book', pg=pg)
         for key, pg, sent, word in fill_specs]

cause = [
    dict(id='cause-roman-ways', cause='Many newcomers respected Roman ways.',
         effect='The language and structure of society remained the same.', evidence=panels[3]['book']),
    dict(id='cause-cities', cause='Trade declined.', effect='Cities began to shrink.',
         evidence='With the decline of trade, cities also began to shrink.'),
    dict(id='cause-skills', cause='Skills were no longer used and passed on.',
         effect='People often forgot those skills.', evidence=panels[18]['book']),
    dict(id='cause-travel', cause='Travel was difficult and sometimes dangerous.',
         effect='Most people stayed in their own areas.', evidence=panels[23]['book']),
]

deep = [
    dict(id='deep-why', level='why',
         q='Why could fixing one region’s roads leave a problem for travelers?',
         premises=[dict(text='Many local governments remained, but the central government had gone.', pg=12),
                   dict(text='A ruler could repair roads in his region without a guarantee that neighboring roads would be fixed.', pg=12)],
         starter='A ruler could fix… But a traveler might still…',
         look=[dict(point='Explain what one local ruler could decide to repair.', pg=12),
               dict(point='Explain that roads in a neighboring region might remain damaged.', pg=12)],
         talk='Why might it help rulers in neighboring regions to work together?'),
    dict(id='deep-compare', level='compare',
         q='How did daily life at first differ from the gradual changes that followed?',
         premises=[dict(text='For most people, day-to-day life went on as before.', pg=10),
                   dict(text='Over time, northern European trade declined and cities began to shrink.', pg=13)],
         starter='At first… Over time…',
         look=[dict(point='Describe something that continued in everyday life.', pg=10),
               dict(point='Describe a later change in trade, cities, or work.', pg=13)],
         talk='Why can a date in a history book mark a change that people experience slowly?'),
    dict(id='deep-whatif', level='whatif',
         q='Imagine an artisan still had work and could teach a younger worker. What might happen to that skill?',
         premises=[dict(text='Without a central government to pay for big public buildings or ships, artisans could not practice their skills.', pg=13),
                   dict(text='When skills were no longer used and passed on, people often forgot them.', pg=14)],
         starter='If the artisan could keep working and teaching, perhaps…',
         look=[dict(point='The artisan might keep practicing the skill.', pg=13),
               dict(point='A younger worker might learn it and pass it on again.', pg='13-14')],
         talk='What skill would you want someone to pass on to you?'),
    dict(id='deep-judge', level='judge',
         q='Is Dark Ages a useful name for this period? Defend your opinion with two book facts.',
         premises=[dict(text='Some valuable skills were forgotten during this time.', pg=14),
                   dict(text='Modern historians see the period as a time of change and growth.', pg=14)],
         starter='I think the name is… because…',
         look=[dict(point='Use a problem the Reader describes, such as forgotten skills or difficult travel.', pg=14),
               dict(point='Consider a strength or change as well. Either opinion can be supported.', pg=14)],
         talk='What other name might describe both the problems and the strengths?'),
]

L = dict(
    meta=dict(pages='10 to 15', standard=2,
              creditExtra='. The scene illustrations were generated with Codex; the map was drawn as an SVG graphic'),
    sections=dict(a='Life as Usual', b='Gradual Change', c='The Dark Ages', d='Spreading Out'),
    panels=panels,
    bq=dict(question='What problems arose as a result of not having a central government?',
            placeholder='Think about roads, trade, city jobs, and skilled workers.',
            boardTitle='Problems after central Roman government ended',
            reasons=[
                ['Roads and aqueducts', 'Many began to fall apart. There was no central government with money to fix roads.', 9],
                ['Trade and cities', 'Trade declined, cities shrank, and city jobs became fewer.', 15],
                ['Artisans and skills', 'Central funding for big buildings and ships was gone. Some skills were no longer practiced or passed on.', 18]],
            summary='Many local governments remained. Central support for roads, big buildings, and ships was gone, while trade, cities, and some skills declined.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts, including words such as most, nearly, and probably.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Check each claim against the Reader.', items=tf),
    cause=cause,
    fill=dict(title='Words from the Reader', intro='Complete the book’s own sentences.',
              banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through',
            intro='These questions are word for word from the Teacher Guide. The guide includes model answers; the sample answers here were written to follow the Reader closely. The last question refers to Spreading Out.',
            items=qa),
    deep=deep, badge=dict(name='Balanced History Explorer'))

official_unscored = [
    dict(id='unit-q1', source='Teacher Guide, printed p. 191; official key printed p. 214',
         q='What changes occurred as a result of the fall of the Western Roman Empire? Circle all correct answers.',
         o=['Outside invaders crossed over the boundaries of what was the Western Roman Empire.',
            'A new central government ruled what was the Western Roman Empire.',
            'Roman roads and aqueducts began to fall apart.', 'There was more trade.'],
         officialLetters=['a', 'c'], officialIndexes=[0, 2],
         reason='This item crosses Chapters 1 and 2. Option a is keyed as a result of the fall, but Chapter 1 already describes invasions before 476. The Chapter 2 Reader supports option c and gradual change. Preserve the official item and key without scoring its compressed chronology.'),
    dict(id='unit-q2', source='Teacher Guide, printed p. 191; official key printed p. 214',
         q='The invasion of the former Western Roman Empire by Germanic people was caused by one main factor. What was it?',
         o=['Germanic people were interested in learning different skills from the artisans.',
            'The merchants in Europe could no longer control their trade routes.',
            'The destruction of Roman aqueducts and roads forced people to move.',
            'There was no central government after the fall of the Roman Empire.'],
         officialLetters=['d'], officialIndexes=[3],
         reason='The official key is d. The Chapter 2 Reader describes the end of central government and later movements, but does not state that all Germanic invasion was caused by this one factor. Chapter 1 describes earlier invasions. Preserve the item and key as unscored source material.'),
]
keys = dict(
    source='CKHG Medieval Europe Teacher Guide, Chapter 2 guided reading and Check for Understanding; Unit Assessment p. 191 and official Answer Key p. 214. No chapter activity page or timeline card exists. All scored MC and Fact/Fib items on this page are Reader-supported practice.',
    answers={}, vocab=list(vocab), bqPoints=3,
    bqNote='The Reader-aligned board has three themes. The TG model lists infrastructure, trade, and expansion of groups; the Reader does not explicitly make expansion a consequence of no central government, so the board uses the Reader’s directly stated loss of artisan funding and skills instead.',
    unscoredOfficial=official_unscored)

# This is a location map, not a historical territory map. The Reader supplies no
# settlement boundaries. maps.mjs requires an outline; the off-view degenerate
# polygon draws no area, so pins and modern reference borders carry the geography.
maps = [dict(
    name='30-ostrogoths-locations', key='ostrogoths',
    title='Central Europe: pins locate modern places named in the Reader. Dashed country borders are modern reference lines. No historical settlement boundary or migration route is shown.',
    bbox=[4, 43, 28, 56], parallels=[44, 54], rotate=[-16, 0],
    outline=[[0, 0], [0, 0], [0, 0]],
    medallion='locations-symbol', medPos=[135, 760, 65],
    labels=[dict(t='CENTRAL EUROPE', x=810, y=275, cls='cty')],
    pins=[dict(n=1, lon=15.4, lat=49.8, text='The Czech Republic: one modern place named to locate the Ostrogoths’ move.', cap=False),
          dict(n=2, lon=19.3, lat=47.2, text='Hungary: the other modern place named to locate the Ostrogoths’ move.', cap=False)])]

(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(L, ensure_ascii=False, indent=2) + ';\n')
(W / 'scenes.tsv').write_text(''.join(slug + '\t' + scene + '\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qa_ev, ensure_ascii=False, indent=2) + '\n')
(W / 'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2) + '\n')
(W / 'maps.json').write_text(json.dumps(maps, ensure_ascii=False, indent=2) + '\n')

# A plain geometric icon is sufficient for the map medallion; no generated art.
icon = Image.new('RGB', (180, 180), '#ecdcb4')
draw = ImageDraw.Draw(icon)
draw.ellipse((25, 25, 155, 155), fill='#a9bcc2', outline='#5a4528', width=5)
draw.ellipse((50, 60, 78, 88), fill='#8c2f1f')
draw.ellipse((102, 102, 130, 130), fill='#8c2f1f')
buf = io.BytesIO()
icon.save(buf, format='PNG')
(W / 'assets' / 'locations-symbol.b64').write_text(base64.b64encode(buf.getvalue()).decode())
print(f'Wrote {len(panels)} panels, {len(scenes)} picture scenes, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(qa)} Q&A, {len(fills)} fill-ins')
