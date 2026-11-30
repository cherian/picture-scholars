from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch10-a-serf-and-his-turf'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
MAN = 'The adult serf man has short brown hair and wears a plain brown wool tunic, dark leggings and simple leather shoes.'
WOMAN = 'The adult serf woman wears a plain muted-green wool dress and simple cream headcloth.'
LORD = 'The adult lord wears a muted blue wool cloak over a simple tunic, without a crown or armor.'
panels, scenes = [], []


def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    image = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=image+'.webp', alt=caption,
               caption=caption, book=book, vocab=list(vocab),
               bubbles=[dict(who='Guide', kind='speech', text=bubble,
                             x=6, y=5, w=88, notail=True)])
    if core:
        row['core'] = True
    panels.append(row)
    scenes.append((image, scene + SUFFIX))


p('a', 'the-medieval-majority', 72,
  'Most people in medieval Europe were peasants, or common people.',
  'Most people in medieval Europe were not lords, ladies, or knights. They were peasants, or common people.',
  'Exactly two adult peasants stand in a cultivated field, one holding a small basket of harvested vegetables and the other holding a simple wooden hand tool. '+MAN+' '+WOMAN+' Calm ordinary working day, no lord, weapons, animals or buildings.',
  'The story of medieval Europe includes these workers.', ['peasant'], core=True)
p('a', 'serfs-on-the-manor', 72,
  'Most peasants were serfs. They lived on manor estates and worked for a lord.',
  'Most peasants were serfs who lived on the manor estates and worked for a lord.',
  'Exactly one adult serf man works with a simple wooden hoe in a planted field while exactly one adult lord stands a short distance away watching. '+MAN+' '+LORD+' The serf is working and the lord has empty hands. No animals or buildings.',
  'Most peasants served a lord.', core=True)
p('a', 'some-peasants-worked-freely', 72,
  'Some peasants chose to work freely instead of serving a lord.',
  'Some peasants, though, chose to work freely and not serve a lord.',
  'Exactly one adult peasant in a plain gray wool tunic works independently in a small vegetable plot, bending to tend a plant. No lord, overseer, other people, weapons, animals or buildings.',
  'The Reader says some peasants worked freely.')
p('a', 'a-new-lord-the-same-land', 72,
  'When a new lord took over a manor estate, its serfs had to stay and serve him.',
  'In fact, if a manor estate was taken over by a new lord, the serfs had to remain there to serve the new lord.',
  'Exactly one adult serf man stands in a field with his hoe, looking toward exactly one newly arrived adult lord who points calmly toward the field. '+MAN+' '+LORD+' Everyone stands; no transfer ceremony, money, contract, old lord, animals or buildings.',
  'The serfs remained with the estate.', core=True)

p('b', 'many-people-were-freed', 74,
  'As Christianity spread, the Church opposed enslaving Christians. Many enslaved people were freed; these men were called freedmen.',
  'However, as more and more people became Christian, the Church became opposed to enslaving Christians. As a result, many people who had been enslaved were freed. These men were known as freedmen.',
  'Exactly one ordinary adult freedman in a plain gray-brown wool tunic stands alone on an open country path, looking ahead thoughtfully. His hands are empty and unbound. No chains, restraints, ceremony, priest, cross, weapons, other people, animals or buildings. A quiet illustrative portrait, not a specific historical event.',
  'The Reader calls these men freedmen.', core=True)
p('b', 'freedom-and-poverty', 74,
  'Freedmen were generally poor after lives spent enslaved. Freedom did not solve all their difficulties.',
  'Unfortunately, freedmen were not always able to make much use of their freedom. Since they had been enslaved all their lives, they were generally poor.',
  'Exactly one adult freedman in a worn but intact gray-brown wool tunic sits thoughtfully beside a small plain cloth bundle on a grassy verge. No distressing injury, begging crowd, coins, chains, animals or buildings.',
  'Many freedmen still faced great difficulties.')
p('b', 'land-without-safety', 74,
  'Even if freedmen could buy land, they probably could not protect themselves from warring tribes and powerful lords.',
  'Even if they could buy land, they probably would not have been able to protect themselves against warring tribes and powerful lords.',
  'Exactly one ordinary adult freedman in a gray-brown wool tunic stands alone beside a small field, looking thoughtfully across open countryside. He has no armor or weapons. No visible attackers, fighting, injuries, other people, animals or buildings.',
  'Owning land did not promise safety.')
p('b', 'trading-freedom-for-security', 74,
  'Around the 900s, many freedmen placed themselves under a feudal lord’s protection. They traded freedom for security.',
  'Therefore, around the 900s, many freedmen began to trade freedom for security by placing themselves under the protection of a feudal lord. This is how many freedmen became serfs.',
  'Exactly one adult freedman in a plain gray-brown wool tunic stands facing exactly one adult feudal lord on a field path. '+LORD+' Both stand with empty hands; the freedman looks serious, the lord gestures toward the fields. No kneeling, oath ceremony, handshake, contract, guard, weapons, animals or buildings.',
  'This is how many freedmen became serfs.', ['security'], core=True)
