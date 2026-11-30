from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch12-women-in-the-middle-ages'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
HILDEGARD = 'Hildegard is an adult nun with a thoughtful oval face and brown eyes, wearing a plain dark wool robe and simple ivory head covering; no jewelry, halo or ornate vestments.'
YOUNG_HILDEGARD = 'Young Hildegard is a girl with brown eyes and brown hair under a plain pale head covering, wearing a simple brown wool dress; no jewelry or halo.'
JUTTA = 'Jutta is an adult woman with a calm face and gray eyes, wearing a plain gray-brown wool robe and ivory head covering; no jewelry, halo or ornate vestments.'
CONVENT = 'A modest stone convent with low buildings, timber roofs and round-arched openings; no castle, battlements, towers or Gothic spires.'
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


p('a', 'hard-working-lives', 86,
  'Most men and women were peasants and serfs. Women shared the hard lives of their families.',
  'Most men and women of this time were peasants and serfs. Women had the same hard lives as their fathers, husbands, and brothers.',
  'Exactly one adult peasant woman and one adult peasant man work beside each other in an open crop field. Both wear simple wool clothing and hold plain wooden farming tools. No buildings, nobles, animals or other people.',
  'Most women had hard working lives.', core=True)
p('a', 'hauling-water', 86,
  'Girls began farm work while they were young. One of their jobs was hauling water.',
  'Just like boys, girls did farm work when they were young. They had to haul water, tend to crops, and care for animals.',
  'Exactly one peasant girl in a simple wool dress carries a small wooden bucket of water along a grassy path. A shallow stream is visible nearby. No well, bridge, buildings, other people or animals.',
  'Farm work began in childhood.')
p('a', 'crops-and-animals', 86,
  'Girls also tended crops and cared for animals.',
  'They had to haul water, tend to crops, and care for animals.',
  'Exactly one peasant girl in a plain wool dress tends a small row of crops in an open field. Exactly one goat stands beside a low plain wooden rail nearby. No bucket, buildings or other people or animals.',
  'Crops and animals both needed care.')
p('a', 'weaving-cloth', 88,
  'Weaving was one of the jobs that filled adult women’s days.',
  'Adult women spent much of their time weaving, cooking, feeding farm animals, and caring for children.',
  'Exactly one adult peasant woman in a plain wool dress sits at a simple wooden loom, weaving plain cloth in a modest stone-and-timber room. No words, decorative symbols, children, animals or other people.',
  'Making cloth took work and time.')
p('a', 'cooking-and-care', 88,
  'Women spent much of their time cooking, feeding farm animals, and caring for children.',
  'Adult women spent much of their time weaving, cooking, feeding farm animals, and caring for children.',
  'Exactly one adult peasant woman prepares food in a modest room beside a low hearth. Exactly one young child sits safely beside her, far from the hearth. One cooking pot and one wooden bowl; simple wool clothing, no animals, other people or modern kitchen objects.',
  'Cooking and caring for children were daily work.')
p('a', 'busy-fields', 88,
  'At busy times, women and men worked together in the fields. They grew food for their families and the lord.',
  'During really busy times, women and men worked together in the fields. They needed to grow enough food for the lord of the manor, as well as for their own families.',
  'Exactly two adult peasant women and two adult peasant men work together gathering crops in an open field. Plain wool clothing, simple baskets and wooden tools. No lord, buildings, animals or extra people.',
  'The harvest had to feed more than one household.', core=True)

p('b', 'health-in-the-middle-ages', 88,
  'People’s ideas about health and medicine differed from ours. Many people died from diseases.',
  'In the Middle Ages, people had very different ideas about health and medicine than we do today. Many people died from diseases, and few lived as long as the average modern American.',
  'Exactly one living adult woman rests sitting upright on a simple bed in a modest stone room. Exactly one adult woman sits beside her offering a plain cup. Calm supportive mood; both fully clothed. No severe illness, injuries, dead people, medical tools or modern objects.',
  'Disease made life difficult.', core=True)
p('b', 'a-better-diet', 88,
  'Nobles and wealthy townspeople were a little healthier than serfs because they ate better and had enough food.',
  'Nobles and wealthy townspeople were a little healthier than serfs because their diet was better, and they certainly had enough to eat.',
  'Exactly one adult wealthy woman and one adult wealthy man sit at a wooden table with several simple food dishes in a plain stone dining room. Modest good wool clothing, no crown, feast crowd, servants, luxury objects or writing.',
  'A better diet helped a little.', core=True)
