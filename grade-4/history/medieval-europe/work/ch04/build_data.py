from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch04-prayer-and-work'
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


p('a', 'bennet-of-nursia', 24,
  'Bennet was born in Nursia, northeast of Rome, around the fall of the Western Roman Empire.',
  'Just about the time of the fall of the Western Roman Empire, a boy named Bennet was born in the mountain village of Nursia, northeast of Rome. He was a very serious child who thought a lot about right and wrong.',
  '{BENNET} stands thoughtfully on a mountain path beside two modest stone-and-plaster village houses in Nursia. Exactly one child; no adults, animals, distant towns or religious symbols.',
  'Even as a child, Bennet thought about right and wrong.', core=True)
p('a', 'leaving-rome', 26,
  'Bennet went to Rome to study. Upset by lying and cheating, he left to become a monk.',
  'Bennet’s parents sent him to Rome to study, but the lying, cheating, and dishonesty he saw in the city upset him. He left Rome and decided to live as a monk, devoting himself to a religious life.',
  '{BENNET} walks away from {ROME_LATE} with a small plain cloth bundle. He looks serious rather than frightened. Exactly one person, no parents, merchants, soldiers or visible writing.',
  'Bennet chose a religious life.', ['monk'])
p('a', 'alone-in-a-cave', 26,
  'Like some other European monks, Bennet lived alone in a cave. He stayed for three years.',
  'They went without food, or lived in a cave for years on end. That is what Bennet did at first. He spent three years living in a cave by himself.',
  '{BENEDICT}, representing Bennet as an adult before the story calls him Benedict, sits alone near the entrance of a simple rocky cave, hands resting together. Exactly one healthy adult; no injury, deprivation, food, extra people or buildings.',
  'At first, his religious life was a solitary one.')
p('a', 'serve-people', 26,
  'Now called Benedict, he came to believe that monks should serve God and people.',
  'Eventually, Bennet, now called Benedict, decided that it was not enough to pray alone in a cave. He believed that monks should serve God and people.',
  '{BENEDICT} stands at the open entrance of the same rocky cave, looking toward a country path. Exactly one person, empty hands, no halo or buildings.',
  'Benedict wanted a life of prayer and service.', core=True)
p('a', 'a-difficult-beginning', '26-27',
  'Monks invited Benedict to lead them, but refused his call to help others. Some even tried to poison him.',
  'Benedict accepted, but things did not go very well. When Benedict tried to get the other monks to serve God by helping other people, they refused. The situation became so hostile that some of the monks even tried to poison Benedict.',
  '{BENEDICT} stands on the left speaking calmly to exactly two adult monks in plain wool robes inside a modest stone monastery room. The other monks turn away with closed expressions. Exactly three people; no cups, food, poison, weapons, violence, injury or death.',
  'The other monks refused to follow his idea.')
p('a', 'monte-cassino', 27,
  'Benedict started his own monastery at Monte Cassino and wrote the Rule of Saint Benedict.',
  'Benedict saw that to put his new ideas into practice, he would have to start his own monastery. He moved to the town of Monte Cassino and wrote a book that is known today as the Rule of Saint Benedict. This book contains a list of rules to be followed in the monastery.',
  '{BENEDICT} sits at a wooden table inside {EARLY_MONASTERY}, holding a quill over a book whose pages face away from the viewer and cannot be read. A small window shows the adjoining vegetable garden. Exactly one person; no visible marks on any page.',
  'His new community needed rules for living together.', ['monastery'], core=True)
p('a', 'work-and-prayer', 27,
  'Benedict taught that ordinary, useful work belonged alongside prayer, reading, sleeping, and eating.',
  'Benedict did not ask people to seek holiness by going without food and water. Instead, Benedict asked monks to find God in ordinary, simple, and useful work. Work was balanced with prayer and reading, sleeping, and eating.',
  '{BENEDICT} kneels beside a vegetable bed at {EARLY_MONASTERY}, tending a plant with a small hand tool. Exactly one adult monk; a closed plain book rests on a nearby simple bench. No other people, food or writing.',
  'Useful work was part of Benedict’s religious life.', core=True)

p('b', 'working-together', 27,
  'Getting along and working together mattered in Benedict’s monastery.',
  'He also emphasized the importance of working together, and getting along with everyone else in the monastery.',
  'Exactly two {MONK} work together in the vegetable garden at {EARLY_MONASTERY}: one steadies a basket while the other places vegetables into it. Both stand and cooperate calmly. No other people or animals.',
  'A community depends on people working together.')
p('b', 'prayer-and-music', 27,
  'Monks and nuns spent much time praying. They also composed music and hymns.',
  'Medieval monks (and nuns) spent a lot of time praying. They also composed beautiful music and hymns.',
  'Exactly three {NUN} stand together singing quietly in a modest stone convent prayer room with simple round-arched openings. Hands relaxed, no musical instruments, books, written music, ornate altar, Gothic arches or extra people.',
  'Prayer could be heard in music and hymns.')
p('b', 'benedictine-monasteries', 28,
  'Other communities followed the successful monastery at Monte Cassino. They were called Benedictine monasteries.',
  'Monte Cassino was a successful monastery, and Benedict’s fame spread. Soon other monasteries were created to follow his rules. Monasteries following Saint Benedict’s rules were called Benedictine monasteries.',
  'A quiet wide view of one {EARLY_MONASTERY}, with its low stone buildings and adjoining vegetable garden. Exactly two {MONK} walk together along the garden path. This is one illustrative monastery, not a map or a montage.',
  'Benedict’s rules spread to other communities.')