p('b', 'rights-tied-to-the-land', 74,
  'Serfs had some rights that many enslaved people lacked. Serfs could not be sold apart from the land.',
  'It’s important to note that medieval serfs had some rights that many enslaved people did not. They could not be sold apart from the land.',
  'Exactly one adult serf man stands beside the same planted field, holding a wooden hoe and looking toward the earth. '+MAN+' No sale, coins, chains, lord, other people, animals or buildings. A quiet view of a worker on the land.',
  'Serfs were bound to the land.')
p('b', 'keeping-what-was-left', 74,
  'After paying what they owed the lord, serfs had the right to keep what was left.',
  'And they had the right to keep what was left over after paying whatever they owed to their lord.',
  'Exactly one adult serf man sits beside one small basket of harvested vegetables inside a simple one-room cottage with earthen walls. '+MAN+' He draws the basket closer to himself. No lord, money, scales, writing, extra people or animals; show no measured comparison or diagram.',
  'What remained could belong to the serfs.')
p('b', 'property-for-children', 74,
  'Serfs could pass property on to their children.',
  'In addition, serfs could pass property on to their children.',
  'Exactly one older adult serf man and exactly one young adult son stand together beside a plain wooden stool in a simple earthen-walled cottage. The older man gestures toward the stool while his son listens. Both wear plain brown wool tunics; no documents, death scene, money, other people or animals.',
  'Their children could receive their property.')

p('c', 'hard-work-little-to-keep', '74-75',
  'Lords were supposed to protect serfs. Serfs could do little about unfair treatment and kept little from their hard work.',
  'Lords were supposed to protect their serfs, but if a lord treated a serf unfairly, there was little a serf could do about it. Serfs had to work extremely hard, and they kept only a small amount of what they grew or made.',
  'Exactly one adult serf man carries a bundle of harvested grain through a field at the end of a working day. '+MAN+' He looks tired but steady, with no injury, collapse, other people, animals or buildings.',
  'Serfs had little power when a lord treated them unfairly.', core=True)
p('c', 'a-simple-house', 75,
  'By around 1000, wood was scarce in parts of Europe. A serf’s house typically used a wood frame with mud-and-straw walls.',
  'By around the year 1000, wood was hard to come by in parts of Europe. The house of a serf typically had a simple wood frame, with a mixture of mud and straw spread in between the wooden beams as walls.',
  'Exactly one small low medieval serf cottage, seen close enough to show a simple timber frame and rough mud-and-straw infill walls, with a thick straw roof. One story, no decorative upper floors, stone tower or chimney. Exactly zero people and zero animals; no neighboring buildings.',
  'The house used simple materials.', core=True)
p('c', 'straw-roof-dirt-floor', 75,
  'The roof was straw and the floor was dirt. In wet weather, that floor turned to mud.',
  'The roof of the house was made of straw, and the floor was dirt. In wet weather, the floor turned to mud.',
  'View from just inside one simple low serf cottage doorway during damp weather, showing a muddy earthen floor and the underside of its straw roof on plain beams. No puddle flooding, stone floor, chimney, furniture display, people, animals or view of other buildings.',
  'Wet weather could make the floor muddy.')
p('c', 'sleeping-on-the-floor', 75,
  'Serfs slept on the floor, perhaps on straw that gave a little cushioning and warmth.',
  'Serfs slept on the floor, perhaps with a layer of straw to provide a little bit of cushioning and warmth.',
  'Exactly one adult serf man rests fully clothed on a modest layer of straw on the earthen floor of a small simple cottage. '+MAN+' Calm evening light, no bedstead, mattress, other people or animals. The image illustrates the Reader’s possible straw bedding, not a claim that every home used it.',
  'The Reader says there might be straw bedding.')
p('c', 'sharing-a-home-with-animals', 75,
  'Serfs shared their homes with chickens, sheep, and pigs.',
  'They lived with their animals—chickens, sheep, and pigs.',
  'Inside one low earthen-walled serf cottage, exactly one adult serf woman stands beside exactly one chicken, one sheep and one small pig resting calmly on the dirt floor. '+WOMAN+' All animals remain separate and anatomically clear. No other animals or people, modern furniture or livestock pens.',
  'People and farm animals shared the space.', ['livestock'])
p('c', 'hearth-and-smoke', 75,
  'There was no fireplace. A hearth sat in the middle of the floor, and smoke drifted through a roof hole.',
  'There was no fireplace—just a hearth in the middle of the floor, with smoke drifting up through a hole in the roof.',
  'Interior of one simple low serf cottage with a small stone-edged hearth on the center of the dirt floor, a gentle fire and a thin trail of smoke rising to a small open hole in the straw roof. Exactly zero people and zero animals. No wall fireplace, chimney, modern stove or extra buildings.',
  'Smoke escaped through a hole in the roof.', ['hearth'], core=True)
