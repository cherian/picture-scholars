from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch11-city-life'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
PETER = 'Peter is a fictional young adult serf with short brown hair, a clean-shaven face, a plain muted green wool tunic, brown hose and worn leather shoes.'
MASTER = 'The shoemaker is a middle-aged man with short dark hair and a short dark beard, a brown wool tunic and a plain leather apron.'
APPRENTICE = 'The apprentice is a child with short dark hair, a russet wool tunic and a plain leather apron.'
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


p('a', 'imagine-peter', 78,
  'The Reader asks us to imagine a young serf named Peter. He has spent his life working in fields.',
  'Imagine a young serf who has spent his entire life in the countryside. He spends his days in the fields, working side by side with other serfs.',
  'Exactly three adult serfs work beside one another in an open field. Peter is in the foreground with two other serfs farther along the same field. '+PETER+' Plain medieval wool clothing, no lord, guards, buildings or animals.',
  'Peter is an imagined person who helps us explore city life.', core=True)
p('a', 'firewood-for-the-city', 78,
  'Peter is sent to sell firewood in the city and bring back the money.',
  'Then one day this serf—let’s call him Peter—is sent to the city to sell some firewood. He must sell the wood and bring the money back. He leaves home with a cart filled with firewood.',
  'Exactly one person, Peter, pushes a small wooden handcart filled with firewood along a country path toward a distant medieval city wall and gate. '+PETER+' No horse, companions or other buildings.',
  'His trip begins with a job: sell the wood.')
p('a', 'crowds-everywhere', 80,
  'The crowds shock Peter. He is used to the open fields.',
  'For a young man who spends his days in open fields, the crowds of people pressing against him are a terrible shock.',
  'Peter stands surprised in a busy medieval city street among exactly eight other pedestrians in ordinary wool clothing, nine people total. '+PETER+' Rows of shop buildings, people walking past rather than staring at him. No carts, animals, guards or weapons.',
  'The crowded city feels very different from the fields.', core=True)
p('a', 'busy-city-people', 80,
  'Peter sees children playing, women carrying fruit, and men herding sheep. They pay him no attention.',
  'Peter is astonished by the gangs of children at play, the women carrying baskets of fruit, and the men pushing small herds of sheep before them. And yet none of these people pay any attention to Peter whatsoever!',
  'Exactly six people on a medieval city street: Peter at one side, exactly two children playing together, exactly two women carrying baskets of fruit, and exactly one man guiding exactly three sheep. '+PETER+' The others continue their own activities without looking at Peter. Shop buildings line the street. No extra animals or carts.',
  'People carry on with their own busy lives.')
p('a', 'churches-and-dangers', 80,
  'The city has many churches and places to pray. It also has dangers, including thieves.',
  'The city has many churches. But although there are places to pray, there are dangers, too. Everywhere he looks, he sees thieves and beggars.',
  'Exactly one person, Peter, walks past one medieval stone church, with the roof of a second stone church visible farther along the same city street. '+PETER+' Calm daytime scene. Show no theft, threat, weapons, beggar, criminal stereotype or other people.',
  'Places to pray and dangers existed in the same city.')

p('b', 'listening-for-bells', 80,
  'Tall rows of buildings shade narrow streets. Peter listens to church bells to know the time.',
  'Some of the narrower streets are shadowed by rows of buildings. He listens for the toll of church bells to know the time.',
  'Exactly one person, Peter, stands listening in a narrow medieval city street shaded by rows of tall stone and timber buildings. A single church bell hangs in a small opening above the street. '+PETER+' No clock face, other people, animals or street signs.',
  'Church bells help Peter tell the time.')
p('b', 'mud-and-garbage', 80,
  'Waste and rotting food collect in the streets. Rain makes the dirt streets muddy; dogs and pigs search the garbage.',
  'People dump waste from animals and people into open drains and ditches. Rainy weather has turned the dirt streets to stinky mud tracks. People selling meat and fish throw their unsold, rotting foods into the streets. Dogs and pigs roam around, trying to make a meal of the garbage.',
  'An empty muddy medieval city street beside plain shop walls, with a shallow open roadside ditch and small discarded food scraps. Exactly one dog and exactly one pig sniff the scraps. Zero people. Suggest unpleasant sanitation gently: no visible feces, bodies, bones, dead animals, gore or sewage close-up.',
  'City life could be exciting and unpleasant at the same time.', core=True)
p('b', 'thinking-on-the-way-home', 81,
  'After selling his wood, Peter heads home. The city’s sights and sounds stay in his thoughts.',
  'After selling his firewood, Peter begins to make his way home. Peter cannot stop thinking about the sights and sounds of the city.',
  'Exactly one person, Peter, pushes his now-empty small wooden handcart away from a medieval city gate along a country path, looking thoughtful. '+PETER+' No firewood left, no horse, other people or other buildings.',
  'He has sold his firewood, but he keeps thinking about the city.')
