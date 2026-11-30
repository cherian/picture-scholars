from pathlib import Path
import hashlib
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch14-henry-ii'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
HENRY = 'Henry II is a young adult man with short reddish-brown hair, a short reddish-brown beard and brown eyes, wearing a muted russet wool tunic, dark green mantle and leather belt; any crown is a simple plain gold circlet. No heraldic symbols or full plate armor.'
MAIL = 'The soldiers wear simple chain-mail shirts and plain helmets over wool clothing; no full plate armor or heraldic symbols.'
panels, scenes = [], []


def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    image = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=image+'.webp', alt=caption,
               caption=caption, book=book, vocab=list(vocab),
               bubbles=[dict(who='Guide', kind='speech', text=bubble,
                             x=6, y=5, w=88, notail=True)])
    # Keep the hawk's raised wing and the tax-paying lord's high face clear.
    layout = {11: dict(x=5, y=4, w=45), 27: dict(x=46, y=5, w=48)}
    row['bubbles'][0].update(layout.get(n, {}))
    if core:
        row['core'] = True
    panels.append(row)
    scenes.append((image, scene + SUFFIX))


p('a', 'after-william', 102,
  'William died in 1087. The kings who followed ruled England and parts of France, but were weaker than William.',
  'King William died in 1087. Just as he had done, the kings that followed ruled England and parts of France. However, none of these kings were as strong as William the Conqueror, and that caused problems in England.',
  'Exactly one generic medieval English king, representing one of William’s successors rather than William himself, sits thoughtfully on a plain wooden throne in a stone hall. Plain circlet and wool mantle. No funeral, body, maps, other people, writing or heraldry.',
  'Weak kings struggled to keep order.', core=True)
p('a', 'nobles-seize-power', 104,
  'Nobles saw that William’s successors were weak and tried to seize power. Warfare broke down law and order.',
  'Over time, various nobles, seeing that William’s successors were weak, tried to seize power. This led to constant warfare and a general breakdown of law and order.',
  'Exactly two adult medieval noblemen stand at a distance from each other on an open field, each with one sheathed sword and plain shield. Their expressions are tense, with no active fighting, injury, soldiers, horses or buildings. Chain-mail shirts, no full plate armor.',
  'Power-hungry lords fought for control.', ['successor'], core=True)
p('a', 'ordinary-people-suffer', 104,
  'Ordinary people faced hard times. Armies robbed people and killed those who resisted.',
  'For ordinary people, these were hard times. Armies robbed people and killed anyone who resisted.',
  'Exactly one peasant woman and one peasant man stand unharmed beside an empty open wooden chest in a modest room, looking worried. No soldiers, active robbery, violence, bodies, injuries, weapons or children. Dignified non-graphic image of worried ordinary people.',
  'The fighting hurt ordinary people.')
p('a', 'higher-taxes', 104,
  'Lords raised taxes on their estates because they needed money to fight wars.',
  'Lords needed money to fight their wars, so they increased taxes on their estates.',
  'Exactly one adult peasant places a small plain cloth money pouch on a wooden table before exactly one adult lord in a stone manor room. A few plain unmarked metal discs lie on the table. No text, numerals, weapons, guards or extra people.',
  'Wars meant higher taxes for people on the estates.')
p('a', 'unsafe-trade', 104,
  'Trade could not be carried out safely, so businesses suffered.',
  'Trade could not be conducted safely, so businesses suffered.',
  'Exactly one adult merchant stands hesitantly beside a small handcart carrying bundled plain goods on a country path. The merchant looks down the empty road. No attack, armed people, animals, village, bridge, writing or other people.',
  'Unsafe trade made businesses suffer.', core=True)

p('b', 'williams-great-grandson', 104,
  'Henry II was William the Conqueror’s great-grandson.',
  'Henry II was the great-grandson of William the Conqueror.',
  'Exactly one young adult Henry II stands calmly in a plain stone hall, hands resting at his sides. '+HENRY+' No crown yet, family portraits, family tree, other people, writing or symbols.',
  'Henry belonged to William’s family.', core=True)
p('b', 'too-young-to-rule', 104,
  'Henry was only two when his grandfather, Henry I, died. A cousin took the throne because Henry was so young.',
  'When Henry was only two, his grandfather, Henry I, died. Because of Henry’s young age, the throne was taken by one of his cousins.',
  'Exactly one toddler Henry with reddish-brown hair in a simple wool tunic sits safely on a low cushion in a plain medieval room. No crown on the child, throne, dead grandfather, cousin, adult, weapons or writing.',
  'Henry did not become king when he was two.')
p('b', 'winning-support', 104,
  'At twenty-one, Henry won the support of a number of nobles.',
  'However, when Henry was twenty-one, he won the support of a number of nobles and was crowned King Henry II in Westminster Abbey, in December of 1154.',
  'Exactly one young adult Henry II stands with exactly two adult nobles in a plain stone hall. They face him attentively, empty hands and calm expressions. '+HENRY+' No crown yet, kneeling oath, swords, manuscript, ceremony or extra people.',
  'Support from nobles helped Henry become king.', core=True)