p('c', 'making-what-they-needed', 75,
  'Serfs built their few pieces of furniture, sewed their clothes, and grew or raised their food.',
  'Serfs built the few pieces of furniture they possessed, sewed their own clothes, and grew or raised their own food. In fact, serfs made most everything they needed.',
  'Exactly one adult serf woman sits on a plain homemade wooden stool sewing a simple wool garment inside a modest earthen-walled cottage. '+WOMAN+' A small basket of garden vegetables rests beside the stool. No other people, animals, elaborate furniture, books or modern equipment.',
  'They made most things they needed.')

p('d', 'plowing-the-lords-fields', 75,
  'Serfs spent most of their days working for the lord. Plowing his fields was one of their jobs.',
  'Serfs lived close to the land. They spent most of their days working for the lord of the manor: plowing his fields, planting his seeds, harvesting his crops, and stomping grapes to make his wine.',
  'Exactly one adult serf man guides the handles of a simple wooden plow in a short furrow in open farmland. '+MAN+' A close natural crop shows only the man, handles, rear of the plow and soil; the front pulling mechanism is outside the picture. No visible oxen, horses, lord, other people, animals or buildings; no diagram or floating objects.',
  'Much of the day belonged to the lord’s work.', core=True)
p('d', 'planting-and-harvesting', 75,
  'Planting the lord’s seeds and harvesting his crops also filled the serfs’ days.',
  'They spent most of their days working for the lord of the manor: plowing his fields, planting his seeds, harvesting his crops, and stomping grapes to make his wine.',
  'Exactly one adult serf woman gathers a small sheaf of ripe grain in a field. '+WOMAN+' She holds the stalks carefully; no other person, lord, animals, buildings, sharp blade in use or second scene. This panel illustrates harvesting only.',
  'The crops took work from planting to harvest.')
p('d', 'grapes-for-the-lords-wine', 75,
  'Serfs also stomped grapes to make the lord’s wine.',
  'They spent most of their days working for the lord of the manor: plowing his fields, planting his seeds, harvesting his crops, and stomping grapes to make his wine.',
  'Exactly one adult serf man stands inside one low round wooden tub of grapes, stomping them with bare feet and lifting his tunic hem safely above his knees. He has short brown hair and a plain brown wool tunic. Open countryside behind him. No drinking, cups, children, other people, animals or buildings.',
  'This was another job done for the lord.')
p('d', 'wool-and-small-livestock', 75,
  'Women often cared for small livestock. They sheared the master’s sheep, spun yarn, and wove cloth.',
  'Women were often in charge of small livestock. They would shear the master’s sheep, spin the wool into yarn, and weave it into cloth.',
  'Exactly one adult serf woman sits on a plain stool in open grass, spinning a small bundle of sheep wool with a simple drop spindle. '+WOMAN+' Exactly one woolly sheep stands nearby. No spinning wheel, loom, other tools, extra people, extra animals or buildings. One natural scene illustrating spinning.',
  'Sheep’s wool could become yarn and cloth.', ['livestock'], core=True)
p('d', 'garden-and-children', 75,
  'Women also tended the family vegetable garden and cared for the children.',
  'Women also had the job of tending the family vegetable garden and caring for the children.',
  'Exactly one adult serf woman kneels to tend a small vegetable garden while exactly one young child sits safely beside her holding a leaf. '+WOMAN+' The child wears a plain brown wool tunic. No sharp tools, extra people, animals or buildings.',
  'Work for the family also needed attention.')

p('e', 'a-simple-diet', '75-76',
  'Serfs had very little for themselves. Their diet was mostly bread, vegetables, and ale or beer.',
  'While the serfs prepared food and goods for the master, they had very little themselves. They lived mostly on bread, vegetables, and ale or beer.',
  'Exactly one adult serf man and exactly one adult serf woman sit at a plain wooden table with a loaf of bread and two bowls of vegetables inside one modest earthen-walled cottage. '+MAN+' '+WOMAN+' No drinking vessels, alcohol drinking, children, meat, feast, extra people or animals.',
  'Their everyday food was simple.', core=True)
p('e', 'womens-diets-improved', 76,
  'Historians note that women’s diets seemed to improve after about 1000. This helped women live longer and have more children.',
  'Interestingly, historians have noted that women’s diets seemed to improve after about the year 1000. This helped them live longer and have more children, contributing to the population boom of the High Middle Ages.',
  'Exactly one adult serf woman and exactly two children sit together outside one modest mud-and-straw cottage near a small vegetable garden. '+WOMAN+' The children wear simple brown wool clothes. A bowl of vegetables and bread rests nearby. No pregnancy depiction, birth, physician, extra people, animals, luxurious food or diagram.',
  'The Reader links better diets with population growth.')