p('b', 'peter-returns', 81,
  'Peter decides to run away to the city. After a few weeks back on the manor estate, he escapes.',
  'Then, he makes a decision. He will run away to live there. As he continues home, he begins to make a plan. After a few weeks back on the manor estate, Peter escapes to the city.',
  'Exactly one person, Peter, walks toward the open gate in a medieval city wall. '+PETER+' He is alone with empty hands, no cart, guards, pursuers, weapons, animals or additional buildings. Do not show him being welcomed, hired or granted freedom.',
  'He still needs to find a way to earn a living.')
p('b', 'shops-on-the-street', 81,
  'The city’s busy streets are full of shops, including bakers, tailors, carpenters, and cobblers.',
  'The streets are full of shops. There are tailors, barbers, furriers, grocers, carpenters, cobblers, leather tanners, and bakers. These shops are more like market stalls opening right onto the busy street.',
  'Exactly three people: Peter walks past a medieval bakery stall with one baker and an adjacent shoemaker stall with one shoemaker. Bread sits on the baker’s counter and plain leather shoes on the cobbler’s counter. '+PETER+' Shops open directly onto the city street, with no signs, lettering, extra shoppers or animals.',
  'Shops open right onto the street.', core=True)
p('b', 'making-goods-in-back', 81,
  'People make goods at the back of the shops. The finished goods are sold in the shops.',
  'In the back of each shop people make the items that will be sold in the shops.',
  'Inside one medieval shoemaker’s shop, exactly one adult shoemaker sits at a rear workbench making a plain leather shoe. Completed leather shoes rest on a simple shelf inside the workshop. '+MASTER+' One continuous room, not a split panel. No other people, street crowd or animals.',
  'Making and selling happen in the same shop.')
p('b', 'asking-for-work', 81,
  'Peter visits shopkeepers and clerks to ask how he can find work.',
  'Peter wants to find a way to work in a shop. He goes from place to place, talking with shopkeepers and clerks about how to find a job.',
  'Exactly two people, Peter and one adult shopkeeper, talk across the open counter of a small medieval shoe shop. '+PETER+' The shopkeeper gestures while Peter listens. Plain shoes at the counter, no coin payment, handshake, hiring contract, other people or animals.',
  'Wanting a shop job does not mean he can start one.')

p('c', 'crafts-and-guilds', '81-82',
  'Each kind of city business has a guild. Shoemakers, carpenters, and tailors are among the examples.',
  'For example, there are guilds for shoemakers, carpenters, hat makers, tailors, clock makers, and jewelers.',
  'Exactly two adult shoemakers compare plain leather shoes at a bench in one medieval shoe workshop. Plain wool tunics and leather aprons, orderly hand tools and shoe materials. No apprentice, customers, other trades, clocks, written guild symbols or signs.',
  'A guild controls a particular craft.', ['guild'], core=True)
p('c', 'master-craftsmen', 82,
  'Master craftsmen lead the guild and make rules for their craft. Most are men, but some are women.',
  'The leading members of each guild, called master craftsmen, make rules for their craft in the city. (They are called craftsmen because they are mostly men, though there are some women, too.)',
  'Exactly four adult master shoemakers, three men and one woman, discuss a pair of leather shoes at a wooden table inside a medieval workshop. All wear plain wool work clothing with simple aprons. Everyone listens respectfully to the woman pointing at the workmanship. No crown, written document, children or extra people.',
  'The guild’s leaders make the craft’s rules.')
p('c', 'quality-and-training', 82,
  'Guild rules set standards for product quality and training.',
  'The guilds set standards for things like product quality and training.',
  'Exactly two adult shoemakers inspect the careful stitching on a plain leather shoe in a medieval workshop. One holds the shoe and the other points at its seam. Simple wool work clothing and aprons, no paper rules, badges, children, other people or animals.',
  'Guild standards shape both the work and the training.')
p('c', 'starting-as-an-apprentice', 82,
  'Most future guild members begin as children. They spend years learning and helping a master.',
  'Guilds require would-be members to train for a certain number of years with a guild member. Most start out as apprentices when they are children, helping their master at work.',
  'Exactly two people, one adult master shoemaker and one child apprentice, sit beside a workbench in a medieval shoe workshop. The master demonstrates how to hold a leather shoe while the child watches and helps. '+MASTER+' '+APPRENTICE+' No Peter, extra people or machinery.',
  'An apprentice learns a trade from a master craftsman.', ['apprentice'], core=True)
p('c', 'too-old-to-begin', 82,
  'Peter learns that he is too old to start as an apprentice.',
  'Peter learns that he is too old to start as an apprentice.',
  'Exactly two people, Peter and one adult master shoemaker, talk beside the open front of a medieval shoe workshop. Peter listens thoughtfully; the master gently explains with an open-hand gesture. '+PETER+' '+MASTER+' Peter wears no apron and holds no tools. No child, other people or animals.',
  'Peter must look for a different kind of work.')
