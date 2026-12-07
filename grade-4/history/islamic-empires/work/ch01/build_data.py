import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); from build_lib import Chapter
c = Chapter(__file__, 'ch01-pillars-of-islam', '2 to 11', dict(a='The Call to Prayer', b='Toward Mecca', c='God’s Messenger', d='The Five Pillars of Islam'))
P = c.panel
P('a', 2, 'climbing-the-tower', 'It is just after noon in Cairo, Egypt, in the year 1082 CE. Khalid ibn Zayd climbs the stairs that circle the outside of a tall tower.',
  'Khalid ibn Zayd climbed the stairs that circled the outside of the tower. It was not an easy climb. The city was Cairo, Egypt, and the year was 1082 CE. There were 175 steps in all, but Khalid no longer thought to count them.',
  '{KHALID} alone climbs the outside staircase winding around a tall sand-colored stone tower under a bright midday sun. Below and beyond him lie the rooftops of {CAIRO}',
  [('Khalid', '175 steps! I do not count them anymore.', 'thought')], 'Khalid climbs the stairs around the outside of a tall tower above Cairo.', core=True)
P('a', 2, 'the-call', 'Khalid reaches the top. He raises his hands beside his head, takes a deep breath, and calls his neighbors to prayer. The tower is a minaret, and Khalid is a muezzin.',
  'When he reached the top step of the tower, he turned and looked down on the courtyard below. Then, he raised his hands beside his head, palms forward, took a deep breath, and called his neighbors to prayer.',
  '{KHALID} alone stands at the top of a plain stone minaret, both hands raised beside his head with palms facing forward, mouth open as he calls out. A courtyard lies far below.',
  [('Khalid', 'Neighbors, come to prayer!')], 'Khalid stands at the top of the minaret with his hands raised beside his head and calls out.', core=True, vocab=['minaret', 'muezzin'])
P('a', 2, 'taking-their-places', 'The worshippers get ready with care. They take off their shoes, cover their heads, and face a small arch cut into the wall.',
  'Before entering the area, worshippers removed their shoes, covered their heads, and carefully took their places facing a small arch cut into the wall.',
  'Inside the covered prayer area of {CAIRO_MOSQUE} Seen from behind, exactly six men in plain robes with covered heads and bare feet stand side by side in one row, facing a small plain empty arch set into the wall ahead. Pairs of simple leather sandals sit on the stone in the foreground.',
  [('A worshipper', 'Shoes off, heads covered. Now we are ready.')], 'Barefoot worshippers with covered heads stand in a row facing a small arch in the wall.')
P('a', 4, 'heads-to-the-ground', 'The worshippers pray in Arabic, “Allahu Akbar,” which means “God is great!” Then they kneel and bow their heads to the ground.',
  'Like Khalid, they raised their hands beside their heads, palms forward, and prayed in Arabic, “Allahu Akbar” (“God is great!”)—Allah being the Arabic word for God. The worshippers then knelt down and bowed their heads to the ground, while praising God for his goodness.',
  'Inside the shaded prayer area of {CAIRO_MOSQUE} Seen from the side, exactly five men in plain robes with covered heads and bare feet kneel in one row on plain reed mats, bowing forward with their foreheads and palms on the ground, all facing the same way.',
  [('The worshippers', 'Allahu Akbar. God is great!')], 'Worshippers kneel in a row and bow their heads to the ground.', core=True)
P('b', 4, 'prayer-anywhere', 'Many Muslims pray in a mosque. But Muslims believe they can pray anywhere. Wherever they are, they face toward Mecca.',
  'Many Muslims pray in a building called a mosque (mahsk). Muslims, however, believe prayer can take place anywhere. When they pray, Muslims face toward Mecca, an important city in Islam.',
  'Exactly two medieval travelers, a man in a plain tan robe and turban and another man in a plain brown robe and turban, kneel side by side in prayer on small plain mats on open desert sand, both facing the same direction. One resting camel sits behind them. No buildings.',
  [('A traveler', 'No mosque is near, but we can still pray.')], 'Two travelers kneel in prayer in the open desert beside a resting camel.', core=True, vocab=['mosque'])
