from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch08-life-in-a-castle'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep all faces and action below the upper quarter, with sky or the same room continuing naturally to every edge. No frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
panels, scenes = [], []


def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    image = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=image + '.webp', alt=caption,
               caption=caption, book=book, vocab=list(vocab),
               bubbles=[dict(who='Guide', kind='speech', text=bubble,
                             x=6, y=5, w=88, notail=True)])
    if core:
        row['core'] = True
    panels.append(row)
    scenes.append((image, scene + SUFFIX))


p('a', 'real-castles', 58,
  'Castles are real, even though fairy tales add imaginary characters. Medieval castles still stand in Europe.',
  'Castles are real, however, even if some of the characters in these stories are not. Even today you can see medieval castles all over Europe.',
  'A single medieval European stone castle stands on a grassy rise, with a central stone keep and plain enclosing stone wall. Wide distant view in natural daylight. No people, animals, roads, flags, modern visitor equipment or magical figures. This is a real-looking castle, not a fairy-tale palace.',
  'Let’s explore real castle life.')
p('a', 'built-for-protection', 58,
  'Kings and some nobles built castles to defend themselves and their estates against attacks.',
  'Castles were designed to be fortresses. Kings and some nobles built castles to defend themselves and their estates against attacks.',
  'Exactly one adult noble in a plain wool cloak and one adult guard in a knee-length mail shirt stand inside the closed gateway of an early stone castle. They look toward the heavy wooden doors. The stone castle wall and gateway fill the background. No crowd, attackers, crowns, plate armor or other buildings.',
  'Defense was a castle’s main purpose.', ['fortress'], True)
p('a', 'high-ground', 58,
  'Forts usually stood on high ground, where defenders could look down on an attacking enemy.',
  'The forts were usually built on high ground. This way the defenders could look down on the attacking enemy.',
  'Exactly one adult guard wearing a knee-length mail shirt and simple iron helmet stands behind a low stone parapet of a hilltop castle. Over his shoulder the view opens downward to an empty grassy slope. No enemy figures, animals, other settlements or plate armor.',
  'High ground gave defenders a view from above.')
p('a', 'wooden-fort-and-moat', 58,
  'Early medieval forts had wooden fences. A surrounding ditch, called a moat, was often filled with water.',
  'In the early Middle Ages, people built wooden forts, with wooden fences around them. Surrounding the fence was a big ditch, called a moat, that was often filled with water.',
  'One simple early medieval wooden fort on a grassy rise, enclosed by a timber palisade fence with a broad water-filled ditch outside it. A single plain timber shelter is visible inside. Natural ground-level exterior view. No people, animals, stone castle, stone towers, drawbridge, labels or cutaway diagram.',
  'A moat was a ditch around the fort.')
p('a', 'wood-could-burn', 58,
  'Wooden castles were easy to build, but flaming arrows could set them on fire.',
  'Wooden castles were easy to build, but they provided little protection against flaming arrows.',
  'Close natural view of one flaming arrow embedded in the wooden palisade of an early medieval fort. A small patch of flame catches on the timber; no spreading disaster. Empty outdoor scene, with no people, animals, bodies, additional arrows or other buildings.',
  'Wood offered little protection from flaming arrows.')
p('a', 'building-in-stone', 58,
  'Stone offered better protection. By the year 1000, many stone castles were being built in different parts of Europe.',
  'Kings and nobles realized that they needed to build castles out of stone to get any real protection from invaders. It was certainly a lot more work. But, by the year 1000, many stone castles were being built in different parts of Europe.',
  'Exactly two adult builders in plain wool tunics carefully place one heavy stone block on a low unfinished castle wall. Behind them stands part of an early stone castle keep, still being constructed. A few stone blocks lie nearby. No machinery, cranes, extra workers, animals, battlemented fantasy towers or written plans.',
  'Stone meant more work, but stronger protection.', core=True)

p('b', 'watching-from-a-hill', 59,
  'Builders chose a place they could defend. Hilltops and high watchtowers helped soldiers spot approaching enemies.',
  'A hilltop was easier to defend. Soldiers could see their enemies coming. Castles had high watchtowers for spotting approaching enemies.',
  'Exactly one adult castle guard in a plain tunic, mail shirt and simple iron helmet watches the landscape from a high stone watchtower on a hilltop. Show his body in the lower half of the picture with the watchtower wall and broad empty valley beyond. No attackers, animals, flags or distant towns.',
  'Location was part of the defense.', core=True)
p('b', 'walls-and-water', 59,
  'Most castles had tall stone walls and a water-filled moat around them.',
  'Most castles were surrounded by tall stone walls and a water-filled moat.',
  'A low exterior view across a broad water-filled moat toward one tall medieval stone castle wall. The thick wall rises from the far bank. No people, animals, bridges, boats, nearby houses, diagram labels or cutaway view.',
  'Water and stone guarded the way in.')
p('b', 'the-drawbridge', 59,
  'A drawbridge could lower to make a roadway over the moat, or rise to remove it.',
  'Drawbridges could be lowered or raised to create or remove a roadway over the moat.',
  'Natural exterior view of one medieval stone castle gatehouse with exactly one timber drawbridge raised partway above its water-filled moat. The hinge joins the bridge deck to the gatehouse threshold; two simple chains support the free end. No people, animals, boats, second bridge, labels or comparison panels.',
  'The roadway could be raised away.', core=True)
