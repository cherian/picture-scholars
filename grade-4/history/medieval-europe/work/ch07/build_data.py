from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch07-to-the-manor-born'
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

p('a', 'a-manor-estate', '49-50',
  'A typical manor estate included a manor house, a church, a mill, serfs’ houses, and fields.',
  'A manor house, a church, a mill, serfs’ houses, and fields were all part of a typical manor estate in the Middle Ages.',
  'A natural wide landscape view of a medieval manor estate: one low stone manor house, one modest stone church, one low timber mill, two simple thatched serf cottages, and planted fields. Empty landscape with exactly zero people and zero animals. No castle, battlements, towers or diagram labels.',
  'A manor estate was much like a village.', ['manor', 'estate', 'village'], core=True)
p('a', 'around-the-manor', 50,
  'In much of northern Europe, a lord lived in a castle or manor house. Fields and workers’ homes usually surrounded the manor house.',
  'In much of northern Europe, each lord lived in a castle or manor house. The manor house was usually surrounded by the land where the food was grown and where the people who worked in the fields lived.',
  'One low stone manor house stands beside planted fields and exactly two modest thatched cottages. Natural ground-level view across the field toward the buildings. Exactly zero people and zero animals. No castle, towers, battlements or additional buildings.',
  'Homes and farmland stood close together.')
p('a', 'nearly-everything', '48, 50',
  'Nearly everything the people needed was grown or made on the estate. Most people farmed.',
  'Nearly everything that people needed was grown or made there. Most of the people who lived on the estate farmed.',
  'Exactly two adult serfs in simple wool clothing work in a planted field: one man carries a basket of harvested crops while one woman tends the growing plants. Natural countryside with no buildings or animals.',
  'Self-sufficient means needing no help from others to live or survive.', ['self-sufficient'], core=True)
p('a', 'making-everyday-things', 50,
  'People on the manor made their own soap, candles, furniture, leather, tools, and cloth.',
  'In addition to their food, people who lived on the estate made their own soap, candles, furniture, leather, tools, and cloth.',
  'Inside one modest medieval cottage workroom, exactly one adult woman in plain wool clothing works with cloth at a simple wooden loom. A wooden stool, plain candle and small piece of leather rest nearby. No other people or animals; no books, writing or elaborate machinery.',
  'Food was only part of what the estate produced.')
p('a', 'the-blacksmith', 50,
  'Skilled workers also lived on the estate. A blacksmith made metal tools, horseshoes, and even swords.',
  'There were also some skilled workers, such as blacksmiths who made metal tools, horseshoes, and even swords.',
  'Exactly one adult blacksmith in a plain wool tunic and leather apron stands beside a small anvil inside a simple open-sided medieval smithy, holding a hammer over one horseshoe. Two plain iron hand tools lie nearby. No weapons being used, extra people, animals or text.',
  'The blacksmith’s skill helped supply the manor.')
p('a', 'the-manor-church', 50,
  'There was usually a church for worship, baptisms, weddings, and funerals. A graveyard would probably be nearby.',
  'In addition to the manor house for the lord, and cottages for the people who lived on the estate, there was usually a church. Sunday worship, baptisms, weddings, and funerals were held there. Next to the manor church there would probably be a graveyard where people from the estate were buried when they died.',
  'Exactly two adults in plain medieval wool clothing walk toward the round-arched doorway of one small stone manor church with a simple timber roof. Only the church and grassy ground are visible. No graves, funerals, bodies, animals, extra people, tall tower or lettering.',
  'Many important moments brought people to the church.')

p('b', 'land-and-serfs', '50-51',
  'The lord let serfs use his land. Serfs were bound to the estate and required to work for him.',
  'The lord of the manor allowed serfs, farmers who were bound to the lord’s land, to use his land.',
  'Exactly two adults stand beside a cultivated field: one lord in a muted blue wool cloak points to the field while one serf in a plain brown wool tunic holds a simple hand tool and listens. The serf remains standing; no handshake, smiles suggesting a free agreement, documents, buildings or animals.',
  'Serfs could not simply choose to leave.', ['serf'], core=True)
p('b', 'food-animals-and-wood', 51,
  'Serfs grew food, kept grazing animals, and used wood from the forests.',
  'The serfs grew food on the land, kept animals that grazed on the land, and used the wood from the forests.',
  'Exactly one adult serf in a plain wool tunic stands beside exactly two grazing goats on grassy pasture at the edge of a woodland. A small tied bundle of collected firewood rests beside the serf. No buildings, other people or other animals.',
  'The land supplied several things people needed.')
p('b', 'the-lords-mill', 51,
  'The lord provided a mill to grind the grain grown on the manor.',
  'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.',
  'Exactly one adult mill worker in a simple wool tunic works beside a large horizontal circular grinding stone inside a modest medieval timber mill. A sack of grain stands beside the stone. Keep the mechanism simple; no modern machinery, other people, animals or labels.',
  'Grain could be ground at the lord’s mill.', core=True)