p('e', 'village-healers', 76,
  'Sick serfs depended on village healers, who used local herbs to treat illnesses.',
  'If serfs got sick, they depended on village healers, who used local herbs to treat illnesses.',
  'Exactly one older adult village healer in a plain gray wool robe sits beside exactly one mildly ill adult serf man inside a small earthen-walled cottage. '+MAN+' The healer holds a few green herbs beside a plain bowl; the serf sits upright resting, with no wounds, distressing symptoms, magical glow, modern medical equipment, other people or animals.',
  'Local herbs were part of a healer’s work.', ['healer'], core=True)
p('e', 'health-mattered-to-lords', 76,
  'Lords might have physicians, though their cures were probably no more advanced. Many lords knew hard work required reasonably healthy serfs.',
  '(Lords might have a professional physician, though his cures were probably not any more advanced.) Of course, not all lords were cruel and heartless. Many realized that if their serfs were going to work hard, they had to be reasonably healthy.',
  'Exactly one adult lord and exactly one adult serf man stand in a quiet field, speaking calmly. '+LORD+' '+MAN+' The lord has empty hands, without a medical gift or treatment; the serf looks reasonably healthy. No physician, cure demonstration, weapons, extra people, animals or buildings.',
  'A lord’s work depended on healthy workers.')

p('f', 'holy-days-and-rest', '76-77',
  'Holiday comes from holy days. With Sundays, saints’ days, and other holidays, people did little work about a hundred days a year.',
  'In fact, the word holiday comes from the “holy days” that were part of the calendar in the Middle Ages. With Sundays, saints’ days, and other holidays, there were about a hundred days each year when people did little work. On the holy days, the whole manor attended church.',
  'Exactly four people walk toward the round-arched entrance of one small plain stone manor church: one adult serf man, one adult serf woman, one adult lord and one adult lady in a muted red wool dress. '+MAN+' '+WOMAN+' '+LORD+' Everyone stands and walks, no kneeling, priest, extra people, animals or other buildings. No lettering, elaborate spires or calendar.',
  'Holy days brought the manor together at church.', core=True)
p('f', 'holiday-tournaments', 77,
  'Knightly tournaments often took place on holidays.',
  'The knightly tournaments you read about earlier often took place on holidays.',
  'Exactly two adult medieval knights on exactly two horses prepare for a tournament in a grassy open field. They wear chain-mail shirts and plain helmets, carry simple shields and hold lowered blunt tournament lances, with no impact or injury. No full plate armor, spectators, banners, buildings, extra people or animals.',
  'There could be more than worship on a holy day.')
p('f', 'music-and-dancing', 77,
  'People held parties with music and dancing.',
  'People held parties with music and dancing.',
  'Exactly three ordinary medieval adults celebrate on open grass: one musician seated with a plain lute and two adults dancing together. All wear simple muted wool clothing. No extra people, stage, banners, animals or buildings.',
  'A party could brighten a hard life.')
p('f', 'sports-on-holy-days', 77,
  'Bowling and wrestling were among the sports people enjoyed.',
  'They took part in sports such as bowling and wrestling.',
  'Exactly two adult peasants in simple wool tunics play an ordinary medieval outdoor bowling game on level earth: one rolls a plain wooden ball gently toward a small group of unmarked wooden pins, and the other watches from beside him. No bowling alley, numbers, modern lane, wrestling, spectators, animals or buildings.',
  'Sports were part of the celebrations.')
p('f', 'entertainment-to-look-forward-to', 77,
  'People watched jugglers and magicians and listened to minstrels. Holidays gave them something to look forward to.',
  'They watched jugglers and magicians and listened to traveling troubadours and minstrels. These holidays gave people something to look forward to and lightened the load of serfdom.',
  'Exactly one traveling adult minstrel in a plain muted red wool tunic sings while holding a simple lute, watched by exactly two adult peasants seated on grass. The listeners wear plain brown and green wool clothes. No magical effects, extra performers, crowds, animals, stage or buildings.',
  'Holidays lightened the load of serfdom.', core=True)