p('c', 'becoming-a-journeyman', 83,
  'An apprentice who proves skillful can be promoted to journeyman.',
  'When an apprentice proves himself or herself to be skillful in the craft, he or she is promoted to journeyman.',
  'Exactly two people in a medieval shoe workshop: one young adult shoemaker shows a carefully finished leather shoe to one older master shoemaker, who examines it attentively. Simple wool work clothing and leather aprons. No Peter, ceremony, medal, crown, certificate or extra people.',
  'A journeyman has proved skill in the craft.', ['journeyman'], core=True)
panels[-1]['bubbles'][0].update(x=46, w=48)
p('c', 'earning-wages', 83,
  'A journeyman may practice the trade and earn wages. Some work for a master; others work with another journeyman.',
  'At this point he or she is allowed to practice the trade in the community and earn wages. A journeyman might work for the master he apprenticed with. Or he might go into business with another journeyman.',
  'Exactly two adult journeyman shoemakers work together at separate places along one bench in a medieval shoe workshop. Plain leather shoes and hand tools, simple wool tunics and leather aprons. No Peter, child, master claiming authority, written agreement or customers.',
  'Skill opens the way to paid craft work.', ['journeyman'])
p('c', 'years-of-skilled-work', 83,
  'A journeyman works for many years to prove both skill and reliability.',
  'A journeyman will work in this way for many years to prove himself to be highly skilled in his craft and a reliable member of the guild.',
  'Exactly one adult journeyman shoemaker concentrates on stitching a leather shoe at a bench in a medieval workshop. Several carefully finished shoes rest nearby. Plain wool clothing and apron. No Peter, customers, hourglass, calendar, symbols or other people.',
  'Becoming highly skilled takes years of work.')
p('c', 'a-masterpiece', 83,
  'To become a master, a journeyman must produce a masterpiece. For a shoemaker, that means a pair of perfect shoes.',
  'Finally, the journeyman can request that the guild raise him to the status of master. Part of the process of becoming a master require that the journeyman produce a masterpiece. A masterpiece is a perfect example of a finished product for his craft. For example, a shoemaker’s masterpiece is a pair of perfect shoes.',
  'Exactly one adult journeyman shoemaker presents exactly one well-matched pair of plain, finely made leather shoes to exactly one adult master shoemaker in a medieval workshop. The master studies the stitching; the journeyman holds both shoes. No Peter, modern soles, printed labels, trophy, crown or extra people.',
  'A masterpiece proves the skills needed to keep guild standards.', ['masterpiece'], core=True)
panels[-1]['bubbles'][0].update(y=84)

p('d', 'safer-travel-more-trade', 83,
  'Trade had been limited after Rome’s fall. As Europe became somewhat safer, trade began to grow.',
  'Between the fall of Rome and about the year 1000, there was not much travel or trade among areas in Europe. As Europe became somewhat safer from bandits and outlaws, trade began to increase.',
  'Exactly two adult merchants walk along an open medieval country road carrying cloth-wrapped goods. Calm daylight, rolling fields and trees. Simple wool traveling clothes. No Peter, bandits, battle, guards, weapons, buildings or animals.',
  'Safer travel helped trade increase.')
p('d', 'goods-between-cities', 83,
  'Merchants need people to carry goods to other towns and cities for sale.',
  'Merchants now needed people to carry their goods to other towns and cities to sell.',
  'Exactly two adults outside a medieval city gate: one merchant gestures toward a wooden handcart loaded with plain cloth bundles while one carrier takes its handles. Simple wool clothing, no Peter, horse, armed guards, written shipping labels or extra people.',
  'Growing trade creates work carrying goods.', core=True)
p('d', 'peters-new-plan', 83,
  'Peter decides to look for work in the growing trade between cities.',
  'Peter decides to look for work in the growing trade between cities.',
  'Exactly two people, Peter and one adult merchant, talk beside a cart of plain cloth bundles near a medieval city gate. '+PETER+' Peter points toward the goods as he asks about work. No wage payment, handshake, promise of a job, tools, horse or extra people.',
  'He looks for work; the Reader does not say he has found it.')
p('d', 'cities-grow', 83,
  'Trade and business help cities grow. London, Paris, and Venice are among the cities that expand.',
  'Cities in Europe grew along with trade and business. London, Paris, Venice, and many other cities began to expand. Many people preferred city life to life on a manor estate.',
  'A view along one lively medieval city market street with rows of shops and houses. Exactly four adults, two shopkeepers behind counters and two shoppers carrying small bundles. Generic European city with no identifying landmark, map, label, new-building construction or animals.',
  'Many people prefer city life to life on a manor estate.', core=True)