p('b', 'almost-everything', 28,
  'Benedictine monks tried to be self-sufficient: they grew and made almost everything they needed.',
  'These monasteries tried to be self-sufficient. That means that the monks grew and made almost everything they needed for themselves. They had gardens in which they raised their own vegetables.',
  'One {MONK} tends neat rows of vegetables at {EARLY_MONASTERY}. A basket of harvested vegetables sits beside him. Exactly one person; no other crops, animals or outside buildings.',
  'Notice the word “almost.”', core=True)
p('b', 'eggs-milk-and-cheese', 28,
  'Chickens supplied eggs, goats supplied milk, and the monks made cheese.',
  'They kept chickens and goats to provide eggs and milk. They made cheese.',
  'One {MONK} stands beside exactly two chickens and one goat in a modest monastery yard. A basket with eggs, a plain milk pail and a small wheel of cheese sit on a low wooden bench. Exactly one person and three animals.',
  'Animals helped supply food for the community.')
p('b', 'bread-and-clothing', 28,
  'Monks baked bread, sewed their clothing, brewed beer, and made wine.',
  'They also baked their own bread, sewed their own clothing, brewed beer, and made wine.',
  'Exactly two {MONK} work in one simple stone monastery workroom: the left monk shapes a loaf of bread on a wooden table, while the right monk sits sewing a plain wool robe. No drink, barrel, oven fire, other people or writing.',
  'They made many everyday things for themselves.')
p('b', 'customs-change', 28,
  'In the Middle Ages, almost everyone drank small amounts of beer daily. People then considered it healthy because of its grains.',
  'This is a good example of how customs change over time. In the Middle Ages, almost everyone drank small amounts of beer every day. Beer was considered a healthy drink because of the grains used to make it.',
  'A still life in a simple medieval monastery storeroom: one small closed wooden barrel beside a bowl of grain on a low shelf. No people, children, drinking, cups, bottles, labels or lettering. This illustrates a historical custom only.',
  'This describes a belief and custom from the Middle Ages.')
p('b', 'meals-and-reading', '28-29',
  'Monks usually had one meal and an evening snack. At meals, they listened to a monk reading religious books.',
  'There was usually just one meal a day, with a cold snack in the evening. Meals consisted of bread with eggs, cheese, or fish. The monks ate at assigned places. There was no conversation during the meals, but one monk read aloud from the Scriptures, or other religious books.',
  'Inside a plain stone monastery dining room, exactly two {MONK} sit eating bread and cheese at a wooden table while one other {MONK} stands reading from a book turned away from the viewer. Exactly three people; the diners listen quietly. No drink, writing or extra people.',
  'The diners listened instead of chatting.', ['scripture'])

p('c', 'the-prayer-bell', 29,
  'The bell called everyone to prayer. Monks stopped their work and went to the church.',
  'Benedict also asked monks to follow a shared schedule. When the bell rang for prayer, everyone in the monastery stopped whatever he was doing and went to the church.',
  'At {EARLY_MONASTERY}, exactly two {MONK} leave a small gardening tool and a basket beside a vegetable bed and walk toward a modest low stone church with a round-arched doorway. One small bell hangs under a plain timber shelter. No bell tower or extra people.',
  'The shared schedule guided everyone’s day.', core=True)
p('c', 'a-day-in-the-monastery', 29,
  'Monks spent about six hours praying, six doing manual work, and four studying and writing. They slept seven to eight hours.',
  'A day in the monastery was divided into three general work periods. Monks spent about six hours in prayer and six hours doing manual work such as gardening, cooking, or sewing. About four hours were spent studying and writing. Monks slept seven to eight hours a night.',
  'One {MONK} sits studying a closed plain book beside a simple wooden bed in a modest stone monastery room. The book rests under his hand while he pauses. Exactly one person; no clocks, sundials, written schedules, diagrams or visible text.',
  'Prayer, work, study, and sleep all had a place.')
p('c', 'the-abbot', 29,
  'The abbot led the monastery and made its rules. All monks had to obey him.',
  'The abbot made the rules in the monastery, and all monks had to obey him.',
  'One abbot, an older man in a plain undyed wool robe and simple cord belt, stands speaking to exactly two {MONK} seated on a low bench in a modest stone monastery room. Exactly three people; no mitre, crown, staff, throne or writing.',
  'The leader of a monastery was its abbot.', ['abbot'])
p('c', 'welcome-guests', 29,
  'Monks had to welcome all guests, including people who had not been invited.',
  'Monks were required to show hospitality to all guests, whether invited or not.',
  'One {MONK} stands in the round-arched doorway of {EARLY_MONASTERY}, welcoming one adult traveler in a plain wool cloak carrying a small cloth bundle. The monk gestures inward. Exactly two people, no crowd, weapons or animals.',
  'Hospitality meant welcoming guests.', core=True)