p('b', 'community-ovens', 51,
  'The lord also provided large community ovens for baking bread.',
  'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.',
  'Exactly one adult woman in plain wool clothing uses a long wooden peel to place one loaf of bread into a large rounded masonry community oven in a simple medieval baking shelter. No visible flames, other people, animals, modern cookware or lettering.',
  'The ovens served people on the manor.')
p('b', 'plows-wagons-and-oxen', 51,
  'The lord supplied plows, wagons, and teams of oxen to pull them.',
  'The lord also provided farming equipment such as plows and wagons, and teams of oxen to pull the plows and wagons.',
  'Exactly one adult serf in plain wool clothing guides one simple wooden plow drawn by exactly two oxen yoked side by side across a medieval field. Only one plow and two oxen, no wagon, horses, other people or buildings.',
  'Equipment and oxen helped people work the land.')
p('b', 'decisions-and-law', 51,
  'The lord provided law and order, made important decisions, and could punish a serf caught committing a crime.',
  'The lord of the manor had other responsibilities, too. The lord provided the serfs with law and order. The lord had the authority to make important decisions. He also had the right to punish a serf caught committing a crime.',
  'Inside a plain stone manor-house room, exactly one lord in a muted dark wool cloak sits on a simple wooden chair while exactly one adult serf in plain clothing stands speaking to him. Calm discussion of a decision; no violence, punishment, restraints, guards, papers or text.',
  'The lord held great power over the estate.', core=True)
p('b', 'limits-on-freedom', 51,
  'A serf could not leave the estate or marry without the lord’s approval. Only the king and Church law could limit the lord’s power.',
  'In addition, a serf could not leave the estate he or she lived on, nor could he or she marry without the lord’s approval. Only the king and the law of the Church could limit the lord’s powers.',
  'Exactly three adults inside a modest stone manor-house room: a male lord in a muted blue cloak stands facing one male and one female serf in plain brown wool clothes. The pair stand together waiting for a decision. No wedding ceremony, religious official, chains, guards, documents or extra people.',
  'Serfs had very little choice about their lives.')
p('b', 'protection-from-attack', 51,
  'The lord protected the people on the estate. His army would defend them if an enemy attacked.',
  'The lord also protected the people who lived on the manor estate. If an enemy were to attack, the lord’s army would protect his people.',
  'Exactly two medieval armed retainers wearing plain mail shirts over wool tunics and simple iron helmets stand watch beside a field path. They hold plain shields and lowered spears. Exactly one adult serf stands safely behind them at a distance. No enemy, fighting, injury, buildings, horses or extra people.',
  'Protection was one of the lord’s responsibilities.', core=True)

p('c', 'work-in-the-fields', 51,
  'Serfs spent most of their time in the fields, producing food for the lord and his household.',
  'The serfs had to spend most of their time working in the fields, producing food for the lord of the manor and his household.',
  'Exactly two adult serfs in plain wool clothing harvest grain in a medieval field: one cuts stalks with a small sickle and one gathers them into a sheaf. No lord, buildings, extra people, animals or modern equipment.',
  'Much of their labor supported the lord’s household.', core=True)
p('c', 'busy-seasons', 51,
  'Planting and harvesting seasons brought even more work for serfs.',
  'During certain times of the year, such as the planting and the harvesting seasons, the amount of work required would be increased.',
  'Exactly one adult serf in a plain wool tunic bends to gather several already-cut sheaves of grain in a broad field during harvest. The sheaves fill the foreground and suggest much work still to do. No other people, animals, buildings, carts or machinery.',
  'Some seasons demanded more work than others.')
p('c', 'milk-and-eggs', 51,
  'Serfs gave the lord part of everything they produced, including milk and eggs.',
  'Serfs also had to give part of everything they grew or produced to the lord of the manor. They had to give the lord a portion of the milk they got from their goats and cows. They gave him some of the eggs they got from their chickens.',
  'Exactly one adult serf woman in plain wool clothing places a small milk pail and a basket of eggs on a wooden table while exactly one lord in a muted wool cloak stands on the other side inside a modest manor storeroom. No money, barter goods, animals, extra people or labels.',
  'They owed a share of what they produced.')
p('c', 'firewood-and-flour', '51-52',
  'Serfs gave some firewood to the lord. Using his mill meant giving him some of the flour too.',
  'They gave him some of the firewood they collected in the forest. And if they used the lord’s mill to grind their grain into flour, they had to give the lord some of that, too.',
  'Exactly one adult serf in a plain wool tunic sets a small flour sack beside a tied bundle of firewood inside a modest manor storeroom. Show a little flour at the open sack mouth, no written marks, other people, animals, mill mechanism or extra buildings.',
  'The lord received more than food from the fields.')
p('c', 'repairs-and-heavy-work', 52,
  'Serfs repaired the manor’s walls and moved or stacked heavy barrels.',
  'For example, the serfs had to keep the walls of the lord’s manor repaired. If heavy barrels needed to be stacked or moved, the serfs had to do it.',
  'Exactly two adult serfs in plain wool tunics work beside a low stone manor-house wall: one carefully fits a replacement stone into the wall while the other rolls a plain wooden barrel along the ground. Exactly two people; no ladders, machinery, additional workers, animals or writing.',
  'Their duties reached beyond farming.', core=True)