p('b', 'crowned-in-westminster', 104,
  'Henry was crowned in Westminster Abbey in December 1154.',
  'However, when Henry was twenty-one, he won the support of a number of nobles and was crowned King Henry II in Westminster Abbey, in December of 1154.',
  'Exactly one young adult Henry II stands already wearing a simple plain gold circlet inside a twelfth-century abbey with stone walls and round arches. '+HENRY+' No person placing the crown, bishop, crowd, throne, Gothic spires, lettering or other people.',
  'Henry II became England’s king.', core=True)
p('b', 'bright-with-a-temper', 105,
  'Henry was bright and educated. He spoke French and Latin, but little English. Usually gentle, he also had a terrible temper.',
  'Bright and well-educated, Henry spoke French and Latin, but he did not speak much English. Usually he was good-natured and gentle, but he was known to have a terrible temper.',
  'Exactly one adult Henry II sits thoughtfully beside a closed plain book in a modest stone chamber. '+HENRY+' Attentive serious expression, no rage, attack, speech marks, open text or other people.',
  'Henry had both a gentle side and a fierce temper.')

p('c', 'the-sport-of-hawking', 105,
  'Henry loved hunting and hawking. Hawking used trained falcons and other birds of prey to capture birds.',
  'Henry loved to hunt, and he loved to go hawking. Hawking was a sport that used trained falcons and birds of prey to capture other birds.',
  'Exactly one adult Henry II stands on an open grassy field watching exactly one trained falcon flying nearby. '+HENRY+' No captured prey, killing, blood, weapons, horse, dogs, buildings, other birds or people.',
  'Hawking used trained hunting birds.', core=True)
p('c', 'a-bird-on-his-glove', 105,
  'Henry liked traveling with a favorite bird perched on his leather glove. Hunting birds were treated with care.',
  'These hunting birds were treated with care, like expensive hunting dogs. Henry loved to travel around with a favorite bird perched on his leather glove.',
  'Exactly one adult Henry II walks slowly on an empty country path, holding his gloved left forearm level. Exactly one calm falcon perches securely on his leather glove. '+HENRY+' No horse, prey, dogs, buildings, writing or extra people.',
  'A leather glove held his favorite bird.')
p('c', 'birds-in-the-banquet-hall', 105,
  'Henry and his nobles often brought trained birds into the banquet hall and fed them treats.',
  'He and his nobles often brought their trained birds to the banquet hall and fed them treats.',
  'Exactly one adult Henry II and one adult noble sit at a wooden banquet table in a plain stone hall. Each has exactly one trained falcon perched on a leather glove; each offers his bird a tiny indistinct morsel. '+HENRY+' No dead prey, bones, blood, written menus, other animals or people.',
  'The hunting birds received careful treatment.')
p('c', 'stronger-than-the-lords', 105,
  'Henry wanted to end England’s wars and make the king stronger than the lords.',
  'Henry was full of energy and ideas. He was determined to end the wars that had plagued England. He also intended to make sure the king would always be stronger than the lords who served him.',
  'Exactly one adult Henry II stands firmly in a stone hall before exactly two attentive adult nobles. '+HENRY+' All hands empty; no court documents, threats, kneeling, weapons, maps or extra people.',
  'Henry wanted the king to be number one.', core=True)
p('c', 'challenging-powerful-lords', 105,
  'One of Henry’s first acts was to go into battle against lords who had become too powerful.',
  'One of his first acts as king was to take to the field of battle and go after lords who had grown greedy and too powerful.',
  'Exactly one adult Henry II on exactly one horse leads exactly two adult soldiers on foot across an open field before any fighting. '+HENRY+' Henry wears a chain-mail shirt under his mantle; '+MAIL+' Sheathed swords only, no enemy, active combat, injury, buildings or extra people.',
  'He challenged lords who threatened his power.')

p('d', 'more-than-an-army', 105,
  'Henry realized that a strong army was not enough. He also needed laws and government.',
  'Henry soon realized that he needed more than a good army to be a strong leader. He needed laws and government to make sure the kingdom ran in an orderly manner.',
  'Exactly one adult Henry II sits with exactly one adult adviser at a plain wooden table in a stone room. One closed plain book lies on the table. '+HENRY+' No weapons, soldiers, maps, readable text or extra people.',
  'Laws and government mattered, too.', ['government'], core=True)