p('c', 'care-for-tools', 29,
  'A gardening tool deserved great care, just as a precious altar piece did.',
  'They had to treat all the monastery’s possessions—whether gardening tools or precious altar pieces—with great care.',
  'One {MONK} carefully wipes soil from a small hand trowel in a simple monastery workroom. Two other clean garden tools hang neatly on a wooden rack. Exactly one person; no precious vessels, altar, writing or extra people.',
  'Ordinary tools mattered, too.')

p('d', 'nuns-too', 29,
  'Benedict’s Rule influenced other monasteries and convents, so its influence reached nuns too.',
  'The Rule of Saint Benedict had a great influence not only on Benedictine monasteries but also on other types of monasteries that developed later. This influence extended to convents and therefore to nuns, too.',
  'Exactly two {NUN} work together in the vegetable garden of a modest low stone convent with timber roofs and round-arched openings. One carries a basket and one tends the plants. No monks, children, towers or extra people.',
  'Women’s religious communities followed these ideas as well.', ['convent'], core=True)
p('d', 'missionaries', 30,
  'Monasteries supplied missionaries to spread Christianity. Benedict himself was a missionary.',
  'Monasteries took on the role of supplying missionaries to spread Christianity. Saint Benedict himself was a missionary.',
  '{BENEDICT} stands on an open country path explaining his religious beliefs to exactly two adult listeners in plain early-medieval wool clothing. All are calm and attentive. Exactly three people; no forced action, weapons, halos, written materials or buildings.',
  'A missionary traveled to spread a religious belief.', ['missionary'])
p('d', 'patrick-and-ireland', 30,
  'Saint Patrick brought the Christian religion to Ireland.',
  'Perhaps one of the most famous missionaries was Saint Patrick, who brought the Christian religion to Ireland.',
  'Saint Patrick, an adult missionary with short brown hair, a short beard and a simple brown wool robe, speaks to exactly one adult listener in a plain wool tunic on a grassy Irish country path. Exactly two people; no shamrock, snakes, mitre, halo, map, cross staff or buildings.',
  'Remember Patrick’s destination: Ireland.')
p('d', 'augustine-and-britain', 30,
  'Saint Augustine of Canterbury brought Christianity to the Anglo-Saxons of Britain.',
  'Saint Augustine of Canterbury, another famous missionary, brought Christianity to the Anglo-Saxons of Britain.',
  'Saint Augustine of Canterbury, an adult missionary with short dark hair and a simple gray-brown wool robe, speaks to exactly one Anglo-Saxon adult in a plain wool tunic and trousers on an open grassy path in Britain. Exactly two people; no mitre, halo, map, weapons or buildings.',
  'Augustine’s listeners were Anglo-Saxons in Britain.')
p('d', 'boniface-and-germany', 30,
  'Saint Boniface converted many groups in what is now Germany.',
  'Saint Boniface converted many groups of people in what is now Germany.',
  'Saint Boniface, an adult missionary with short light-brown hair and a simple brown wool robe, speaks to exactly two adults in plain early-medieval wool tunics on a quiet grassy path in the region now called Germany. Exactly three people; no weapons, tree cutting, mitre, halo, map or buildings.',
  'The Reader says “what is now Germany.”')
p('d', 'hospitals-for-the-poor', 30,
  'Governments gave little or no help to poor people. Benedict urged monasteries to help; monks and nuns ran hospitals for the poor.',
  'During this time, governments provided little or no help for poor people. Saint Benedict believed that each monastery should offer help to the poor and needy. Thanks to him, over time, more help came from the Church. Monks and nuns ran hospitals for the poor and schools for children to train to become monks and nuns.',
  'Inside a modest stone hospital room, one {NUN} gently offers a bowl of food to one adult resting upright on a simple wooden bed with a plain blanket. Exactly two people; no wounds, blood, sickness details, medicine bottles, medical symbols or deaths.',
  'Caring for poor people was part of their Christian duty.', core=True)
p('d', 'schools-for-religious-life', 30,
  'Monks and nuns ran schools where children trained to become monks and nuns.',
  'Monks and nuns ran hospitals for the poor and schools for children to train to become monks and nuns. Young boys and girls trained from an early age to become monks and nuns.',
  'One {NUN} teaches exactly two young girls in plain wool tunics and simple head coverings inside a modest stone convent schoolroom. The teacher holds a closed plain book and the children listen. Exactly three people; no desks with writing, alphabet, blackboard or extra people.',
  'These schools trained children for religious life.', core=True)

p('e', 'libraries-and-rare-books', 31,
  'Books were rare and expensive. In Europe, almost all libraries were in monasteries; important Islamic libraries existed in Asia and Africa.',
  'One of the most important things that monasteries and convents did was to set up libraries. In the early Middle Ages, books were rare and expensive. Some people went their whole lives without ever seeing a book. Every book that had been written was copied by hand! Although there were important Islamic libraries in Asia and Africa, in Europe almost all the libraries that existed were in monasteries.',
  'One {MONK} stands beside a small wooden shelf holding a few closed, plain leather-bound manuscripts in a modest stone monastery library. Exactly one person; all book spines and covers are blank. No printed books, globe, map, paper labels or extra people.',
  'A library was a precious store of knowledge.')