p('b', 'extra-lines-of-defense', 59,
  'Some castles had more than one wall and moat, creating extra lines of defense.',
  'Some castles had more than one moat and more than one wall. Drawbridges could be lowered or raised to create or remove a roadway over the moat. These extra walls and moats provided additional lines of defense.',
  'One continuous natural view of a medieval castle from a nearby grassy rise: two nested stone walls with a moat outside each wall and the keep within. Show the walls and water as a believable landscape seen in perspective, not a plan, cutaway or labeled diagram. No people, animals, bridges or other settlements.',
  'Some castles had a second line of defense.')
p('b', 'underground-passages', 59,
  'Some castles had underground tunnels so soldiers could move between different parts of the castle.',
  'Some castles also had underground tunnels for moving soldiers between different parts of the castle.',
  'Inside one plain stone-lined underground castle passage, exactly two adult soldiers in mail shirts and simple helmets walk in the same direction toward a visible open doorway. Soft daylight from the doorway lights the corridor. No torches, weapons in use, extra soldiers, branches, labels or cross-section diagram.',
  'Some soldiers could move beneath the castle.')
p('b', 'walkways-on-the-walls', 59,
  'Walkways on the walls let defenders shoot arrows or drop heavy objects and hot oil toward attackers below.',
  'On top of the walls there were usually walkways from which soldiers could shoot arrows or dump boulders and hot oil down on the attacking enemy.',
  'Exactly two adult defenders wearing simple iron helmets and mail shirts stand on a broad walkway behind a medieval castle wall parapet. One holds a bow angled safely downward beyond the wall; the other stands near two large rounded stones resting on the walkway. No attackers visible, falling objects, oil, fire, injury, bodies, extra people or plate armor.',
  'Defenders could use weapons from above.')
p('b', 'the-keep', 59,
  'The keep was a central tower inside the castle walls.',
  'Within the castle walls was a central tower called a keep.',
  'A single broad stone keep rises within the walls of a medieval castle. View from the empty inner courtyard looking toward the keep doorway; the outer stone wall is visible at the sides. No people, animals, other towers, flags, palace domes, labels or cutaway diagrams.',
  'The central tower was called the keep.', core=True)

p('c', 'holding-out', 60,
  'The keep helped people hold out when an enemy surrounded the castle.',
  'The keep was built to help people hold out for a long time against an enemy who surrounded the castle.',
  'Exactly one adult guard in a simple mail shirt and one adult servant in a plain tunic stand just inside the stone doorway of a castle keep. A heavy closed timber door and thick stone walls show the enclosed space. Both are calm. No attackers, animals, extra people, weapons in use or supplies not named.',
  'A keep offered shelter during a long attack.')
p('c', 'work-and-food', 60,
  'In or near the keep were stables, workshops, a large oven, and a kitchen.',
  'In or near the keep were stables, workshops, a large oven, and a kitchen.',
  'Exactly one adult cook in a plain wool tunic works at a large built-in masonry oven in a medieval castle kitchen near the keep. A wooden table holds a simple loaf of bread. Stone walls and timber ceiling continue through the scene. No modern pots, tableware, machinery, extra people or animals.',
  'The castle had places to work and prepare food.', core=True)
p('c', 'a-well-and-animal-stalls', 60,
  'A well supplied water, and farm animals had stalls inside the castle.',
  'There was a well for water and stalls for farm animals.',
  'An empty medieval castle courtyard contains one stone-lined well with a simple wooden bucket and one low open-sided animal shelter with two empty stalls. Stone castle walls enclose the yard. No people, animals, pumps, iron machinery, labels or buildings beyond the castle.',
  'The well brought water from the ground.', ['well'])
p('c', 'storerooms', 60,
  'Storerooms held grain and other foods for the many people living inside the castle.',
  'There were also storerooms where grains and other foods were kept. These stores were not unlimited, however. Many people—kings, nobles, servants, and soldiers—lived inside a castle.',
  'Exactly one adult servant in a plain tunic stands in a stone castle storeroom beside several open sacks of grain and covered wooden food containers. The servant checks the stored food, with both hands visible. No written inventory, labels, barrels of drink, animals, additional people or modern shelving.',
  'Stored food supported many people.')
p('c', 'supplies-could-run-out', 60,
  'People could survive inside for many months, but food and supplies would eventually run out unless replaced.',
  'Unless food and supplies were replaced, they would eventually be used up. The chickens would stop laying eggs, and the cows would stop giving milk. Still, people could survive behind a castle’s walls for many months.',
  'Exactly one adult servant in a plain tunic looks into a nearly empty grain sack in a medieval castle storeroom. Two empty baskets rest on a shelf nearby. Show an ordinary healthy person, not starvation. No food delivery, animals, written inventory, extra people or scenes outside the room.',
  'Strong walls could not make supplies last forever.', core=True)

p('d', 'strong-but-not-unbeatable', 60,
  'A castle was a strong fort, but patient, well-armed attackers could capture it.',
  'Castles were strong forts, but well-armed, patient attackers could take a castle.',
  'Exactly two adult attacking soldiers in simple iron helmets and mail shirts stand on open ground at a distance from one medieval stone castle. One carries a plain shield; the other holds an unstrung bow downward. They study the closed castle gates without charging. No horses, extra soldiers, siege machines, plate armor, flames or injuries.',
  'Strong defenses did not make a castle unbeatable.')
