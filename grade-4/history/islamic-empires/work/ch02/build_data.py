import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); from build_lib import Chapter
c = Chapter(__file__, 'ch02-muhammad', '12 to 17', dict(a='Who Was the Prophet?', b='Muhammad: The Prophet', c='A Narrow Escape: The Hegira'))
P = c.panel
NOONE = ' Absolutely no people, no figures, no silhouettes, no shadows of people and no hands anywhere.'
LEAD = 'exactly four older Arabian clan leaders with gray or dark beards, in plain robes of four different colors (brown, dark blue, rust red and olive green) and simple head cloths'
COURT = 'the sandy court beside {KAABA}'
P('a', 12, 'mecca-long-ago', 'Our story begins in Mecca, a city in Arabia, more than 1,400 years ago. Muhammad was born there in about 570 CE.',
  'Muhammad was born in the Arabian city of Mecca more than 1,400 years ago, in about 570 CE.',
  'A wide view at sunrise over {MECCA}' + NOONE, [('Storyteller', 'This is Mecca, more than 1,400 years ago.')], 'The small desert town of Mecca at sunrise.', core=True)
P('a', 12, 'raised-by-his-uncle', 'Muhammad’s father died shortly before he was born. In Arabian tribal society, that made him an orphan. His uncle raised him.',
  'Muhammad’s father died shortly before he was born. According to Arabian tribal society, when a father dies, a child becomes an orphan, and so Muhammad became an orphan. He was raised by his uncle.',
  'The quiet front of one low mud-brick house in an early Arabian desert town in warm evening light. The plain wooden door stands half open, a small clay oil lamp glows on the step, and a folded blanket lies on a low bench.' + NOONE,
  [('Storyteller', 'His uncle gave him a home.')], 'A lamp glows on the step of a small mud-brick house.')
P('a', 12, 'a-respected-trader', 'Muhammad grew up to be a trader. A trader buys and sells things. The people in his community respected him.',
  'Muhammad grew up to become a well-respected trader in his community.',
  'Exactly three camels rest on the sand beside neat piles of trade goods: rolled plain cloth, leather bags, clay jars and baskets of dates. Low mud-brick houses behind them.' + NOONE,
  [('Storyteller', 'He became a trader people respected.')], 'Three camels rest beside cloth, jars, and baskets ready for trade.', core=True)
P('a', 14, 'the-flood', 'Muslims tell a story to show why people respected Muhammad. One year, a flood badly damaged the Kaaba, the holy shrine in Mecca.',
  'Muslims tell a story about Muhammad to show why people respected him. One year, floodwaters badly damaged the Kaaba.',
  'Muddy brown floodwater swirls around the base of one large plain cube-shaped building of rough gray stone, with no cloth, no bands and no decoration, in a rocky desert valley under dark rain clouds. One lower corner of its wall is cracked.' + NOONE,
  [('Storyteller', 'The floodwater has reached the Kaaba!')], 'Brown floodwater swirls around the Kaaba under dark clouds.', core=True)
P('a', 14, 'the-loose-stone', 'The Kaaba holds a sacred black stone. The flood knocked the stone loose from its special place in the wall.',
  'The Kaaba is a holy shrine in Mecca that houses a sacred black stone. The flood knocked the stone loose from its special place in one of the Kaaba’s walls.',
  'Close view of one smooth, rounded black stone about the size of a melon lying on wet sand at the foot of a rough gray stone wall. In the wall just above it is an empty hollow where the stone used to sit. Small puddles shine nearby.' + NOONE,
  [('Storyteller', 'The sacred stone has come loose.')], 'A smooth black stone lies on wet sand below an empty hollow in the wall.', core=True, vocab=['sacred'])