p('e', 'copying-by-hand', 31,
  'Monks worked long hours copying ancient texts by hand, often by candlelight.',
  'Every book that had been written was copied by hand! Monks worked long hours, often by candlelight, copying ancient texts.',
  'One {MONK} sits at a wooden desk copying a manuscript with a quill by one candle in a simple stone room. View the backs of the two open books so their writing surfaces face the monk and are completely hidden. Exactly one person; no readable marks or printed material.',
  'Every word had to be copied by hand.', core=True)
p('e', 'beautiful-manuscripts', '31-32',
  'Monks decorated letters and page borders and made illustrations. Their handwritten books are now valued as works of art.',
  'They also decorated the first letters of important words and the borders of their manuscripts, and they produced beautiful illustrations. Today, these handwritten books from the Middle Ages are considered valuable works of art.',
  'Close view of one {MONK} decorating the outer border of a manuscript page with a small brush at a wooden desk. Show only a floral border and a tiny painted bird on the near edge; the entire central writing area is turned away and hidden by the angled book. Exactly one person; no letters or marks resembling text.',
  'The work could be beautiful as well as useful.', ['manuscript'])
p('e', 'latin-writing', 32,
  'Nearly all early medieval manuscripts were written in Latin, Europe’s official written language.',
  'Nearly all the manuscripts from the early Middle Ages were written in Latin. Even after the fall of the Roman Empire, Latin remained the official written language in Europe. Any document that had religious, legal, or scholarly significance was written in Latin.',
  'One {MONK} carefully places a closed manuscript on a plain wooden shelf in a simple monastery library. Exactly one person; all covers and spines are completely blank. No letters, language symbols, maps or visible writing.',
  'Keep the book’s words: “nearly all.”', core=True)

p('f', 'religious-schools-and-reading', 32,
  'For the most part, the only people who could read and write were priests, monks, and nuns. Most students in religious schools were training for religious careers.',
  'For the most part, the only people who knew how to read and write during this time were priests, monks, and nuns. This was largely because the only schools that existed were religious schools. And most of the students there were in training for a religious career. People learned about the Bible from listening to a priest, monk, or nun.',
  'One {MONK} reads to exactly two adult listeners in plain wool clothing in a modest stone room. The book faces the monk and its writing is hidden. Exactly three people; the listeners are attentive, with no books of their own. No writing or extra people.',
  'People could learn about the Bible by listening.')
p('f', 'watching-and-doing', 32,
  'Most people learned by watching and doing. Children learned from parents; young men learned skilled crafts beside master artisans.',
  'Most people learned by watching and doing. Children would watch their parents make things, take care of animals, and farm. They grew up learning to do these things. Eventually they would get married and pass on these skills to their own children. For more skilled crafts, such as shoe-making and barrel-making, young men would work alongside master artisans to learn their craft.',
  'Inside a plain early-medieval timber workshop, one adult master shoemaker in a wool tunic shows one younger adult man how to shape a simple leather shoe on a wooden bench. Exactly two people; both work with their hands, with no books, signs, writing or outside buildings.',
  'Learning could happen through hands and eyes.', core=True)
p('f', 'spoken-words', '32-33',
  'Reading was usually aloud to a group. People considered a spoken oath more important than writing and signing one.',
  'Most of the time one person would read aloud to a group. If people wanted to make an oath, it was considered more important to say it out loud than to write it down and sign it.',
  'Inside a modest stone convent room, one {NUN} reads aloud from a book facing away from the viewer to exactly two seated {NUN}. Exactly three people; no written oath, signatures, raised swearing hand, text or extra people.',
  'Spoken words carried great importance.')
p('f', 'work-continues', 33,
  'Monasteries and convents still exist, and monks and nuns continue their work.',
  'Monasteries and convents still exist in the modern world, and monks and nuns continue the work they have done for more than a thousand years.',
  'One {NUN} tends a vegetable bed in a quiet, simple stone convent courtyard. An ordinary present-day religious community shown through work that continues from the past; no historic named site, technology, cars, visitors or writing. Exactly one person.',
  'The work of these communities continues today.')
p('f', 'many-kinds-of-help', 33,
  'For hundreds of years, monks and nuns served Europe as teachers, writers, librarians, book publishers, doctors, and nurses.',
  'But, for hundreds of years, monks and nuns were the teachers, writers, librarians, book publishers, doctors, and nurses for all of Europe.',
  'One {NUN} sits teaching one child in plain medieval wool clothing inside a simple stone religious schoolroom. The nun has a closed plain manuscript on her lap; the child listens closely. Exactly two people, no writing, medical props, halos or extra people.',
  'Benedict’s ideas linked prayer with useful service.', core=True)

vocab = {key: dict(w=key, d=definition) for key, definition in [
    ('monk', 'a member of a religious community of men who promise to live very simply'),
    ('monastery', 'a place where a community of monks live'),
    ('scripture', 'the sacred writings of a religion'),
    ('abbot', 'the leader of a monastery'),
    ('convent', 'a community of nuns, or women who live a simple, religious life'),
    ('missionary', 'a person on a journey for the purpose of spreading a particular religious belief'),
    ('manuscript', 'a book or document written by hand'),
]}

mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    mc.append(dict(id='mc-' + key, sec=sec, pg=pg, q=question, o=options,
                   a=answer, src='Practice', evidence=evidence, why=why))