P('b', 4, 'mecca-map', 'Find Mecca on the map. It is on the Arabian Peninsula, in the country we now call Saudi Arabia.',
  'Mecca is located on the Arabian Peninsula in the Middle East in present-day Saudi Arabia.', None,
  [('Map guide', 'Find pin 1. That is Mecca!')], 'A map of the Arabian Peninsula with pins for Mecca and Cairo.', map='mecca')
c.panels[-1]['img'] = '06-mecca-map.svg'
P('b', 4, 'the-kaaba', 'Mecca is the holiest city for Muslims because Muhammad, the prophet of Islam, was born there. The Kaaba is there too. Muslims make a pilgrimage, or hajj, to it.',
  'For Muslims, Mecca is the holiest city because it is the birthplace of Muhammad, the prophet of Islam. It is also the location of an important religious site called the Kaaba where Muslims perform an annual pilgrimage (hajj).',
  'A wide medieval view of {KAABA}. A modest crowd of pilgrims, men and women, all in simple plain white clothing, walks calmly around it, seen small and from a distance. Dry rocky hills behind.',
  [('A pilgrim', 'I have come so far to see the Kaaba.')], 'Pilgrims in white walk around the Kaaba in Mecca.', core=True, vocab=['prophet', 'pilgrimage'])
P('c', 6, 'back-to-school', 'Khalid’s son, Yusuf, goes to a madrasa, or Islamic school. He learns to read Arabic and to live by the Koran, the sacred scripture of Islam.',
  'There his son, Yusuf, could attend a madrasa (ma-dra-sah), or Islamic school. There, Yusuf learned how to read Arabic and how to live according to the Koran, the sacred scripture of Islam.',
  '{YUSUF} walks in through the plain arched doorway of {CAIRO_MADRASA} He carries one closed plain brown leather book against his chest and looks eager. {MADRASA_TEACHER} sits on the mat and welcomes him.',
  [('Yusuf', 'Noon prayers are over. Back to class!')], 'Yusuf walks into his schoolroom carrying a closed book as his teacher welcomes him.', core=True)
P('c', 6, 'peace-be-upon-you', 'The teacher greets the class with a wish for peace. The students answer together.',
  '“Peace be upon you,” the teacher greeted the students. “And on you be peace,” responded the students in one voice.',
  'In {CAIRO_MADRASA} {MADRASA_TEACHER} sits on the left facing exactly four boys who sit together on the right: {YUSUF}, {ALI_STUDENT}, {HASSAN} and {ISHAQ}. The teacher has one open hand raised in greeting. The boys smile and answer.',
  [('The teacher', 'Peace be upon you.'), ('The students', 'And on you be peace.')], 'The teacher greets four boys sitting on a mat in the schoolroom.')
P('c', 6, 'a-trick-question', 'The teacher asks why Muslims worship Muhammad. It is a trick question! Yusuf explains that Muslims honor Muhammad as God’s greatest messenger, but they worship God alone.',
  'Yusuf knew it was a trick question. “Sir,” he answered, “we do not worship Muhammad, peace be upon him. We honor him as God’s greatest messenger, but we worship God alone.”',
  'In {CAIRO_MADRASA} exactly two people: {MADRASA_TEACHER} sits on the left with a small knowing smile, and {YUSUF} sits on the right, upright and confident, one hand lifted as he answers.',
  [('The teacher', 'Why do we Muslims worship Muhammad, peace be upon him?'), ('Yusuf', 'We honor him, sir. We worship God alone.')], 'Yusuf confidently answers his smiling teacher.', core=True)