p('c', 'helping-defend-the-land', 52,
  'If war broke out, serfs had to help defend the lord’s land.',
  'If war broke out, serfs had to help defend the lord’s land.',
  'Exactly two adult serfs in plain wool tunics stand alert beside an open field path, each holding one plain wooden shield and a simple spear pointed upward. Calm defensive watch only; no enemy, fighting, injuries, armor, horses or buildings.',
  'Protection also brought duties for the serfs.')
p('c', 'when-guests-arrived', 52,
  'When the lord had guests, serfs might care for extra horses in the stables or help prepare food in the kitchen.',
  'If the lord had guests, serfs might have to work in the stables taking care of the extra horses, or in the kitchen helping to prepare the food. This meant that the serfs had little time to do chores for themselves.',
  'Inside one modest medieval timber stable, exactly one adult serf in a plain wool tunic tends exactly two horses, placing hay into a wooden feeding trough. No riders, guests, other people, extra horses, saddle decorations or writing.',
  'The lord’s chores left little time for their own.')
p('c', 'little-choice', '52-53',
  'Serfs had little choice. Lords held land, weapons, and authority, and families depended on their protection during unrest.',
  'You might wonder why serfs would agree to give the lord so much. The answer is that within this system there was little choice. During periods of unrest, no peasant family could survive without a lord’s protection.',
  'Exactly three people, an adult man, an adult woman and one child in plain wool clothing, stand together beside one simple thatched cottage at the edge of a field. They look thoughtful and serious, not frightened. No lord, attack, weapons, extra people or animals.',
  'This was a system people were born into.')

p('d', 'a-hard-growing-season', 53,
  'Rich soil did not always mean enough food. England and northern Europe had a short, rainy growing season.',
  'Despite all this hard work, there was not always enough food for all the people who worked on the land. For example, the soil in England and northern Europe was rich, but the growing season was short and rainy. People had to make the most of what they had. When crops failed, people starved.',
  'Exactly one adult serf in a plain wool cloak looks across a rain-soaked field under gray clouds. Young plants and dark soil fill the foreground. Show a healthy person and no hunger, injuries, deaths, buildings, animals or extra people.',
  'A failed crop could have terrible consequences.')
p('d', 'soil-needs-a-rest', 53,
  'Farmers knew that planting a field year after year could weaken its ability to grow healthy crops.',
  'People knew that if a field was farmed year after year, it lost its ability to grow healthy crops. They came up with a solution to that problem: the three-field system.',
  'Exactly one adult farmer in a simple wool tunic kneels in a field to examine a small, thin patch of crops and the soil around it. Natural close view, no scientific apparatus, symbols, diagrams, buildings, animals or other people.',
  'The three-field system helped deal with this problem.')
p('d', 'spring-planting', 53,
  'The cropland was divided into three fields. Each year, one was planted in spring, another in fall, and the third left unplanted.',
  'In this system, all the cropland on an estate was divided into three fields. Each year, one field was planted in the spring, one field was planted in the fall, and one field was left fallow, or unplanted.',
  'Natural ground-level view of exactly one adult farmer in a plain wool tunic scattering seeds in one freshly prepared field in spring, with young green leaves on a single tree at the field edge. This picture shows spring planting only. No diagram, field divisions, labels, buildings, animals or extra people.',
  'The fields had different uses in the same year.', core=True)
p('d', 'a-different-use-next-year', 53,
  'A field changed use each year. In the Reader’s example, spring crops came first, then fall crops the next year.',
  'The next year, each field would be used differently. One year it might be used to grow crops planted in the spring, like wheat and rye. The next year, it would be used to grow crops planted in the fall, like oats, barley, and beans.',
  'Natural ground-level view of exactly one adult farmer in a plain wool cloak scattering seeds in a freshly prepared field in autumn. One tree at the edge has muted golden leaves. Exactly one person, no distinct crop species, diagram, timeline, buildings or animals.',
  'Follow one field as its use changes over time.')
p('d', 'the-fallow-year', 53,
  'In the third year, that field was left unplanted. This gave the soil a chance to recover.',
  'The third year the field would be left unplanted. This gave the soil a chance to recover.',
  'Natural close landscape of one unplanted medieval field with dark soil, a few low wild plants and scattered old plant matter. No planted crop rows, people, animals, buildings, signs, scientific symbols or diagram elements.',
  'Fallow means unplanted.', core=True)
p('d', 'learning-to-work', 54,
  'Children learned skills so they could keep living and working on the estate.',
  'Children learned important skills so that they could continue to live and work on the estate.',
  'Exactly one child in a simple wool tunic carefully works the soil of a small field with a light hand hoe. The child looks focused and healthy. No adult teacher, heavy machinery, danger, animals, buildings or other people.',
  'Children learned skills for life and work on the estate.')