p('d', 'different-courts', 106,
  'The court system was confusing. Lords, the king, and the Church controlled different courts.',
  'The court system was very confusing. Lords were in charge of the courts for certain types of crimes in certain places. The king was in charge of other courts, and the Church was in charge of still others.',
  'Exactly one adult lord sits behind a simple wooden table hearing exactly two adults in a plain medieval courtroom. The lord wears a wool tunic and mantle. No king, priest, jury, modern judge wig, gavel, scales, documents, written signs or extra people.',
  'Different authorities ran different courts.', ['court'])
p('d', 'trials-by-combat', 106,
  'Some accused people had to try to prove their innocence through combat.',
  'There were also different types of trials. In some trials, people accused of crimes might be forced to “prove” their innocence through combat; or they might be forced to pick up a red-hot piece of iron with a bare hand.',
  'An empty medieval courtyard with exactly two sheathed swords and two plain shields resting unused on a low wooden bench. No people, active combat, ordeal, hot iron, fire, injury, blood, bodies, writing or modern objects.',
  'Some trials depended on fighting.', ['trial'])
p('d', 'a-dangerous-test', 106,
  'Other trials forced a person to handle red-hot iron. If the hand did not heal quickly, the person was considered guilty.',
  'If the hand didn’t heal quickly, the person was considered guilty.',
  'An empty simple medieval courtroom: one plain wooden table and one bench in a stone room with ordinary daylight. No people, hot iron, fire, punishment equipment, weapons, hand, injury, blood, body, writing, symbols or modern objects.',
  'This test judged how quickly a hand healed.')
p('d', 'administrators-for-the-law', 106,
  'Henry set up a group of administrators to run the legal system.',
  'Henry II set up a group of administrators who could run the legal system.',
  'Exactly two adult medieval administrators in plain wool robes work together at a low wooden table in a stone room. Each has one closed plain book; one holds a quill above an empty inkwell. No visible manuscript page, letters, king, modern office objects or extra people.',
  'Administrators helped run the system.', ['administrator'], core=True)
p('d', 'meetings-for-fairer-law', '106-107',
  'Henry met with nobles and Church leaders. He ordered a fairer legal system and the right to trial by jury.',
  'In these meetings, Henry ordered a fairer legal system and the right to trial by jury.',
  'Exactly one adult Henry II, one adult noble and one adult Church leader sit together around a plain wooden table in a stone room. '+HENRY+' The Church leader wears a simple cream robe and has a bare head; no ornate hat. Empty table, no manuscript, other people or weapons.',
  'Henry called for a fairer system.')
p('d', 'judges-travel', 106,
  'Judges appointed by the king traveled to hear cases.',
  'Royally appointed judges traveled to hear cases.',
  'Exactly one adult medieval judge in a plain wool robe sits behind a simple wooden table under a tree, listening to exactly two adult people standing before him. Rural grass setting; no buildings, horse, guard, king, wig, gavel, scales, writing or extra people.',
  'Judges took the king’s courts on the road.')
p('d', 'hearing-the-evidence', 107,
  'The people on a jury first hear evidence.',
  'The job of people on a jury is to first hear evidence and then decide whether they think the accused person is guilty or innocent.',
  'Exactly four adult medieval jurors in plain wool clothing sit together on wooden benches, listening attentively to exactly one standing adult speaker in a modest stone courtroom. No king, judge, accused prisoner, chains, wig, gavel, documents or extra people. Four jurors are a visual sample, not a claim about required jury size.',
  'First, a jury listens to the evidence.', ['jury'], core=True)
p('d', 'deciding-the-case', 107,
  'After hearing evidence, a jury decides whether it thinks the accused person is guilty or innocent. Jury trials are still used today.',
  'The job of people on a jury is to first hear evidence and then decide whether they think the accused person is guilty or innocent. The jury system Henry began is still in use today.',
  'Exactly four adult medieval jurors in plain wool clothing sit together in quiet discussion around a wooden table in a modest stone room. No accused person, forced confession, punishment, chains, king, gavel, scales, writing or extra people. Four people represent a group, not a specified legal jury size.',
  'Then the jury reaches a decision.')

p('e', 'unreliable-support', 107,
  'Lords who did not fully support the king sometimes sent fewer soldiers than he needed.',
  'Lords who were not fully behind the king did not always support him. They often sent fewer soldiers than he needed.',
  'Exactly one adult Henry II stands in an open field facing exactly two arriving soldiers, looking concerned. '+HENRY+' '+MAIL+' No numerical diagram, ranks of absent soldiers, battlefield, buildings, writing or extra people.',
  'Henry could not always count on enough soldiers.')
p('e', 'requests-ignored', 107,
  'Sometimes lords completely ignored the king’s request for military help.',
  'Sometimes they completely ignored the king’s request for military aid.',
  'Exactly one adult medieval lord sits alone in a plain stone manor room with a closed plain book on a side table. He looks away with folded arms. No messenger, letter, writing, king, soldiers, weapons or extra people.',
  'Sometimes the king received no help at all.')