P('c', '6-7', 'the-cave', 'Yusuf says the angel Gabriel came to Muhammad in a vision and told him to recite a verse. Muslims believe the angel visited Muhammad in a cave outside of Mecca.',
  '“He was afraid. As he ran away, he heard the voice of the angel telling him that he was God’s messenger.” Muslims believe that the angel Gabriel visited Muhammad when he was praying in a cave outside of Mecca.',
  'A completely empty rocky cave mouth high on a dry desert hillside at night under many stars. Soft warm golden light glows gently from inside the empty cave. Absolutely no people, no angel, no figures, no silhouettes, no human-shaped light, no animals and no buildings.',
  [('Yusuf', 'He was afraid. But the angel said he was God’s messenger.')], 'Soft light glows from an empty cave on a desert hillside at night.', core=True, vocab=['vision', 'verse'])
P('c', 8, 'again-and-again', 'Did Muhammad begin right away? No. Yusuf says the angel came again and again until Muhammad began to preach God’s message. The teacher praises Yusuf for listening well.',
  '“No,” said Yusuf, “he was still afraid. But the angel came to him again and again until he began to preach God’s message.” “You have listened well, Yusuf,” said the teacher. Yusuf bowed slightly and smiled, happy with his teacher’s praise.',
  'In {CAIRO_MADRASA} exactly two people: {YUSUF}, standing on the right, bows his head slightly with a happy smile, while {MADRASA_TEACHER}, seated on the left, nods warmly at him.',
  [('The teacher', 'You have listened well, Yusuf.')], 'Yusuf bows slightly and smiles as his teacher praises him.')
P('c', 8, 'only-a-few-believed', 'Next, the teacher asks Ali whether people listened to Muhammad. Ali says only a few of Muhammad’s family and friends believed him at first.',
  '“No,” replied Ali. “At first only a few people among Muhammad’s family and friends believed what he said. Most of the people ignored him or did not accept his message.”',
  'In {CAIRO_MADRASA} exactly two boys sit side by side on the mat: {ALI_STUDENT}, thoughtful, one hand open as he speaks, and {YUSUF}, shorter, listening to him.',
  [('Ali', 'At first, only a few people believed him.')], 'Tall Ali speaks thoughtfully while Yusuf listens beside him.')
P('c', 8, 'statues-in-the-shrine', 'Muhammad said there was only one God, Allah. Many people did not like that. They had lots of gods and kept statues of them in the Kaaba. Today only God is worshipped there.',
  '“He told them they should not worship other gods or idols. The people did not like that because they had lots of gods and put statues of them in the Kaaba.”',
  'A dim plain stone room inside an ancient Arabian shrine. Exactly five simple carved stone statues of different sizes, with plain worn human-like shapes, stand in a row along a bare wall in a shaft of light. Absolutely no living people.',
  [('Ali', 'The people kept statues of their gods in the Kaaba.')], 'Five old carved statues stand along the wall of a dim shrine.', core=True, vocab=['idol', 'shrine'])
P('d', 9, 'the-first-pillar', 'A pillar holds something up. Muslims have five pillars, or foundations, of their faith. The first is belief in one God, with Muhammad as God’s last messenger.',
  '“We believe only in God the Almighty. That is the first pillar, or foundation, of our faith. We believe there is no lord but God and that Muhammad is the last messenger of God.”',
  'In {CAIRO_MADRASA} {MADRASA_TEACHER} sits facing the viewer and holds up exactly one finger as he explains something important. In the foreground, seen from behind, sit exactly two boys: {HASSAN} and {ISHAQ}.',
  [('The teacher', 'We believe only in God. That is the first pillar.')], 'The teacher holds up one finger as he explains the first pillar.', core=True)
P('d', 9, 'the-second-pillar', 'Hassan names the second pillar: prayer. Muslims pray five times a day, from before sunrise until night.',
  '“The second pillar of our faith,” Hassan responded, “is prayer. Five times a day we Muslims pray toward the Kaaba in Mecca. We must pray before the sun rises, after midday, in the afternoon, about sunset, and at night.”',
  'Before sunrise, under a deep blue sky with a faint glow at the horizon, exactly one man in a plain gray robe and turban kneels in prayer on a small plain mat on the flat roof of his house in {CAIRO}',
  [('Hassan', 'The second pillar is prayer, five times a day.')], 'A man kneels in prayer on a rooftop before sunrise.', core=True)