P('a', 14, 'the-clans-argue', 'Many clans, or groups of families, lived in Mecca. Each clan wanted the honor of putting the stone back. They argued and argued.',
  'At that time there were many groups of families, called clans, living in Mecca. These clans argued over which one would have the privilege of replacing the stone.',
  'In front of a rough gray stone wall with a small empty hollow in it, ' + LEAD + ' argue with one another, gesturing with open hands. One smooth black stone lies on the sand between them. No weapons and no pushing.',
  [('Clan leader', 'Our clan should put the stone back!')], 'Four clan leaders argue around the black stone on the sand.', core=True, vocab=['clan'])
P('a', 14, 'who-will-decide', 'The clans could not agree. So they made a plan. The next man to enter the courtyard would decide for them. That man was Muhammad.',
  'They could not agree. They decided that the next man who entered the courtyard would decide. Muhammad was the next man to enter.',
  'Seen from behind, ' + LEAD + ' stand together in a sandy courtyard, looking toward a plain open gateway in a low mud-brick wall. The gateway is completely empty, with only bright sunlight and bare ground beyond it. Nobody is in or near the gateway.',
  [('Clan leader', 'The next man to come in will decide.')], 'The four leaders watch an empty gateway and wait.')
P('a', 14, 'the-stone-on-the-cloak', 'Muhammad found a unique, or one-of-a-kind, answer. He spread his cloak on the ground and placed the sacred stone in the middle.',
  'He found a unique solution. He took off his cloak and spread it on the ground. He placed the sacred stone in the middle of it.',
  'Still life, seen from straight above like a photograph of an object: one smooth, rounded black stone resting on cream-colored woven wool cloth. The folds of the cloth fill almost the whole picture, with only a little bare sand showing at the corners. Nothing else is in the picture.' + NOONE,
  [('Storyteller', 'Look! The stone is in the middle of the cloak.')], 'The black stone rests in the middle of a cloak spread on the sand.', core=True)
P('a', '14-15', 'lifting-together', 'Then every clan leader could help. They held the ends of the cloak and carefully lifted the stone together.',
  'Carefully, they lifted the stone to its place in the wall.',
  'In front of a rough gray stone wall with a small empty hollow at chest height, ' + LEAD + ' stand around a large plain cream-colored wool cloak. Each leader grips one corner with both hands, and together they lift the cloak, which holds one smooth black stone in its middle. Nobody else is present.',
  [('Clan leader', 'All together now. Lift!')], 'Four clan leaders each hold a corner of the cloak and lift the stone together.', core=True)
P('a', 15, 'back-in-its-place', 'Muhammad gently slid the stone into its place. The clan leaders praised him. He had solved a difficult problem.',
  'Finally, Muhammad gently slid the stone into its place. The clan leaders praised him for his solution to a difficult problem.',
  'In front of a rough gray stone wall, ' + LEAD + ' smile and nod to one another with relief. Behind them, one smooth black stone sits neatly in its hollow in the wall. A plain cream cloak lies folded on the sand. Nobody else is present.',
  [('Clan leader', 'What a good solution! Every clan helped.')], 'The clan leaders smile beside the stone, which is back in the wall.')
P('b', 15, 'a-quiet-place', 'Muhammad often went off by himself to think about life. In 610, while he was meditating, he had a vision. He believed the angel Gabriel told him he was to be God’s messenger.',
  'Often he would go off by himself to reflect on life and how it should be lived. In 610, while meditating, Muhammad had a vision. He believed the angel Gabriel, a messenger from God, appeared to him. Gabriel told him he was to be God’s messenger.',
  'A peaceful, empty rocky desert hilltop at night beneath a wide sky full of stars, with a gentle golden glow spreading softly along the horizon. The glow has no shape.' + NOONE + ' No angel, no wings, no human-shaped light, no buildings.',
  [('Storyteller', 'He often came to quiet places to think.')], 'A quiet, empty desert hilltop under a sky full of stars.', core=True, vocab=['meditate'])