p('d', 'renewing-nutrients', 54,
  'Spring and fall crops used different nutrients. Unplanted fields recovered nutrients as old matter broke down.',
  'The three-field system allowed the soil to keep renewing itself. The crops that were planted in the spring used different nutrients than those that were planted in the fall. The fields that were not planted had a chance to recover nutrients as old matter broke down and replenished the soil.',
  'Natural close view of the surface of a fallow field: dark crumbly soil mixed with soft old leaves and broken plant stems, with a small green wild plant at one edge. Exactly zero people and zero animals. No cutaway diagram, arrows, glowing particles, roots underground, labels or buildings.',
  'Nutrients provide what living things need to grow.', ['nutrient'])

p('e', 'close-neighbors', 54,
  'People lived close together on the manor estate and had to cooperate.',
  'People on a manor estate lived closely together. They had to cooperate with one another.',
  'Exactly two adult serfs in plain wool clothing stand speaking together in the shared grassy space between exactly two modest thatched cottages. No disagreement, other people, animals, extra buildings or lettering.',
  'Their work and lives were connected.')
p('e', 'shared-pasture', 54,
  'The people on the manor had to share pastureland.',
  'They had to share pastureland.',
  'Exactly two adult serfs in simple wool tunics stand together at one shared grassy pasture where exactly two cows graze peacefully. One serf gestures across the open grass. No fences dividing the pasture, buildings, other animals or extra people.',
  'Sharing land required cooperation.', core=True)
p('e', 'agreeing-on-the-fields', '54-55',
  'People had to agree when to plant wheat and oats and when to leave fields fallow.',
  'They had to agree on when to plant wheat and oats and when to leave fields fallow.',
  'Exactly three adult farmers in plain wool clothing stand together at the edge of an unplanted field, discussing it with calm open-hand gestures. No maps, writing, diagram, seeds shaped into letters, buildings, animals or extra people.',
  'A shared farming plan needed agreement.')
p('e', 'goods-for-trade', 55,
  'People worked together to make goods for trade.',
  'People had to work together to create or produce goods for trade.',
  'Exactly two adult serfs in a simple cottage workroom cooperate over a length of plain woven cloth: one holds it while the other folds it carefully onto a wooden table. No money, merchants, market stall, labels, animals or other people.',
  'Cooperation also helped them produce goods.')
p('e', 'the-lord-was-still-boss', 55,
  'Cooperation was essential, but the lord remained the boss. Few questioned his higher position in medieval society.',
  'Cooperation was essential to survival. It wasn’t really a choice. A smart lord took good care of his serfs. Yet the lord was always the boss. In the society of the Middle Ages, he was superior to the serfs—and few questioned that.',
  'Exactly one lord in a muted wool cloak stands slightly apart from exactly two serfs in plain wool tunics beside a simple manor-house doorway. The lord speaks while the serfs listen, all at natural human scale. No crowns, kneeling, chains, threats, animals or extra people.',
  'Working together did not make their power equal.', core=True)
p('e', 'holidays-together', 55,
  'Christmas, Easter, and other religious holidays brought the community together at church.',
  'The residents of the manor came together for special holidays. Christmas and Easter and many other religious holidays were celebrated together. The lord, his family, and the serfs would attend church together.',
  'Exactly five people walk toward a small stone church: one lord in a muted wool cloak, one adult woman in a simple fine wool gown, one child in a plain tunic, and two adult serfs in practical wool clothing. No crowns, modern holiday decorations, extra people, animals or lettering.',
  'The lord’s family and the serfs shared celebrations.')
p('e', 'a-lasting-community', 55,
  'Feasts, games, and celebrations helped serfs and their lord form a community that lasted through the Middle Ages.',
  'There would be a feast, games, and celebrations. In this way, serfs and their lord formed a community that endured through the Middle Ages.',
  'Exactly four adults, one lord in a muted blue wool cloak and three serfs in plain brown and gray wool clothing, sit around one wooden table with simple bread and bowls of food at a medieval community feast inside a modest timber hall. Friendly but dignified faces; no alcohol, modern food, extra people, animals or writing.',
  'Shared duties and celebrations shaped manor life.', core=True)

vocab = {
    'self-sufficient': dict(w='self-sufficient', d='needing no help from others to live or survive'),
    'manor': dict(w='manor', d='a large country house and its surrounding land'),
    'estate': dict(w='estate', d='an area of land or property'),
    'village': dict(w='village', d='a group of houses and buildings, smaller than a town, in a rural area'),
    'serf': dict(w='serf', d='a person living on a feudal estate who was required to work for the lord of the manor; a serf could not choose to leave the estate but was required to stay and work the land as the lord demanded; a peasant who is not free'),
    'nutrient': dict(w='nutrient', d='something that provides what is needed to grow and live'),
}
mc = []
def quiz(key, sec, q, options, answer, pg, why, evidence):
    mc.append(dict(id='mc-' + key, sec=sec, q=q, o=options, a=answer, src='Practice',
                   why=f'{why} (p. {pg})', evidence=evidence))