q('nursia', 'a', 24, 'In which mountain village was Bennet born?',
  ['Nursia', 'Ireland', 'Monte Cassino', 'Canterbury'], 0,
  'Just about the time of the fall of the Western Roman Empire, a boy named Bennet was born in the mountain village of Nursia, northeast of Rome.',
  'Bennet was born in Nursia, northeast of Rome. (p. 24)')
q('rome', 'a', 26, 'What upset Bennet when he went to Rome?',
  ['Gardening and sewing', 'Lying, cheating, and dishonesty', 'Reading and writing', 'Praying and singing'], 1,
  'Bennet’s parents sent him to Rome to study, but the lying, cheating, and dishonesty he saw in the city upset him.',
  'Bennet was upset by the lying, cheating, and dishonesty he saw. (p. 26)')
q('balance', 'a', 27, 'In Benedict’s Rule, what was balanced with work?',
  ['War and conquest', 'Trading and traveling', 'Prayer, reading, sleeping, and eating', 'Hunting and racing'], 2,
  'Work was balanced with prayer and reading, sleeping, and eating.',
  'Work had a place alongside prayer, reading, sleeping, and eating. (p. 27)')
q('benedictine', 'b', 28, 'What were monasteries following Saint Benedict’s rules called?',
  ['Roman monasteries', 'Eastern monasteries', 'Royal monasteries', 'Benedictine monasteries'], 3,
  'Monasteries following Saint Benedict’s rules were called Benedictine monasteries.',
  'They were called Benedictine monasteries. (p. 28)')
q('self-sufficient', 'b', 28, 'What did it mean for these monks to be self-sufficient?',
  ['They grew and made almost everything they needed.', 'They bought all their food in Rome.', 'They lived on gifts from kings alone.', 'They traveled every day to find a meal.'], 0,
  'That means that the monks grew and made almost everything they needed for themselves.',
  'The Reader says almost everything, including food and clothing. (p. 28)')
q('meals', 'b', '28-29', 'What did one monk do while the others ate their meals?',
  ['Taught shoe-making', 'Read aloud from the Scriptures or other religious books', 'Sold tools', 'Told stories about kings'], 1,
  'There was no conversation during the meals, but one monk read aloud from the Scriptures, or other religious books.',
  'One monk read aloud while the others ate without conversation. (pp. 28–29)')
q('bell', 'c', 29, 'What happened when the bell rang for prayer?',
  ['Everyone went to sleep.', 'The guests left the monastery.', 'Everyone stopped work and went to the church.', 'The monks went to market.'], 2,
  'When the bell rang for prayer, everyone in the monastery stopped whatever he was doing and went to the church.',
  'The bell called everyone away from work to prayer at the church. (p. 29)')
q('abbot', 'c', 29, 'Who made the rules that all monks in a monastery had to obey?',
  ['The youngest student', 'A visiting merchant', 'A master shoemaker', 'The abbot'], 3,
  'The abbot made the rules in the monastery, and all monks had to obey him.',
  'The abbot was the leader of the monastery. (p. 29)')
q('guests', 'c', 29, 'To whom did monks have to show hospitality?',
  ['All guests, whether invited or not', 'Kings alone', 'Their families alone', 'People who brought money alone'], 0,
  'Monks were required to show hospitality to all guests, whether invited or not.',
  'The rule included every guest, invited or not. (p. 29)')
q('patrick', 'd', 30, 'Where did Saint Patrick bring the Christian religion?',
  ['Germany', 'Ireland', 'Rome', 'Asia'], 1,
  'Perhaps one of the most famous missionaries was Saint Patrick, who brought the Christian religion to Ireland.',
  'Saint Patrick brought the Christian religion to Ireland. (p. 30)')
q('augustine', 'd', 30, 'To whom did Saint Augustine of Canterbury bring Christianity?',
  ['The people of Nursia', 'The people of Ireland', 'The Anglo-Saxons of Britain', 'The monks of Monte Cassino'], 2,
  'Saint Augustine of Canterbury, another famous missionary, brought Christianity to the Anglo-Saxons of Britain.',
  'Augustine brought Christianity to the Anglo-Saxons of Britain. (p. 30)')
q('boniface', 'd', 30, 'Where did Saint Boniface convert many groups of people?',
  ['What is now Ireland', 'What is now Italy', 'What is now France', 'What is now Germany'], 3,
  'Saint Boniface converted many groups of people in what is now Germany.',
  'The Reader says what is now Germany. (p. 30)')
mc.append(dict(id='mc-unit-q5', sec='d', pg=30, src='Unit test',
               q='Which of the following is an example of how Saint Benedict’s changes helped people during the Middle Ages?',
               o=['Benedict’s changes helped make monasteries important centers for spreading Christianity and helping the poor.',
                  'Benedict’s changes asked people to go without food and water.',
                  'Benedict’s changes made it possible for more people, including families, to live in monasteries.',
                  'Benedict’s changes encouraged some rich monks to make him leader of a monastery.'],
               a=0, why='Monasteries supplied missionaries and offered help to the poor and needy. (p. 30)'))
q('schools', 'd', 30, 'What were children in these schools training to become?',
  ['Kings and queens', 'Monks and nuns', 'Soldiers and generals', 'Merchants and sailors'], 1,
  'Monks and nuns ran hospitals for the poor and schools for children to train to become monks and nuns.',
  'The schools trained children to become monks and nuns. (p. 30)')