p('b', 'the-missing-connection', 88,
  'People did not understand germs or viruses. They did not connect good hygiene with good health.',
  'But, because people at the time had no understanding of germs or viruses, people did not recognize the relationship between good hygiene and good health.',
  'Exactly one adult medieval woman stands thoughtfully beside a simple wooden basin and a plain water jug in a modest stone room. Her hands rest at her sides. Ordinary daylight; no germ drawings, scientific symbols, modern soap bottles, text or other people.',
  'Hygiene means cleanliness.', ['hygiene'], core=True)
p('b', 'risks-for-mothers-and-children', 88,
  'Giving birth could be dangerous. Mothers, babies, and young children faced serious risks from poor health.',
  'As a result, natural occurrences such as giving birth could be dangerous. Women and their babies often died in childbirth. And even if they survived childbirth, many young children died of illness before they reached adulthood.',
  'Exactly one fully clothed living mother sits upright holding exactly one safely swaddled living baby, while exactly one healthy-looking young child sits beside her. Quiet caring moment in a modest medieval room. No childbirth, exposed body, illness symptoms, injury, blood, death or other people.',
  'Many families faced sadness and tragedy.')

p('c', 'a-religious-life', 88,
  'Women had few career choices. A religious life was one possibility.',
  'There weren’t many career choices for women, either. One possibility was to choose a religious life.',
  'Exactly one adult woman in a simple brown wool dress approaches the open doorway of a modest stone convent. Exactly one nun in a dark wool robe and pale head covering welcomes her. '+CONVENT+' No relatives, animals, writing or other people.',
  'A convent offered one possible way of life.', ['religious'], core=True)
p('c', 'devoted-to-god', 89,
  'Convents were like monasteries, but for women. Their members devoted their lives to God.',
  'Convents were like monasteries, but for women; the members devoted their lives to God.',
  'Exactly two adult nuns in simple dark wool robes and pale head coverings sit quietly with hands together in a modest convent prayer room with round-arched windows. No monks, ornate vestments, miraculous light, books with writing or other people.',
  'Devotion means strong loyalty to a cause or belief.', ['devotion'])
p('c', 'prayer-and-help', 89,
  'Women in convents devoted their lives to prayer and helping people.',
  'Women in convents devoted their lives to prayer and to helping people.',
  'Exactly one adult nun in a simple dark wool robe and pale head covering offers a plain food bowl to exactly one adult peasant woman at the doorway of a modest stone convent. No other people, animals, writing or extra buildings.',
  'Their lives included helping others.')
p('c', 'girls-could-join', 89,
  'Even girls from peasant and serf families could join a convent.',
  'Even girls who were peasants or serfs could join a convent.',
  'Exactly one peasant girl in a plain wool dress and exactly one adult nun in a dark robe and pale head covering stand together inside the simple open gate of a modest convent. The girl holds a small cloth bundle. No parents, jewels, animals or extra people.',
  'Girls from poor families could join, too.')
p('c', 'different-work', 89,
  'Everyone prayed together, but poorer girls worked in the convent’s kitchens and fields.',
  'While everyone prayed together, the poorer girls worked in the kitchens and in the fields. Basically they did the same kinds of jobs their families did outside the convent walls.',
  'Exactly one adolescent girl in a plain brown wool dress and pale head covering prepares vegetables at a wooden table in a modest convent kitchen. Through an open doorway, an empty crop field is visible. No wealthy girl, other people, animals or modern kitchen objects.',
  'Joining a convent did not make every life the same.', core=True)
p('c', 'the-abbess', 89,
  'The leader of a convent was called an abbess.',
  'The leader of a convent was called an abbess.',
  'Exactly one mature abbess in a simple dark wool robe and pale head covering stands attentively with exactly two adult nuns in similar plain clothing in a modest convent courtyard. The abbess speaks with an open hand. No crown, staff, jewelry, writing or other people.',
  'An abbess led the convent.', ['abbess'], core=True)
p('c', 'making-peace', 89,
  'Some convent leaders arranged peace agreements between nobles who were fighting.',
  'During times of conflict, some leaders of convents were successful negotiators. They arranged peace agreements between warring nobles.',
  'Exactly one abbess in a plain dark wool robe and pale head covering sits between exactly two adult male nobles at a simple wooden table in a modest stone room. Both nobles wear wool tunics and listen calmly. Empty table, no document, weapons, crown, battle or other people.',
  'Some leaders helped nobles make peace.')