P('b', 15, 'kind-words-at-home', 'At first, he was confused and frightened. His wife, some family members, and friends reassured him. They told him he was meant to be a prophet.',
  'At first, he was confused and frightened. His wife, some family members, and friends reassured him. They told him he was meant to be a prophet who spoke on behalf of God.',
  'Night in {MECCA} One small house has warm yellow lamplight shining from its open doorway and little window, while the other houses are dark.' + NOONE,
  [('Storyteller', 'His family and friends gave him courage.')], 'Warm light shines from one small house at night.')
P('b', 15, 'equal-in-gods-eyes', 'In 613, after a second vision, Muhammad began sharing the messages. He said there was only one God, Allah. He taught that all believers were equal in God’s eyes.',
  'In 613, after a second vision, Muhammad began sharing the messages he received. He said that there was only one God, Allah. Muhammad also taught that all believers were equal in God’s eyes.',
  'Exactly five early Arabian people stand side by side as equals on a sandy street, all facing the viewer with calm, hopeful faces: a wealthy merchant in a fine plain blue robe, a shepherd in rough brown wool, an old woman in a gray robe and head covering, a young woman in a plain green robe and head covering, and a laborer in a patched tan tunic. Nobody is in front of them and nobody leads them.',
  [('Follower', 'Rich or poor, we are equal in God’s eyes.')], 'Five people, rich and poor, stand side by side as equals.', core=True)
P('b', 15, 'share-your-wealth', 'Muhammad said the rich must share with the poor. He warned that people would be judged by their actions, not by their wealth.',
  'The rich, he said, must share their wealth with the poor. He warned people that they would be judged by their actions, not by their wealth.',
  'At the door of a mud-brick house, exactly two people: a wealthy woman in a fine plain purple robe and head covering hands a full basket of bread and dates to a thin young mother in a patched brown robe and head covering, who smiles in thanks.',
  [('Follower', 'Please take this. We must share what we have.')], 'A wealthy woman gives a basket of food to a poor mother.', core=True)
P('b', '15-16', 'worried-merchants', 'Many people opposed the messages. Visitors of many faiths spent a lot of money in Mecca. Would they still come if the city worshipped only Allah?',
  'Some people accepted the messages shared by Muhammad, but many opposed them. People of many faiths came to Mecca to worship their gods at the Kaaba. They spent a lot of money in Mecca.',
  'At an open-air market stall in {MECCA} exactly two worried merchants, one stout man in an orange robe and one thin man in a gray robe, both with head cloths, talk together in low voices behind a table of plain cloth, jars and a small pile of coins.',
  [('Merchant', 'What if the visitors stop coming to Mecca?')], 'Two worried merchants talk at their market stall.', core=True)
P('c', 16, 'followers-leave', 'Muhammad worried that his followers were not safe. Two Arab clans invited them to Medina. In July 622, most of his followers left Mecca, but Muhammad stayed behind.',
  'Muhammad and his followers were invited by two Arab clans to move to Medina, a town two hundred or so miles north of Mecca. In July 622, Muhammad arranged to have most of his followers leave Mecca. But Muhammad himself remained in Mecca.',
  'A small group of early Arabian families leaves a desert town at dawn: exactly three women with head coverings, exactly two young boys, and exactly two girls walk beside exactly two camels loaded with plain bundles. No adult men.',
  [('Follower', 'I hope we will be safe in Medina.')], 'Families walk away from town with loaded camels at dawn.', core=True)
P('c', 16, 'hegira-map', 'Find both towns on the map. Medina is about two hundred miles north of Mecca.',
  'Muhammad and his followers were invited by two Arab clans to move to Medina, a town two hundred or so miles north of Mecca.', None,
  [('Map guide', 'Go north from pin 1 to pin 2.')], 'A map with pins for Mecca and Medina on the Arabian Peninsula.', map='hegira')