q('hand-copying', 'e', 31, 'How were books copied in the early Middle Ages?',
  ['By printing presses', 'By machines', 'By hand', 'By taking photographs'], 2,
  'Every book that had been written was copied by hand!',
  'Every book was copied by hand. (p. 31)')
q('latin', 'e', 32, 'In what language were nearly all early medieval manuscripts written?',
  ['English', 'German', 'Irish', 'Latin'], 3,
  'Nearly all the manuscripts from the early Middle Ages were written in Latin.',
  'Nearly all these manuscripts were written in Latin. (p. 32)')
q('rare-books', 'e', 31, 'What does the Reader say about books in the early Middle Ages?',
  ['They were rare and expensive.', 'Every home had a library.', 'They were cheap and easy to buy.', 'They were all short.'], 0,
  'In the early Middle Ages, books were rare and expensive.',
  'Books were rare and expensive; some people never saw a book. (p. 31)')
q('learning', 'f', 32, 'How did most people learn?',
  ['By reading silently', 'By watching and doing', 'By buying libraries', 'By writing laws'], 1,
  'Most people learned by watching and doing.',
  'Children watched their parents, and young men learned crafts alongside master artisans. (p. 32)')
q('read-aloud', 'f', 32, 'How was reading usually done in monasteries and convents?',
  ['Everyone read a separate book in silence.', 'Only children read.', 'One person read aloud to a group.', 'Readers used a printing press.'], 2,
  'Most of the time one person would read aloud to a group.',
  'One person usually read aloud while others listened. (p. 32)')

tf = []


def fib(key, sec, statement, answer, page, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {page})',
               dict(id='tf-' + key, sec=sec, evidence=evidence)])


fib('cave', 'a', 'Bennet first spent three years living alone in a cave.', True, 26,
    'He spent three years in a cave by himself.', 'He spent three years living in a cave by himself.')
fib('useful-work', 'a', 'Benedict asked monks to find God in ordinary, simple, and useful work.', True, 27,
    'Useful work was part of Benedict’s religious life.',
    'Instead, Benedict asked monks to find God in ordinary, simple, and useful work.')
fib('food', 'b', 'Benedictine monks bought all their vegetables from merchants.', False, 28,
    'They raised their own vegetables in gardens.',
    'They had gardens in which they raised their own vegetables.')
fib('care', 'c', 'Monks were required to treat gardening tools with great care.', True, 29,
    'All the monastery’s possessions needed great care.',
    'They had to treat all the monastery’s possessions—whether gardening tools or precious altar pieces—with great care.')
fib('abbot', 'c', 'The leader of a monastery was called the missionary.', False, 29,
    'The leader was the abbot.', 'The abbot made the rules in the monastery, and all monks had to obey him.')
fib('nuns', 'd', 'Benedict’s ideas influenced convents and nuns too.', True, 29,
    'The Rule’s influence extended to convents and nuns.',
    'This influence extended to convents and therefore to nuns, too.')
fib('patrick', 'd', 'Saint Patrick brought the Christian religion to Germany.', False, 30,
    'Saint Patrick brought it to Ireland.',
    'Perhaps one of the most famous missionaries was Saint Patrick, who brought the Christian religion to Ireland.')
fib('schools', 'd', 'These religious schools trained children to become monks and nuns.', True, 30,
    'Monks and nuns ran schools for that training.',
    'Monks and nuns ran hospitals for the poor and schools for children to train to become monks and nuns.')
fib('latin', 'e', 'Nearly all manuscripts from the early Middle Ages were written in English.', False, 32,
    'Nearly all were written in Latin.',
    'Nearly all the manuscripts from the early Middle Ages were written in Latin.')
fib('reading', 'f', 'Most people in monasteries and convents read silently to themselves.', False, 32,
    'Most of the time one person read aloud to a group.',
    'Reading was an important activity in many monasteries and convents, but few people sat and read silently to themselves. Most of the time one person would read aloud to a group.')

# Checkpoints count tagged questions across both banks: three per section.
checkpoint_ids = {
    'mc-nursia', 'mc-rome', 'mc-balance',
    'mc-benedictine', 'mc-self-sufficient', 'mc-meals',
    'mc-bell', 'mc-abbot', 'mc-guests',
    'mc-augustine', 'mc-unit-q5', 'mc-schools',
    'mc-hand-copying', 'mc-latin', 'mc-rare-books',
    'mc-learning', 'mc-read-aloud', 'tf-reading',
}
for metadata in mc + [item[3] for item in tf]:
    if metadata['id'] not in checkpoint_ids:
        metadata.pop('sec')