p('d', 'a-remembered-composer', 89,
  'Hildegard’s music can still be heard in modern recordings. She also wrote a musical drama.',
  'As evidence of this, we can listen to modern recordings of the music she wrote in the Middle Ages. She is one of the earliest composers in history whose life story is known to us. She wrote a musical drama or play. It is the only one of its kind known from this period.',
  'Exactly one adult Hildegard sits at a low wooden writing desk in a modest convent room, holding a quill above a closed plain book. '+HILDEGARD+' No visible page, musical notes, modern recording equipment, other people or animals.',
  'Her work is remembered today.', ['composer'], core=True)
p('d', 'born-in-germany', 90,
  'Hildegard of Bingen was born in Germany in 1098.',
  'Hildegard of Bingen was born in 1098 in Germany.',
  'A quiet medieval German household interior with exactly one fully clothed adult woman sitting upright holding one safely swaddled newborn baby representing Hildegard. Simple wool clothing, low wooden furniture, no childbirth, exposed body, crown, maps, symbols, writing or other people.',
  'Her story began in Germany.')
p('d', 'hildegards-visions', 90,
  'Hildegard began having religious visions as a child. She had them throughout her life.',
  'She began having religious visions when she was a child. She had these visions throughout her life. The visions were powerful and affected her greatly.',
  'Exactly one young Hildegard sits thoughtfully by a window in a modest stone room. '+YOUNG_HILDEGARD+' Ordinary natural daylight only; no visible vision, glowing brain, halo, angel, supernatural figure, floating symbols, other people or animals.',
  'A vision is an image others cannot see.', ['vision'])
p('d', 'jutta-teaches', 90,
  'Hildegard’s parents sent her to live with a holy woman named Jutta. Jutta taught her to read and write.',
  'When she was still quite young, her parents sent her to live with a famous holy woman who was to be her teacher. This woman’s name was Jutta. Jutta taught Hildegard how to read and write.',
  'Exactly one young Hildegard and exactly one adult Jutta sit side by side at a low wooden desk in a plain stone room. Jutta points to a plain closed book while Hildegard listens, holding a quill. '+YOUNG_HILDEGARD+' '+JUTTA+' No parents, visible lettering, musical notes or other people.',
  'Jutta helped Hildegard learn.', core=True)
p('d', 'religious-education', 90,
  'Jutta also gave Hildegard her religious education.',
  'Hildegard also received her religious education from Jutta.',
  'Exactly one young Hildegard and one adult Jutta sit facing one another on simple benches in a modest stone prayer room. Jutta speaks gently with one open hand while Hildegard listens. '+YOUNG_HILDEGARD+' '+JUTTA+' No books, writing, supernatural light or other people.',
  'Her learning included religion.')
p('d', 'inspired-to-create', 90,
  'Hildegard’s visions inspired her to write music, poems, plays, and books.',
  'Her visions inspired her to write beautiful music, poems, plays, and books.',
  'Exactly one adult Hildegard works at a low wooden desk with a quill in her hand and a few closed plain books beside her. '+HILDEGARD+' The writing surface is angled away so no writing or musical notes can be seen. Modest convent room; no visible visions, other people or animals.',
  'She created many kinds of works.', core=True)
p('d', 'admired-works', 90,
  'The pope and other religious and political leaders admired Hildegard’s works.',
  'Hildegard’s works were admired by the pope and by other religious and political leaders.',
  'Exactly one adult Hildegard stands in a modest convent room holding a closed plain book at waist height. '+HILDEGARD+' No pope, political leader, meeting, audience, crown, writing or other people: this is a portrait of the creator, not an invented meeting.',
  'Important leaders admired her work.')
p('d', 'a-convent-in-bingen', 90,
  'Eventually, Hildegard started a new convent in the German town of Bingen.',
  'Eventually, Hildegard started a new convent in the German town of Bingen.',
  'Exactly one adult Hildegard stands at the entrance of a modest new stone convent in Bingen, with exactly one adult nun beside her in a plain dark robe and pale head covering. '+HILDEGARD+' '+CONVENT+' No construction workers, tools, castle, neighboring houses, signs or extra people.',
  'Hildegard started a convent of her own.', core=True)