quiz('village', 'a', 'What was a manor estate a lot like?',
     ['A village', 'A royal army', 'A busy seaport', 'A traveling fair'], 0, 50,
     'The manor estate was a lot like a village.',
     'The manor estate, as it was called, was a lot like a village.')
quiz('goods', 'a', 'Which group of things did people make on the manor estate?',
     ['Coins, jewels, and crowns', 'Soap, candles, furniture, leather, tools, and cloth', 'Ships, anchors, and sails', 'Printed newspapers and maps'], 1, 50,
     'People made these things as well as growing food.',
     'In addition to their food, people who lived on the estate made their own soap, candles, furniture, leather, tools, and cloth.')
quiz('blacksmith', 'a', 'Which workers made metal tools and horseshoes?',
     ['Millers', 'Bakers', 'Blacksmiths', 'Priests'], 2, 50,
     'Blacksmiths were skilled workers who made metal tools, horseshoes, and even swords.',
     'There were also some skilled workers, such as blacksmiths who made metal tools, horseshoes, and even swords.')
quiz('serf', 'b', 'How did serfs use the land?',
     ['They built great seaports.', 'They opened royal schools.', 'They sold the estate to merchants.', 'They grew food, kept grazing animals, and used forest wood.'], 3, 51,
     'Serfs used the land for crops, animals, and wood.',
     'The serfs grew food on the land, kept animals that grazed on the land, and used the wood from the forests.')
quiz('mill', 'b', 'Why did the lord provide a mill?',
     ['To grind the grain grown on the manor', 'To train new knights', 'To make wool into cloth', 'To hold church services'], 0, 51,
     'The mill ground grain; community ovens were used for bread.',
     'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.')
quiz('law', 'b', 'Who had the authority to make important decisions on the manor?',
     ['A visiting merchant', 'The lord', 'The youngest child', 'A traveling singer'], 1, 51,
     'The lord provided law and order and made important decisions.',
     'The lord had the authority to make important decisions.')
quiz('protection', 'b', 'Who would protect the people if an enemy attacked the estate?',
     ['A group of merchants', 'The village children', 'The lord’s army', 'The lord’s guests'], 2, 51,
     'Protecting people from attack was one of the lord’s responsibilities.',
     'If an enemy were to attack, the lord’s army would protect his people.')
quiz('field-work', 'c', 'What work took most of the serfs’ time?',
     ['Writing books for the Church', 'Sailing ships for merchants', 'Building roads for distant cities', 'Working in the fields to produce food for the lord’s household'], 3, 51,
     'Most of their time was spent producing food in the fields.',
     'The serfs had to spend most of their time working in the fields, producing food for the lord of the manor and his household.')
quiz('busy-seasons', 'c', 'When did the amount of work required from serfs increase?',
     ['During planting and harvesting seasons', 'Only on religious holidays', 'Whenever merchants visited cities', 'Only after a wedding'], 0, 51,
     'Planting and harvesting were times when more work was required.',
     'During certain times of the year, such as the planting and the harvesting seasons, the amount of work required would be increased.')
quiz('sharing', 'c', 'What did serfs have to give the lord from what they produced?',
     ['Only broken tools', 'Part of everything they grew or produced', 'A written list instead of goods', 'Only things they could not use'], 1, 51,
     'The serfs had to give the lord part of everything they grew or produced.',
     'Serfs also had to give part of everything they grew or produced to the lord of the manor.')
quiz('guests', 'c', 'What extra work might serfs do when the lord had guests?',
     ['Print books for the guests', 'Choose a new king', 'Care for extra horses or help prepare food', 'Teach children to sail'], 2, 52,
     'Guests could mean extra work in the stables or kitchen.',
     'If the lord had guests, serfs might have to work in the stables taking care of the extra horses, or in the kitchen helping to prepare the food.')
quiz('soil', 'd', 'What happened if a field was farmed year after year?',
     ['It became a forest at once.', 'Its crops always doubled.', 'It needed less care each year.', 'It lost its ability to grow healthy crops.'], 3, 53,
     'The field lost its ability to grow healthy crops.',
     'People knew that if a field was farmed year after year, it lost its ability to grow healthy crops.')
quiz('three-fields', 'd', 'How were the three fields used in the same year?',
     ['One was planted in spring, one in fall, and one left fallow.', 'All were planted in spring for a single harvest.', 'All were left fallow for grazing animals.', 'One held a castle, one a church, and one a mill.'], 0, 53,
     'Each year, one field had spring planting, one had fall planting, and one was unplanted.',
     'Each year, one field was planted in the spring, one field was planted in the fall, and one field was left fallow, or unplanted.')
quiz('fallow', 'd', 'What does fallow mean?',
     ['Ready for harvest', 'Unplanted', 'Covered by a building', 'Filled with grain'], 1, 53,
     'A fallow field was left unplanted.',
     'Each year, one field was planted in the spring, one field was planted in the fall, and one field was left fallow, or unplanted.')
quiz('nutrients', 'd', 'Why did leaving a field unplanted help its soil?',
     ['It turned soil into stone.', 'It removed all rain from the field.', 'Fields not planted could recover nutrients as old matter broke down.', 'It made planting unnecessary forever.'], 2, 54,
     'Old matter broke down and replenished the soil’s nutrients.',
     'The fields that were not planted had a chance to recover nutrients as old matter broke down and replenished the soil.')