qa = [
    dict(id='qa-bennet', core=True,
         q='Why did Bennet decide to devote himself to religion?',
         model='Bennet’s parents sent him to Rome to study. The lying, cheating, and dishonesty he saw upset him. He left Rome and decided to become a monk, devoting himself to a religious life.',
         modelSrc='sample', look=[dict(point='Explain what upset Bennet in Rome.', pg=26),
                                   dict(point='Describe the life he decided to live instead.', pg=26)]),
    dict(id='qa-rule', core=True,
         q='What ideas did Benedict present in his book, the Rule of Saint Benedict?',
         model='The Rule of Saint Benedict suggested that monks serve their religion through everyday work and life, balanced with prayer, reading, sleeping, and eating. The book also emphasized creating a community, where everybody got along and worked together.',
         modelSrc='tg', look=[dict(point='Useful work was balanced with other parts of life.', pg=27),
                               dict(point='People should work together and get along.', pg=27)]),
    dict(id='qa-self-sufficient', core=True,
         q='What did it mean for monasteries to be self-sufficient?',
         model='The monks tried to be self-sufficient: they grew and made almost everything they needed. They grew vegetables, kept chickens and goats, made cheese and bread, and sewed their clothing.',
         modelSrc='sample', look=[dict(point='Keep the Reader’s word almost.', pg=28),
                                   dict(point='Give examples of food or clothing the monks produced.', pg=28)]),
    dict(id='qa-help', core=True,
         q='How did Benedictine monks help society?',
         model='Monasteries supplied missionaries to spread Christianity. Monks and nuns ran hospitals for poor people and schools to train children for religious life. They also set up libraries and copied books by hand, keeping knowledge alive.',
         modelSrc='sample', look=[dict(point='Explain help for poor people and training for religious life.', pg=30),
                                   dict(point='Describe how libraries and copying books kept knowledge alive.', pg=31)]),
]
normalize_source = lambda text: re.sub(r'[^a-z0-9]', '', text.lower())
teacher_text = normalize_source((W / 'tg.txt').read_text())
for item in qa:
    assert normalize_source(item['q']) in teacher_text, f"Question is not in the Teacher Guide: {item['id']}"
    if item['modelSrc'] == 'tg':
        assert normalize_source(item['model']) in teacher_text, f"Model is not in the Teacher Guide: {item['id']}"

qa_evidence = {
    'qa-bennet': [[26, 'Bennet’s parents sent him to Rome to study, but the lying, cheating, and dishonesty he saw in the city upset him.'],
                  [26, 'He left Rome and decided to live as a monk, devoting himself to a religious life.']],
    'qa-rule': [[27, 'Instead, Benedict asked monks to find God in ordinary, simple, and useful work.'],
                [27, 'Work was balanced with prayer and reading, sleeping, and eating.'],
                [27, 'He also emphasized the importance of working together, and getting along with everyone else in the monastery.']],
    'qa-self-sufficient': [[28, 'These monasteries tried to be self-sufficient.'],
                           [28, 'That means that the monks grew and made almost everything they needed for themselves.'],
                           [28, 'They had gardens in which they raised their own vegetables.'],
                           [28, 'They kept chickens and goats to provide eggs and milk. They made cheese. They also baked their own bread, sewed their own clothing, brewed beer, and made wine.']],
    'qa-help': [[30, 'Monasteries took on the role of supplying missionaries to spread Christianity.'],
                [30, 'Monks and nuns ran hospitals for the poor and schools for children to train to become monks and nuns.'],
                [31, 'One of the most important things that monasteries and convents did was to set up libraries.'],
                [31, 'Every book that had been written was copied by hand!'],
                [31, 'Knowledge was kept alive by monks, who would spend lots of time copying books for monastery libraries.']],
}

fill_specs = [
    ('rome', 26, 'Bennet’s parents sent him to Rome to study, but the lying, cheating, and dishonesty he saw in the city upset him.', 'Rome'),
    ('cave', 26, 'He spent three years living in a cave by himself.', 'cave'),
    ('monte-cassino', 27, 'He moved to the town of Monte Cassino and wrote a book that is known today as the Rule of Saint Benedict.', 'Monte Cassino'),
    ('rules', 27, 'This book contains a list of rules to be followed in the monastery.', 'rules'),
    ('goats', 28, 'They kept chickens and goats to provide eggs and milk.', 'goats'),
    ('vegetables', 28, 'They had gardens in which they raised their own vegetables.', 'vegetables'),
    ('schedule', 29, 'Benedict also asked monks to follow a shared schedule.', 'schedule'),
    ('abbot', 29, 'The abbot made the rules in the monastery, and all monks had to obey him.', 'abbot'),
    ('latin', 32, 'Nearly all the manuscripts from the early Middle Ages were written in Latin.', 'Latin'),
    ('watching', 32, 'Most people learned by watching and doing.', 'watching'),
]
fills = [dict(id='fill-' + key, s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=page)
         for key, page, sentence, answer in fill_specs]