p('e', 'working-in-business', 91,
  'Some women went into business with their husbands, although women had fewer options than men.',
  'Although women had fewer options than men, it was possible for women to go into business with their husbands.',
  'Exactly one adult medieval woman and one adult man work side by side in a simple weaving workshop. The woman arranges plain woven cloth while the man stands beside a wooden loom. Plain wool clothing, no customers, children, writing or other people.',
  'A husband and wife could work in business together.', core=True)
p('e', 'continuing-the-work', 91,
  'If a woman’s husband died, she was allowed to continue working in their business.',
  'And if their husbands died, they were allowed to continue to work.',
  'Exactly one adult medieval woman calmly works alone in a simple weaving workshop, folding plain cloth beside a wooden loom. Plain wool clothing, dignified steady expression. No husband, body, funeral, grave, customers, writing or other people.',
  'A woman could continue the business.')
p('e', 'starting-a-business', 91,
  'Some women started businesses of their own. The Reader says this was not typical.',
  'There were some women who managed to start up their own businesses, though this was not typical.',
  'Exactly one adult medieval woman stands proudly in a small simple weaving workshop, arranging plain cloth on a wooden bench beside a loom. No husband, customer, written sign, money, animals or other people.',
  'Some women started their own businesses.')
p('e', 'women-in-the-trades', 91,
  'Records show women working as brewers, glassmakers, weavers, and in other trades.',
  'Historians have found records of women who worked as brewers, glassmakers, weavers, and in other trades.',
  'Exactly one adult medieval woman glassmaker in plain wool clothing stands at a sturdy workbench inspecting a simple glass vessel. A few unmarked glass vessels sit on the bench. Modest workshop room, no active furnace, hot glass, alcohol, writing, customers or other people.',
  'Women worked in several trades.')
p('e', 'universities-excluded-women', 91,
  'The first universities began in Italy, England, and France. Women could not attend or receive official training there for law or medicine.',
  'The first ones were started in Italy, England, and France. These universities advanced learning in many areas, but women were not allowed to attend. This made it impossible for women to be officially trained for careers in law or medicine.',
  'Exactly one adult male medieval teacher addresses exactly three adult male students seated on plain wooden benches in a stone university room. Simple long wool robes and closed plain books, round-arched windows. No women, children, written board, visible lettering or other people.',
  'Universities were closed to women.', ['university'], core=True)
p('e', 'learning-to-teach', 91,
  'Women in convents kept learning and sharing knowledge. Certain convents trained women to teach young children.',
  'Women in convents, though, continued to learn and share knowledge. Certain convents trained women to teach young children, and others trained women to provide health care and help families.',
  'Exactly one adult nun in a plain dark wool robe and pale head covering teaches exactly two young children seated on a low bench in a modest convent room. She holds a closed plain book while speaking to them. No written marks, numbers, board, toys or other people.',
  'Some convents prepared women to teach.')
p('e', 'helping-families', 91,
  'Other convents trained women to provide health care and help families.',
  'Certain convents trained women to teach young children, and others trained women to provide health care and help families.',
  'Exactly one adult nun in a plain dark wool robe and pale head covering sits beside exactly one living adult woman resting upright on a simple bed in a modest convent room. The nun offers a plain cup. Quiet caring scene; no medical procedure, herbs, injury, modern equipment or other people.',
  'Convent learning could help other people.', core=True)