p('e', 'inside-the-city-walls', 84,
  'Churches, halls, shops, and houses crowd behind the city walls.',
  'Churches, government buildings, guildhalls, shops, and houses crowded behind the safety of city walls during the later Middle Ages.',
  'A broad view of one medieval city inside its stone defensive wall: one church, one plain government hall, one guildhall, several shop buildings and houses close together. Zero people and zero animals, even in the distance. No castle, palace, modern objects, map perspective, written signs or labels.',
  'The city brings many kinds of buildings together.')
p('e', 'money-for-a-charter', 84,
  'Towns offer money to a king, or sometimes a lord, in exchange for a charter.',
  'Eager to establish local governments, towns offered their king, or sometimes a lord, a sum of money for a charter.',
  'Exactly three adults in a plain medieval hall: two town representatives stand on one side of a wooden table, and one crowned king stands on the other. One representative offers a small pouch of coins; the king holds a rolled parchment charter with no visible writing. No guards, kneeling, weapons or extra people.',
  'A charter gives the town permission to choose local officials.', ['charter'], core=True)
p('e', 'local-officials', 84,
  'A charter lets townspeople elect their own mayors, sheriffs, and other local officials.',
  'A charter was a document that granted townspeople permission to elect their own mayors, sheriffs, and other officials.',
  'Exactly three adult townspeople discuss local affairs around a wooden table inside a modest medieval city hall. A rolled parchment charter rests at the center with no visible writing. Ordinary respectable wool clothing, no crowns, ballot box, written ballots, voting tokens, guards or extra people.',
  'Local government becomes part of city life.', ['charter'])
p('e', 'who-could-vote', 84,
  'Only powerful merchants can vote in these city elections.',
  'However, the only people who could vote in these elections were the powerful merchants.',
  'Exactly three adult prosperous merchants meet around a wooden table inside a medieval city hall, discussing the choice of a local official. Fine but plain wool clothing and small closed purses. No king, peasants, children, written ballots, ballot box, tokens, crowns or extra people.',
  'The right to vote belongs to powerful merchants.', core=True)
p('e', 'lords-lose-influence', 85,
  'From around 1000, lords slowly lose power to kings. People’s ties to lords weaken.',
  'From around 1000 onward, the feudal lords slowly began to lose influence and power to the kings. People were required to be loyal to the king, but their ties to lords were weakening.',
  'Exactly two adults stand in a plain medieval royal hall: one king with a simple crown and one noble lord without a crown. The king addresses the lord, who listens. Both wear dignified wool clothing. No humiliation, force, kneeling, battle, weapons, additional people or written symbols.',
  'Power shifts slowly from feudal lords toward kings.')
p('e', 'city-wealth-and-kings', 85,
  'Kings use wealth from towns and cities to become more powerful.',
  'Kings used the wealth from towns and cities to become more powerful.',
  'Exactly two adults in a modest medieval hall: a crowned king stands beside a wooden table while a town representative places a small pouch of coins on it. No army, soldiers, construction, weapons, visible documents or extra people.',
  'City wealth helps kings gain power.', core=True)
p('e', 'a-slow-change', 85,
  'Strong kings establish kingdoms such as England, France, and Castile. The decline of feudalism takes many years.',
  'Over time, strong kings established kingdoms such as England, France, and Castile (central Spain). However, just as the decline of the Western Roman Empire happened over a long period of time, the decline of the feudal system took many years, too.',
  'Exactly one medieval king with a simple crown stands in a plain stone royal hall, looking outward through an open doorway. His calm posture suggests established authority. No map, geographic outlines, national flags, coats of arms, timeline, written dates, other people or animals.',
  'Feudalism declines over many years, not all at once.')