vocab = {
    'peasant': dict(w='peasant', d='a person of low social rank, usually a farmer or unskilled worker'),
    'security': dict(w='security', d='safety, freedom from danger'),
    'hearth': dict(w='hearth', d='the bottom of a fireplace'),
    'livestock': dict(w='livestock', d='the animals kept on a farm'),
    'healer': dict(w='healer', d='a person who cures the sick'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    mc.append(dict(id='mc-'+key, sec=sec, pg=pg, q=question, o=options, a=answer,
                   evidence=evidence, why=why+f' (p. {pg})', src='Practice'))


q('majority', 'a', 72, 'Who were most people in medieval Europe?',
  ['Lords with great estates', 'Knights in tournament contests', 'Peasants, or common people', 'Kings ruling kingdoms'], 2,
  'They were peasants, or common people.',
  'Most people were peasants, or common people.')
q('most-peasants', 'a', 72, 'How did most peasants live?',
  ['As serfs on manor estates, working for a lord', 'As nobles ruling kingdoms', 'As knights training for tournaments', 'As traveling performers at every holiday'], 0,
  'Most peasants were serfs who lived on the manor estates and worked for a lord.',
  'Most peasants were serfs who worked for a lord.')
q('new-lord', 'a', 72, 'What happened to serfs when a new lord took over their estate?',
  ['They became knights at a ceremony.', 'They moved into the king’s castle.', 'They chose a new estate every year.', 'They had to remain and serve the new lord.'], 3,
  'In fact, if a manor estate was taken over by a new lord, the serfs had to remain there to serve the new lord.',
  'The serfs stayed on the estate and served its new lord.')
q('freedmen', 'b', 74, 'What happened to many enslaved people as the Church opposed enslaving Christians?',
  ['They all became feudal lords.', 'Many people who had been enslaved were freed.', 'They all trained as knights.', 'They became professional physicians.'], 1,
  'As a result, many people who had been enslaved were freed.',
  'Many enslaved people were freed; the Reader calls these men freedmen.')
q('security', 'b', 74, 'Why did many freedmen place themselves under a feudal lord’s protection?',
  ['To learn tournament games', 'To become traveling minstrels', 'To trade freedom for security', 'To train as professional physicians'], 2,
  'Therefore, around the 900s, many freedmen began to trade freedom for security by placing themselves under the protection of a feudal lord.',
  'They traded freedom for security under a lord’s protection.')
q('property', 'b', 74, 'To whom could serfs pass property?',
  ['Their children', 'Only their lord', 'Only village healers', 'Only the king'], 0,
  'In addition, serfs could pass property on to their children.',
  'Serfs could pass their property on to their children.')
q('house-walls', 'c', 75, 'What typically filled the spaces between the wooden beams of a serf’s house?',
  ['Large sheets of glass', 'A mixture of mud and straw', 'Polished marble blocks', 'Thick steel plates'], 1,
  'The house of a serf typically had a simple wood frame, with a mixture of mud and straw spread in between the wooden beams as walls.',
  'Mud and straw filled the spaces in the wooden frame.')
q('sleeping', 'c', 75, 'Where did serfs sleep?',
  ['In large feather beds', 'On raised marble benches', 'Inside covered wagons', 'On the floor, perhaps with a layer of straw'], 3,
  'Serfs slept on the floor, perhaps with a layer of straw to provide a little bit of cushioning and warmth.',
  'The Reader says they slept on the floor, perhaps on straw.')
q('animals', 'c', 75, 'Which group of animals does the Reader say shared serfs’ homes?',
  ['Horses, hounds, and hawks', 'Cows, goats, and donkeys', 'Chickens, sheep, and pigs', 'Oxen, ducks, and geese'], 2,
  'They lived with their animals—chickens, sheep, and pigs.',
  'The animals were chickens, sheep, and pigs.')
q('field-work', 'd', 75, 'What work filled most of a serf’s days for the lord?',
  ['Plowing fields, planting seeds, harvesting crops, and stomping grapes', 'Composing songs and performing at parties', 'Practicing jousting and polishing armor', 'Painting shields and building thrones'], 0,
  'They spent most of their days working for the lord of the manor: plowing his fields, planting his seeds, harvesting his crops, and stomping grapes to make his wine.',
  'The Reader lists field work and stomping grapes as work for the lord.')
q('wool', 'd', 75, 'What work did women do with the master’s sheep and their wool?',
  ['Paint the sheep and decorate shields', 'Train the sheep to pull war wagons', 'Trade every sheep for a castle', 'Shear sheep, spin wool into yarn, and weave it into cloth'], 3,
  'They would shear the master’s sheep, spin the wool into yarn, and weave it into cloth.',
  'Women would shear sheep, spin wool into yarn, and weave cloth.')
q('family-work', 'd', 75, 'What family tasks did women also do?',
  ['Prepare knights for battle and lead armies', 'Tend the vegetable garden and care for children', 'Build every castle and rule kingdoms', 'Write laws and choose new kings'], 1,
  'Women also had the job of tending the family vegetable garden and caring for the children.',
  'They tended the family garden and cared for the children.')
q('simple-food', 'e', 76, 'Which foods were part of serfs’ simple diet?',
  ['Bread and vegetables', 'Meat pies and sugar sweets at every meal', 'Only roasted game birds', 'Only seafood from distant oceans'], 0,
  'Serfs lived on a very simple diet that included bread and vegetables.',
  'Their simple diet included bread and vegetables.')
q('womens-diets', 'e', 76, 'What did historians notice about women’s diets after about 1000?',
  ['They became only meat.', 'They stopped including vegetables.', 'They seemed to improve.', 'They were the same as every lord’s diet.'], 2,
  'Interestingly, historians have noted that women’s diets seemed to improve after about the year 1000.',
  'Historians noted that women’s diets seemed to improve.')
q('healers', 'e', 76, 'Who treated sick serfs, and what did they use?',
  ['Knights using tournament weapons', 'Minstrels using dancing shoes', 'Kings using steel armor', 'Village healers using local herbs'], 3,
  'If serfs got sick, they depended on village healers, who used local herbs to treat illnesses.',
  'Village healers used local herbs to treat illnesses.')
q('holy-days', 'f', 77, 'What did the whole manor do on holy days?',
  ['March to war', 'Attend church', 'Move to a new estate', 'Crown a new king'], 1,
  'On the holy days, the whole manor attended church.',
  'The whole manor attended church on holy days.')
q('days-of-little-work', 'f', 77, 'What gave people about a hundred days of little work each year?',
  ['Daily tournaments lasting all year', 'A new king’s arrival every week', 'Sundays, saints’ days, and other holidays', 'A harvest that lasted every month'], 2,
  'With Sundays, saints’ days, and other holidays, there were about a hundred days each year when people did little work.',
  'Sundays and other holy days gave people days with little work.')
q('entertainers', 'f', 77, 'Which entertainers did people enjoy on holidays?',
  ['Jugglers, magicians, traveling troubadours, and minstrels', 'Castle builders, blacksmiths, and millers', 'Kings reading every law aloud', 'Physicians giving cures to every lord'], 0,
  'They watched jugglers and magicians and listened to traveling troubadours and minstrels.',
  'People enjoyed jugglers, magicians, troubadours, and minstrels.')

tf = []


def fib(key, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})',
               dict(id='tf-'+key, evidence=evidence)])