c.panels[-1]['img'] = '17-hegira-map.svg'
P('c', 17, 'the-secret-road', 'Some people in Mecca planned to kill Muhammad. In September 622, he learned of the plan. He and a trusted friend secretly left and took little-used routes.',
  'Some Meccans were so upset by Muhammad’s teaching that they planned to kill him. In September 622, when he learned of his enemies’ plans, Muhammad and a trusted friend secretly left Mecca. They traveled on little-used routes to Medina.',
  'A narrow, lonely, little-used track winds between dark rocky desert hills under a thin crescent moon. The track is completely empty.' + NOONE + ' No animals and no buildings.',
  [('Storyteller', 'They chose a path that few people used.')], 'An empty, narrow track winds through desert hills at night.', core=True)
P('c', 17, 'welcome-to-medina', 'Many people in Medina welcomed Muhammad. Some of them followed other religions, such as the Jewish people, who followed Judaism.',
  'Many people in Medina welcomed Muhammad, including those who followed other religions, such as the Jewish people who followed Judaism.',
  'At the edge of {MEDINA} a cheerful group of exactly six townspeople, two men, two women with head coverings and two children, stand under tall date palms, smiling straight toward the viewer with hands raised in welcome. Nobody is arriving in the picture.',
  [('Neighbor', 'Welcome to Medina!')], 'Smiling people wave in welcome under the palm trees of Medina.', core=True)
P('c', 17, 'a-new-calendar', 'The escape from Mecca to Medina is called the Hegira. It is so important that the Muslim calendar dates from the year it took place.',
  'The escape of Muhammad and his followers from Mecca to Medina is very important to Muslims. This event is called the Hegira (hih-jye-ruh). The Muslim calendar dates from the year in which the Hegira took place.',
  'A thin bright crescent moon in a deep blue evening sky above the quiet rooftops and date palms of {MEDINA}' + NOONE,
  [('Storyteller', 'The Muslim calendar dates from this year.')], 'A crescent moon shines over the rooftops and palms of Medina.', core=True)