p('d', 'the-battering-ram', 60,
  'Many soldiers used a huge log as a battering ram against strong, ironclad castle doors.',
  'The battering ram was one method used by attackers. Many soldiers were required to hold up a huge log that was banged against the heavy, ironclad castle doors until the doors broke open.',
  'Exactly seven adult attacking soldiers in plain tunics, mail shirts and simple iron helmets hold one huge horizontal bare log together at waist height. Its front end faces heavy iron-strapped wooden doors in a stone castle gateway. The log is not suspended from a machine. No extra people, defenders, falling missiles, injuries, animals or plate armor.',
  'The heavy log struck the doors again and again.')
p('d', 'fire-inside-stone-walls', 60,
  'Stone walls did not protect everything from fire. Inside were wooden buildings, hay, and other things that could burn.',
  'Attackers also shot flaming arrows into the keep. The walls may have been stone, but castles still had buildings within made out of wood. They also had hay in the stables, and other items that could catch fire.',
  'Inside a stone castle courtyard, a small wooden stable contains a visible pile of hay. Exactly one flaming arrow has landed in the empty dirt near the stable, with a tiny flame at its tip. No people, animals, injuries, burning hay, major blaze, other arrows or extra buildings.',
  'Wood and hay could still catch fire.')
p('d', 'undermining-the-walls', 61,
  'Attackers sometimes dug beneath castle walls to weaken them until they collapsed.',
  'Sometimes attackers would dig tunnels under the stone walls and weaken them to the point of collapse.',
  'A natural ground-level view at the outside base of a medieval castle wall. Exactly two adult attackers in plain wool tunics are digging into a small dark tunnel entrance beneath the wall, using simple short-handled tools. Show only the visible tunnel mouth, not a cutaway. The wall remains standing; no collapse, injury, trapped people, bones, animals or extra soldiers.',
  'Some attackers tried to weaken the walls from below.')
p('d', 'the-siege', 61,
  'Direct attacks rarely worked. In a siege, attackers surrounded the castle and blocked food, weapons, and other supplies.',
  'Nevertheless, since castles were so strong, direct attack rarely worked. Most attackers relied on siege, or blockade, to win. In a siege, an attacking army would surround the castle so that food, weapons, and other supplies could not reach the people inside.',
  'Exactly six adult attacking soldiers in plain wool tunics, mail shirts and simple helmets stand spaced across the only visible approach road outside one distant stone castle with closed gates. Two hold shields and four hold spears upright at rest. The scene illustrates a blockade from one side; no flags, carts, civilians, horses, extra soldiers, tents or modern objects.',
  'A siege cut off the castle’s supplies.', ['siege'], True)
p('d', 'waiting-out-the-defenders', 61,
  'Castles prepared for sieges, but their supplies could run out. Then attackers would try to take over.',
  'Castles were prepared for sieges. But after weeks their supplies would run out. Then the attackers would attempt to take over the castle.',
  'Exactly two adult castle defenders in plain wool tunics and mail shirts stand inside a stone storeroom, looking at one empty grain bin and one nearly empty sack. Both remain healthy and calm. No signs of starvation, dead animals, enemies, extra people, clocks, writing or modern objects.',
  'Waiting could weaken a castle’s defense.')
p('d', 'siege-towers', 61,
  'Attackers rolled tall wooden siege towers up to the walls, then climbed over from the towers.',
  'Attackers used siege towers, tall wooden towers that rolled on wheels and could hold soldiers. These towers were rolled up to the castle walls. Soldiers climbed up the towers and over the castle walls.',
  'One tall plain wooden siege tower on four broad wooden wheels stands immediately beside one medieval stone castle wall. Exactly two adult attackers in mail shirts and simple helmets are visible: one climbs the tower ladder inside its open side, and one at the top steps toward the castle wall. No extra soldiers, defenders, falling people, injury, flames, horses, labels or cutaway diagram.',
  'The tower gave attackers a way over the wall.', core=True)
p('d', 'a-small-army-could-hold-out', 61,
  'A small army inside a castle could hold out for quite a while against a much larger force.',
  'Nevertheless, a castle was a strong fortress. A small army inside could hold out for quite a while against a much larger attacking force.',
  'Exactly three adult castle defenders in simple mail shirts and iron helmets stand spaced behind a solid stone parapet inside a medieval castle. They look outward calmly, with bows lowered. This close view shows only defenders and their protective wall; no attackers, animals, flags or other buildings.',
  'The walls helped a smaller force resist.')
p('d', 'help-from-other-vassals', 61,
  'A king or noble under siege tried to call other vassals for help. Attackers might have to face another army too.',
  'A king or noble under siege would try to get word to other vassals to come to his aid. An army surrounding the castle had to be prepared to fight both the castle troops and another army.',
  'Exactly one adult noble in a plain wool cloak stands beside one adult soldier in a mail shirt in a stone castle chamber. The noble speaks quietly while the soldier listens. One small window shows an empty sky. No letter, map, writing, messenger escaping, extra people, weapons in use or animals.',
  'Help might come from outside the castle.')