quiz('pasture', 'e', 'What land did people on the manor have to share?',
     ['A royal hunting park', 'A city marketplace', 'A seaport', 'Pastureland'], 3, 54,
     'Sharing pastureland was one reason they had to cooperate.',
     'They had to share pastureland.')
quiz('trade', 'e', 'What did people work together to create or produce?',
     ['Goods for trade', 'Written laws for the king', 'Ocean ships for war', 'Printed books for schools'], 0, 55,
     'They worked together to produce goods for trade.',
     'People had to work together to create or produce goods for trade.')
quiz('holidays', 'e', 'Which holidays did the Reader name as shared celebrations?',
     ['Harvest Day and the king’s birthday', 'Christmas and Easter', 'The first day of every month', 'A knight’s first tournament'], 1, 55,
     'The manor community celebrated Christmas, Easter, and many other religious holidays.',
     'Christmas and Easter and many other religious holidays were celebrated together.')

tf=[]
def fib(key, sec, statement, truth, pg, why, evidence):
    tf.append([statement, truth, ('True. ' if truth else 'Fib. ') + why + f' (p. {pg})',
               dict(id='tf-' + key, sec=sec, evidence=evidence)])
fib('nearly', 'a', 'Nearly everything people needed was grown or made on the estate.', True, 50,
    'The Reader says nearly everything was grown or made there.',
    'Nearly everything that people needed was grown or made there.')
fib('blacksmith', 'a', 'Blacksmiths made candles instead of metal tools.', False, 50,
    'Blacksmiths made metal tools, horseshoes, and even swords.',
    'There were also some skilled workers, such as blacksmiths who made metal tools, horseshoes, and even swords.')
fib('ovens', 'b', 'The lord provided large community ovens for baking bread.', True, 51,
    'The lord provided the ovens as well as a mill.',
    'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.')
fib('leaving', 'b', 'Serfs could leave the estate whenever they wished.', False, 51,
    'A serf could not leave the estate or marry without the lord’s approval.',
    'In addition, a serf could not leave the estate he or she lived on, nor could he or she marry without the lord’s approval.')
fib('repairs', 'c', 'Serfs had to help keep the manor’s walls repaired.', True, 52,
    'Their work included keeping the lord’s manor walls repaired.',
    'For example, the serfs had to keep the walls of the lord’s manor repaired.')
fib('own-time', 'c', 'Serving the lord left serfs plenty of time for their own chores.', False, 52,
    'The Reader says they had little time for their own chores.',
    'This meant that the serfs had little time to do chores for themselves.')
fib('fallow', 'd', 'Every field was planted with crops every year in the three-field system.', False, 53,
    'Each year one field was left fallow, or unplanted.',
    'Each year, one field was planted in the spring, one field was planted in the fall, and one field was left fallow, or unplanted.')
fib('different-nutrients', 'd', 'Spring and fall crops used different nutrients.', True, 54,
    'Different crops used different nutrients from the soil.',
    'The crops that were planted in the spring used different nutrients than those that were planted in the fall.')
fib('pasture', 'e', 'People on the manor had to share pastureland.', True, 54,
    'They had to share pastureland and cooperate.',
    'They had to share pastureland.')
fib('boss', 'e', 'Cooperation made serfs and the lord equal in power.', False, 55,
    'The lord remained the boss in medieval society.',
    'Yet the lord was always the boss. In the society of the Middle Ages, he was superior to the serfs—and few questioned that.')

checkpoint_ids = {'mc-village','mc-goods','tf-nearly',
                  'mc-mill','mc-protection','tf-leaving',
                  'mc-field-work','mc-guests','tf-repairs',
                  'mc-three-fields','mc-fallow','tf-different-nutrients',
                  'mc-trade','mc-holidays','tf-boss'}
for metadata in mc + [x[3] for x in tf]:
    if metadata['id'] not in checkpoint_ids:
        metadata.pop('sec')