P('d', 9, 'the-third-pillar', 'The third pillar is sharing wealth with the poor. It is called zakat. Muhammad taught that Muslims must help people in need.',
  '“The third pillar,” Hassan continued, “is sharing wealth with the poor. It is called zakat. Muhammad taught that we must help the poor and those in need by giving them money.”',
  'On a quiet street of {CAIRO} exactly two people: a merchant in a clean plain blue robe and turban gently places a few plain coins into the open hands of an older woman in a worn, patched brown robe and head covering. Both look at each other with kindness and dignity.',
  [('Hassan', 'The third pillar is sharing wealth with the poor.')], 'A merchant gives coins to an older woman in need.', core=True)
P('d', 10, 'the-fourth-pillar', 'Ishaq names the fourth pillar: fasting. During the month of Ramadan, Muslims do not eat or drink between sunrise and sunset.',
  '“The fourth pillar is fasting,” Ishaq said. “We Muslims fast during the month of Ramadan. That means . . . uhm . . . it means that we do not eat or drink between sunrise and sunset for the whole month.”',
  'Late in the day in a simple home in medieval Cairo, exactly three people, a father, a mother with a head covering, and a young daughter, sit on a rug around a low tray holding a bowl of dates, flat bread and a clay water jug. Nobody is eating or drinking; their hands rest in their laps as they wait. Through an arched window the sun is still above the horizon.',
  [('Ishaq', 'In Ramadan we do not eat or drink until sunset.')], 'A family waits beside food that nobody has touched while the sun is still up.', core=True, vocab=['ramadan'])
P('d', '10-11', 'the-fifth-pillar', 'Ishaq thinks hard, and then he remembers! The fifth pillar is a pilgrimage to Mecca. Muslims should go at least once in their lives, if they are able.',
  '“The fifth pillar,” Ishaq finally said, “is to make a pilgrimage to Mecca. “If we are able,” Ishaq continued, “we should visit Mecca at least once in our lives.”',
  'A small medieval caravan crosses a wide golden desert: exactly four travelers in plain robes and head coverings, two walking and two riding, with exactly three camels carrying plain bundles. Rocky hills far ahead. No buildings.',
  [('Ishaq', 'If we are able, we should visit Mecca once in our lives.')], 'Travelers with camels cross the desert on a pilgrimage.', core=True)
P('d', 11, 'a-proud-teacher', 'The teacher is proud of his students. Today, Islamic schools much like this one are found in many parts of the world, including Egypt, Nigeria, India, France, and the United States.',
  'He was very proud of his students and all they had learned about their faith. Today, Islamic schools much like the one described can be found in many parts of the world, such as Egypt, Nigeria, India, France, and the United States.',
  'In {CAIRO_MADRASA} {MADRASA_TEACHER} sits in the middle, smiling proudly, with exactly four happy boys sitting around him: {YUSUF}, {ALI_STUDENT}, {HASSAN} and {ISHAQ}.',
  [('The teacher', 'You all have answered well today.')], 'The proud teacher sits with his four smiling students.')

