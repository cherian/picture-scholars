import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); from build_lib import Chapter
c = Chapter(__file__, 'ch03-islamic-expansion', '18 to 25', dict(a='From Medina to Mecca Again', b='Muhammad’s Final Years', c='Muhammad’s First Successors', d='Ruling a Growing Empire'))
P = c.panel
NOONE = ' Absolutely no people, no figures, no silhouettes and no shadows of people anywhere.'
ELD = 'exactly five elders of Medina, older men with white or gray beards in plain robes of cream, brown, gray, olive and dark blue with simple head cloths'
P('a', 18, 'a-new-community', 'The Hegira, Muhammad’s flight to Medina, began a new period in the history of Islam. In Medina, Muhammad worked on building a community. He tried hard to convert people to Islam.',
  'The Hegira, Muhammad’s flight to Medina, marked the beginning of a new period in the history of Islam. Muhammad tried hard to convert the citizens of Medina to Islam. He concentrated on building a community among the people of Medina.',
  'Morning in {MEDINA} Exactly six townspeople of different ages, men and women with head coverings, work together in a friendly way: two carry baskets of dates, two mend a mud-brick wall, and two draw water from a well.',
  [('Neighbor', 'We are building a community here in Medina.')], 'People of Medina work together at a wall and a well.', core=True, vocab=['convert'])
P('a', 18, 'the-crier', 'Muhammad gave Islam its own features. Christians and Jews used wooden clappers or rams’ horns to call people to prayer. Muslims had a crier, or muezzin.',
  'Followers of Christianity and Judaism called people to prayer by using wooden clappers or rams’ horns. Muhammad appointed a crier, or muezzin, to call Muslim believers to prayer.',
  'One crier, a man in a plain white robe and head cloth, stands alone on the flat roof of a low mud-brick house in {MEDINA} He is seen from behind and to the side, hands raised beside his head, calling out over the rooftops at dawn.',
  [('Crier', 'Come to prayer!')], 'A crier calls from a rooftop in Medina at dawn.', core=True)
P('a', 20, 'a-month-of-fasting', 'Jewish people fasted on the Day of Atonement, once a year. Muhammad’s followers fasted between sunrise and sunset for the whole month of Ramadan.',
  'Jews fasted on the Day of Atonement, which came once a year. Muhammad’s followers fasted between sunrise and sunset during the entire month of Ramadan, the ninth month of the Islamic calendar.',
  'A still scene inside a simple mud-brick home: a full bowl of dates, a round flat loaf of bread and a clay water jug sit untouched on a low wooden table beside a small window, with the late afternoon sun still above the horizon outside.' + NOONE,
  [('Follower', 'The sun is still up, so we wait to eat.')], 'Dates, bread, and water sit untouched by a window in the late afternoon.')
P('a', 20, 'turning-toward-mecca', 'At first, Muslims prayed toward Jerusalem, as Jewish people did. Then Muhammad told them to pray toward the Kaaba in Mecca.',
  'Jews prayed toward Jerusalem, their holy city. Muslims also first prayed toward Jerusalem until Muhammad instructed them to pray toward the Kaaba in Mecca.',
  'Seen from directly behind, exactly seven men in plain robes with covered heads stand in one straight row, shoulder to shoulder, in a simple open prayer place with a palm-leaf roof held up by palm trunks. They all face a plain mud-brick wall. Nobody stands in front of the row.',
  [('Follower', 'Now we turn toward Mecca to pray.')], 'A row of worshippers stands under a palm-leaf roof, facing the same way.', core=True)
P('a', 20, 'a-holy-day', 'Each religion had its own holy day of the week. Jewish people set aside Saturday. Christians chose Sunday. Muslims chose Friday.',
  'Jews set aside Saturday as their holy day of the week. Christians chose Sunday. Muslims chose Friday.',
  'On a quiet street of {MEDINA} exactly three neighbors, all men in similar plain robes and head cloths in tan, blue and gray, stand talking together in a calm and friendly way beside a date palm.',
  [('Neighbor', 'Our holy day is Friday.')], 'Three neighbors talk together on a street in Medina.')