vocab = {
    'guild': dict(w='guild', d='a group of businessmen who control a certain craft'),
    'apprentice': dict(w='apprentice', d='a person who is learning a trade from a master craftsman'),
    'journeyman': dict(w='journeyman', d='a guild member who is considered qualified to work for wages in a particular trade'),
    'masterpiece': dict(w='masterpiece', d='a perfect example of a finished product of some craft'),
    'charter': dict(w='charter', d='a document given by a ruler to a group of people that allows them to elect their own government officials'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why, src='Practice'):
    item = dict(id='mc-'+key, sec=sec, pg=pg, src=src, q=question,
                o=options, a=answer, evidence=evidence, why=why+f' (p. {pg})')
    if key in {'shops', 'masters', 'apprentices', 'peter-age', 'slow-change'}:
        item.pop('sec')
    mc.append(item)


q('firewood', 'a', 78, 'What is Peter sent to the city to sell?',
  ['Firewood', 'Perfect shoes', 'Church bells', 'Fruit baskets'], 0,
  'Then one day this serf—let’s call him Peter—is sent to the city to sell some firewood.',
  'Peter is sent to sell firewood and bring the money back.')
q('city-shock', 'a', 80, 'Which feature of the city does the Reader call a terrible shock for Peter?',
  ['children playing', 'large crowds of people', 'herds of sheep', 'churches'], 1,
  'For a young man who spends his days in open fields, the crowds of people pressing against him are a terrible shock.',
  'The large crowds shock Peter, who is used to open fields.')
q('churches', 'a', 80, 'What places to pray does the city have?',
  ['Only guildhalls', 'Only shops', 'Many churches', 'Only fields'], 2,
  'The city has many churches.', 'The city has many churches and dangers.')
q('bells', 'b', 80, 'How does Peter know the time in the shaded streets?',
  ['He reads a clock at every shop.', 'He watches the sun from every street.', 'He counts the carts passing by.', 'He listens for the toll of church bells.'], 3,
  'He listens for the toll of church bells to know the time.', 'Peter listens to the church bells.')
q('mud', 'b', 80, 'What has rainy weather done to the dirt streets?',
  ['Turned them to stinky mud tracks', 'Covered them with smooth paving stones', 'Kept them clean and dry', 'Filled them with tall grass'], 0,
  'Rainy weather has turned the dirt streets to stinky mud tracks.', 'Rainy weather turns dirt streets to stinky mud tracks.')
q('shops', 'b', 81, 'Where do the city’s market-like shops open?',
  ['Into the lord’s fields', 'Right onto the busy street', 'Only inside churches', 'Under the river'], 1,
  'These shops are more like market stalls opening right onto the busy street.', 'The shops open onto the busy street.')
q('shop-work', 'b', 81, 'What happens in the back of each shop?',
  ['Merchants elect local officials.', 'Farmers store their harvest.', 'People make items to sell.', 'Lords collect payments for charters.'], 2,
  'In the back of each shop people make the items that will be sold in the shops.', 'People make the goods that the shops sell.')
q('unit-q12', 'c', 82, 'What important function did a guild fulfill in the medieval world?',
  ['The guild helped serfs find work in the towns.',
   'The guild trained young craftsmen so that the best products were provided.',
   'The guilds trained young men to do farm work on the manor estate.',
   'The guilds helped with day-to-day governing in small villages.'], 1,
  'The guilds set standards for things like product quality and training.',
  'Guilds set standards for product quality and training.', src='Unit test')
q('masters', 'c', 82, 'Who makes the rules for a guild’s craft?',
  ['The leading members, called master craftsmen', 'The youngest apprentices', 'Farmers from the manor estates', 'Visiting merchants from other cities'], 0,
  'The leading members of each guild, called master craftsmen, make rules for their craft in the city.',
  'Master craftsmen are the guild’s leading members.')
q('apprentices', 'c', 82, 'When do most people begin as apprentices?',
  ['After years as journeymen', 'When they are children', 'After making a masterpiece', 'After retiring from a trade'], 1,
  'Most start out as apprentices when they are children, helping their master at work.',
  'Most begin when they are children, helping their master at work.')
q('peter-age', 'c', 82, 'What does Peter learn about becoming an apprentice?',
  ['He is already a master.', 'He must first become a king.', 'He is too old to start.', 'He has already made a masterpiece.'], 2,
  'Peter learns that he is too old to start as an apprentice.', 'Peter is too old to begin as an apprentice.')
q('journeyman', 'c', 83, 'What happens when an apprentice proves skillful in the craft?',
  ['The apprentice becomes a master immediately.', 'The apprentice starts the training over.', 'The apprentice returns to farm work.', 'The apprentice is promoted to journeyman.'], 3,
  'When an apprentice proves himself or herself to be skillful in the craft, he or she is promoted to journeyman.',
  'Skillful apprentices can become journeymen.')
q('masterpiece', 'c', 83, 'What is a shoemaker’s masterpiece?',
  ['A pair of perfect shoes', 'A basket of fruit', 'A cart of firewood', 'A city charter'], 0,
  'For example, a shoemaker’s masterpiece is a pair of perfect shoes.', 'Perfect shoes show the shoemaker’s skill.')
q('safer', 'd', 83, 'What happened as Europe became somewhat safer from bandits and outlaws?',
  ['Trade stayed at the same low level.', 'Trade began to increase.', 'Merchants stopped traveling.', 'City businesses began to close.'], 1,
  'As Europe became somewhat safer from bandits and outlaws, trade began to increase.',
  'Safer travel helped trade increase.')
q('carriers', 'd', 83, 'What did merchants need people to do?',
  ['Train children as apprentices', 'Collect money for charters', 'Carry goods to other towns and cities to sell', 'Set standards for craft training'], 2,
  'Merchants now needed people to carry their goods to other towns and cities to sell.',
  'Merchants needed goods carried between towns and cities.')
q('trade-work', 'd', 83, 'Where does Peter decide to look for work?',
  ['As a city mayor', 'Back on the manor estate', 'As a guild apprentice', 'In the growing trade between cities'], 3,
  'Peter decides to look for work in the growing trade between cities.',
  'Peter looks for work in trade between cities.')
q('charter', 'e', 84, 'What did a charter give townspeople permission to do?',
  ['Elect their own mayors, sheriffs, and other officials', 'Choose every ruler in Europe', 'End all guild training', 'Stop merchants from selling goods'], 0,
  'A charter was a document that granted townspeople permission to elect their own mayors, sheriffs, and other officials.',
  'A charter allowed the election of local officials.')
q('voters', 'e', 84, 'Who could vote in these city elections?',
  ['All guild apprentices', 'Only the powerful merchants', 'All serfs working in the city', 'Every townsperson'], 1,
  'However, the only people who could vote in these elections were the powerful merchants.',
  'The powerful merchants had the right to vote.')
q('wealth', 'e', 85, 'How did kings use wealth from towns and cities?',
  ['To make guild training shorter', 'To turn streets into fields', 'To become more powerful', 'To give all their power to lords'], 2,
  'Kings used the wealth from towns and cities to become more powerful.',
  'City wealth helped kings become more powerful.')
q('slow-change', 'e', 85, 'How long did the decline of feudalism take?',
  ['A single day', 'Only until the next market', 'Only one week', 'Many years'], 3,
  'However, just as the decline of the Western Roman Empire happened over a long period of time, the decline of the feudal system took many years, too.',
  'The decline of feudalism took many years.')

tf = []


def fib(key, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})',
               dict(id='tf-'+key, evidence=evidence)])