Q = c.quiz
Q('mc-1', 1, 'In which city did Khalid climb the tower?', ['Mecca', 'Cairo', 'Medina', 'Paris'], 1, 'The book says the city was Cairo, Egypt. (p. 2)', 'The city was Cairo, Egypt, and the year was 1082 CE.')
Q('mc-2', 3, 'What did the worshippers do before they entered the covered area?', ['They rang a large bell', 'They lit many lamps', 'They removed their shoes and covered their heads', 'They washed the courtyard floor'], 2, 'They removed their shoes, covered their heads, and took their places. (p. 2)')
Q('mc-3', 5, 'Where do Muslims believe prayer can take place?', ['Only at the top of a minaret', 'Only inside a school', 'Only in Cairo', 'Anywhere'], 3, 'Many Muslims pray in a mosque, but they believe prayer can take place anywhere. (p. 4)', 'Muslims, however, believe prayer can take place anywhere.')
Q('mc-4', 7, 'Why is Mecca the holiest city for Muslims?', ['It is the birthplace of Muhammad', 'It has the tallest tower', 'It is where Khalid works', 'It is the largest city in Egypt'], 0, 'Mecca is the birthplace of Muhammad, the prophet of Islam. (p. 4)', 'For Muslims, Mecca is the holiest city because it is the birthplace of Muhammad, the prophet of Islam.')
Q('mc-5', 8, 'What is a madrasa?', ['A tall tower', 'A holy month', 'An Islamic school', 'A long journey'], 2, 'A madrasa is an Islamic school. Yusuf attended one in Cairo. (p. 6)', 'There his son, Yusuf, could attend a madrasa (ma-dra-sah), or Islamic school.')
Q('mc-6', 10, 'What did Yusuf say about how Muslims think of Muhammad?', ['They think he was a king of Egypt', 'They honor him as God’s greatest messenger', 'They think he was an angel', 'They believe he built the minaret'], 1, 'Muslims honor Muhammad as God’s greatest messenger, but they worship God alone. (p. 6)', 'We honor him as God’s greatest messenger, but we worship God alone.”')
Q('mc-7', 13, 'Who believed Muhammad at first?', ['Everyone in Mecca', 'All the teachers in Cairo', 'Nearly all the people', 'A few of his family and friends'], 3, 'At first only a few people among his family and friends believed what he said. (p. 8)', '“At first only a few people among Muhammad’s family and friends believed what he said.')
Q('mc-8', 14, 'What was the Kaaba when Muhammad first began to share his message?', ['A shrine where various gods were worshipped', 'A school for young boys', 'A tower for calling people', 'A market for travelers'], 0, 'Ali says it was a shrine where various gods and idols were worshipped. (p. 8)', '“It was a shrine where various gods and idols were worshipped.”')
Q('mc-9', 16, 'How many times a day do Muslims pray, according to Hassan?', ['Once', 'Twice', 'Five times', 'Ten times'], 2, 'Prayer is the second pillar. Muslims pray five times a day. (p. 9)', 'Five times a day we Muslims pray toward the Kaaba in Mecca.')
Q('mc-10', 17, 'What is zakat?', ['Reading the Koran aloud', 'Sharing wealth with the poor', 'Climbing a minaret', 'Traveling to Cairo'], 1, 'Zakat is the third pillar, sharing wealth with the poor. (p. 9)', '“The third pillar,” Hassan continued, “is sharing wealth with the poor. It is called zakat.')
Q('mc-11', 18, 'During which month do Muslims fast?', ['The month of Ramadan', 'The month of the hajj', 'The first month of school', 'Every month of the year'], 0, 'Fasting during Ramadan is the fourth pillar. (p. 10)', '“We Muslims fast during the month of Ramadan.')
Q('mc-unit-q1', 2, 'The person who calls Muslims to prayer is a', ['minaret.', 'madrasa.', 'muezzin.', 'mosque.'], 2, 'A muezzin calls Muslims to prayer. A minaret is the tower. (pp. 2, 4)', unit=True)
Q('mc-unit-q2', 8, 'The Koran is the', ['place of prayer for Muslims.', 'leader of prayer for Muslims.', 'mosque schoolteacher.', 'holy book for Muslims.'], 3, 'The Koran is the sacred scripture, or holy book, of Islam. (p. 6)', unit=True)
Q('mc-unit-q3', 15, 'Which is not one of the Five Pillars of Islam?', ['helping the poor', 'crusade', 'pilgrimage', 'prayer'], 1, 'The five pillars are belief in one God, prayer, giving to the poor, fasting, and pilgrimage. (pp. 9–11)', unit=True)
Q('mc-unit-q4', 10, 'Muslims follow only the word of', ['Gabriel.', 'Jesus.', 'Abraham.', 'God.'], 3, 'Yusuf says Muslims worship God alone. (p. 6)', unit=True)
BANK = ['to change from one belief or religion to another', 'a high tower on a mosque, from which Muslims may be called to prayer', 'related to religion; holy', 'to think quietly or carefully about something',
        'a religious official who calls Muslims to prayer', 'a place of worship for Muslims', 'a journey undertaken for a religious purpose', 'a person who does not accept or follow the ideas of a particular religion', 'someone chosen by God to bring a message to people']