p('e', 'expensive-but-uncomfortable', 62,
  'Early castles were costly to build, yet cold, drafty, and even smelly to live in.',
  'Castles were very expensive to build, but that doesn’t mean that they were very comfortable to live in. In fact, by today’s standards, living in an early castle would have been awful. These castles were cold, drafty, and even smelly places.',
  'Exactly one adult servant in a plain wool tunic and cloak sits on a simple wooden bench inside a bare early medieval castle hall. The person draws the cloak close for warmth. Rough stone walls and a small open window show the austere room. No luxury furnishings, tapestry, fireplace, ice, snow indoors, other people or animals.',
  'A strong castle was not always a comfortable home.')
p('e', 'sleeping-in-the-great-hall', 62,
  'Most people lived and ate in the Great Hall. Many slept on its floor, using clothes for warmth.',
  'Most people lived and ate in the Great Hall, the largest room in the castle. In early castles the king, or noble, and his family might have had beds in the corner of the hall. Everyone else slept on the floor, often piling any clothes they happened to have under and over themselves for warmth.',
  'Exactly three adults in plain wool clothing sleep peacefully on the floor of one early medieval castle Great Hall. Folded and spread wool clothing lies beneath and over them. Keep their faces and bodies in the lower half. No mattresses, straw beds, pillows, modern blankets, private partitions, animals, servants standing or extra people.',
  'The largest room was also a shared sleeping space.', core=True)
p('e', 'meals-and-benches', 62,
  'Important people probably had chairs; others sat on benches. After meals, tables were moved aside for sleeping.',
  'The Great Hall was also used for meals. Again, only very important people would probably have had chairs to sit in, and everyone else would have sat on long benches alongside tables. After everyone had eaten, the tables were put aside to provide room to sleep.',
  'In a plain early medieval castle Great Hall, exactly one adult noble in a simple cloak sits on a wooden chair at the end of a long table, and exactly three adults in plain tunics sit on a long bench beside it. Plain bowls and simple food sit on the table. No thrones, crowns, forks, goblets, animals, additional diners or elaborate tapestries.',
  'One hall had to serve several purposes.')
p('e', 'an-open-hearth', 62,
  'Some early halls had no fireplace. An open fire burned in a stone hearth in the middle of the room.',
  'Some early halls did not even have fireplaces. An open fire was built in a stone hearth in the center of the room.',
  'A small open wood fire burns within a low stone hearth in the center of an empty early medieval castle Great Hall. Rough stone walls and a high plain timber ceiling surround it. No people, animals, chimney, wall fireplace, candles, lamps, modern stove or writing.',
  'An open hearth supplied heat in some early halls.')
p('e', 'keeping-clean-was-hard', '62-63',
  'Dogs roamed the Great Hall. Waste from wall closets fell outside, and servants had few chances to wash.',
  'It was hard to keep these castles clean. Dogs were allowed to run free in the Great Hall.',
  'Exactly two ordinary dogs walk freely across the floor of an otherwise empty early medieval castle Great Hall. One plain wooden bench and table stand beside a rough stone wall. No people, food scraps, visible waste, toilets, injuries, additional animals or modern cleaning tools.',
  'Daily life included problems of cleanliness.')

p('f', 'more-comfortable-rooms', 63,
  'Over time, castles became more comfortable, especially for kings and nobles. Fireplaces, beds, and private bedrooms were added.',
  'Over time, castles did become more comfortable, especially for the kings and nobles who lived in them. Fireplaces were added. More people had beds and their own bedrooms.',
  'An empty later medieval castle bedroom with one simple timber bed and one built-in stone wall fireplace. A small wood fire burns safely in the fireplace. Use wool bed coverings and plain furniture. No people, animals, chandeliers, modern glass, ornate palace decoration, writing or wall tapestries.',
  'Comfort improved, especially for rulers.', core=True)
p('f', 'tapestries-against-drafts', 63,
  'Tapestries and wood paneling on cold stone walls helped cut down drafts.',
  'Cold stone walls were hung with tapestries or even paneled with wood to cut down on drafts.',
  'Exactly two adult servants in plain wool tunics hang one large woven tapestry against a bare stone wall in a medieval castle room. The tapestry shows only a simple woven tree and flower design, with no figures, symbols or letters. One servant stands on the floor holding its lower edge; the other stands on a low wooden stool securing its upper edge. No extra people, animals or modern tools.',
  'Wall hangings helped reduce drafts.', ['tapestry'], True)
p('f', 'evening-entertainment', 63,
  'Musicians, storytellers, and jugglers entertained people in the Great Hall, especially during dark winter evenings.',
  'The Great Hall was still a center of activity, though. Musical performers, storytellers, and jugglers entertained people while they ate dinner, and long into the evening, too. Various forms of entertainment were especially important during the dark winter nights, when the only source of light and warmth in the castle came from the fire in the Great Hall.',
  'In one medieval castle Great Hall at night, exactly one adult juggler in a plain colorful tunic tosses three plain wooden balls while exactly three adult guests seated on one bench watch. A fire in a wall hearth is the only visible light source. No musicians, extra guests, candles, lamps, animals, pointed hats, clown makeup or writing.',
  'The Great Hall remained a busy gathering place.')
p('f', 'castles-that-still-stand', 63,
  'Many castles were so well built that they still stand nearly a thousand years later.',
  'Castles were so well constructed that many still stand nearly a thousand years after they were built.',
  'A quiet view of one surviving medieval stone castle on a grassy rise, with weathered but standing stone walls and keep. No people, animals, modern roads, railings, visitor signs, cars, flags or other buildings. Natural continuous landscape, not a before-and-after scene.',
  'Many castle walls have lasted for centuries.')