fib('crowds', 'The city’s crowds shock Peter.', True, 80,
    'He is used to spending his days in open fields.',
    'For a young man who spends his days in open fields, the crowds of people pressing against him are a terrible shock.')
fib('bells', 'Peter listens to guild meetings to tell the time.', False, 80,
    'He listens for the toll of church bells.', 'He listens for the toll of church bells to know the time.')
fib('garbage', 'Dogs and pigs try to eat the garbage in the streets.', True, 80,
    'They roam around trying to make a meal of the garbage.',
    'Dogs and pigs roam around, trying to make a meal of the garbage.')
fib('workplace', 'People make a shop’s goods out in the fields.', False, 81,
    'They make the goods in the back of each shop.',
    'In the back of each shop people make the items that will be sold in the shops.')
fib('training', 'Guilds set standards for product quality and training.', True, 82,
    'These standards are part of the guild’s role.',
    'The guilds set standards for things like product quality and training.')
fib('peter-master', 'Peter learns that he can begin as a master craftsman.', False, 82,
    'He learns that he is too old even to start as an apprentice.',
    'Peter learns that he is too old to start as an apprentice.')
fib('perfect-shoes', 'A shoemaker’s masterpiece is a pair of perfect shoes.', True, 83,
    'A masterpiece proves the skills needed for the guild’s high standards.',
    'For example, a shoemaker’s masterpiece is a pair of perfect shoes. The masterpiece is proof that a journeyman has the skills to continue the high standards of the guild.')
fib('voting', 'Every child can vote in city elections under these charters.', False, 84,
    'Only powerful merchants can vote.',
    'However, the only people who could vote in these elections were the powerful merchants.')
fib('king-wealth', 'Kings use wealth from towns and cities to become more powerful.', True, 85,
    'City wealth helps the kings become more powerful.',
    'Kings used the wealth from towns and cities to become more powerful.')
fib('decline', 'The feudal system declines in a single day.', False, 85,
    'Its decline takes many years.',
    'However, just as the decline of the Western Roman Empire happened over a long period of time, the decline of the feudal system took many years, too.')

qa = [
    dict(id='qa-impression', core=True, q='What is Peter’s impression of the city?',
         model='He is astonished by the crowds and the variety of activities. He is excited by all the new sights but horrified by some of the smells. He is fascinated with the city and city life.',
         modelSrc='sample', look=[dict(point='Describe the crowds and activities.', pg=80),
                               dict(point='Explain both his excitement and his thoughts about the smells.', pg=80)]),
    dict(id='qa-guilds', core=True, q='What were guilds, and what did they do?',
         model='A guild was a group that controlled a particular craft. Master craftsmen led the guild and made rules. Guilds set standards for product quality and training. Would-be members trained for years with guild members.',
         modelSrc='sample', look=[dict(point='Explain what craft guilds controlled.', pg=82),
                                   dict(point='Name their standards for quality and training.', pg=82)]),
    dict(id='qa-charter', core=True, q='Why would people want a city charter?',
         model='A charter gave townspeople permission to elect their own mayors, sheriffs, and other officials. It let them establish local government. Only the powerful merchants could vote in those elections.',
         modelSrc='sample', look=[dict(point='Explain what a charter allowed the town to do.', pg=84),
                                   dict(point='Say which people were allowed to vote.', pg=84)]),
    dict(id='qa-feudalism', core=True, q='Why did the growth of cities help bring an end to feudalism?',
         model='Kings used wealth from towns and cities to become more powerful. Lords slowly began to lose power to kings, and people’s ties to lords weakened. The decline of feudalism took many years.',
         modelSrc='sample', look=[dict(point='Connect city wealth with the kings’ growing power.', pg=85),
                                   dict(point='Describe the weakening ties to lords and the slow decline.', pg=85)]),
]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'
    if item['modelSrc'] == 'tg':
        assert norm(item['model']) in tg, item['id']+' model is not in Teacher Guide'