for n, w, a, pn, why in [(12, 'muezzin', 4, 2, 'Khalid is a muezzin. He calls people to prayer. (pp. 2, 4)'), (13, 'mosque', 5, 5, 'Many Muslims pray in a mosque. (p. 4)'), (16, 'pilgrimage', 6, 7, 'The pilgrimage to Mecca is called the hajj. (p. 4)'),
                         (19, 'minaret', 1, 2, 'Khalid calls from the top of a minaret. (pp. 2, 4)'), (20, 'prophet', 8, 7, 'Muhammad is the prophet of Islam. (p. 4)')]:
    Q(f'mc-unit-q{n}', pn, f'Match the word to its meaning: {w}', BANK, a, why, unit=True)

F = c.fib
F(1, 'The tower had 175 steps in all.', True, 'There were 175 steps in all. (p. 2)', 'There were 175 steps in all, but Khalid no longer thought to count them.')
F(4, '“Allahu Akbar” means “Peace be upon you.”', False, '“Allahu Akbar” means “God is great!” (p. 4)', 'Like Khalid, they raised their hands beside their heads, palms forward, and prayed in Arabic, “Allahu Akbar” (“God is great!”)—Allah being the Arabic word for God.')
F(5, 'When Muslims pray, they face toward Mecca.', True, 'Mecca is an important city in Islam. (p. 4)', 'When they pray, Muslims face toward Mecca, an important city in Islam.')
F(8, 'Yusuf learned how to read Greek at the madrasa.', False, 'He learned how to read Arabic. (p. 6)', 'There, Yusuf learned how to read Arabic and how to live according to the Koran, the sacred scripture of Islam.')
F(11, 'Yusuf said the angel who came to Muhammad was Gabriel.', True, 'The angel Gabriel came to him in a vision. (p. 6)', 'the angel Gabriel came to him in a vision and told him to recite a verse.')
F(15, 'Belief in one God is the third pillar of Islam.', False, 'It is the first pillar. The third pillar is sharing wealth with the poor. (p. 9)', 'That is the first pillar, or foundation, of our faith.')
F(18, 'During Ramadan, Muslims fast between sunset and sunrise.', False, 'They fast between sunrise and sunset. (p. 10)', 'it means that we do not eat or drink between sunrise and sunset for the whole month.”')
F(19, 'Muslims who are able should visit Mecca at least once in their lives.', True, 'The pilgrimage to Mecca is the fifth pillar. (pp. 10–11)', '“If we are able,” Ishaq continued, “we should visit Mecca at least once in our lives.”')

c.bank('Book words 1', ['river'], [(2, 'Khalid ibn Zayd climbed the ___ that circled the outside of the tower.', 'stairs'), (4, 'Muslims, however, believe ___ can take place anywhere.', 'prayer'),
    (4, 'Khalid ibn Zayd was ___ of the service he performed.', 'proud'), (6, 'Yusuf knew it was a ___ question.', 'trick')])
c.bank('Book words 2', ['castle'], [(8, '“It was a ___ where various gods and idols were worshipped.”', 'shrine'), (9, 'That is the first pillar, or ___, of our faith.', 'foundation'),
    (9, '“The third pillar,” Hassan continued, “is sharing ___ with the poor.', 'wealth'), (10, '“The fourth pillar is ___,” Ishaq said.', 'fasting')])