p('e', 'money-instead-of-soldiers', 107,
  'Henry introduced the shield tax. Lords had to send money instead of soldiers.',
  'Henry decided to change the law. He introduced the shield tax. The shield tax required lords to send money instead of soldiers.',
  'Exactly one adult lord stands before exactly one adult Henry II, placing a small plain cloth money pouch on a low wooden table in a stone hall. '+HENRY+' Several blank unmarked metal discs, no shield-shaped coins, soldiers, document, lettering or extra people.',
  'The shield tax replaced soldiers with money.', core=True)
p('e', 'his-own-soldiers', 107,
  'Henry could use the money to hire his own soldiers. They would be ready to fight and loyal to him.',
  'Henry could then use the money to hire his own soldiers. His own soldiers would be ready to fight and would be loyal to him.',
  'Exactly one adult Henry II stands with exactly three adult soldiers in an open training field. The soldiers face Henry attentively with sheathed swords and plain shields. '+HENRY+' '+MAIL+' No fighting, lords, buildings, numbers, writing or extra people.',
  'Henry’s soldiers would be loyal and ready.', core=True)
p('e', 'rebuilding-castles', 107,
  'Henry also began a program of rebuilding stone castles.',
  'Henry also started a program of rebuilding stone castles.',
  'Exactly two adult medieval builders in plain wool tunics set stone blocks into a low section of a stone castle wall under repair. Modest twelfth-century stone castle in view, no Gothic spires, cranes, modern equipment, writing, king, soldiers or extra people.',
  'Stone castles were rebuilt, too.')

p('f', 'a-family-of-rulers', 107,
  'A dynasty is a series of rulers from the same family. Henry and the kings who followed him formed the Plantagenet dynasty.',
  'dynasty, n. a series of rulers who are all from the same family',
  'Exactly one adult Henry II sits on a simple wooden throne in a plain stone hall. '+HENRY+' No invented relatives, future kings, family tree, symbols, lettering, portraits or other people.',
  'A dynasty connects rulers from one family.', ['dynasty'], core=True)
p('f', 'a-flower-and-a-name', 107,
  'Plantagenet probably came from the yellow Planta genista flower. Henry’s father liked wearing it as a badge.',
  'The name Plantagenet probably came from a yellow flower called Planta genista that Henry’s father liked to wear as a sort of badge or emblem.',
  'Close view of a small sprig of yellow broom flowers tucked into the shoulder fold of a plain wool mantle, representing the flower Henry’s father liked to wear. No visible face or hands, no emblem design, letters, numbers, coat of arms, extra objects or people.',
  'The Reader says the flower probably gave the family its name.')
p('f', 'the-first-plantagenet-king', 107,
  'Henry II was England’s first Plantagenet king.',
  'Henry II was the first Plantagenet king of England.',
  'Exactly one adult Henry II stands beside a plain wooden throne in a stone hall, wearing his simple gold circlet. '+HENRY+' No flower badge on Henry, future kings, genealogy, map, document, writing or other people.',
  'Henry began a long line of kings.', core=True)