Q = c.quiz
Q('mc-1', 1, 'In which city was Muhammad born?', ['Medina', 'Mecca', 'Cairo', 'Damascus'], 1, 'Muhammad was born in the Arabian city of Mecca. (p. 12)')
Q('mc-2', 2, 'Who raised Muhammad?', ['His father', 'A king', 'His uncle', 'A teacher in Cairo'], 2, 'His father died shortly before he was born, and he was raised by his uncle. (p. 12)', 'He was raised by his uncle.')
Q('mc-3', 6, 'What did the clans argue about?', ['Who would replace the stone', 'Who owned the most camels', 'Where to build a market', 'When to leave for Medina'], 0, 'Each clan wanted the privilege of replacing the stone. (p. 14)', 'These clans argued over which one would have the privilege of replacing the stone.')
Q('mc-4', 8, 'Where did Muhammad place the sacred stone?', ['Inside a clay jar', 'On top of the wall', 'On a camel’s back', 'In the middle of his cloak'], 3, 'He spread his cloak on the ground and placed the stone in the middle of it. (p. 14)', 'He took off his cloak and spread it on the ground. He placed the sacred stone in the middle of it.')
Q('mc-5', 11, 'In what year did Muhammad have his first vision?', ['570', '610', '613', '622'], 1, 'He had a vision in 610, while meditating. (p. 15)', 'In 610, while meditating, Muhammad had a vision.')
Q('mc-6', 13, 'What did Muhammad teach about all believers?', ['They were equal in God’s eyes', 'They should become traders', 'They had to live in Mecca', 'They should worship statues'], 0, 'He taught that all believers were equal in God’s eyes. (p. 15)', 'Muhammad also taught that all believers were equal in God’s eyes.')
Q('mc-7', 14, 'What did Muhammad say the rich must do?', ['Build a larger shrine', 'Move away from Mecca', 'Share their wealth with the poor', 'Pay the clan leaders'], 2, 'He said the rich must share their wealth with the poor. (p. 15)', 'The rich, he said, must share their wealth with the poor.')
Q('mc-8', 16, 'Who invited Muhammad and his followers to Medina?', ['The angel Gabriel', 'His uncle', 'The merchants of Mecca', 'Two Arab clans'], 3, 'Two Arab clans invited them to move to Medina. (p. 16)', 'Muhammad and his followers were invited by two Arab clans to move to Medina, a town two hundred or so miles north of Mecca.')
Q('mc-9', 18, 'Who traveled with Muhammad when he secretly left Mecca?', ['A large army', 'A trusted friend', 'All the clan leaders', 'A group of merchants'], 1, 'Muhammad and a trusted friend secretly left Mecca. (p. 17)', 'In September 622, when he learned of his enemies’ plans, Muhammad and a trusted friend secretly left Mecca.')
Q('mc-10', 20, 'What dates from the year of the Hegira?', ['The Muslim calendar', 'The building of the Kaaba', 'The great flood', 'The market in Mecca'], 0, 'The Muslim calendar dates from the year of the Hegira. (p. 17)', 'The Muslim calendar dates from the year in which the Hegira took place.')
Q('mc-unit-q5', 6, 'A group of families claiming a common ancestor is called a', ['kingdom.', 'clan.', 'dynasty.', 'caravan.'], 1, 'Many clans lived in Mecca. (p. 14)', unit=True)
Q('mc-unit-q6', 12, 'Who is the main prophet of Islam?', ['Ali', 'Muhammad', 'Yusuf', 'Khalid'], 1, 'Muhammad’s family and friends told him he was meant to be a prophet. (p. 15)', unit=True)
Q('mc-unit-q7', 20, 'The Hegira was', ['the city to which Muhammad and his followers moved.', 'Muhammad’s escape to Medina.', 'an extraordinary effort and struggle.', 'the name of the chief clan of Mecca.'], 1, 'The Hegira was the escape from Mecca to Medina. (p. 17)', unit=True)
BANK = ['to change from one belief or religion to another', 'a high tower on a mosque, from which Muslims may be called to prayer', 'related to religion; holy', 'to think quietly or carefully about something',
        'a religious official who calls Muslims to prayer', 'a place of worship for Muslims', 'a journey undertaken for a religious purpose', 'a person who does not accept or follow the ideas of a particular religion', 'someone chosen by God to bring a message to people']
Q('mc-unit-q14', 11, 'Match the word to its meaning: meditate', BANK, 3, 'Muhammad had a vision while meditating. (p. 15)', unit=True)
Q('mc-unit-q18', 5, 'Match the word to its meaning: sacred', BANK, 2, 'The Kaaba is a holy shrine that houses a sacred black stone. (p. 14)', unit=True)

F = c.fib
F(3, 'Muhammad grew up to become a trader.', True, 'He was a well-respected trader. (p. 12)')
F(4, 'A fire badly damaged the Kaaba.', False, 'Floodwaters badly damaged the Kaaba. (p. 14)', 'One year, floodwaters badly damaged the Kaaba.')
F(7, 'Muhammad was the next man to enter the courtyard.', True, 'So Muhammad would decide what to do. (p. 14)', 'Muhammad was the next man to enter.')
F(9, 'One clan leader lifted the stone by himself.', False, 'The clan leaders lifted the stone together. (p. 15)', 'Carefully, they lifted the stone to its place in the wall.')
F(11, 'Muhammad believed the angel Gabriel appeared to him.', True, 'Gabriel told him he was to be God’s messenger. (p. 15)', 'He believed the angel Gabriel, a messenger from God, appeared to him.')
F(14, 'Muhammad warned that people would be judged by their wealth.', False, 'He said they would be judged by their actions. (p. 15)', 'He warned people that they would be judged by their actions, not by their wealth.')
F(16, 'Medina is north of Mecca.', True, 'It is a town two hundred or so miles north of Mecca. (p. 16)', 'Muhammad and his followers were invited by two Arab clans to move to Medina, a town two hundred or so miles north of Mecca.')
F(16, 'Muhammad left Mecca before most of his followers did.', False, 'Most of his followers left in July 622, but Muhammad remained in Mecca. (p. 16)', 'But Muhammad himself remained in Mecca.')