qa_evidence = {
    'qa-impression': [[80, 'For a young man who spends his days in open fields, the crowds of people pressing against him are a terrible shock.'],
                      [80, 'Peter is astonished by the gangs of children at play, the women carrying baskets of fruit, and the men pushing small herds of sheep before them.'],
                      [80, 'Peter is excited by all the new sights. But he is also horrified by some of the new smells.'],
                      [80, 'Nevertheless, Peter is fascinated with the city and city life.']],
    'qa-guilds': [[82, 'The leading members of each guild, called master craftsmen, make rules for their craft in the city.'],
                  [82, 'The guilds set standards for things like product quality and training.'],
                  [82, 'Guilds require would-be members to train for a certain number of years with a guild member.']],
    'qa-charter': [[84, 'Eager to establish local governments, towns offered their king, or sometimes a lord, a sum of money for a charter.'],
                   [84, 'A charter was a document that granted townspeople permission to elect their own mayors, sheriffs, and other officials.'],
                   [84, 'However, the only people who could vote in these elections were the powerful merchants.']],
    'qa-feudalism': [[85, 'From around 1000 onward, the feudal lords slowly began to lose influence and power to the kings.'],
                     [85, 'People were required to be loyal to the king, but their ties to lords were weakening.'],
                     [85, 'Kings used the wealth from towns and cities to become more powerful.'],
                     [85, 'However, just as the decline of the Western Roman Empire happened over a long period of time, the decline of the feudal system took many years, too.']],
}
fill_specs = [
    ('firewood', 78, 'He leaves home with a cart filled with firewood.', 'firewood'),
    ('bells', 80, 'He listens for the toll of church bells to know the time.', 'church bells'),
    ('mud', 80, 'Rainy weather has turned the dirt streets to stinky mud tracks.', 'mud'),
    ('shops', 81, 'The streets are full of shops.', 'shops'),
    ('quality', 82, 'The guilds set standards for things like product quality and training.', 'quality'),
    ('apprentice', 82, 'Peter learns that he is too old to start as an apprentice.', 'apprentice'),
    ('journeyman', 83, 'When an apprentice proves himself or herself to be skillful in the craft, he or she is promoted to journeyman.', 'journeyman'),
    ('masterpiece', 83, 'A masterpiece is a perfect example of a finished product for his craft.', 'masterpiece'),
    ('trade', 83, 'Peter decides to look for work in the growing trade between cities.', 'trade'),
    ('merchants', 84, 'However, the only people who could vote in these elections were the powerful merchants.', 'merchants'),
]
fills = [dict(id='fill-'+key, s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]
order = dict(title='The guild training path', prompt='Put the stages of craft training in the order the Reader describes.', steps=[
    dict(id='order-apprentice', text='Begin as an apprentice, helping a master.',
         evidence='Most start out as apprentices when they are children, helping their master at work.'),
    dict(id='order-journeyman', text='Prove skill and become a journeyman.', after='order-apprentice',
         evidence='When an apprentice proves himself or herself to be skillful in the craft, he or she is promoted to journeyman.'),
    dict(id='order-master', text='After years of work, request master status and produce a masterpiece.', after='order-journeyman',
         evidence='A journeyman will work in this way for many years to prove himself to be highly skilled in his craft and a reliable member of the guild. Finally, the journeyman can request that the guild raise him to the status of master. Part of the process of becoming a master require that the journeyman produce a masterpiece.'),
])
deep = [
    dict(id='deep-why', level='why', q='Why did city growth help kings gain power while feudal lords lost influence?',
         premises=[dict(text='Kings used wealth from towns and cities to become more powerful.', pg=85),
                   dict(text='People’s ties to lords were weakening.', pg=85)],
         starter='City wealth helped kings… while lords…',
         look=[dict(point='Connect the wealth of towns with the power of kings.', pg=85),
               dict(point='Describe the weakening ties to feudal lords.', pg=85)],
         talk='Why should we describe this as a slow change?'),
    dict(id='deep-compare', level='compare', q='How were an apprentice and a journeyman alike and different?',
         premises=[dict(text='Most apprentices started as children, helping their masters at work.', pg=82),
                   dict(text='Journeymen could practice their trade and earn wages.', pg=83)],
         starter='Both learned and worked at a craft. An apprentice… A journeyman…',
         look=[dict(point='Describe an apprentice’s learning and work.', pg=82),
               dict(point='Explain what a journeyman could do after proving skill.', pg=83)],
         talk='How did the masterpiece fit into this path?'),
    dict(id='deep-whatif', level='whatif', q='Suppose merchants no longer needed goods carried between cities. How might Peter’s plans change?',
         premises=[dict(text='Peter was too old to begin as an apprentice.', pg=82),
                   dict(text='He decided to look for work in the growing trade between cities.', pg=83)],
         starter='Peter might have to… because…',
         look=[dict(point='He might lose the kind of work he hoped to find.', pg=83),
               dict(point='Maybe he would look elsewhere, since he was too old to begin as an apprentice.', pg=82)],
         talk='Which facts help you explain the difficulty without inventing what Peter actually did?'),
    dict(id='deep-judge', level='judge', q='Would you have wanted to stay in Peter’s city? Support your opinion with benefits and difficulties.',
         premises=[dict(text='The city’s sights excited Peter, but its smells horrified him.', pg=80),
                   dict(text='The city had many shops selling goods and services.', pg=81)],
         starter='I would… because… But I would also have to think about…',
         look=[dict(point='Use a fact about the city’s sights, crowds, smells, or dangers.', pg=80),
               dict(point='Use a fact about work in the shops. Either opinion can be supported.', pg=81)],
         talk='Which fact might make someone choose the other answer?'),
]
lesson = dict(
    meta=dict(pages='78 to 85', standard=2),
    sections=dict(a='Peter Meets the City', b='Streets, Shops, and Work', c='Guilds and Craft Training',
                  d='Trade and Growing Cities', e='Charters, Kings, and Change'),
    panels=panels,
    bq=dict(question='How was life in a medieval city different from life on a manor estate?',
            placeholder='Think about crowds, shops, work, guilds, and local government.',
            boardTitle='Fields, crowds, crafts, and city government',
            reasons=[['Crowded streets', 'Peter was used to open fields. City crowds shocked him.', 3],
                     ['Difficult conditions', 'Waste, mud, and garbage made the city unpleasant.', 7],
                     ['Making and selling', 'Many shops made and sold goods along the streets.', 10],
                     ['Guild training', 'Craft guilds set standards and required years of training.', 16],
                     ['Work in trade', 'Merchants needed people to carry goods between cities.', 23],
                     ['Local government', 'Charters allowed local elections, but only powerful merchants could vote.', 29]],
            summary='City life had crowds, shops, crafts, and trade. It also had dirt and danger. Guilds controlled crafts, and charters let powerful merchants choose local officials.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='One question comes from the official Unit Assessment. The others are Reader practice.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Each completed sentence comes from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word or phrase', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. The models are sample answers based on the Reader.', items=qa),
    order=order, deep=deep, badge=dict(name='Medieval City Explorer'))
keys = dict(
    source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q12 on printed p.192/PDF p.198, Q13 on printed p.193/PDF p.199; official answer key on printed p.214/PDF p.220 gives b for both. Questions, options and keys visually verified. AP11.1 key also visually verified on printed p.214.',
    answers={'mc-unit-q12': 1}, vocab=list(vocab), bqPoints=6,
    officialItems=[dict(id='unit-q13', q='What would a person in medieval Europe see in a city but not on a manor estate?',
        options=['children playing', 'large crowds of people', 'herds of sheep', 'churches'],
        officialAnswer='b', officialIndex=1, scored=False,
        reason='This comparison relies on manor details from earlier chapters. Preserve the exact official question, options and key here; the comic uses a separate Reader-only practice question about the crowds that shock Peter.')],
    officialActivityPages=[dict(id='AP11.1', title='Trade Networks in the Middle Ages', scored=False,
        reason='This map-reading exercise depends on its printed activity map and scale. Preserve the official key; the comic does not reproduce or score that map exercise.',
        answers={'1': 'Five', '2': 'Winchester', '3': 'These cities had access to ocean trading routes.',
                 '4': 'Southwest', '5': 'Straight 1,500 miles; by trade route 2,300 miles.'})],
    officialVocabularyItems=[dict(id='unit-q33', word='apprentice', officialAnswer='i', definition='a person who is learning a trade from a master craftsman',
        scored=False, reason='The official matching-bank item is represented by the Reader vocabulary card and word-match game, not scored as a separate Unit Assessment item.')],
    officialTimelineCards=[dict(year='1200s',
        text='In the 1200s, trade and towns grew along with the guilds, which controlled craftsmen and apprentices. People moved from the countryside to start new lives in the towns.',
        source='Chapter 11 Timeline Image Card as extracted in report.txt; TG places it in the 1200s section.', displayed=False,
        reason='The Reader gives its own broad sequence but does not date guild growth to the 1200s. Preserve the official card separately without adding a date to the Reader lesson.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} core Q&A')