P('a', '20-21', 'conflict-in-medina', 'Most Jewish people in Medina kept their own religion. Conflicts grew between them and Muhammad’s followers. In the end, the Jewish people of Medina were driven out, killed, or enslaved. You may find this part of the story sad.',
  'Muhammad converted some of the people of Medina to Islam, though generally most Jewish people there resisted and continued to follow their own religion. Then conflicts appeared between the Jews of Medina and the followers of Muhammad. Eventually, the Jewish people of Medina were either driven out, killed, or enslaved.',
  'A silent, empty street of low mud-brick houses at dusk under a gray sky. One wooden door hangs open, and a single clay jar and a folded blanket have been left behind on the step.' + NOONE + ' No damage, no fire, no weapons.',
  [('Storyteller', 'These homes are empty now.')], 'An empty street with an open door and a blanket left on the step.')
P('a', 21, 'return-to-mecca', 'The merchants of Mecca were not pleased that Islam was spreading. Meccans attacked Medina several times but were turned back. In 630, Muhammad entered Mecca with a large force. Few Meccans fought him.',
  'The merchants of Mecca, however, were not pleased. Meccans launched several attacks on Medina but were turned back. Finally, in 630, backed by a large force, Muhammad entered Mecca. Few Meccans fought against him.',
  'Inside {MECCA} exactly five townspeople, men and women with head coverings, stand quietly in their doorways with empty hands, looking with surprise along an empty street toward the hills. No soldiers, no army, no riders and no weapons are in the picture.',
  [('A woman of Mecca', 'They are here. Almost nobody is fighting!')], 'People of Mecca stand in their doorways and look down an empty street.', core=True)
P('a', 21, 'the-center-of-islam', 'Muhammad destroyed the statues of the many gods in the Kaaba. He made it a holy place for Islam’s God alone. Mecca was now the center of Islam.',
  'Muhammad destroyed the statues or idols of the many gods in the Kaaba. He restored the Kaaba into a holy place dedicated to Islam’s God alone. Mecca was now the center of Islam.',
  'A calm early morning view of one large plain cube-shaped building of rough gray stone, with no cloth, bands or decoration, standing alone in an open sandy court with low mud-brick houses and rocky hills beyond. A small pile of broken stone rubble lies to one side.' + NOONE,
  [('Storyteller', 'Now the Kaaba is for God alone.')], 'The Kaaba stands in a quiet court with a pile of broken stone beside it.', core=True)
P('b', 21, 'islam-keeps-spreading', 'Muhammad lived two more years. Islam kept spreading across the Arabian Peninsula. Muslim warriors helped spread it by conquering nearby communities.',
  'Muhammad lived two more years after his return to Mecca. During this time, Islam continued to spread throughout the Arabian Peninsula. Muslim warriors helped spread Islam by conquering neighboring communities.',
  'Seen from far away, a long line of many early Arabian riders on camels and horses crosses a wide golden desert plain below rocky hills. The riders are tiny and no face can be seen. Spears are held upright. No fighting.',
  [('Storyteller', 'Islam is spreading across Arabia.')], 'A long line of riders crosses a wide desert plain.', core=True)
P('b', 21, 'a-single-book', 'Muslims believe Muhammad received revelations from Allah. After his death, they were collected in a single book, the Koran. Muslims believe it is the final word of God.',
  'Muslims believe Muhammad continued to receive revelations from Allah during this time. After his death the revelations were collected in a single book, the Koran. Muslims believe the Koran is the final word of God.',
  'One thick closed book with a completely plain dark brown leather cover rests on a low carved wooden stand, lit by a small clay oil lamp, in a simple quiet room with bare cream walls.' + NOONE,
  [('Storyteller', 'The revelations were collected in one book.')], 'A closed leather book rests on a wooden stand beside an oil lamp.', core=True, vocab=['revelation'])
P('b', 21, 'a-sad-day', 'Some followers thought Muhammad would live forever. But in 632, he became ill and died.',
  'Some of his followers thought Muhammad would live forever, but in 632 he became ill. The man known as God’s messenger died.',
  'At sunset in {MEDINA} exactly five sorrowful townspeople, men and women with head coverings, sit or stand close together outside under the date palms, heads bowed, comforting one another. No body, no grave and no funeral.',
  [('Follower', 'God’s messenger has died.')], 'Sad townspeople comfort one another under the palms at sunset.')