p('f', 'warfare-changed', 63,
  'Thick walls defended against bows and arrows. Toward the end of the Middle Ages, cannons made castle walls easier to break down.',
  'During the early Middle Ages, foot soldiers used bows and arrows as their main weapons. You can see how those thick castle walls would be a good defense against a bow and arrow. But, toward the end of the Middle Ages, the use of cannons in battle made it easier to break down a castle’s walls.',
  'Close natural exterior view of a thick medieval castle stone wall with exactly two ordinary wooden arrows lying harmlessly on the empty ground at its base. The wall stands undamaged. No people, animals, cannons, cannonballs, gunpowder, firearms, smoke, explosions or modern objects. The picture illustrates the earlier bow-and-arrow defense only.',
  'New weapons changed how well castle walls protected people.', ['warfare'], True)

vocab = {
    'fortress': dict(w='fortress', d='a fort; a place that has been built to be strong enough to provide protection'),
    'well': dict(w='well', d='a hole dug deep into the ground to get water'),
    'siege': dict(w='siege', d='a battle strategy in which enemy soldiers surround a building or place so that those under attack cannot receive supplies; blockade'),
    'tapestry': dict(w='tapestry', d='a handwoven wall hanging that may depict people and/or a scene'),
    'warfare': dict(w='warfare', d='the activity of fighting a war'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    row = dict(id='mc-' + key, pg=pg, q=question, o=options, a=answer,
               src='Practice', evidence=evidence, why=why)
    if sec:
        row['sec'] = sec
    mc.append(row)


mc.append(dict(id='mc-unit-q10', sec='a', pg=58, src='Unit test',
               q='What was the primary purpose of a castle?',
               o=['farming', 'defense', 'religion', 'trade'], a=1,
               why='Kings and some nobles built castles to defend themselves and their estates. (p. 58)'))
q('wooden-weakness', 'a', 58, 'What does the Reader describe as easy to build but providing little protection against flaming arrows?',
  ['Deep water-filled moats', 'Tall stone walls', 'Wooden castles', 'Underground tunnels'], 2,
  'Wooden castles were easy to build, but they provided little protection against flaming arrows.',
  'Wooden castles provided little protection against flaming arrows. (p. 58)')
q('moat', None, 58, 'What was the big ditch surrounding an early fort’s fence called?',
  ['A keep', 'A workshop', 'A Great Hall', 'A moat'], 3,
  'Surrounding the fence was a big ditch, called a moat, that was often filled with water.',
  'A moat was the surrounding ditch, often filled with water. (p. 58)')
q('watchtowers', 'b', 59, 'What helped soldiers spot approaching enemies?',
  ['High watchtowers', 'Kitchen ovens', 'Private bedrooms', 'Food storerooms'], 0,
  'Castles had high watchtowers for spotting approaching enemies.',
  'High watchtowers helped soldiers see enemies coming. (p. 59)')
q('drawbridge', 'b', 59, 'What could be raised or lowered to create or remove a roadway over the moat?',
  ['A tapestry', 'Drawbridges', 'A kitchen oven', 'A well'], 1,
  'Drawbridges could be lowered or raised to create or remove a roadway over the moat.',
  'The drawbridge controlled the roadway over the moat. (p. 59)')
q('keep', None, 59, 'What was the central tower inside the castle walls called?',
  ['The Great Hall', 'The moat', 'The keep', 'The stable'], 2,
  'Within the castle walls was a central tower called a keep.',
  'The keep was the castle’s central tower. (p. 59)')
q('well', 'c', 60, 'What supplied water inside the castle?',
  ['A tapestry', 'A battering ram', 'A grain sack', 'A well'], 3,
  'There was a well for water and stalls for farm animals.',
  'A well supplied water. (p. 60)')
q('storerooms', 'c', 60, 'Where were grains and other foods kept?',
  ['In storerooms', 'On watchtowers', 'Under the moat', 'On drawbridges'], 0,
  'There were also storerooms where grains and other foods were kept.',
  'Storerooms held grain and other food. (p. 60)')
q('battering-ram', 'd', 60, 'What did attackers bang against the ironclad castle doors?',
  ['A wooden bench', 'A huge log', 'A tapestry', 'A food basket'], 1,
  'Many soldiers were required to hold up a huge log that was banged against the heavy, ironclad castle doors until the doors broke open.',
  'The huge log was a battering ram. (p. 60)')
q('doors', None, 60, 'What made battering down a castle door difficult?',
  ['The doors were made of cloth.', 'The doors were left open.', 'The doors were strong.', 'The doors were under water.'], 2,
  'Battering down the door was difficult. Castle doors were strong.',
  'Castle doors were strong, and defenders attacked the men holding up the ram. (p. 60)')
q('wood-inside', None, 60, 'What inside stone castle walls could catch fire?',
  ['The well water', 'The moat water', 'The stones themselves', 'Wooden buildings and hay'], 3,
  'The walls may have been stone, but castles still had buildings within made out of wood. They also had hay in the stables, and other items that could catch fire.',
  'Wooden buildings and hay could burn even inside stone walls. (p. 60)')
q('siege', 'd', 61, 'What did an attacking army do during a siege?',
  ['Surrounded the castle so supplies could not reach the people inside', 'Brought fresh food into the castle', 'Built bedrooms for the defenders', 'Invited the defenders to a feast'], 0,
  'In a siege, an attacking army would surround the castle so that food, weapons, and other supplies could not reach the people inside.',
  'A siege, or blockade, stopped supplies from reaching the people inside. (p. 61)')
q('tunnels', None, 61, 'How did attackers sometimes weaken stone walls?',
  ['By hanging tapestries', 'By digging tunnels under them', 'By bringing grain to the keep', 'By lowering the drawbridge'], 1,
  'Sometimes attackers would dig tunnels under the stone walls and weaken them to the point of collapse.',
  'Digging beneath the walls could weaken them until they collapsed. (p. 61)')
q('outside-help', None, 61, 'Whom did a king or noble under siege try to call for help?',
  ['Fairy godmothers', 'Musical performers', 'Other vassals', 'Storytellers'], 2,
  'A king or noble under siege would try to get word to other vassals to come to his aid.',
  'Other vassals could come to his aid. (p. 61)')
q('great-hall', 'e', 62, 'Where did most people in the castle live and eat?',
  ['In the watchtower', 'On the drawbridge', 'In private apartments', 'In the Great Hall'], 3,
  'Most people lived and ate in the Great Hall, the largest room in the castle.',
  'The Great Hall was the largest room and a shared living and eating space. (p. 62)')
q('sleeping', 'e', 62, 'Where did people other than the ruler’s family sleep in the early castles described?',
  ['On the floor', 'In heated private bedrooms', 'In hanging beds', 'In the kitchen oven'], 0,
  'Everyone else slept on the floor, often piling any clothes they happened to have under and over themselves for warmth.',
  'They slept on the floor and used clothes for warmth. (p. 62)')
q('early-hearth', None, 62, 'Where was an open fire built in some early halls?',
  ['On a wooden table', 'In a stone hearth in the center of the room', 'Inside a food basket', 'On a bed'], 1,
  'An open fire was built in a stone hearth in the center of the room.',
  'Some early halls used an open fire in a central stone hearth. (p. 62)')
q('drafts', 'f', 63, 'What helped cut down drafts from cold stone walls?',
  ['Empty food sacks', 'Raised drawbridges', 'Tapestries or wood paneling', 'Siege towers'], 2,
  'Cold stone walls were hung with tapestries or even paneled with wood to cut down on drafts.',
  'Tapestries and wood paneling helped cut down on drafts. (p. 63)')
q('entertainment', 'f', 63, 'Who entertained people in the Great Hall?',
  ['Only castle guards', 'Attacking armies', 'Only builders', 'Musical performers, storytellers, and jugglers'], 3,
  'Musical performers, storytellers, and jugglers entertained people while they ate dinner, and long into the evening, too.',
  'Performers entertained people during dinner and into the evening. (p. 63)')
q('earlier-weapons', None, 63, 'What main weapons did foot soldiers use during the early Middle Ages?',
  ['Bows and arrows', 'Cannons', 'Battering rams', 'Kitchen tools'], 0,
  'During the early Middle Ages, foot soldiers used bows and arrows as their main weapons.',
  'The Reader names bows and arrows as their main weapons in the early Middle Ages. (p. 63)')

tf = []


def fib(key, sec, statement, answer, pg, why, evidence):
    meta = dict(id='tf-' + key, evidence=evidence)
    if sec:
        meta['sec'] = sec
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {pg})', meta])


fib('stone-castles', 'a', 'By the year 1000, many stone castles were being built in different parts of Europe.', True, 58,
    'The Reader says many stone castles were being built by this time.',
    'But, by the year 1000, many stone castles were being built in different parts of Europe.')
fib('keep', 'b', 'The keep was a central tower inside the castle walls.', True, 59,
    'The keep was within the walls.', 'Within the castle walls was a central tower called a keep.')
fib('unlimited-supplies', 'c', 'A castle’s food and supplies lasted forever, even without being replaced.', False, 60,
    'Food and supplies would eventually be used up.', 'Unless food and supplies were replaced, they would eventually be used up.')
fib('siege-towers', 'd', 'Siege towers were tall wooden towers that rolled on wheels.', True, 61,
    'Attackers rolled the towers up to the castle walls.',
    'Attackers used siege towers, tall wooden towers that rolled on wheels and could hold soldiers.')
fib('chairs', 'e', 'Everyone in an early castle probably sat on a chair at meals.', False, 62,
    'Only very important people probably had chairs; everyone else sat on long benches.',
    'Again, only very important people would probably have had chairs to sit in, and everyone else would have sat on long benches alongside tables.')
fib('late-cannons', 'f', 'Toward the end of the Middle Ages, cannons made castle walls easier to break down.', True, 63,
    'The change in weapons made thick castle walls easier to break down.',
    'But, toward the end of the Middle Ages, the use of cannons in battle made it easier to break down a castle’s walls.')
fib('hilltops', None, 'Hilltops made castles easier to defend.', True, 59,
    'Soldiers could see enemies coming, and enemies had to march up the hill.',
    'A hilltop was easier to defend. Soldiers could see their enemies coming.')
fib('defense', None, 'Direct attacks usually worked easily against strong castles.', False, 61,
    'Strong castles made direct attack difficult; it rarely worked.',
    'Nevertheless, since castles were so strong, direct attack rarely worked.')
fib('private-rooms', None, 'Most people in early castles had their own rooms or apartments.', False, 62,
    'Few people had their own rooms or apartments.',
    'Many people lived in a castle, but few of them had their own rooms or apartments.')
fib('comfort', None, 'Over time, castles became more comfortable, especially for kings and nobles.', True, 63,
    'Fireplaces, beds, and bedrooms were added.',
    'Over time, castles did become more comfortable, especially for the kings and nobles who lived in them.')

qa = [
    dict(id='qa-purpose', core=True, q='Why were castles built?', modelSrc='sample',
         model='Kings and some nobles built castles to defend themselves and their estates against attacks. Castles were fortresses: strong places built to provide protection.',
         look=[dict(point='Explain the need for defense.', pg=58),
               dict(point='Name the people and property being protected.', pg=58)]),
    dict(id='qa-keep', core=True, q='What was the keep?', modelSrc='sample',
         model='The keep was the central tower inside the castle walls. It helped people hold out for a long time when an enemy surrounded the castle.',
         look=[dict(point='Identify the central tower.', pg=59),
               dict(point='Explain why it helped people under attack.', pg=60)]),
    dict(id='qa-siege', core=True,
         q='Why was a siege the preferred method of trying to gain control of a castle, rather than attacking it directly from the start?',
         modelSrc='tg',
         model='Castles were very strong, so direct attack rarely worked. A long siege would exhaust the supplies of the people inside, leaving them weaker when the attack came.',
         look=[dict(point='Explain why a direct attack was hard.', pg=61),
               dict(point='Explain why supplies could not reach the castle.', pg=61)]),
    dict(id='qa-life', core=True,
         q='Would you like or dislike castle life? Give details from the text to support your answer.',
         modelSrc='sample',
         model='I would dislike the cold, drafty early castles and sleeping on the floor. I might like the storytellers and jugglers in the Great Hall. Another answer can choose differently with details from the Reader.',
         look=[dict(point='Choose like, dislike, or a mix, and use a fact about comfort.', pg=62),
               dict(point='Add a fact about later castle life or entertainment.', pg=63)]),
]
normalized = lambda text: re.sub(r'[^a-z0-9]', '', text.lower())
teacher = normalized((W / 'tg.txt').read_text())
for item in qa:
    assert normalized(item['q']) in teacher, f"Question missing from TG: {item['id']}"
    if item['modelSrc'] == 'tg':
        assert normalized(item['model']) in teacher, f"Model missing from TG: {item['id']}"

qa_evidence = {
    'qa-purpose': [[58, 'Castles were designed to be fortresses. Kings and some nobles built castles to defend themselves and their estates against attacks.'],
                   [58, 'fortress, n. a fort; a place that has been built to be strong enough to provide protection']],
    'qa-keep': [[59, 'Within the castle walls was a central tower called a keep.'],
               [60, 'The keep was built to help people hold out for a long time against an enemy who surrounded the castle.']],
    'qa-siege': [[61, 'Nevertheless, since castles were so strong, direct attack rarely worked.'],
                [61, 'In a siege, an attacking army would surround the castle so that food, weapons, and other supplies could not reach the people inside.'],
                [61, 'Castles were prepared for sieges. But after weeks their supplies would run out. Then the attackers would attempt to take over the castle.']],
    'qa-life': [[62, 'These castles were cold, drafty, and even smelly places.'],
               [62, 'Everyone else slept on the floor, often piling any clothes they happened to have under and over themselves for warmth.'],
               [63, 'Musical performers, storytellers, and jugglers entertained people while they ate dinner, and long into the evening, too.']],
}

fill_specs = [
    ('fortresses', 58, 'Castles were designed to be fortresses.', 'fortresses'),
    ('wooden', 58, 'Wooden castles were easy to build, but they provided little protection against flaming arrows.', 'Wooden'),
    ('watchtowers', 59, 'Castles had high watchtowers for spotting approaching enemies.', 'watchtowers'),
    ('keep', 59, 'Within the castle walls was a central tower called a keep.', 'keep'),
    ('well', 60, 'There was a well for water and stalls for farm animals.', 'well'),
    ('storerooms', 60, 'There were also storerooms where grains and other foods were kept.', 'storerooms'),
    ('siege', 61, 'Most attackers relied on siege, or blockade, to win.', 'siege'),
    ('floor', 62, 'Everyone else slept on the floor, often piling any clothes they happened to have under and over themselves for warmth.', 'floor'),
    ('tapestries', 63, 'Cold stone walls were hung with tapestries or even paneled with wood to cut down on drafts.', 'tapestries'),
    ('arrows', 63, 'During the early Middle Ages, foot soldiers used bows and arrows as their main weapons.', 'arrows'),
]
fills = [dict(id='fill-' + key, s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]

cause = [
    dict(id='cause-strong', cause='Castles were so strong.', effect='Direct attack rarely worked.',
         evidence='Nevertheless, since castles were so strong, direct attack rarely worked.'),
    dict(id='cause-blockade', cause='An attacking army surrounded the castle.',
         effect='Food, weapons, and other supplies could not reach the people inside.',
         evidence='In a siege, an attacking army would surround the castle so that food, weapons, and other supplies could not reach the people inside.'),
    dict(id='cause-drafts', cause='Stone walls were hung with tapestries or paneled with wood.',
         effect='Drafts were cut down.',
         evidence='Cold stone walls were hung with tapestries or even paneled with wood to cut down on drafts.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did attackers often choose a siege instead of a direct attack?',
         premises=[dict(text='Strong castles made direct attack difficult.', pg=61),
                   dict(text='A siege stopped food, weapons, and other supplies from reaching people inside.', pg=61)],
         starter='A direct attack was hard because… A siege worked differently because…',
         look=[dict(point='Connect strong walls with the difficulty of direct attack.', pg=61),
               dict(point='Explain what happens when supplies run out.', pg=61)],
         talk='How did the castle’s strength make patience useful to attackers?'),
    dict(id='deep-compare', level='compare', q='How did comfort change from early castles to later castles?',
         premises=[dict(text='Most people slept on the floor of the early Great Hall.', pg=62),
                   dict(text='Later, more people had beds and bedrooms, and fireplaces were added.', pg=63)],
         starter='In early castles… Over time…',
         look=[dict(point='Use a detail about early sleeping or warmth.', pg=62),
               dict(point='Compare it with a later improvement; note who benefited especially.', pg=63)],
         talk='Which improvement do you think made the biggest difference?'),
    dict(id='deep-whatif', level='whatif', q='Imagine the castle’s drawbridge could no longer be raised. How might that affect its defense?',
         premises=[dict(text='A drawbridge could be raised or lowered to remove or create a roadway over the moat.', pg=59),
                   dict(text='Most castles had tall walls and a water-filled moat.', pg=59)],
         starter='The castle might be harder to defend because…',
         look=[dict(point='The roadway might stay open across the moat.', pg=59),
               dict(point='Attackers might approach more easily, though the castle would still have walls.', pg=59)],
         talk='What part of your answer is in the book, and what part is your own reasoning?'),
    dict(id='deep-judge', level='judge', q='Which mattered more during a siege: strong walls or stored food? Defend your choice with facts.',
         premises=[dict(text='Since castles were so strong, direct attack rarely worked.', pg=61),
                   dict(text='Food and supplies would eventually be used up unless replaced.', pg=60)],
         starter='I think… mattered more because… Another important need was…',
         look=[dict(point='Use a fact about protection from attack.', pg=61),
               dict(point='Use a fact about limited supplies. Either choice can be supported.', pg=60)],
         talk='How could someone defend the other choice?'),
]

# Bubble-only placement keeps the castle roof, siege-tower soldier and raised hands clear.
panels[0]['bubbles'][0].update(x=5, y=5, w=42)
panels[8]['bubbles'][0].update(x=5, y=5, w=35)
panels[12]['bubbles'][0].update(x=4, y=5, w=30)
panels[35]['bubbles'][0].update(x=5, y=5, w=45)
panels[24]['bubbles'][0].update(x=3, y=4, w=25)
panels[33]['bubbles'][0].update(x=5, y=5, w=35)

lesson = dict(
    meta=dict(pages='56 to 63', standard=2),
    sections=dict(a='Why Build a Castle?', b='Designed for Defense', c='Life Behind the Walls',
                  d='Castles Under Attack', e='Living in the Great Hall', f='Comfort and Change'),
    panels=panels,
    bq=dict(question='Why were castles important in the Middle Ages?',
            placeholder='Think about protection, strong defenses, and supplies inside the walls.',
            boardTitle='A place built for protection',
            reasons=[['Defense', 'Kings and some nobles built castles to defend themselves and their estates.', 2],
                     ['Strong features', 'High ground, walls, moats, and drawbridges helped defend the castle.', 9],
                     ['Supplies inside', 'The keep and nearby work areas, water, and food helped people hold out.', 15],
                     ['Resisting an army', 'A small army behind castle walls could resist a much larger force for quite a while.', 26]],
            summary='Castles were fortresses that protected people and estates. Strong defenses and supplies inside helped people resist attack, although a castle could still be captured.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader to answer. The first question is from the official unit assessment.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Check each statement against the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Each completed sentence is copied from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied word for word from the Teacher Guide. The siege model is the guide’s answer; the others are Reader-based sample answers.', items=qa),
    cause=cause, deep=deep, badge=dict(name='Castle Explorer'))

keys = dict(
    source='CKHG Medieval Europe bundled Teacher Guide. Unit Assessment Q10: printed p. 192 / PDF p. 198; vocabulary matching Q29: printed p. 195 / PDF p. 201; official key: printed p. 214 / PDF p. 220. Full applicable items/options and the key are copied into work/ch08/tg.txt in OFFICIAL SOURCE APPENDIX; independently checked against work/.cache/h1-teacher-raw.txt.',
    answers={'mc-unit-q10': 1}, vocab=list(vocab), bqPoints=4,
    officialMatching={'unit-q29': {'term': 'tapestry', 'answerLetter': 'f',
                                  'definition': 'a handwoven wall hanging that may depict people and/or a scene'}},
    notes='Ch8 has no activity page or timeline card. The official tapestry matching key is preserved here; the interactive word-match game uses the five Reader vocabulary definitions.')

(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(lesson, ensure_ascii=False, indent=2) + ';\n')
(W / 'scenes.tsv').write_text(''.join(slug + '\t' + scene + '\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2) + '\n')
(W / 'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2) + '\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, '
      f'{len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} book fill-ins, {len(qa)} core Q&A')