cause = [
    dict(id='cause-rome', cause='The lying, cheating, and dishonesty in Rome upset Bennet.',
         effect='He left Rome and decided to live as a monk.',
         evidence='Bennet’s parents sent him to Rome to study, but the lying, cheating, and dishonesty he saw in the city upset him. He left Rome and decided to live as a monk, devoting himself to a religious life.'),
    dict(id='cause-bell', cause='The bell rang for prayer.',
         effect='Everyone stopped work and went to the church.',
         evidence='When the bell rang for prayer, everyone in the monastery stopped whatever he was doing and went to the church.'),
    dict(id='cause-schools', cause='The only schools were religious schools.',
         effect='For the most part, priests, monks, and nuns were the people who could read and write.',
         evidence='For the most part, the only people who knew how to read and write during this time were priests, monks, and nuns. This was largely because the only schools that existed were religious schools.',
         effectFirst=True),
]
deep = [
    dict(id='deep-why', level='why', q='Why did Benedict decide to start his own monastery?',
         premises=[dict(text='Other monks refused to serve God by helping people.', pg=27),
                   dict(text='Benedict saw that he needed his own monastery to put his ideas into practice.', pg=27)],
         starter='Benedict wanted… But the other monks…',
         look=[dict(point='Explain what the other monks refused to do.', pg=27),
               dict(point='Connect the new monastery with Benedict’s ideas.', pg=27)],
         talk='Why might a shared rule help a community work together?'),
    dict(id='deep-compare', level='compare', q='How did Benedict’s new ideas differ from his first life in a cave?',
         premises=[dict(text='Bennet spent three years alone in a cave.', pg=26),
                   dict(text='Benedict later asked monks to do useful work and get along with one another.', pg=27)],
         starter='At first… Later…',
         look=[dict(point='Describe the earlier life alone.', pg=26),
               dict(point='Compare it with work, prayer, and cooperation in the monastery.', pg=27)],
         talk='Which parts of the new life would require other people?'),
    dict(id='deep-whatif', level='whatif', q='Imagine monks ignored the prayer bell. How might that change life in their community?',
         premises=[dict(text='Benedict asked monks to follow a shared schedule.', pg=29),
                   dict(text='When the bell rang for prayer, everyone stopped work and went to the church.', pg=29)],
         starter='Without following the bell, the monks might…',
         look=[dict(point='Maybe some monks would keep working while others prayed.', pg=29),
               dict(point='Their day might be less shared; explain your reasoning.', pg=29)],
         talk='What might be useful about everyone following the same schedule?'),
    dict(id='deep-judge', level='judge', q='Which service do you think helped people most: hospitals or libraries? Use facts to support your choice.',
         premises=[dict(text='Monks and nuns ran hospitals for the poor.', pg=30),
                   dict(text='Monks copied books for monastery libraries and kept knowledge alive.', pg=31)],
         starter='I think… helped most because…',
         look=[dict(point='Use a fact about help for poor people.', pg=30),
               dict(point='Use a fact about books and knowledge. Either choice can be supported.', pg=31)],
         talk='Why might someone choose the other service?'),
]

# Keep the panel 31 shelving action visible beside the guide bubble.
panels[30]['bubbles'][0]['w'] = 50

lesson = dict(
    meta=dict(pages='24 to 33', standard=2),
    sections=dict(a='Bennet Becomes Benedict', b='Useful Work', c='A Shared Life',
                  d='Helping Beyond the Monastery', e='Books as Works of Art', f='Learning and Lasting Help'),
    panels=panels,
    bq=dict(question='How did Saint Benedict’s ideas help people in Europe during the Middle Ages?',
            placeholder='Think about useful work, care for people, and keeping knowledge alive.',
            boardTitle='Prayer joined to useful service',
            reasons=[['Useful work', 'Benedict asked monks to serve through ordinary, useful work.', 7],
                     ['Shared life', 'Monks worked together, welcomed guests, and cared for their possessions.', 19],
                     ['Help for the poor', 'Monks and nuns ran hospitals for poor people.', 26],
                     ['Training for religious life', 'Schools trained children to become monks and nuns.', 27],
                     ['Keeping knowledge alive', 'Libraries and books copied by hand preserved knowledge.', 29]],
            summary='Benedict’s ideas joined prayer with useful work and service. Monks and nuns cared for people and kept knowledge alive.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    tf=dict(mode='fib', title='Fact or Fib?', intro='Check each statement against the Reader.', items=tf),
    mc=dict(mode='boss', title='Boss Quiz', intro='Use what the Reader says. One question comes from the official unit assessment.', items=mc),
    fill=dict(title='Words from the Reader', intro='Each completed sentence is copied from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word or name', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions come word for word from the Teacher Guide. One model uses the guide’s answer; the others are sample answers based on the Reader.', items=qa),
    cause=cause, deep=deep, badge=dict(name='Prayer and Work Explorer'))

keys = dict(
    source='CKHG Medieval Europe Teacher Guide: Unit Assessment Q5, printed p. 191 (PDF p. 197); AP4.1 exercise, printed p. 207 (PDF p. 213); official Q5 and AP4.1 answer keys, printed p. 214 (PDF p. 220). Validated against the bundled PDF, work/.cache/h1-teacher-raw.txt, and work/ch04/report.txt. Exact Q5 and key excerpts are appended to work/ch04/tg.txt under OFFICIAL SOURCE APPENDIX.',
    answers={'mc-unit-q5': 0}, vocab=list(vocab), bqPoints=5,
    activityKeys={'AP4.1': {'1': 'bishop', '2': 'Roman', '3': 'Catholic', '4': 'Orthodox',
                          '5': 'monastery', '6': 'rules', '7': 'books',
                          '8': 'schools, hospitals (in either order)'}},
    activityNotes={'AP4.1': 'The official sheet combines Chapters 3 and 4. Its full key is preserved here. The interactive fill-ins are separately labeled Reader practice, using Chapter 4 sentences; they are not a rewritten or invented official exercise.'})

(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(lesson, ensure_ascii=False, indent=2) + ';\n')
(W / 'scenes.tsv').write_text(''.join(slug + '\t' + scene + '\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2) + '\n')
(W / 'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2) + '\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, '
      f'{len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} book fill-ins, {len(qa)} core Q&A')