P('c', 23, 'who-will-lead', 'Muhammad seems to have left no instructions for choosing a new leader. People disagreed about who should lead. The leaders who came after him were called caliphs.',
  'When Muhammad died, he appears to have left no instructions for choosing a successor. But Muhammad’s death caused conflict over who was the rightful leader of the Islamic community. Muhammad’s successors were called caliphs (kay-lihfs).',
  'Inside a plain mud-brick room in Medina, ' + ELD + ', sit in a circle on woven mats and talk seriously together. Two of them gesture as they disagree. No weapons.',
  [('Elder', 'Who should lead us now?')], 'Five elders sit in a circle and talk seriously.', core=True, vocab=['caliph'])
P('c', 23, 'the-first-caliph', 'Two men stood ready: Ali, Muhammad’s cousin, and Abu Bakr, one of his closest friends. The elders of Medina chose Abu Bakr. Umar was the second caliph. Ali was passed over both times.',
  'The important elders of Medina chose Abu Bakr. But Abu Bakr, the first caliph, lived for only two more years. The second Caliph was Umar, another close companion of Muhammad’s. Once again, Ali was overlooked.',
  'Outside a mud-brick house in {MEDINA} ' + ELD + ', stand together. One elder speaks to exactly four listening townspeople, two men and two women with head coverings, who are seen from behind.',
  [('Elder', 'We have chosen Abu Bakr.')], 'Elders share their news with people outside a house in Medina.', core=True)
P('c', 23, 'two-branches', 'The conflict did not go away. A civil war created two branches of Islam. The Shiite are the followers of Ali. The other branch is the Sunni.',
  'Within twenty-four years of Muhammad’s death, there was a civil war that created the two branches of Islam—the Shiite, who are the followers of Ali, and the Sunni.',
  'One sandy desert track splits into exactly two separate tracks that curve away to the left and to the right between low hills in soft evening light.' + NOONE + ' No signs, no animals and no buildings.',
  [('Storyteller', 'One path became two.')], 'A desert track splits into two paths.', core=True)
P('c', '23-24', 'wind-and-sand', 'In a battle for the city of Damascus, the Muslim warriors faced a much larger army. Then a strong wind blew from behind them. It blew dust and sand at the enemy, who could not see.',
  'a strong wind blew in from behind the Muslim troops, swirling dust and sand and blinding the enemy forces. The Muslim warriors were able to win an important victory.',
  'On a hot desert plain, a huge swirling wall of golden dust and sand blows from left to right. On the left, seen from behind, a group of early Arabian warriors with plain round shields and head cloths stand ready with the desert at their backs. On the right, distant soldiers are dim shapes shielding their eyes inside the dust. The two groups are far apart and nobody is fighting.',
  [('Warrior', 'The wind is on our side!')], 'A great cloud of sand blows past the warriors toward a distant army.', core=True)
P('c', 24, 'damascus', 'The great ancient Syrian city of Damascus now belonged to the Muslims. It became the capital of an Islamic empire.',
  'The great ancient Syrian city of Damascus was theirs. Damascus became the capital of an Islamic empire.',
  'A wide golden-hour view of {DAMASCUS} Green gardens and a small river lie in front of the walls.' + NOONE,
  [('Storyteller', 'Damascus is now a capital city.')], 'The walled city of Damascus beside green gardens.')
P('d', '24-25', 'spread-of-islam-map', 'Look how far Muslim rule spread within one hundred years of Muhammad’s death! It reached the borders of India and China in the east and Spain in the west.',
  'Within one hundred years after the death of the Prophet Muhammad, Muslim rule had spread from the Arabian Peninsula to the borders of India and China in the east. It spread through North Africa and into Spain in the west.', None,
  [('Map guide', 'Start at Mecca. Then look east and west.')], 'A map with the lands under Muslim rule by 750 shaded, from Spain to the borders of India.', map='spread', core=True)