vocab = {
    'hygiene': dict(w='hygiene', d='cleanliness'),
    'religious': dict(w='religious', d='relating to beliefs about God or several gods to explain how the world started, why things happen, and how people should live in the world'),
    'devotion': dict(w='devotion', d='strong loyalty to a cause or belief'),
    'abbess': dict(w='abbess', d='the leader of a convent'),
    'composer': dict(w='composer', d='a person who writes music'),
    'vision': dict(w='vision', d='an image in one’s mind or imagination that others cannot see'),
    'university': dict(w='university', d='a school where advanced learning is taught'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    item = dict(id='mc-'+key, sec=sec, pg=pg, q=question, o=options,
                a=answer, src='Practice', evidence=evidence, why=why+f' (p. {pg})')
    if key in {'convent-work', 'hildegard-birth', 'visions', 'business', 'university-countries'}:
        item.pop('sec')
    mc.append(item)


q('most-people', 'a', 86, 'What were most men and women in the Middle Ages?',
  ['Peasants and serfs', 'Popes and bishops', 'Nobles and kings', 'Composers and university teachers'], 0,
  'Most men and women of this time were peasants and serfs.', 'Most were peasants and serfs.')
q('girls-work', 'a', 86, 'Which jobs did girls do when they were young?',
  ['Lead universities and write laws', 'Haul water, tend crops, and care for animals', 'Arrange every peace agreement', 'Teach all the religious leaders'], 1,
  'They had to haul water, tend to crops, and care for animals.', 'Girls helped with water, crops, and animals.')
q('busy-times', 'a', 88, 'What happened during really busy times on the farm?',
  ['Only the lord worked.', 'Everyone stopped growing food.', 'Women and men worked together in the fields.', 'Every family moved into a convent.'], 2,
  'During really busy times, women and men worked together in the fields.', 'Women and men worked together in the fields.')
q('diet', 'b', 88, 'Why were nobles and wealthy townspeople a little healthier than serfs?',
  ['They all lived in convents.', 'They had learned about viruses.', 'They did every farm job themselves.', 'Their diet was better, and they had enough to eat.'], 3,
  'Nobles and wealthy townspeople were a little healthier than serfs because their diet was better, and they certainly had enough to eat.',
  'A better diet and enough food helped them a little.')
q('hygiene', 'b', 88, 'What does hygiene mean?',
  ['Cleanliness', 'A school', 'A trade', 'A musical play'], 0,
  'hygiene, n. cleanliness', 'Hygiene means cleanliness.')
q('birth', 'b', 88, 'What does the Reader say about giving birth in the Middle Ages?',
  ['It gave every mother a business.', 'It could be dangerous.', 'It made all families wealthy.', 'It ended childhood illness.'], 1,
  'As a result, natural occurrences such as giving birth could be dangerous.', 'Giving birth could be dangerous.')
q('convent-members', 'c', 89, 'Who lived a religious life in convents?',
  ['Only kings', 'Only male university teachers', 'Women who devoted their lives to God', 'Nobles who fought each other'], 2,
  'Convents were like monasteries, but for women; the members devoted their lives to God.', 'Convents were religious communities for women.')
q('convent-work', 'c', 89, 'Where did poorer girls work in a convent?',
  ['Only in universities', 'Only in glassmaking shops', 'Only in royal courts', 'In the kitchens and fields'], 3,
  'While everyone prayed together, the poorer girls worked in the kitchens and in the fields.', 'Poorer girls worked in kitchens and fields.')
q('abbess', 'c', 89, 'What was the leader of a convent called?',
  ['An abbess', 'A university', 'A composer', 'A serf'], 0,
  'The leader of a convent was called an abbess.', 'An abbess led a convent.')
q('peace', 'c', 89, 'What did some convent leaders arrange between warring nobles?',
  ['Musical plays', 'Peace agreements', 'Farm tools', 'University lessons'], 1,
  'They arranged peace agreements between warring nobles.', 'Some convent leaders helped arrange peace agreements.')
q('hildegard-birth', 'd', 90, 'Where was Hildegard born?',
  ['England', 'Italy', 'Germany', 'France'], 2,
  'Hildegard of Bingen was born in 1098 in Germany.', 'Hildegard was born in Germany.')
q('jutta', 'd', 90, 'Who taught Hildegard how to read and write?',
  ['A university professor', 'A wealthy brewer', 'The pope', 'Jutta'], 3,
  'Jutta taught Hildegard how to read and write.', 'Jutta was Hildegard’s teacher.')
q('visions', 'd', 90, 'When did Hildegard begin having religious visions?',
  ['When she was a child', 'After she became a university teacher', 'After she opened a glassmaking shop', 'Only after she started her convent'], 0,
  'She began having religious visions when she was a child.', 'Her religious visions began when she was a child.')
q('works', 'd', 90, 'What did Hildegard’s visions inspire her to write?',
  ['Plans for farm tools', 'Music, poems, plays, and books', 'University rules against women', 'Lists of glassmaking prices'], 1,
  'Her visions inspired her to write beautiful music, poems, plays, and books.', 'Her visions inspired these creative works.')
q('bingen', 'd', 90, 'What did Hildegard eventually start in Bingen?',
  ['A university for women', 'A brewing business', 'A new convent', 'A royal court'], 2,
  'Eventually, Hildegard started a new convent in the German town of Bingen.', 'Hildegard started a new convent in Bingen.')
q('business', 'e', 91, 'With whom could women go into business?',
  ['Only an abbess', 'Only a pope', 'Only a university teacher', 'Their husbands'], 3,
  'Although women had fewer options than men, it was possible for women to go into business with their husbands.', 'Women could go into business with their husbands.')
q('trades', 'e', 91, 'Which workers does the Reader say historians found records of?',
  ['Women who were brewers, glassmakers, and weavers', 'Women who ruled every kingdom', 'Women who taught law at universities', 'Women who arranged every peace agreement'], 0,
  'Historians have found records of women who worked as brewers, glassmakers, weavers, and in other trades.', 'The records name brewers, glassmakers, and weavers.')
q('university-countries', 'e', 91, 'Where did the first universities begin?',
  ['Germany alone', 'Italy, England, and France', 'Only inside convents', 'Only on manor estates'], 1,
  'The first ones were started in Italy, England, and France.', 'The first universities began in Italy, England, and France.')
mc.append(dict(id='mc-unit-q14', sec='e', pg=91, src='Unit test',
               q='Which of the following actions would have been most unlikely for a woman in medieval Europe?',
               o=['becoming a nun in a convent', 'leading a convent as an abbess',
                  'attending a university as a student', 'selling food at a market'], a=2,
               why='Women were not allowed to attend universities. (p. 91)'))
q('convent-learning', 'e', 91, 'What did certain convents train women to do?',
  ['Close every school', 'Become kings', 'Make all peace agreements', 'Teach young children'], 3,
  'Certain convents trained women to teach young children, and others trained women to provide health care and help families.',
  'Certain convents trained women to teach young children.')

tf = []


def fib(key, sec, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})',
               dict(id='tf-'+key, evidence=evidence)])