vocab = {
    'successor': dict(w='successor', d='a person who becomes king, queen, or leader after the recent leader’s death'),
    'government': dict(w='government', d='a small group of people who have the authority to make rules for a much larger group, such as people living in a particular city, region, or country'),
    'court': dict(w='court', d='a place where legal matters are presented and decisions made about disputes or people who have broken the law'),
    'trial': dict(w='trial', d='a legal process used to decide if a person is guilty or innocent'),
    'administrator': dict(w='administrator', d='a person responsible for carrying out the day-to-day workings of an organization'),
    'jury': dict(w='jury', d='a group of people who listen to information presented during a trial in a court and make decisions about whether someone is guilty or innocent'),
    'dynasty': dict(w='dynasty', d='a series of rulers who are all from the same family'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    item = dict(id='mc-'+key, sec=sec, pg=pg, q=question, o=options,
                a=answer, src='Practice', evidence=evidence, why=why+f' (p. {pg})')
    if key in {'government', 'first-evidence'}:
        item.pop('sec')
    mc.append(item)


q('weak-successors', 'a', 104, 'What did nobles do when they saw that William’s successors were weak?',
  ['Tried to seize power', 'Gave up their estates', 'Closed every court', 'Stopped fighting forever'], 0,
  'Over time, various nobles, seeing that William’s successors were weak, tried to seize power.', 'Nobles tried to seize power.')
q('taxes', 'a', 104, 'Why did lords increase taxes on their estates?',
  ['To buy flowers for Henry', 'They needed money to fight their wars.', 'To teach everyone Latin', 'To pay for all the trained birds'], 1,
  'Lords needed money to fight their wars, so they increased taxes on their estates.', 'The lords needed money for wars.')
q('trade', 'a', 104, 'Why did businesses suffer?',
  ['All people stopped buying goods.', 'Every lord became a merchant.', 'Trade could not be conducted safely.', 'The king sold every estate.'], 2,
  'Trade could not be conducted safely, so businesses suffered.', 'Trade could not be conducted safely, so businesses suffered.')
q('family', 'b', 104, 'How was Henry II related to William the Conqueror?',
  ['He was William’s father.', 'He was William’s brother.', 'He was William’s cousin.', 'He was William’s great-grandson.'], 3,
  'Henry II was the great-grandson of William the Conqueror.', 'Henry II was William’s great-grandson.')
q('cousin', 'b', 104, 'Who took the throne because Henry was very young?',
  ['One of Henry’s cousins', 'A traveling judge', 'A merchant', 'A trained falcon'], 0,
  'Because of Henry’s young age, the throne was taken by one of his cousins.', 'One of Henry’s cousins took the throne.')
q('coronation', 'b', 104, 'Where was Henry II crowned king?',
  ['In a hunting field', 'In Westminster Abbey', 'At a merchant’s workshop', 'On a country road'], 1,
  'However, when Henry was twenty-one, he won the support of a number of nobles and was crowned King Henry II in Westminster Abbey, in December of 1154.', 'He was crowned in Westminster Abbey.')
q('hawking', 'c', 105, 'What did hawking use to capture other birds?',
  ['Fishing boats', 'Wooden carts', 'Trained falcons and birds of prey', 'Court administrators'], 2,
  'Hawking was a sport that used trained falcons and birds of prey to capture other birds.', 'Hawking used trained birds of prey.')
q('glove', 'c', 105, 'Where did Henry’s favorite bird perch while he traveled?',
  ['On his crown', 'Inside his book', 'On a tax pouch', 'On his leather glove'], 3,
  'Henry loved to travel around with a favorite bird perched on his leather glove.', 'The bird perched on Henry’s leather glove.')
q('goal', 'c', 105, 'What did Henry intend the king to be?',
  ['Stronger than the lords who served him', 'Less powerful than every lord', 'A servant to every merchant', 'The keeper of every court’s birds'], 0,
  'He also intended to make sure the king would always be stronger than the lords who served him.', 'Henry wanted the king to be stronger than the lords.')
q('government', 'd', 105, 'Besides a good army, what did Henry need for an orderly kingdom?',
  ['More banquet treats', 'Laws and government', 'A different flower badge', 'More hawking gloves'], 1,
  'He needed laws and government to make sure the kingdom ran in an orderly manner.', 'Henry needed laws and government.')
q('administrators', 'd', 106, 'Who did Henry set up to run the legal system?',
  ['A group of falconers', 'A group of merchants', 'A group of administrators', 'A group of castle builders'], 2,
  'Henry II set up a group of administrators who could run the legal system.', 'Administrators could run the legal system.')
q('judges', 'd', 106, 'What did royally appointed judges travel to do?',
  ['Train birds', 'Gather flowers', 'Rebuild castles', 'Hear cases'], 3,
  'Royally appointed judges traveled to hear cases.', 'The judges traveled to hear cases.')
mc.append(dict(id='mc-unit-q17', sec='d', pg=107, src='Unit test',
               q='How did the introduction of trial by jury by Henry II help create a fairer legal system?',
               o=['With a jury trial, a king could no longer force lords to go to court.',
                  'With a jury trial, a king could not use the shield tax.',
                  'With a jury trial, the king decided whether someone was innocent or guilty.',
                  'With a jury trial, a group of people considered the evidence and decided whether someone was innocent or guilty.'], a=3,
               why='A jury hears evidence and decides whether the accused person is guilty or innocent. (p. 107)'))
q('first-evidence', 'd', 107, 'What does a jury do first?',
  ['Hear evidence', 'Send money to the king', 'Fight a battle', 'Choose a new king'], 0,
  'The job of people on a jury is to first hear evidence and then decide whether they think the accused person is guilty or innocent.', 'A jury first hears evidence.')
q('shield-tax', 'e', 107, 'What did the shield tax require lords to send?',
  ['Trained hunting birds', 'Money instead of soldiers', 'Yellow flowers', 'Judges instead of money'], 1,
  'The shield tax required lords to send money instead of soldiers.', 'The shield tax required money instead of soldiers.')
q('castles', 'e', 107, 'What did Henry begin rebuilding?',
  ['Wooden marketplaces', 'Hunting boats', 'Stone castles', 'Every estate’s farm'], 2,
  'Henry also started a program of rebuilding stone castles.', 'Henry began a program of rebuilding stone castles.')
mc.append(dict(id='mc-unit-q18', sec='e', pg=107, src='Unit test',
               q='How did introducing the shield tax make English kings more powerful?',
               o=['It gave them all the money in the kingdom.',
                  'They no longer had to rely on nobles for soldiers as they could now raise and pay for their own armies.',
                  'They could now print their own money.',
                  'It ended the need to fight wars in Europe.'], a=1,
               why='The king could use the money to hire his own soldiers, who would be ready and loyal to him. (p. 107)'))
q('dynasty', 'f', 107, 'What is a dynasty?',
  ['A group of trained birds', 'A system of fighting trials', 'A court that collects only coins', 'A series of rulers from the same family'], 3,
  'dynasty, n. a series of rulers who are all from the same family', 'A dynasty is a series of rulers from one family.')
q('plantagenet-first', 'f', 107, 'Who was the first Plantagenet king of England?',
  ['Henry II', 'William the Conqueror', 'Henry’s father', 'A court administrator'], 0,
  'Henry II was the first Plantagenet king of England.', 'Henry II was the first Plantagenet king.')
q('plantagenet-name', 'f', 107, 'What does the Reader say probably gave Plantagenet its name?',
  ['A leather hunting glove', 'A yellow flower called Planta genista', 'A stone castle near London', 'A new trial by jury'], 1,
  'The name Plantagenet probably came from a yellow flower called Planta genista that Henry’s father liked to wear as a sort of badge or emblem.', 'The name probably came from the yellow Planta genista flower.')

tf = []


def fib(key, sec, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})',
               dict(id='tf-'+key, evidence=evidence)])