c.panels[-1]['img'] = '17-spread-of-islam-map.svg'
P('d', '24-25', 'a-slow-change', 'The caliphs ruled a huge area. Most conquered people did not become Muslims right away. It took hundreds of years, but over time most did convert.',
  'Although Muslim caliphs ruled this vast territory, most conquered people did not immediately convert to Islam. This took hundreds of years. However, over time most conquered people did convert.',
  'In the shady courtyard of a medieval Syrian home, exactly three people of one family sit together: an old grandmother with a head covering, a grown woman with a head covering, and a small girl, listening to the grandmother tell a story.',
  [('Grandmother', 'Big changes can take a very long time.')], 'A grandmother tells a story to her daughter and granddaughter.')
P('d', 25, 'running-an-empire', 'The caliphs had to organize and govern their growing empire. They used their armed forces to control it. They collected taxes and made Arabic the official language of the government.',
  'The caliphs worked to organize and govern their growing empire. They used their powerful armed forces to control that empire. They collected taxes. They made Arabic the official language of the government.',
  'In a plain arched government room in medieval Damascus, exactly three people: one seated official in a green robe and turban counts small plain coins on a low table, while two townsmen in brown and blue robes wait their turn. A closed wooden box sits on the table. No paper, books or writing.',
  [('Official', 'Next, please. I am collecting the taxes.')], 'An official counts coins on a table while two men wait.', core=True)
P('d', 25, 'people-of-the-book', 'Jews and Christians also worshipped one God. The caliphs called them “People of the Book.” They had more rights than other non-Muslims. They paid a tax, but they did not have to serve in the army.',
  'Jews and Christians were known as “People of the Book.” Muslims believed that Jews and Christians worshipped the same God as Muslims. As “People of the Book,” Jews and Christians had more rights and privileges than other non-Muslims, although they did pay a tax.',
  'At a busy but peaceful medieval Damascus market under a plain cloth awning, exactly four adults, two men and two women in similar plain robes with covered heads, talk and trade fruit, bread and cloth with one another.',
  [('Neighbor', 'We pay a tax, but we need not join the army.')], 'Neighbors talk and trade at a market in Damascus.', core=True)