A = c.ask
A(1, 'What is Khalid ibn Zayd’s job?', 'Khalid ibn Zayd is a muezzin. He calls people to prayer.', [('The name of his job.', 4), ('The call he gives five times a day.', 4)])
A(4, 'Why do Muslims consider Mecca a holy city?', 'Mecca is the birthplace of Muhammad, the prophet of Islam.', [('Mecca is the birthplace of Muhammad.', 4), ('You could also mention the Kaaba.', 4)], core=True)
A(5, 'Who is Muhammad?', 'In Islam, Muhammad is considered God’s, or Allah’s, greatest messenger.', [('Muslims honor him as God’s messenger.', 6), ('Muslims worship God alone.', 6)], core=True)
A(6, 'What was the Kaaba when Muhammad first started to spread his message? What is the Kaaba today?', 'The Kaaba was first a shrine where many gods were worshipped. Today it is the holiest place in Islam.', [('What it was at first.', 8), ('What it is today.', 8)])
A(7, 'Why was Muhammad’s message so unpopular at first?', 'He told people that there was only one God, Allah, and that they should not worship other gods or idols. The people did not like that because they had lots of gods and put statues of them in the Kaaba.', [('What he said about God.', 8), ('What the people worshipped.', 8)], core=True, src='sample',
  ev=[(8, 'he told them that there was only one God, Allah.'), (8, 'He told them they should not worship other gods or idols. The people did not like that because they had lots of gods and put statues of them in the Kaaba.')])
A(8, 'What are the Five Pillars of Islam?', 'The Five Pillars are: belief that there is only one God; prayer five times a day; giving to the poor; fasting during Ramadan; and making a pilgrimage to Mecca, or hajj.', [('Belief, prayer, and giving to the poor.', 9), ('Fasting and pilgrimage.', '10-11')], core=True)

T = c.think
T('why', 'Why did many people dislike what Muhammad told them about God?', [('He told them they should not worship other gods or idols.', 8), ('The people did not like that because they had lots of gods and put statues of them in the Kaaba.', 8)],
  'Many people disliked his message because...', [('He said there was only one God.', 8), ('The people had lots of gods and statues.', 8)], 'Why can it be hard for people to change what they believe?')
T('compare', 'How was the Kaaba different before and after it became the holiest place in Islam?', [('It was a shrine where various gods and idols were worshipped.', 8), ('Today only God is worshipped there.', 8)],
  'Before, the Kaaba was... Today, it is...', [('Various gods were worshipped there before.', 8), ('Only God is worshipped there today.', 8)], 'Can you think of another place that is used in a new way today?')
T('whatif', 'What might have changed for Khalid’s neighbors if nobody had called them to prayer?', [('Five times a day he climbed the tall tower and called people to prayer.', 4), ('Muslims believe prayer can take place anywhere.', 4)],
  'Without the call, his neighbors might...', [('Maybe they would need another way to know when to pray.', 4), ('Maybe they would still pray, because prayer can take place anywhere.', 4)], 'What sounds or signals tell you what time it is?')
T('judge', 'What helped Yusuf more in class: listening well or speaking with confidence?', [('“You have listened well, Yusuf,” said the teacher.', 8), ('Yusuf answered with confidence.', 6)],
  'I think... helped him more because...', [('Use the teacher’s praise for listening.', 8), ('Use how Yusuf answered. Either opinion can work.', 6)], 'Which one is harder for you? Why?')