fib('young-workers', 'a', 'Girls started farm work only after becoming adults.', False, 86,
    'Girls did farm work when they were young.', 'Just like boys, girls did farm work when they were young.')
fib('work-together', 'a', 'Women and men worked together in the fields during busy times.', True, 88,
    'They needed food for their own families and the lord.', 'During really busy times, women and men worked together in the fields.')
fib('wealthy-diet', 'b', 'Wealthy townspeople had poorer diets than serfs.', False, 88,
    'Their diet was better, and they had enough to eat.',
    'Nobles and wealthy townspeople were a little healthier than serfs because their diet was better, and they certainly had enough to eat.')
fib('birth-danger', 'b', 'Giving birth could be dangerous in the Middle Ages.', True, 88,
    'Women and babies often died in childbirth.', 'As a result, natural occurrences such as giving birth could be dangerous.')
fib('abbess-university', 'c', 'An abbess was the leader of a university.', False, 89,
    'An abbess was the leader of a convent.', 'The leader of a convent was called an abbess.')
fib('poor-girls', 'c', 'Girls from peasant and serf families could join a convent.', True, 89,
    'They could join, though their work differed from that of wealthier girls.',
    'Even girls who were peasants or serfs could join a convent.')
fib('hildegard-france', 'd', 'Hildegard was born in France.', False, 90,
    'Hildegard was born in Germany.', 'Hildegard of Bingen was born in 1098 in Germany.')
fib('jutta-teacher', 'd', 'Jutta taught Hildegard to read and write.', True, 90,
    'Jutta also gave Hildegard her religious education.', 'Jutta taught Hildegard how to read and write.')
fib('university-open', 'e', 'Medieval universities allowed women to attend.', False, 91,
    'Women were not allowed to attend.', 'These universities advanced learning in many areas, but women were not allowed to attend.')
fib('health-care', 'e', 'Some convents trained women to provide health care and help families.', True, 91,
    'Women in convents continued to learn and share knowledge.',
    'Certain convents trained women to teach young children, and others trained women to provide health care and help families.')