c.bank('Book words 1', ['teacher'], [(12, 'He was raised by his ___.', 'uncle'), (14, 'One year, ___ badly damaged the Kaaba.', 'floodwaters'), (14, 'He found a ___ solution.', 'unique'), (15, 'Carefully, they lifted the ___ to its place in the wall.', 'stone')])
c.bank('Book words 2', ['garden'], [(15, 'Muhammad was a ___ man.', 'thoughtful'), (15, 'Muhammad also taught that all believers were ___ in God’s eyes.', 'equal'), (17, 'They traveled on little-used ___ to Medina.', 'routes'), (17, 'The Muslim ___ dates from the year in which the Hegira took place.', 'calendar')])

A = c.ask
A(1, 'What is the story that Muslims tell about Muhammad and a problem in the Kaaba? How did Muhammad solve the problem?', 'The problem was that a flood knocked a stone loose from one of the Kaaba’s walls. Since the Kaaba is a holy shrine, every clan wanted the honor of putting the stone back in its proper place. Muhammad solved the problem by having the clans cooperate to replace the stone. He put the stone on top of his cloak and asked all of the clan leaders to lift it together to put it back in the wall.',
  [('The flood, the loose stone, and how the clans argued.', 14), ('The cloak and how the leaders lifted it together.', '14-15')], core=True)
A(2, 'How did the story show that Muhammad possessed the necessary qualities for a good leader?', 'The story shows that Muhammad was thoughtful, creative, and intelligent in coming up with a solution to the problem that did not favor just one clan. He was able to think of a way to get all of the clans to cooperate, so that all were happy.',
  [('A word that describes him, such as thoughtful.', 15), ('How all the clan leaders lifted the stone.', '14-15')])
A(3, 'What were the main points of Muhammad’s message?', 'People should pray to Allah, who was the only God; all believers were equal; the rich should share their wealth with the poor; people would be judged by what they did, not how rich they were.',
  [('One God, and all believers are equal.', 15), ('The rich must share. People are judged by their actions.', 15)], core=True)
A(4, 'Why were some people unhappy with Muhammad’s messages?', 'People of many faiths came to Mecca to worship their gods at the Kaaba, and they spent a lot of money there. Some people were worried that these visitors would not come if the people of Mecca worshipped only Allah.',
  [('Why visitors came to Mecca.', 15), ('The money they spent there.', 15)], core=True, src='sample', ev=[(15, 'People of many faiths came to Mecca to worship their gods at the Kaaba. They spent a lot of money in Mecca.')])
A(5, 'Why did Muhammad leave Mecca?', 'Muhammad’s enemies were plotting to kill him because they did not like what he had to say.', [('What his enemies planned.', 17), ('Why they were upset.', 17)], core=True)
A(6, 'How is the Hegira honored today in the Muslim world?', 'The Muslim calendar dates from the year in which the Hegira took place.', [('What the Hegira was.', 17), ('What the Muslim calendar dates from.', 17)], src='sample', ev=[(17, 'The Muslim calendar dates from the year in which the Hegira took place.')])

T = c.think
T('why', 'Why did the clans need someone else to decide about the stone?', [('These clans argued over which one would have the privilege of replacing the stone.', 14), ('They could not agree.', 14)],
  'The clans needed help because...', [('Each clan wanted the privilege of replacing the stone.', 14), ('They could not agree.', 14)], 'When have you needed someone else to help settle an argument?')