fib('majority', 'Most people in medieval Europe were knights.', False, 72,
    'Most were peasants, or common people.',
    'Most people in medieval Europe were not lords, ladies, or knights. They were peasants, or common people.')
fib('free-peasants', 'Some peasants chose to work freely and not serve a lord.', True, 72,
    'The Reader says some peasants made this choice.',
    'Some peasants, though, chose to work freely and not serve a lord.')
fib('sold-apart', 'Serfs could not be sold apart from the land.', True, 74,
    'This was one of the rights the Reader describes.', 'They could not be sold apart from the land.')
fib('property', 'Serfs could pass property on to their children.', True, 74,
    'Serfs had this right.', 'In addition, serfs could pass property on to their children.')
fib('roof', 'The roof of a serf’s house was made of steel plates.', False, 75,
    'The roof was made of straw.', 'The roof of the house was made of straw, and the floor was dirt.')
fib('fireplace', 'A serf’s house had a fireplace built into the wall.', False, 75,
    'There was no fireplace, just a hearth in the middle of the floor.',
    'There was no fireplace—just a hearth in the middle of the floor, with smoke drifting up through a hole in the roof.')
fib('livestock', 'Women were often in charge of small livestock.', True, 75,
    'Women often cared for small livestock, including the master’s sheep.',
    'Women were often in charge of small livestock. They would shear the master’s sheep, spin the wool into yarn, and weave it into cloth.')
fib('herbs', 'Village healers used tournament lances to treat illnesses.', False, 76,
    'They used local herbs.', 'If serfs got sick, they depended on village healers, who used local herbs to treat illnesses.')
fib('holy-days', 'People did their usual full day of work on every holy day.', False, 77,
    'There were about a hundred days each year when people did little work.',
    'With Sundays, saints’ days, and other holidays, there were about a hundred days each year when people did little work.')
fib('sports', 'Bowling and wrestling were among the sports people enjoyed on holidays.', True, 77,
    'The Reader describes both sports.', 'They took part in sports such as bowling and wrestling.')