fib('taxes-war', 'a', 'Lords increased taxes because they needed money for wars.', True, 104,
    'They increased taxes on their estates.', 'Lords needed money to fight their wars, so they increased taxes on their estates.')
fib('safe-trade', 'a', 'Trade was safe during the fighting between lords.', False, 104,
    'Trade could not be conducted safely, so businesses suffered.', 'Trade could not be conducted safely, so businesses suffered.')
fib('grandson', 'b', 'Henry II was William the Conqueror’s great-grandson.', True, 104,
    'Henry belonged to William’s family.', 'Henry II was the great-grandson of William the Conqueror.')
fib('always-gentle', 'b', 'Henry was always gentle and never had a temper.', False, 105,
    'He was usually gentle, but he had a terrible temper.', 'Usually he was good-natured and gentle, but he was known to have a terrible temper.')
fib('hawking-fish', 'c', 'Hawking was a sport that used trained fish to capture birds.', False, 105,
    'Hawking used trained falcons and birds of prey.', 'Hawking was a sport that used trained falcons and birds of prey to capture other birds.')
fib('bird-glove', 'c', 'Henry traveled with a favorite bird perched on his leather glove.', True, 105,
    'The hunting birds were treated with care.', 'Henry loved to travel around with a favorite bird perched on his leather glove.')
fib('judges-travel', 'd', 'Royally appointed judges traveled to hear cases.', True, 106,
    'The judges traveled to hear cases.', 'Royally appointed judges traveled to hear cases.')
fib('jury-tax', 'd', 'A jury’s main job was to collect the shield tax.', False, 107,
    'A jury hears evidence and decides whether the accused person is guilty or innocent.',
    'The job of people on a jury is to first hear evidence and then decide whether they think the accused person is guilty or innocent.')
fib('tax-birds', 'e', 'The shield tax required lords to send birds instead of soldiers.', False, 107,
    'It required lords to send money instead of soldiers.', 'The shield tax required lords to send money instead of soldiers.')
fib('loyal-soldiers', 'e', 'Henry’s own soldiers would be ready to fight and loyal to him.', True, 107,
    'Henry could hire his own soldiers with the money.', 'His own soldiers would be ready to fight and would be loyal to him.')
fib('first-plantagenet', 'f', 'Henry II was the first Plantagenet king of England.', True, 107,
    'He was the first king of this dynasty in England.', 'Henry II was the first Plantagenet king of England.')
fib('name-castle', 'f', 'The Reader says Plantagenet probably came from a stone castle’s name.', False, 107,
    'It probably came from a yellow flower called Planta genista.',
    'The name Plantagenet probably came from a yellow flower called Planta genista that Henry’s father liked to wear as a sort of badge or emblem.')