T('compare', 'How did some people of Mecca and many people of Medina treat Muhammad differently?', [('Some Meccans were so upset by Muhammad’s teaching that they planned to kill him.', 17), ('Many people in Medina welcomed Muhammad.', 17)],
  'In Mecca, some people... In Medina, many people...', [('Some Meccans were upset by his teaching.', 17), ('Many people in Medina welcomed him.', 17)], 'What makes a new person feel welcome?')
T('whatif', 'What might have happened if Muhammad had chosen just one clan to replace the stone?', [('These clans argued over which one would have the privilege of replacing the stone.', 14), ('The clan leaders praised him for his solution to a difficult problem.', 15)],
  'If he had chosen one clan, the others might...', [('Maybe the other clans would still argue.', 14), ('Maybe the leaders would not all praise the solution.', 15)], 'How can you solve a problem so that everyone gets to help?')
T('judge', 'Which shows more about Muhammad’s character: the story of the stone or his message about sharing?', [('He found a unique solution.', 14), ('The rich, he said, must share their wealth with the poor.', 15)],
  'I think... shows more because...', [('Use how he solved the problem of the stone.', '14-15'), ('Use what he said about the rich and the poor. Either opinion can work.', 15)], 'What do people’s choices tell you about them?')

c.extra = dict(
 bq=dict(question='What does Muhammad’s decision regarding the replacement of the holy stone reveal about his character?', placeholder='Think about the cloak and who got to help.', boardTitle='What the stone story shows',
  reasons=[['He was thoughtful', 'He thought of a unique solution to a difficult problem.', 8], ['He was fair', 'He let all of the clan leaders lift the stone together.', 9], ['He earned praise', 'The clan leaders praised him for his solution.', 10]],
  summary='The story shows that Muhammad was thoughtful and fair. He found a solution that let every clan help, and the clan leaders praised him for it.'),
 order=dict(title='Put Muhammad’s life in order', prompt='Use the years in the book.', steps=[
  dict(id='o1', text='Muhammad is born in Mecca.', year=570, yearText='about 570', evidence='Muhammad was born in the Arabian city of Mecca more than 1,400 years ago, in about 570 CE.'),
  dict(id='o2', text='He has a vision while meditating.', year=610, yearText='610', evidence='In 610, while meditating, Muhammad had a vision.'),
  dict(id='o3', text='He begins sharing the messages he received.', year=613, yearText='613', evidence='In 613, after a second vision, Muhammad began sharing the messages he received.'),
  dict(id='o4', text='He and a trusted friend secretly leave Mecca.', year=622, yearText='622', evidence='In September 622, when he learned of his enemies’ plans, Muhammad and a trusted friend secretly left Mecca.')]),
 cause=[dict(id='c1', cause='A flood hit the Kaaba.', effect='The sacred stone was knocked loose from its special place.', evidence='The flood knocked the stone loose from its special place in one of the Kaaba’s walls.'),
  dict(id='c2', cause='The clans could not agree.', effect='They let the next man who entered the courtyard decide.', evidence='They could not agree. They decided that the next man who entered the courtyard would decide.'),
  dict(id='c3', cause='Muhammad learned of his enemies’ plans.', effect='He secretly left with a trusted friend.', evidence='In September 622, when he learned of his enemies’ plans, Muhammad and a trusted friend secretly left Mecca.')],
 comicSays=dict(panels=[6, 9, 13, 15, 19], alias={}),
 timeline=[dict(year='622', text='In 622 CE, Muhammad and his followers escaped to Medina (the Hegira).')])
c.write([('sacred', 'sacred', 'related to religion; holy'), ('clan', 'clan', 'a group of families claiming a common ancestor'), ('meditate', 'meditate', 'to think quietly or carefully about something')],
 'Story of the Stone Explorer', 'These questions come from the Teacher Guide. The answers come from the guide or from the book. Say yours first, then compare.', 'Some questions are from the unit test. The practice questions were written for this comic from the book.')