qa = [
    dict(id='qa-freedmen', core=True,
         q='How did a population of freedmen in Europe become a population of serfs?',
         model='Freedmen were generally poor. Even if they could buy land, they probably could not protect themselves against warring tribes and powerful lords. Around the 900s, many traded freedom for security by placing themselves under a feudal lord’s protection. This is how many freedmen became serfs.',
         modelSrc='sample', look=[dict(point='Explain the poverty and danger many freedmen faced.', pg=74),
                                   dict(point='Explain how many traded freedom for a lord’s protection.', pg=74)]),
    dict(id='qa-rights', core=True,
         q='How were serfs similar to and different from the earlier enslaved people?',
         model='Serfs had to remain on the estate and serve its lord. Being a serf was something like being an enslaved person. But serfs had some rights that many enslaved people did not. They could not be sold apart from the land, could keep what remained after paying their lord, and could pass property on to their children.',
         modelSrc='sample', look=[dict(point='Explain why serfs had to remain on the estate.', pg=72),
                                   dict(point='Describe rights that serfs had.', pg=74)]),
    dict(id='qa-choice', core=True,
         q='Do you think it was a smart choice for freedmen to become serfs?',
         model='For many poor freedmen, protection was important. They probably could not protect themselves against warring tribes and powerful lords. I think trading freedom for that protection was a good choice. But serfs had to remain on the estate, even with a new lord. Answers can differ when they use facts from the Reader.',
         modelSrc='sample', look=[dict(point='Explain the poverty and danger many freedmen faced.', pg=74),
                                   dict(point='Discuss freedom and the fact that serfs had to remain on the estate.', pg=72)]),
    dict(id='qa-holidays', core=True,
         q='Serfs did little or no work for about a quarter of the year. Why?',
         model='The Church was part of everyday life, and the calendar included many holy days. With Sundays, saints’ days, and other holidays, people did little work about a hundred days each year. They attended church and also enjoyed sports and entertainment.',
         modelSrc='sample', look=[dict(point='Describe Sundays, saints’ days, and other holidays.', pg=77),
                                   dict(point='Explain what people did on holy days.', pg=77)]),
]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'
qa_evidence = {
    'qa-freedmen': [
        [74, 'Since they had been enslaved all their lives, they were generally poor.'],
        [74, 'Even if they could buy land, they probably would not have been able to protect themselves against warring tribes and powerful lords.'],
        [74, 'Therefore, around the 900s, many freedmen began to trade freedom for security by placing themselves under the protection of a feudal lord. This is how many freedmen became serfs.']],
    'qa-rights': [
        [72, 'In fact, if a manor estate was taken over by a new lord, the serfs had to remain there to serve the new lord.'],
        [72, 'If you’re thinking that being a serf sounds something like being an enslaved person, you’re right.'],
        [74, 'It’s important to note that medieval serfs had some rights that many enslaved people did not.'],
        [74, 'They could not be sold apart from the land.'],
        [74, 'And they had the right to keep what was left over after paying whatever they owed to their lord.'],
        [74, 'In addition, serfs could pass property on to their children.']],
    'qa-choice': [
        [74, 'Since they had been enslaved all their lives, they were generally poor.'],
        [74, 'Even if they could buy land, they probably would not have been able to protect themselves against warring tribes and powerful lords.'],
        [74, 'Therefore, around the 900s, many freedmen began to trade freedom for security by placing themselves under the protection of a feudal lord.'],
        [72, 'In fact, if a manor estate was taken over by a new lord, the serfs had to remain there to serve the new lord.']],
    'qa-holidays': [
        [76, 'In fact, the word holiday comes from the “holy days” that were part of the calendar in the Middle Ages.'],
        [77, 'With Sundays, saints’ days, and other holidays, there were about a hundred days each year when people did little work.'],
        [77, 'On the holy days, the whole manor attended church.'],
        [77, 'People held parties with music and dancing.'],
        [77, 'They watched jugglers and magicians and listened to traveling troubadours and minstrels.']],
}