qa = [
    dict(id='qa-lord', core=True,
         q='What responsibilities did the lord of the manor have toward his serfs?',
         model='The lord of the manor gave serfs access to the land. He also provided a mill and equipment to the serfs. In addition, he carried out law and order, made important decisions, and protected them from attack.',
         modelSrc='tg', look=[dict(point='Land, a mill, and equipment.', pg='50-51'),
                               dict(point='Law and order, decisions, and protection.', pg=51)]),
    dict(id='qa-serfs', core=True,
         q='What responsibilities did the serfs have toward the lord of the manor?',
         model='The serfs worked in the fields and did other necessary chores for the lord of the manor. They were responsible for providing the lord and his family with some of the food they grew and raised. In addition, they had to provide him with portions of their firewood and flour.',
         modelSrc='tg', look=[dict(point='Field work and other chores.', pg='51-52'),
                               dict(point='Shares of food, firewood, and flour.', pg='51-52')]),
    dict(id='qa-fields', core=True,
         q='What was the three-field system?',
         model='The three-field system involved dividing an area of land into three fields. One of the fields was planted in the fall, another was planted in the spring, and the third was left unplanted. Different crops were grown during different years on the same piece of land. This process allowed the soil to recover its nutrients.',
         modelSrc='tg', look=[dict(point='Spring planting, fall planting, and an unplanted field.', pg=53),
                               dict(point='The soil had time to recover.', pg='53-54')]),
    dict(id='qa-cooperation', core=True,
         q='What would have happened if people in the Middle Ages had refused to cooperate?',
         model='It would have been very difficult to live during the Middle Ages in Europe without cooperation. Families depended on the aid of their community in order to use common land, such as pastures, in a way that benefited everybody. If people had refused to cooperate, many people would probably have gone hungry, and much less would have been accomplished.',
         modelSrc='tg', look=[dict(point='People had to share pastureland.', pg=54),
                               dict(point='Cooperation was essential to survival.', pg=55)]),
]
normalize = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
teacher = normalize((W/'tg.txt').read_text())
for q in qa:
    assert normalize(q['q']) in teacher, q['id']
    assert normalize(q['model']) in teacher, q['id']

qa_evidence = {
    'qa-lord': [[51, 'The serfs grew food on the land, kept animals that grazed on the land, and used the wood from the forests.'],
                [51, 'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.'],
                [51, 'The lord also provided farming equipment such as plows and wagons, and teams of oxen to pull the plows and wagons.'],
                [51, 'The lord provided the serfs with law and order. The lord had the authority to make important decisions.'],
                [51, 'If an enemy were to attack, the lord’s army would protect his people.']],
    'qa-serfs': [[51, 'The serfs had to spend most of their time working in the fields, producing food for the lord of the manor and his household.'],
                 [51, 'Serfs also had to give part of everything they grew or produced to the lord of the manor.'],
                 [51, 'They gave him some of the firewood they collected in the forest.'],
                 [51, 'And if they used the lord’s mill to grind their grain into flour, they had to give the lord some of that, too.'],
                 [52, 'For example, the serfs had to keep the walls of the lord’s manor repaired. If heavy barrels needed to be stacked or moved, the serfs had to do it.']],
    'qa-fields': [[53, 'In this system, all the cropland on an estate was divided into three fields.'],
                  [53, 'Each year, one field was planted in the spring, one field was planted in the fall, and one field was left fallow, or unplanted.'],
                  [53, 'The next year, each field would be used differently.'],
                  [53, 'The third year the field would be left unplanted. This gave the soil a chance to recover.'],
                  [54, 'The fields that were not planted had a chance to recover nutrients as old matter broke down and replenished the soil.']],
    'qa-cooperation': [[54, 'People on a manor estate lived closely together. They had to cooperate with one another. They had to share pastureland.'],
                       [55, 'People had to work together to create or produce goods for trade.'],
                       [55, 'Cooperation was essential to survival. It wasn’t really a choice.']],
}

fill_specs = [
    ('village',50,'The manor estate, as it was called, was a lot like a village.','village'),
    ('farmed',50,'Most of the people who lived on the estate farmed.','farmed'),
    ('mill',51,'The lord provided a mill to grind the grain grown on the manor, and large community ovens for baking the grain into bread.','mill'),
    ('oxen',51,'The lord also provided farming equipment such as plows and wagons, and teams of oxen to pull the plows and wagons.','oxen'),
    ('decisions',51,'The lord had the authority to make important decisions.','decisions'),
    ('firewood',51,'They gave him some of the firewood they collected in the forest.','firewood'),
    ('war',52,'If war broke out, serfs had to help defend the lord’s land.','war'),
    ('unplanted',53,'The third year the field would be left unplanted.','unplanted'),
    ('christmas',55,'Christmas and Easter and many other religious holidays were celebrated together.','Christmas'),
    ('trade',55,'People had to work together to create or produce goods for trade.','trade'),
]
fills=[dict(id='fill-'+key,s=sentence.replace(answer,'____',1),a=[answer],src='book',pg=pg)
       for key,pg,sentence,answer in fill_specs]

order = dict(title='Follow one field',
             prompt='Put the Reader’s example in order. These are successive years for one field, not three steps in a single year.',
             steps=[
                 dict(id='field-spring',text='One year: grow crops planted in spring, like wheat and rye.',
                      evidence='One year it might be used to grow crops planted in the spring, like wheat and rye.'),
                 dict(id='field-fall',text='The next year: grow crops planted in fall, like oats, barley, and beans.',after='field-spring',
                      evidence='The next year, it would be used to grow crops planted in the fall, like oats, barley, and beans.'),
                 dict(id='field-fallow',text='The third year: leave the field unplanted so the soil can recover.',after='field-fall',
                      evidence='The third year the field would be left unplanted. This gave the soil a chance to recover.'),
             ])