qa = [
    dict(id='qa-england', core=True, q='What was England like when Henry came to power?',
         model='William’s successors were weak, and nobles tried to seize power. There was constant warfare and a breakdown of law and order. Armies robbed people, and lords increased taxes for their wars. Trade could not be conducted safely, so businesses suffered.',
         modelSrc='sample', look=[dict(point='Describe the fighting and breakdown of law and order.', pg=104),
                                   dict(point='Explain how ordinary people and businesses suffered.', pg=104)]),
    dict(id='qa-pleasure', core=True, q='Why was Henry considered “a man of pleasure”?',
         model='Henry loved hunting and hawking. He traveled with a favorite bird on his leather glove. He and his nobles often brought their trained birds to the banquet hall and fed them treats.',
         modelSrc='sample', look=[dict(point='Name Henry’s favorite sports.', pg=105),
                                   dict(point='Describe how he cared for and traveled with his birds.', pg=105)]),
    dict(id='qa-courts', core=True,
         q='How did Henry change the court system in his kingdom? What additional information did you learn from the illustration and caption on page 106?',
         model='Henry set up administrators to run the legal system and held conferences with nobles and Church leaders. He began a jury system in which people heard evidence and decided whether the accused person was guilty or innocent. The illustration’s caption says that royally appointed judges traveled to hear cases.',
         modelSrc='sample', look=[dict(point='Explain the work of administrators.', pg=106),
                                   dict(point='Describe what a jury does.', pg=107),
                                   dict(point='Mention the judges who traveled to hear cases.', pg=106)]),
    dict(id='qa-shield-tax', core=True, q='What was the shield tax?',
         model='The shield tax required lords to send money instead of soldiers. Henry could use the money to hire his own soldiers. His own soldiers would be ready to fight and loyal to him.',
         modelSrc='sample', look=[dict(point='Say what lords had to send instead of soldiers.', pg=107),
                                   dict(point='Explain how the money helped Henry get loyal soldiers.', pg=107)]),
]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'
qa_evidence = {
    'qa-england': [[104, 'Over time, various nobles, seeing that William’s successors were weak, tried to seize power.'],
                   [104, 'This led to constant warfare and a general breakdown of law and order.'],
                   [104, 'Armies robbed people and killed anyone who resisted.'],
                   [104, 'Lords needed money to fight their wars, so they increased taxes on their estates.'],
                   [104, 'Trade could not be conducted safely, so businesses suffered.']],
    'qa-pleasure': [[105, 'Henry loved to hunt, and he loved to go hawking.'],
                    [105, 'Henry loved to travel around with a favorite bird perched on his leather glove.'],
                    [105, 'He and his nobles often brought their trained birds to the banquet hall and fed them treats.']],
    'qa-courts': [[106, 'Henry II set up a group of administrators who could run the legal system.'],
                  [106, 'He held several conferences with nobles and Church leaders.'],
                  [107, 'The job of people on a jury is to first hear evidence and then decide whether they think the accused person is guilty or innocent.'],
                  [107, 'The jury system Henry began is still in use today.'],
                  [106, 'Royally appointed judges traveled to hear cases.']],
    'qa-shield-tax': [[107, 'The shield tax required lords to send money instead of soldiers.'],
                      [107, 'Henry could then use the money to hire his own soldiers.'],
                      [107, 'His own soldiers would be ready to fight and would be loyal to him.']],
}
fill_specs = [
    ('power', 104, 'Over time, various nobles, seeing that William’s successors were weak, tried to seize power.', 'power'),
    ('taxes', 104, 'Lords needed money to fight their wars, so they increased taxes on their estates.', 'taxes'),
    ('great-grandson', 104, 'Henry II was the great-grandson of William the Conqueror.', 'great-grandson'),
    ('glove', 105, 'Henry loved to travel around with a favorite bird perched on his leather glove.', 'glove'),
    ('government', 105, 'He needed laws and government to make sure the kingdom ran in an orderly manner.', 'government'),
    ('administrators', 106, 'Henry II set up a group of administrators who could run the legal system.', 'legal'),
    ('cases', 106, 'Royally appointed judges traveled to hear cases.', 'cases'),
    ('money', 107, 'The shield tax required lords to send money instead of soldiers.', 'money'),
    ('castles', 107, 'Henry also started a program of rebuilding stone castles.', 'castles'),
    ('Plantagenet', 107, 'Henry II was the first Plantagenet king of England.', 'Plantagenet'),
]
fills = [dict(id='fill-'+key.lower(), s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]
cause = [
    dict(id='cause-wars', cause='Lords needed money to fight their wars.',
         effect='They increased taxes on their estates.',
         evidence='Lords needed money to fight their wars, so they increased taxes on their estates.'),
    dict(id='cause-trade', cause='Trade could not be conducted safely.',
         effect='Businesses suffered.',
         evidence='Trade could not be conducted safely, so businesses suffered.'),
    dict(id='cause-shield-tax', cause='The shield tax required lords to send money instead of soldiers.',
         effect='Henry could use the money to hire his own soldiers.',
         evidence='The shield tax required lords to send money instead of soldiers. Henry could then use the money to hire his own soldiers.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did the shield tax make the king more powerful?',
         premises=[dict(text='Lords sometimes sent fewer soldiers than Henry needed or ignored his request for military aid.', pg=107),
                   dict(text='The shield tax required money instead of soldiers, so Henry could hire his own soldiers.', pg=107)],
         starter='Before the shield tax… After it…',
         look=[dict(point='Explain the problem with depending on the lords for soldiers.', pg=107),
               dict(point='Explain why Henry’s own soldiers helped him.', pg=107)],
         talk='Why would loyalty matter as much as the number of soldiers?'),
    dict(id='deep-compare', level='compare', q='How was trial by jury different from the earlier trials described in the Reader?',
         premises=[dict(text='Some earlier trials used combat or red-hot iron.', pg=106),
                   dict(text='A jury first hears evidence and then decides whether the accused person is guilty or innocent.', pg=107)],
         starter='In the earlier trials… With a jury…',
         look=[dict(point='Name one earlier way people were judged.', pg=106),
               dict(point='Explain the role of evidence in a jury trial.', pg=107)],
         talk='Why might listening to evidence help make the system fairer?'),
    dict(id='deep-whatif', level='whatif', q='Imagine Henry still had to depend on lords for all his soldiers. What might happen if they ignored him?',
         premises=[dict(text='Lords sometimes completely ignored the king’s request for military aid.', pg=107),
                   dict(text='Henry wanted the king to be stronger than the lords.', pg=105)],
         starter='If the lords ignored him, Henry might…',
         look=[dict(point='Maybe Henry would have too few soldiers when he needed them.', pg=107),
               dict(point='Explain why that might make it harder to be stronger than the lords.', pg=105)],
         talk='How did the shield tax address that problem?'),
    dict(id='deep-judge', level='judge', q='Which change do you think helped Henry lead more: his own soldiers or his changes to the courts?',
         premises=[dict(text='Henry’s own soldiers would be ready to fight and loyal to him.', pg=107),
                   dict(text='Henry set up administrators for the legal system and began a jury system.', pg='106-107')],
         starter='I think… helped more because…',
         look=[dict(point='Use a fact about soldiers or courts to support your choice.', pg='106-107'),
               dict(point='Explain your reason. Either choice can be supported.', pg='106-107')],
         talk='Why might someone choose the other change?'),
]
lesson = dict(
    meta=dict(pages='102 to 107', standard=2),
    sections=dict(a='Weak Kings and Trouble', b='Henry Becomes King', c='Pleasure and Power',
                  d='Law and Order', e='The Shield Tax', f='A Long Line of Kings'),
    panels=panels,
    bq=dict(question='How did the shield tax benefit King Henry II and future kings?',
            placeholder='Think about money, soldiers, readiness, and loyalty.',
            boardTitle='From unreliable help to loyal soldiers',
            reasons=[['A problem with support', 'Lords did not always send enough soldiers.', 25],
                     ['Money instead of soldiers', 'The shield tax required lords to send money.', 27],
                     ['The king’s own soldiers', 'The king could use the money to hire soldiers himself.', 28],
                     ['Ready and loyal', 'Those soldiers would be ready to fight and loyal to the king.', 28]],
            summary='The shield tax let the king collect money instead of relying on lords to send soldiers. He could hire his own soldiers, who would be ready to fight and loyal to him.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts. The marked Unit test questions keep the Teacher Guide’s wording and answers.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Every completed sentence comes from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. The sample answers follow the Reader.', items=qa),
    timeline=[dict(year='1154', text='Henry II became the king of England. During his reign, he challenged opposing lords and introduced the shield tax.')],
    cause=cause, deep=deep, badge=dict(name='Henry II History Explorer'))
keys = dict(source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q17/Q18, printed p. 193/PDF 199, official keys d/b at printed p. 214/PDF 220. Q28 jury definition g at printed p. 195/PDF 201, key g at p. 214. Visually verified and appended to tg.txt. Chapter14 Timeline Image Card in report.txt supplies 1154. No activity page exists for this chapter.',
            answers={'mc-unit-q17': 3, 'mc-unit-q18': 1}, vocab=list(vocab), bqPoints=4, timelineYears=['1154'],
            officialTimelineCards=[dict(year='1154',
                                        text='In 1154, Henry II became the king of England. During his reign, he challenged opposing lords and raised taxes.',
                                        displayed=False,
                                        reason='The Reader says Henry introduced the shield tax; raised taxes could imply an increase. The displayed timeline keeps the verified date and uses the Reader’s specific description instead.')],
            officialMatching=[dict(id='unit-q28', term='jury', officialAnswer='g',
                                   definition='a group of people who listen to information during a trial to decide whether a person is guilty or innocent',
                                   scored=False, reason='The original whole-unit matching exercise is preserved as a source record; the chapter word-matching game uses the Reader vocabulary definition.')])
# The exact Reader sentence crosses a page break after “and”; raw extraction
# inserts the vocabulary sidebar and page number before its second half.
split_quote = 'In these meetings, Henry ordered a fairer legal system and the right to trial by jury.'
split_norm = norm(split_quote)
split_key = split_norm[:24]+'-'+hashlib.sha1(split_norm.encode()).hexdigest()[:8]
(W/'align-exceptions.txt').write_text('book|'+split_key+'|Exact sentence visually checked on printed pp. 106–107 (PDF 112–113). Raw extraction places the p. 106 vocabulary sidebar and p. 107 number between its two halves. No wording is changed.\n')
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} core Q&A')