c.extra = dict(
 bq=dict(question='Within the religion of Islam, who is Muhammad?', placeholder='Think about what Yusuf and the teacher say about him.', boardTitle='Who is Muhammad in Islam?',
  reasons=[['The prophet of Islam', 'He was born in Mecca, the holiest city for Muslims.', 7], ['God’s messenger', 'Muslims honor him as God’s greatest messenger. They worship God alone.', 10], ['The last messenger', 'Muslims believe he is the last messenger of God.', 15]],
  summary='Muhammad is the prophet of Islam. Muslims believe he was God’s messenger, and the last of God’s messengers. They honor him, but they worship God alone.'),
 order=dict(title='Put the call to prayer in order', prompt='Follow Khalid and the worshippers from the stairs to the prayer.', steps=[
  dict(id='o1', text='Khalid climbs the stairs around the tower.', evidence='Khalid ibn Zayd climbed the stairs that circled the outside of the tower.'),
  dict(id='o2', text='He reaches the top and looks down.', evidence='When he reached the top step of the tower, he turned and looked down on the courtyard below.', after='o1'),
  dict(id='o3', text='He raises his hands and calls his neighbors.', evidence='Then, he raised his hands beside his head, palms forward, took a deep breath, and called his neighbors to prayer.', after='o2'),
  dict(id='o4', text='The worshippers raise their hands and pray in Arabic.', evidence='Like Khalid, they raised their hands beside their heads, palms forward, and prayed in Arabic, “Allahu Akbar” (“God is great!”)—Allah being the Arabic word for God.', after='o3'),
  dict(id='o5', text='They kneel and bow their heads to the ground.', evidence='The worshippers then knelt down and bowed their heads to the ground, while praising God for his goodness.', after='o4')]),
 cause=[dict(id='c1', cause='Mecca is the birthplace of Muhammad.', effect='Mecca is the holiest city for Muslims.', evidence='For Muslims, Mecca is the holiest city because it is the birthplace of Muhammad, the prophet of Islam.', effectFirst=True),
  dict(id='c2', cause='They had put lots of statues in the Kaaba.', effect='The people did not like being told to stop worshipping other gods.', evidence='He told them they should not worship other gods or idols. The people did not like that because they had lots of gods and put statues of them in the Kaaba.', effectFirst=True),
  dict(id='c3', cause='The angel came again and again.', effect='Muhammad began to preach.', evidence='But the angel came to him again and again until he began to preach God’s message.”')],
 bookQuotes=[dict(id='bq1', quote='Peace be upon you,', who='The teacher', options=['The teacher', 'Ali', 'Khalid'], pg=6, attribution='“Peace be upon you,” the teacher greeted the students.'),
  dict(id='bq2', quote='It is the holiest place in Islam,', who='Ali', options=['Hassan', 'Ali', 'Ishaq'], pg=8, attribution='“It is the holiest place in Islam,” answered Ali, adding quickly, “and today only God is worshipped there.”'),
  dict(id='bq3', quote='we should visit Mecca at least once in our lives.', who='Ishaq', options=['Yusuf', 'Hassan', 'Ishaq'], pg=11, attribution='“If we are able,” Ishaq continued, “we should visit Mecca at least once in our lives.”')],
 comicSays=dict(panels=[2, 8, 12, 13, 17, 19], alias={}),
 timeline=[dict(year='610', text='In 610 CE, Muhammad had his first vision of an angel speaking to him as God’s messenger.')])
c.write([('minaret', 'minaret', 'a high tower on a mosque, from which Muslims may be called to prayer'), ('muezzin', 'muezzin', 'a religious official who calls Muslims to prayer'), ('mosque', 'mosque', 'a place of worship for Muslims'),
 ('prophet', 'prophet', 'someone chosen by God to bring a message to people'), ('pilgrimage', 'pilgrimage (hajj in Arabic)', 'a journey undertaken for a religious purpose'), ('vision', 'vision', 'an image in one’s mind or imagination that others cannot see'),
 ('verse', 'verse', 'a part of a poem, song, or religious text, such as the Bible, or rhymed prose, such as the Koran'), ('idol', 'idol', 'an object, such as a statue or carving, that represents a god and is worshipped'),
 ('shrine', 'shrine', 'a place considered holy because it is associated with a religious person or saint'), ('ramadan', 'Ramadan', 'a holy month in the Islamic calendar when Muslims fast from sunrise to sunset')],
 'Five Pillars Explorer', 'These questions come from the Teacher Guide. The answers come from the guide or from the book. Say yours first, then compare.', 'Some questions are from the unit test. The practice questions were written for this comic from the book.')