deep = [
    dict(id='deep-why',level='why',q='Why did the three-field system help the soil?',
         premises=[dict(text='A field farmed year after year lost its ability to grow healthy crops.',pg=53),
                   dict(text='Unplanted fields recovered nutrients as old matter broke down.',pg=54)],
         starter='The soil needed… The three-field system helped because…',
         look=[dict(point='Explain the problem with farming a field year after year.',pg=53),
               dict(point='Connect fallow land with recovering nutrients.',pg=54)],
         talk='How did changing a field’s use help people make the most of their land?'),
    dict(id='deep-compare',level='compare',q='How did the lord’s duties differ from the serfs’ duties?',
         premises=[dict(text='The lord provided land, equipment, law and order, and protection.',pg='50-51'),
                   dict(text='Serfs worked, shared what they produced, and did other chores.',pg='51-52')],
         starter='The lord provided… The serfs had to…',
         look=[dict(point='Give examples of what the lord supplied.',pg=51),
               dict(point='Give examples of the work and goods serfs owed.',pg='51-52')],
         talk='Who held more power in this exchange? Use a fact from the Reader.'),
    dict(id='deep-whatif',level='whatif',q='Imagine neighbors disagreed about when to plant and which field to leave fallow. What might happen?',
         premises=[dict(text='People shared pastureland and had to agree about planting and fallow fields.',pg='54-55'),
                   dict(text='Cooperation was essential to survival.',pg=55)],
         starter='Without agreement, the neighbors might…',
         look=[dict(point='Maybe farming would be harder without a shared plan.',pg='54-55'),
               dict(point='Explain how disagreement might affect their ability to live and work.',pg=55)],
         talk='What could the neighbors do to solve the disagreement?'),
    dict(id='deep-judge',level='judge',q='Which would you choose to show how manor life depended on cooperation: shared fields or shared celebrations?',
         premises=[dict(text='People shared pastureland and agreed when to plant crops.',pg='54-55'),
                   dict(text='The lord, his family, and serfs celebrated religious holidays together.',pg=55)],
         starter='I would choose… because…',
         look=[dict(point='Use a fact about work or shared land.',pg='54-55'),
               dict(point='Use a fact about celebrations. Either choice can be supported.',pg=55)],
         talk='How could someone support the other choice?'),
]

lesson = dict(meta=dict(pages='48 to 55',standard=2),
    sections=dict(a='A Self-Sufficient Village',b='What the Lord Provided',c='What Serfs Owed',
                  d='The Three-Field System',e='Cooperation Was the Key'),
    panels=panels,
    bq=dict(question='What kinds of jobs were serfs required to do on the manor estate?',
            placeholder='Think about fields, goods, repairs, defense, and guests.',
            boardTitle='The many duties of a serf',
            reasons=[['Work the fields','Produce food for the lord and his household.',15],
                     ['Share goods','Give part of food, firewood, and flour to the lord.',18],
                     ['Repair and carry','Keep the manor walls repaired and move heavy barrels.',19],
                     ['Defend the land','Help defend the lord’s land if war broke out.',20],
                     ['Care for guests','Sometimes work in the stables or kitchen when guests came.',21]],
            summary='Serfs farmed, gave the lord shares of their goods, repaired the manor, moved heavy barrels, and helped defend the land. Guests could bring extra work in the stables and kitchen.'),
    vocab=vocab,cards=list(vocab),matchWords=True,
    tf=dict(mode='fib',title='Fact or Fib?',intro='Check each statement against the Reader.',items=tf),
    mc=dict(mode='boss',title='Boss Quiz',intro='These practice questions use the Reader’s facts.',items=mc),
    fill=dict(title='Words from the Reader',intro='Each completed sentence is copied from the Reader.',
              banks=[dict(id='reader-words',title='Choose the missing word',items=fills)]),
    qa=dict(title='Talk it through',intro='These questions and model answers come word for word from the Teacher Guide. Use the Reader facts in each checklist.',items=qa),
    order=order,deep=deep,badge=dict(name='Manor Life Explorer'))

official_q9=dict(id='unit-q9',q='Why were serfs an important part of the manor system?',
    options=['Serfs built cottages for the lords and ladies of the estate.',
             'Serfs sold food and things they made to the lord of the manor.',
             'Serfs protected the manor in times of war.',
             'Serfs were necessary in order to farm the manor land to produce food.'],
    officialAnswer='d',officialIndex=3,scored=False,
    reason='Option c is also true in Reader p. 52: “If war broke out, serfs had to help defend the lord’s land.” The official key d is preserved unchanged; a separate Reader practice question asks what work took most of the serfs’ time.')
keys=dict(source='CKHG Medieval Europe Teacher Guide Unit Assessment Q9: printed p. 192 (PDF198); official answer key printed p. 214 (PDF220), verified directly against bundled PDF. Exact question/options/key appended to tg.txt. Q9 is retained unscored because more than one option is supported by the Reader.',
          vocab=list(vocab),bqPoints=5,officialItems=[official_q9])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence,ensure_ascii=False,indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys,ensure_ascii=False,indent=2)+'\n')
(W/'rubrics.json').write_text(json.dumps([official_q9],ensure_ascii=False,indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} Q&A.')