Q = c.quiz
Q('mc-1', 1, 'What did Muhammad concentrate on in Medina?', ['Digging gold mines', 'Building a community', 'Sailing to Spain', 'Writing laws for Rome'], 1, 'He concentrated on building a community among the people of Medina. (p. 18)', 'He concentrated on building a community among the people of Medina.')
Q('mc-2', 2, 'How did Muhammad have Muslims called to prayer?', ['With a ram’s horn', 'With wooden clappers', 'With a large drum', 'By a crier, or muezzin'], 3, 'Muhammad appointed a crier, or muezzin. (p. 18)', 'Muhammad appointed a crier, or muezzin, to call Muslim believers to prayer.')
Q('mc-3', 5, 'Which day did Muslims choose as their holy day?', ['Friday', 'Saturday', 'Sunday', 'Monday'], 0, 'Muslims chose Friday. Jews set aside Saturday, and Christians chose Sunday. (p. 20)', 'Muslims chose Friday.')
Q('mc-4', 8, 'What did Muhammad do to the statues in the Kaaba?', ['He sold them', 'He moved them to Medina', 'He destroyed them', 'He painted them'], 2, 'He destroyed the statues of the many gods. The Kaaba became a holy place for Islam’s God alone. (p. 21)', 'Muhammad destroyed the statues or idols of the many gods in the Kaaba.')
Q('mc-5', 9, 'How long did Muhammad live after his return to Mecca?', ['Two more years', 'Ten more years', 'One more month', 'Forty more years'], 0, 'He lived two more years after his return to Mecca. (p. 21)', 'Muhammad lived two more years after his return to Mecca.')
Q('mc-6', 10, 'What was collected in the Koran?', ['The taxes of the empire', 'The maps of Arabia', 'The songs of the traders', 'The revelations'], 3, 'After Muhammad’s death, the revelations were collected in a single book, the Koran. (p. 21)', 'After his death the revelations were collected in a single book, the Koran.')
Q('mc-7', 13, 'Whom did the elders of Medina choose?', ['Ali', 'Umar', 'Abu Bakr', 'Khalid'], 2, 'The elders chose Abu Bakr, who became the first caliph. (p. 23)', 'The important elders of Medina chose Abu Bakr.')
Q('mc-8', 14, 'Who are the Shiite?', ['The merchants of Mecca', 'The followers of Ali', 'The soldiers of Rome', 'The elders of Damascus'], 1, 'The Shiite are the followers of Ali. The other branch is the Sunni. (p. 23)')
Q('mc-9', 15, 'What helped the Muslim warriors win the battle for Damascus?', ['A strong wind', 'A deep river', 'A heavy snow', 'A dark night'], 0, 'A strong wind blew dust and sand, blinding the enemy forces. (pp. 23–24)', 'a strong wind blew in from behind the Muslim troops, swirling dust and sand and blinding the enemy forces.')
Q('mc-10', 17, 'How far west had Muslim rule spread?', ['To India', 'To China', 'To Persia', 'Into Spain'], 3, 'It spread through North Africa and into Spain in the west. (p. 24)', 'It spread through North Africa and into Spain in the west.')
Q('mc-11', 19, 'Which language became the official language of the government?', ['Greek', 'Arabic', 'Latin', 'Persian'], 1, 'The caliphs made Arabic the official language. (p. 25)', 'They made Arabic the official language of the government.')
Q('mc-12', 20, 'Who were known as “People of the Book”?', ['Traders and sailors', 'Warriors and elders', 'Jews and Christians', 'Scholars and teachers'], 2, 'Jews and Christians were known as “People of the Book.” (p. 25)', 'Jews and Christians were known as “People of the Book.”')
Q('mc-13', 18, 'How long did it take for most conquered people to convert?', ['A few weeks', 'Hundreds of years', 'One summer', 'Two years'], 1, 'Most conquered people did convert over time, but it took hundreds of years. (pp. 24–25)', 'This took hundreds of years.')
Q('mc-unit-q8', 12, 'Muhammad’s successors were called', ['prophets.', 'kings.', 'emperors.', 'caliphs.'], 3, 'Muhammad’s successors were called caliphs. (p. 23)', unit=True)
BANK = ['to change from one belief or religion to another', 'a high tower on a mosque, from which Muslims may be called to prayer', 'related to religion; holy', 'to think quietly or carefully about something',
        'a religious official who calls Muslims to prayer', 'a place of worship for Muslims', 'a journey undertaken for a religious purpose', 'a person who does not accept or follow the ideas of a particular religion', 'someone chosen by God to bring a message to people']
Q('mc-unit-q17', 1, 'Match the word to its meaning: convert', BANK, 0, 'Muhammad tried hard to convert the citizens of Medina to Islam. (p. 18)', unit=True)

F = c.fib
F(3, 'Ramadan is the ninth month of the Islamic calendar.', True, 'Muhammad’s followers fasted during the entire month. (p. 20)', 'Muhammad’s followers fasted between sunrise and sunset during the entire month of Ramadan, the ninth month of the Islamic calendar.')
F(4, 'Muslims first prayed toward Damascus.', False, 'They first prayed toward Jerusalem. Then Muhammad instructed them to pray toward the Kaaba in Mecca. (p. 20)', 'Muslims also first prayed toward Jerusalem until Muhammad instructed them to pray toward the Kaaba in Mecca.')
F(7, 'Muhammad entered Mecca with a large force in 630.', True, 'Few Meccans fought against him. (p. 21)', 'Finally, in 630, backed by a large force, Muhammad entered Mecca.')
F(11, 'Muhammad died in 750.', False, 'He became ill and died in 632. (p. 21)', 'Some of his followers thought Muhammad would live forever, but in 632 he became ill. The man known as God’s messenger died.')
F(13, 'The second caliph was Umar.', True, 'Umar was another close companion of Muhammad’s. (p. 23)', 'The second Caliph was Umar, another close companion of Muhammad’s.')
F(16, 'Damascus is an ancient city in Spain.', False, 'Damascus is an ancient Syrian city. (p. 24)', 'The great ancient Syrian city of Damascus was theirs.')
F(19, 'The caliphs collected taxes.', True, 'Taxes were part of how they governed the empire. (p. 25)', 'They collected taxes.')
F(20, '“People of the Book” paid no tax.', False, 'They did pay a tax. It released them from having to serve in the army. (p. 25)', 'This tax, according to Islamic law, provided them with protection and released them from having to serve in the army.')