fill_specs = [
    ('peasants', 72, 'They were peasants, or common people.', 'peasants'),
    ('freedmen', 74, 'As a result, many people who had been enslaved were freed. These men were known as freedmen.', 'freedmen'),
    ('security', 74, 'Therefore, around the 900s, many freedmen began to trade freedom for security by placing themselves under the protection of a feudal lord.', 'security'),
    ('children', 74, 'In addition, serfs could pass property on to their children.', 'children'),
    ('straw', 75, 'The roof of the house was made of straw, and the floor was dirt.', 'straw'),
    ('smoke', 75, 'There was no fireplace—just a hearth in the middle of the floor, with smoke drifting up through a hole in the roof.', 'smoke'),
    ('livestock', 75, 'Women were often in charge of small livestock.', 'livestock'),
    ('herbs', 76, 'If serfs got sick, they depended on village healers, who used local herbs to treat illnesses.', 'herbs'),
    ('church', 77, 'On the holy days, the whole manor attended church.', 'church'),
    ('dancing', 77, 'People held parties with music and dancing.', 'dancing'),
]
fills = [dict(id='fill-'+key, s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]
cause = [
    dict(id='cause-freedom', cause='The Church became opposed to enslaving Christians.',
         effect='Many who had been enslaved were freed.',
         evidence='However, as more and more people became Christian, the Church became opposed to enslaving Christians. As a result, many people who had been enslaved were freed.'),
    dict(id='cause-diets', cause='Women’s diets seemed to improve after about the year 1000.',
         effect='Women could live longer and have more children.',
         evidence='Interestingly, historians have noted that women’s diets seemed to improve after about the year 1000. This helped them live longer and have more children, contributing to the population boom of the High Middle Ages.'),
    dict(id='cause-holidays', cause='Jugglers, magicians, troubadours, and minstrels entertained people on holidays.',
         effect='These holidays gave people something to look forward to and lightened the load of serfdom.',
         evidence='They watched jugglers and magicians and listened to traveling troubadours and minstrels. These holidays gave people something to look forward to and lightened the load of serfdom.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did many freedmen trade freedom for a lord’s protection?',
         premises=[dict(text='Freedmen were generally poor.', pg=74),
                   dict(text='Even if they could buy land, they probably could not protect themselves against warring tribes and powerful lords.', pg=74)],
         starter='Many freedmen wanted… because…',
         look=[dict(point='Explain the danger and poverty they faced.', pg=74),
               dict(point='Explain what security from a lord offered.', pg=74)],
         talk='What did they gain, and what did they give up?'),
    dict(id='deep-compare', level='compare', q='How did an ordinary working day differ from a holy day for a serf?',
         premises=[dict(text='Serfs spent most of their days working for the lord of the manor.', pg=75),
                   dict(text='On holy days the manor attended church, and people enjoyed sports and entertainment.', pg=77)],
         starter='On an ordinary day… On a holy day…',
         look=[dict(point='Give an example of work for the lord.', pg=75),
               dict(point='Compare it with worship and a holiday activity.', pg=77)],
         talk='Why might a holiday be especially welcome after hard work?'),
    dict(id='deep-whatif', level='whatif', q='Imagine a rainy week in a serf’s home. What might be uncomfortable?',
         premises=[dict(text='In wet weather, the dirt floor turned to mud.', pg=75),
                   dict(text='Serfs slept on the floor, perhaps with a layer of straw.', pg=75)],
         starter='During a rainy week, the family might…',
         look=[dict(point='The muddy floor might make moving around the house harder.', pg=75),
               dict(point='Sleeping on the floor might feel less comfortable; explain your reasoning.', pg=75)],
         talk='Which detail in the Reader helped you imagine that problem?'),
    dict(id='deep-judge', level='judge', q='Which better explains “close to the land”: serfs’ daily work or the rule that they stayed with the estate?',
         premises=[dict(text='Serfs had to remain on an estate when a new lord took it over.', pg=72),
                   dict(text='Serfs spent most of their days plowing, planting, harvesting, and stomping grapes to make the lord’s wine.', pg=75)],
         starter='I think… is the stronger example because…',
         look=[dict(point='Use the rule about remaining on the estate.', pg=72),
               dict(point='Use a fact about work on the land. Either choice can be supported.', pg=75)],
         talk='Can both examples help explain the phrase in different ways?'),
]
# Leave the smoke path/roof opening and the plowman's high-left head visible.
panels[16]['bubbles'][0].update(x=4, y=5, w=36)
panels[18]['bubbles'][0].update(x=48, y=5, w=46)

lesson = dict(
    meta=dict(pages='72 to 77', standard=2),
    sections=dict(a='The Medieval Majority', b='Freedom, Security, and Rights', c='A Serf’s Home',
                  d='Working Close to the Land', e='Food and Health', f='Holidays'),
    panels=panels,
    bq=dict(question='Why does the author say that serfs lived close to the land?',
            placeholder='Think about the estate, homes, food, and daily work.',
            boardTitle='Tied to the land in several ways',
            reasons=[['The same estate', 'Serfs had to stay when a new lord took over.', 4],
                     ['Bound to the land', 'Serfs could not be sold apart from the land.', 9],
                     ['Homes and food', 'Their houses used simple materials, and they grew or raised their own food.', 18],
                     ['Daily work', 'Most days were spent working for the lord in fields and other tasks.', 19]],
            summary='Serfs were tied to their estate. They used materials from the land, grew or raised food, and spent most days working for the lord.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts. These questions are practice for this comic.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Each completed sentence comes from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word or phrase', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied word for word from the Teacher Guide. The answers are Reader-based samples.', items=qa),
    cause=cause, deep=deep, badge=dict(name='Life on the Land Explorer'))
keys = dict(
    source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q9, printed p. 192 / PDF p. 198; key d, printed p. 214 / PDF p. 220. Exact official item preserved unscored because Reader p. 52 also supports option c. Q27 peasant matching key h comes from printed p. 195 / PDF p. 201 and the same official key. Chapter 10 has no activity page or timeline card.',
    answers={}, vocab=list(vocab), bqPoints=4,
    officialItems=[dict(id='unit-q9', q='Why were serfs an important part of the manor system?',
                        options=['Serfs built cottages for the lords and ladies of the estate.',
                                 'Serfs sold food and things they made to the lord of the manor.',
                                 'Serfs protected the manor in times of war.',
                                 'Serfs were necessary in order to farm the manor land to produce food.'],
                        officialAnswer='d', officialIndex=3, scored=False,
                        reason='The exact official key is preserved. Reader p. 52 also says serfs helped defend the lord’s land during war, so c is Reader-supported too. Ch10 uses a separate practice item about the work that filled most days.'),
                   dict(id='unit-q27', term='peasant', officialAnswer='h',
                        officialDefinition='a person of low social rank, usually a farmer or unskilled worker',
                        scored=False, reason='The full unit matching exercise includes terms from other chapters. The Reader definition is taught here in the five-word matching game.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} core Q&A')