qa = [
    dict(id='qa-hygiene', core=True, q='Why was poor hygiene common during the Middle Ages?',
         model='People did not understand germs or viruses. They did not recognize the connection between good hygiene and good health.',
         modelSrc='sample', look=[dict(point='Mention the lack of understanding about germs and viruses.', pg=88),
                                   dict(point='Explain the relationship between hygiene and health.', pg=88)]),
    dict(id='qa-hildegard', core=True, q='Why do you think Hildegard of Bingen is one of the best-known women of the Middle Ages?',
         model='Hildegard wrote music, poems, plays, and books. Her works were admired by the pope and other religious and political leaders. We can listen to modern recordings of her music today.',
         modelSrc='sample', look=[dict(point='Name works Hildegard created.', pg=90),
                                   dict(point='Explain how her music is still heard today.', pg=89)]),
    dict(id='qa-business', core=True, q='How could a woman in the Middle Ages end up running her own business?',
         model='A woman could go into business with her husband. If he died, she was allowed to continue to work. Some women also started businesses of their own, although this was not typical.',
         modelSrc='sample', look=[dict(point='Explain how a woman could continue a business after her husband died.', pg=91),
                                   dict(point='Mention that some women started their own businesses.', pg=91)]),
    dict(id='qa-universities', core=True,
         q='Why did the development of universities not benefit women? What impact did this have on their career choices?',
         model='Women were not allowed to attend universities. This meant that they could not be officially trained for careers in law or medicine. Women in convents could still learn, and some convents trained them to teach young children or provide health care.',
         modelSrc='sample', look=[dict(point='Explain who was not allowed to attend universities.', pg=91),
                                   dict(point='Explain why women could not get official training for law or medicine.', pg=91),
                                   dict(point='Mention learning that continued in convents.', pg=91)]),
]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'
qa_evidence = {
    'qa-hygiene': [[88, 'But, because people at the time had no understanding of germs or viruses, people did not recognize the relationship between good hygiene and good health.']],
    'qa-hildegard': [[90, 'Her visions inspired her to write beautiful music, poems, plays, and books.'],
                     [90, 'Hildegard’s works were admired by the pope and by other religious and political leaders.'],
                     [89, 'As evidence of this, we can listen to modern recordings of the music she wrote in the Middle Ages.']],
    'qa-business': [[91, 'Although women had fewer options than men, it was possible for women to go into business with their husbands.'],
                    [91, 'And if their husbands died, they were allowed to continue to work.'],
                    [91, 'There were some women who managed to start up their own businesses, though this was not typical.']],
    'qa-universities': [[91, 'These universities advanced learning in many areas, but women were not allowed to attend.'],
                        [91, 'This made it impossible for women to be officially trained for careers in law or medicine.'],
                        [91, 'Women in convents, though, continued to learn and share knowledge.'],
                        [91, 'Certain convents trained women to teach young children, and others trained women to provide health care and help families.']],
}
fill_specs = [
    ('peasants', 86, 'Most men and women of this time were peasants and serfs.', 'peasants'),
    ('fields', 88, 'During really busy times, women and men worked together in the fields.', 'fields'),
    ('religious', 88, 'One possibility was to choose a religious life.', 'religious'),
    ('abbess', 89, 'The leader of a convent was called an abbess.', 'abbess'),
    ('peace', 89, 'They arranged peace agreements between warring nobles.', 'peace'),
    ('Germany', 90, 'Hildegard of Bingen was born in 1098 in Germany.', 'Germany'),
    ('Jutta', 90, 'Jutta taught Hildegard how to read and write.', 'Jutta'),
    ('music', 90, 'Her visions inspired her to write beautiful music, poems, plays, and books.', 'music'),
    ('Bingen', 90, 'Eventually, Hildegard started a new convent in the German town of Bingen.', 'Bingen'),
    ('knowledge', 91, 'Women in convents, though, continued to learn and share knowledge.', 'knowledge'),
]
fills = [dict(id='fill-'+key.lower(), s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]
cause = [
    dict(id='cause-diet', cause='Their diet was better, and they had enough to eat.',
         effect='Nobles and wealthy townspeople were a little healthier than serfs.',
         evidence='Nobles and wealthy townspeople were a little healthier than serfs because their diet was better, and they certainly had enough to eat.', effectFirst=True),
    dict(id='cause-visions', cause='Hildegard had inspiring visions.',
         effect='She wrote beautiful music, poems, plays, and books.',
         evidence='Her visions inspired her to write beautiful music, poems, plays, and books.'),
    dict(id='cause-universities', cause='Women were not allowed to attend universities.',
         effect='They could not be officially trained for careers in law or medicine.',
         evidence='These universities advanced learning in many areas, but women were not allowed to attend. This made it impossible for women to be officially trained for careers in law or medicine.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did being excluded from universities limit women’s career choices?',
         premises=[dict(text='Women were not allowed to attend universities.', pg=91),
                   dict(text='Women could not be officially trained for careers in law or medicine.', pg=91)],
         starter='Women could not… so…',
         look=[dict(point='Explain the rule about attending universities.', pg=91),
               dict(point='Connect that rule to official training for law or medicine.', pg=91)],
         talk='How was learning in a convent different from attending a university?'),
    dict(id='deep-compare', level='compare', q='How did joining a convent change a poor girl’s life, and what work stayed similar?',
         premises=[dict(text='Girls did farm work when they were young.', pg=86),
                   dict(text='Women in convents devoted their lives to prayer and helping people.', pg=89),
                   dict(text='Poorer girls in convents worked in kitchens and fields.', pg=89)],
         starter='In the convent she… but she still…',
         look=[dict(point='Describe the religious life she could join.', pg=89),
               dict(point='Compare her work with the jobs her family did outside the convent.', pg=89)],
         talk='Did joining a convent remove every difference between rich and poor girls?'),
    dict(id='deep-whatif', level='whatif', q='Imagine Hildegard had never learned to read and write from Jutta. What might have been harder?',
         premises=[dict(text='Jutta taught Hildegard how to read and write.', pg=90),
                   dict(text='Hildegard wrote music, poems, plays, and books.', pg=90)],
         starter='Without that learning, she might…',
         look=[dict(point='Maybe writing down her poems or books would have been harder.', pg=90),
               dict(point='Explain how reading and writing might have helped her share her work.', pg=90)],
         talk='Which of her works might have depended most on that learning?'),
    dict(id='deep-judge', level='judge', q='Which Hildegard achievement would you most want to learn more about: her creative works or her new convent?',
         premises=[dict(text='Hildegard wrote music, poems, plays, and books.', pg=90),
                   dict(text='She started a new convent in Bingen.', pg=90)],
         starter='I would choose… because…',
         look=[dict(point='Use a fact about her creative works or her convent.', pg=90),
               dict(point='Give a reason for your choice. Either choice can be supported.', pg=90)],
         talk='What might someone who chose the other answer want to discover?'),
]
lesson = dict(
    meta=dict(pages='86 to 91', standard=2),
    sections=dict(a='How Women Lived', b='Poor Health', c='Convent Leaders',
                  d='Hildegard of Bingen', e='Trade and Learning'),
    panels=panels,
    bq=dict(question='What was it like to be a woman in the Middle Ages?',
            placeholder='Think about work, health, convents, and opportunities to learn.',
            boardTitle='Work, health, and opportunities',
            reasons=[['Hard work', 'Most women were peasants or serfs with much work to do.', 1],
                     ['Poor health', 'Disease and childbirth could be dangerous.', 10],
                     ['Religious life', 'Convents offered a life of prayer and helping others.', 13],
                     ['Remarkable achievements', 'Hildegard created works and started a convent.', 25],
                     ['Limited choices', 'Some women worked in businesses, but universities excluded women.', 30]],
            summary='Most women worked hard and faced poor health. They had fewer career choices than men. Convents, some businesses, and women such as Hildegard show several ways women learned, worked, and helped others.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts. The marked Unit test question keeps the Teacher Guide’s wording and answer.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Every completed sentence comes from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. The sample answers use the Reader’s facts.', items=qa),
    cause=cause, deep=deep, badge=dict(name='Medieval Women Explorer'))
keys = dict(source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q14 printed p. 193/PDF 199, answer c at printed p. 214/PDF 220. AP12.1 printed p. 211/PDF 217, official crossword key printed p. 214/PDF 220. All visually verified; exact resources appended to tg.txt. No timeline card for this chapter.',
            answers={'mc-unit-q14': 2}, vocab=list(vocab), bqPoints=5,
            officialActivities=[dict(id='ap12.1', title='Women in the Middle Ages', type='crossword', scored=False,
                                     reason='The official crossword is preserved as a source record. The page uses a separate, clearly labeled Reader sentence fill-in exercise.',
                                     across={'3':'childbirth','5':'weavers','7':'abbess','8':'visions'},
                                     down={'1':'universities','2':'kitchens','3':'convent','4':'Hildegard','6':'nuns'})])
# Panel 9's face occupies the left-center upper area; keep the Guide bubble to its right.
next(p for p in panels if p['n'] == 9)['bubbles'][0].update(x=53, w=41)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} core Q&A')