c.bank('Book words 1', ['river'], [(18, 'He concentrated on building a ___ among the people of Medina.', 'community'), (21, 'Few ___ fought against him.', 'Meccans'), (21, 'Mecca was now the ___ of Islam.', 'center'), (21, 'Muslims believe the Koran is the ___ word of God.', 'final')])
c.bank('Book words 2', ['bridge'], [(23, 'The important ___ of Medina chose Abu Bakr.', 'elders'), (24, 'The great ancient Syrian ___ of Damascus was theirs.', 'city'), (25, 'They collected ___.', 'taxes'), (25, 'They made Arabic the official ___ of the government.', 'language')])

A = c.ask
A(1, 'What are some of the religious practices of Islam that you just read about?', 'A muezzin calls followers to prayer. Muslims fast during the month of Ramadan. Muslims pray facing Mecca. Friday is the holy day of the week.', [('The call to prayer and the fast.', '18-20'), ('Facing Mecca, and the holy day.', 20)], core=True)
A(2, 'How did Mecca become the center of Islam?', 'Meccans launched several attacks on Medina but were turned back. In 630, Muhammad entered Mecca with a large force. He destroyed the idols in the Kaaba and dedicated the shrine to God alone. Mecca was now the center of Islam.',
  [('The attacks and the return to Mecca.', 21), ('The idols and the Kaaba.', 21)], core=True, src='sample', ev=[(21, 'Meccans launched several attacks on Medina but were turned back. Finally, in 630, backed by a large force, Muhammad entered Mecca.'), (21, 'He restored the Kaaba into a holy place dedicated to Islam’s God alone. Mecca was now the center of Islam.')])
A(3, 'What is the Koran?', 'It is the holy book of Islam, a collection of revelations to Muhammad. Muslims believe the Koran is the final word of God and therefore has no errors.', [('What was collected in it.', 21), ('What Muslims believe about it.', 21)])
A(4, 'Who were the caliphs?', 'They were the successors to Muhammad and the rulers of the Muslim world.', [('They came after Muhammad.', 23), ('They ruled a growing empire.', '24-25')])
A(5, 'How did the two branches of Islam that continue to exist today, the Shiite and the Sunni, come about?', 'Muhammad’s death caused conflict over who was the rightful leader. The elders of Medina chose Abu Bakr, and the second caliph was Umar. Ali was overlooked. A civil war then created the two branches: the Shiite, who are the followers of Ali, and the Sunni.',
  [('The conflict over the rightful leader.', 23), ('The civil war and the two branches.', 23)], core=True, src='sample', ev=[(23, 'But Muhammad’s death caused conflict over who was the rightful leader of the Islamic community.'), (23, 'The important elders of Medina chose Abu Bakr.'), (23, 'Once again, Ali was overlooked. Within twenty-four years of Muhammad’s death, there was a civil war that created the two branches of Islam—the Shiite, who are the followers of Ali, and the Sunni.')])
A(6, 'How did Islam spread throughout the Middle East, Europe, and Asia?', 'Islam spread through the leadership of the caliphs and through military battles fought by Islamic warriors.', [('What the caliphs did.', 23), ('The battles, such as the one for Damascus.', '23-24')], core=True)

T = c.think
T('why', 'Why did people disagree after Muhammad died?', [('When Muhammad died, he appears to have left no instructions for choosing a successor.', 23), ('But Muhammad’s death caused conflict over who was the rightful leader of the Islamic community.', 23)],
  'People disagreed because...', [('He appears to have left no instructions.', 23), ('People did not agree on the rightful leader.', 23)], 'How does your class or family choose a leader?')
T('compare', 'How were Muslim practices like Jewish practices, and how were they different?', [('Jews fasted on the Day of Atonement, which came once a year.', 20), ('Muhammad’s followers fasted between sunrise and sunset during the entire month of Ramadan.', 20)],
  'Both groups... But Muslims...', [('Both groups fasted.', 20), ('They fasted at different times and had different holy days.', 20)], 'What is something your family shares with other families but does in its own way?')
T('whatif', 'What might have happened at Damascus if the wind had blown the other way?', [('A much larger army outnumbered the Muslim warriors.', 23), ('A strong wind blew in from behind the Muslim troops, swirling dust and sand and blinding the enemy forces.', '23-24')],
  'If the wind had changed, the Muslim warriors might...', [('Maybe the sand would blind the Muslim warriors.', 24), ('Maybe the larger army would win.', 23)], 'How much do you think luck matters?')
T('judge', 'What helped the caliphs more: winning battles or organizing the empire?', [('The first four caliphs conquered land throughout Syria, Egypt, North Africa, and Persia.', 23), ('The caliphs worked to organize and govern their growing empire.', 25)],
  'I think... helped more because...', [('Use a fact about conquered land.', 23), ('Use a fact about taxes or language. Either opinion can work.', 25)], 'What is hard about being in charge of a big group?')

c.extra = dict(
 bq=dict(question='Why was the flight to Medina the start of a new period in the history of Islam?', placeholder='Think about what happened in Medina, in Mecca, and after Muhammad died.', boardTitle='Why Medina was a new beginning',
  reasons=[['A new community', 'In Medina, Muhammad built a community and gave Islam its own features.', 1], ['Back to Mecca', 'In 630, he returned, and Mecca became the center of Islam.', 8], ['Islam spread far', 'After Muhammad died, Muslim rule spread east and west under the caliphs.', 17]],
  summary='In Medina, Muhammad built a community, and Islam got its own features. Then he returned to Mecca and made it the center of Islam. After his death, the caliphs spread Muslim rule to many other lands.'),
 order=dict(title='Put the story of expansion in order', prompt='Use the years in the book.', steps=[
  dict(id='o1', text='Muhammad enters Mecca with a large force.', year=630, yearText='630', evidence='Finally, in 630, backed by a large force, Muhammad entered Mecca.'),
  dict(id='o2', text='Muhammad becomes ill and dies.', year=632, yearText='632', evidence='Some of his followers thought Muhammad would live forever, but in 632 he became ill.'),
  dict(id='o3', text='Islam has spread across the shaded lands on the map.', year=750, yearText='750', evidence='This map shows how far Islam spread from the time of Muhammad’s death in 632 to 750 CE.'),
  dict(id='o4', text='Muslim armies conquer Constantinople.', year=1453, yearText='1453', evidence='Muslim armies also advanced as far as Constantinople, the capital of the Byzantine Empire, conquering it in 1453.')]),
 cause=[dict(id='c1', cause='Muhammad’s death', effect='Conflict over who was the rightful leader of the community', evidence='But Muhammad’s death caused conflict over who was the rightful leader of the Islamic community.'),
  dict(id='c2', cause='A strong wind blew in from behind the Muslim troops.', effect='Dust and sand were blinding the enemy forces.', evidence='a strong wind blew in from behind the Muslim troops, swirling dust and sand and blinding the enemy forces.'),
  dict(id='c3', cause='There was a civil war.', effect='The two branches of Islam, the Shiite and the Sunni, were created.', evidence='Within twenty-four years of Muhammad’s death, there was a civil war that created the two branches of Islam—the Shiite, who are the followers of Ali, and the Sunni.')],
 comicSays=dict(panels=[2, 11, 12, 15, 18, 19], alias={}),
 timeline=[dict(year='632–750', text='Between 632 CE and 750 CE, Islam spread to the borders of India and China in the east, through northern Africa, and into Spain.')])
c.write([('convert', 'convert', 'to change from one belief or religion to another'), ('revelation', 'revelation', 'something that is made known to humans by God'), ('caliph', 'caliph', 'a successor of Muhammad; the leader of Islam')],
 'Islamic Expansion Explorer', 'These questions come from the Teacher Guide. The answers come from the guide or from the book. Say yours first, then compare.', 'Two questions are from the unit test. The practice questions were written for this comic from the book.')
