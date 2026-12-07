import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); from build_lib import Chapter
c = Chapter(__file__, 'ch04-islamic-culture', '26 to 33', dict(a='Islamic Civilization Thrives', b='Learning and Discovery', c='Architecture and Art'))
P = c.panel
BLANK = ' Every page, scroll and sheet in the picture is completely blank.'
P('a', 26, 'a-new-capital', 'New rulers took control of the Islamic empire. They moved the center of government from Damascus to Baghdad, in what is now Iraq.',
  'Then, when new rulers took control of the empire, they moved the center of government from Damascus to Baghdad, in what is now Iraq. Baghdad became the center of a great empire.',
  'A wide morning view across a broad river to {BAGHDAD} Small plain wooden boats cross the water, and tiny townspeople walk along the bank.',
  [('Traveler', 'So this is Baghdad, the new center of the empire!')], 'The river city of Baghdad with small boats on the water.', core=True)
P('a', 26, 'a-stronger-empire', 'These rulers did not conquer much new land. They made the empire stronger with trade, agriculture, or farming, and learning.',
  'The new rulers did not conquer much new land. Instead, they strengthened their empire though trade, agriculture, and learning.',
  'Green farm fields beside a narrow water channel near a medieval river city in Iraq. Exactly three farmers, two men in plain tunics with head cloths and one woman with a head covering, harvest golden wheat and load it into baskets.',
  [('Farmer', 'Good farms help make a strong empire.')], 'Three farmers harvest wheat beside a water channel.')
P('a', 26, 'goods-and-ideas', 'Traders crossed the empire with goods from many lands. They exchanged ideas, customs, and practices too.',
  'Traders crossed the empire exchanging goods from India, Arabia, North Africa, and the Ottoman Empire. Traders also exchanged ideas, customs, and practices.',
  'In a lively covered market in {BAGHDAD} exactly three traders, one from India in a plain orange wrap and turban, one from North Africa in a plain blue robe, and one from Arabia in a plain cream robe, talk with interest around a table of plain cloth, spices in bowls and clay jars.',
  [('Trader', 'I will trade you cloth, and a good story too!')], 'Three traders talk around a table of cloth and spices.', core=True)
P('a', 26, 'writings-come-to-baghdad', 'The empire had conquered many old centers of learning, such as Alexandria in Egypt. Traders and officials brought the writings they found there to Baghdad and other great cities.',
  'The Islamic Empire had conquered many ancient centers of learning, such as Alexandria in Egypt. Traders and government officials brought the writings they found to Baghdad and other great Islamic cities.',
  'At the arched doorway of a library in {BAGHDAD} a trader in a dusty tan robe hands a bundle of tied, rolled scrolls to a delighted scholar in a blue robe and white turban. One loaded camel waits behind the trader. Exactly two people.' + BLANK,
  [('Trader', 'These old writings came all the way from Egypt.')], 'A trader hands a bundle of scrolls to a happy scholar.')
P('a', 28, 'saving-old-books', 'Muslim scholars translated the works of great Greek thinkers into Arabic. They saved many old Greek and Roman works. Centuries later, Europeans rediscovered them, thanks to Muslim scribes.',
  'Muslim scholars translated the works of Greek philosophers such as Plato, Aristotle, Galen, and many other great scholars into Arabic. They saved many original works of Greek and Roman thinkers.',
  'In a quiet arched library room in {BAGHDAD} exactly three scribes in plain robes and turbans sit cross-legged at low wooden desks with reed pens held above their sheets. Shelves of closed plain leather books stand behind them.' + BLANK,
  [('Scribe', 'We must copy this with care, so it is not lost.')], 'Three scribes work at low desks in a library.', core=True, vocab=['scribe'])
P('a', 28, 'the-astrolabe', 'Muslim scholars greatly improved the astrolabe. People used this tool for navigation and to study the stars.',
  'Muslim scholars greatly improved the accuracy of the astrolabe, which was used for navigation and astronomy.',
  'On the deck of a medieval wooden sailing ship at night under many stars, one sailor in a plain brown robe and turban holds up a round brass disk-shaped instrument by its top ring and looks up at the stars. The brass disk is smooth and plain with one simple straight pointer and no markings. Exactly one person.',
  [('Sailor', 'The stars will help us find our way.')], 'A sailor holds up a round brass astrolabe under the stars.', core=True, vocab=['navigation'])
P('a', '28-29', 'ten-numerals', 'Indian writings introduced the numerals 0 through 9. Once they were translated into Arabic, people called them “Arabic numbers.” You use them every day!',
  'Indian writings introduced the numerals 0 through 9. However, since their translation into Arabic, they have been called “Arabic numbers.”', None,
  [('Number guide', 'You use these same ten numerals in math class!')], 'The ten numerals from 0 through 9.', core=True)
c.panels[-1]['img'] = '07-ten-numerals.svg'
P('b', 29, 'many-kinds-of-learning', 'Muslim scholars did more than translate old works. They made great advances in philosophy, astronomy, medicine, and mathematics.',
  'Muslim scholars didn’t just translate ancient works. They made great advances in many fields, including philosophy, astronomy, medicine, and mathematics.',
  'In a sunny courtyard garden in {BAGHDAD} exactly three scholars in plain robes and turbans study together: one examines a leafy green plant, one looks at a plain brass globe, and one thinks with his chin on his hand.' + BLANK,
  [('Scholar', 'There is so much more to discover!')], 'Three scholars study a plant and a globe in a courtyard garden.', core=True)
P('b', 29, 'a-new-mathematics', 'One mathematician, Muhammad al-Khwarizmi, created a new form of mathematics called algebra. He built on the work of Greek mathematicians. He is a different person from the Prophet Muhammad.',
  'One mathematician, Muhammad al-Khwarizmi, created an entirely new form of mathematics—algebra. He built on the work of Greek mathematicians to create new ways of working with numbers.',
  'In a plain study room in {BAGHDAD} {AL_KHWARIZMI} sits alone at a low table, carefully arranging plain flat wooden squares and rectangles into a larger square shape. No paper, numbers or symbols.',
  [('Al-Khwarizmi', 'I have found a new way to work with numbers.')], 'The mathematician al-Khwarizmi arranges wooden squares on a table.', core=True, vocab=['algebra'])
P('b', 30, 'leading-doctors', 'Muslim doctors were far ahead of those in western Europe. They were the first to describe measles and smallpox accurately and to discover how some diseases spread.',
  'In medicine, Muslim doctors were far ahead of those in western Europe. Muslim doctors were the first to describe measles and smallpox accurately. They were the first to discover how some diseases spread.',
  'In a clean, bright medieval hospital room with plain white walls, a kind doctor in a gray robe and white turban sits beside a bed and gently checks the wrist of a young boy who is resting under a blanket. The boy’s mother, with a head covering, stands nearby. Exactly three people. The boy has clear skin.',
  [('Doctor', 'Rest now. I will watch you closely.')], 'A doctor checks a boy who is resting in bed.', core=True)
P('b', 30, 'a-wonder-child', 'Ibn Sina was born in 980 CE. He was called a wonder child. It is said that he had memorized the whole Koran by the time he was ten!',
  'Ibn Sina was born in 980 CE. He was a wonder child. It is said that he memorized the Koran by the time he was ten and learned medicine and philosophy by the time he was a teenager.',
  'In a simple medieval home with a plain rug, one bright-eyed boy of about nine with black hair and a small white cap, in a plain maroon tunic, sits cross-legged with his eyes closed, reciting from memory. One closed plain leather book rests on a wooden stand beside him. Exactly one person.',
  [('Ibn Sina', 'I can say every verse from memory!')], 'Young Ibn Sina recites from memory beside a closed book.')
P('b', 30, 'the-canon-of-medicine', 'When he grew up, Ibn Sina wrote a detailed medical encyclopedia, the Canon of Medicine. It was used to teach doctors throughout the Muslim world, and later in Europe.',
  'As an adult he wrote a detailed medical encyclopedia, the Canon of Medicine, and a review of all the philosophical sciences of his day. The encyclopedia was used to teach doctors throughout the Muslim world. Later, it was translated and used in Europe for hundreds of years.',
  'In a lamp-lit study, {IBN_SINA} sits alone at a low wooden desk, reed pen in hand above a thick open book. Small clay medicine jars and bunches of dried herbs sit around him.' + BLANK,
  [('Ibn Sina', 'This book will help teach other doctors.')], 'Ibn Sina writes at his desk among medicine jars and herbs.', core=True)
P('b', 31, 'cordoba', 'Muslims conquered southern Spain. The Spanish city of Córdoba became a center of art and learning, with three thousand mosques, seven hundred libraries, and several universities.',
  'The Spanish city of Córdoba became a center of Muslim art and learning. Córdoba boasted three thousand mosques, seven hundred libraries, and several universities.',
  'A sunny street in {CORDOBA} Exactly four students, young men in plain colorful robes carrying closed plain books, walk and talk together past orange trees.',
  [('Student', 'So many libraries! Where shall we read today?')], 'Students carry books along a sunny street in Córdoba.', core=True)
P('b', 31, 'the-great-mosque', 'The Great Mosque of Córdoba is called La Mezquita. It was built in 784. Later, it was turned into a Catholic cathedral.',
  'La Mezquita—the Great Mosque of Córdoba—was built in 784. Later, it was turned into a Catholic cathedral.',
  'Inside the Great Mosque of Córdoba: a deep forest of slender stone columns holding up rows of double rounded arches striped in red and cream, with soft light falling across the bare stone floor. Absolutely no people. No calligraphy, altar or cross.',
  [('Guide', 'Look at all these arches!')], 'Rows of columns and striped arches inside the Great Mosque of Córdoba.')
P('b', 31, 'sharing-with-europe', 'Knowledge traveled to Europe. By 1150, European doctors were reading translations of Ibn Sina’s works. By 1200, Europeans had been introduced to algebra.',
  'By 1150, European doctors were reading translations of Ibn Sina’s medical encyclopedia and philosophical works. By 1200, Europeans had been introduced to algebra.',
  'In a plain stone room in medieval Europe, exactly two European doctors, an older man with a gray beard in a long dark blue wool robe and a younger clean-shaven man in a brown wool robe, lean with excitement over one thick open book on a wooden table beside a candle.' + BLANK,
  [('European doctor', 'We can learn so much from Ibn Sina.')], 'Two European doctors lean over a thick open book.', core=True)
P('c', 32, 'a-beautiful-building', 'Muslim architects designed some of the most beautiful buildings in the world. One of them is the Great Mosque of Samarra, in Iraq.',
  'Some of the most beautiful buildings in the world were designed by Muslim architects. The Great Mosque of Samarra, in Iraq, is one of these buildings.',
  'A wide view in golden light of {GREAT_MOSQUE_SAMARRA} Two tiny travelers on foot in the foreground look up at it.',
  [('Traveler', 'What a beautiful building!')], 'The Great Mosque of Samarra with its tall spiral tower.', core=True)
P('c', 32, 'patterns-everywhere', 'Muslim artists made complex patterns in bright colors. They put them on pottery, tile, glass, wood, plaster, stucco, and even brick.',
  'Muslim artists created complex patterns and designs in bright colors. They applied these patterns to all types of surfaces: pottery, tile, glass, wood, plaster, stucco, and even brick.',
  'In a sunlit workshop, one tile maker, a woman in a plain green robe and head covering, sets a bright blue tile into a large wall panel of interlocking stars and geometric shapes in blue, turquoise, white and gold. The pattern has only geometric shapes, with no letters. Bowls of colored tile pieces sit beside her. Exactly one person.',
  [('Tile maker', 'One more star, and my pattern is done.')], 'A tile maker sets a blue tile into a bright star pattern.', core=True, vocab=['stucco'])
P('c', 32, 'elegant-writing', 'Islamic artists developed calligraphy, the art of elegant writing. They often wrote words from the Koran this way. They turned words into works of art.',
  'Islamic artists developed calligraphy, the art of elegant writing. Muslims often used calligraphy to write words from the Koran. Thus, they turned the words into works of art.',
  'Close view of an artist at a low desk, a man in a plain blue robe and white turban, dipping a reed pen into a small pot of black ink, about to begin. The large sheet of cream paper in front of him is completely blank and unmarked. Exactly one person.',
  [('Artist', 'I will make each word a work of art.')], 'An artist dips a reed pen in ink above a blank sheet of paper.', core=True, vocab=['calligraphy'])
P('c', '32-33', 'the-arabian-nights', 'Muslim poets wrote beautiful poems. Other writers told stories that are still read today. One great collection is A Thousand and One Nights, also called The Arabian Nights.',
  'Muslim poets wrote poems of great beauty. Other Muslim writers told stories that are still read today.',
  'On a warm evening in a courtyard lit by plain lanterns, a lively storyteller, a woman in a plain deep purple robe and head covering, tells a tale with her hands spread wide to exactly four listeners, two adults and two children, who sit on rugs and lean in with wonder.',
  [('Storyteller', 'Shall I tell you one more story?')], 'A storyteller tells a tale to four listeners by lantern light.')
P('c', 33, 'the-seljuk-turks', 'Islam continued to spread by preaching, by trade, and by warfare. Then a new group of Muslims, the Seljuk Turks, took control of much of the empire. By 1100, they had seized more than half of the old Byzantine Empire.',
  'During this time a new group of Muslims, the Seljuk (sel-jook) Turks, took control of much of the Islamic Empire. They did not stop there. By 1100, the Seljuk Turks had seized more than half of the old Byzantine Empire.',
  'Many Seljuk Turk riders on horseback, wearing plain long coats and fur-trimmed caps, with bows in cases at their sides, ride in a long line over green and brown hills beneath a wide cloudy sky. Nobody is fighting. No flags.',
  [('Seljuk rider', 'We will not stop here. Ride on!')], 'A long line of Seljuk Turk riders crosses the hills.', core=True)

Q = c.quiz
Q('mc-1', 1, 'Which city became the new center of government?', ['Damascus', 'Mecca', 'Baghdad', 'Cairo'], 2, 'New rulers moved the center of government from Damascus to Baghdad. (p. 26)', 'Baghdad became the center of a great empire.')
Q('mc-2', 2, 'How did the new rulers strengthen their empire?', ['Through trade, agriculture, and learning', 'By closing the markets', 'By moving to Spain', 'Through a war with India'], 0, 'They strengthened it with trade, agriculture, and learning. (p. 26)', 'Instead, they strengthened their empire though trade, agriculture, and learning.')
Q('mc-3', 3, 'Besides goods, what did traders exchange?', ['Armies and castles', 'Ideas, customs, and practices', 'Rivers and farms', 'Crowns and thrones'], 1, 'Traders also exchanged ideas, customs, and practices. (p. 26)', 'Traders also exchanged ideas, customs, and practices.')
Q('mc-4', 5, 'What did Muslim scholars do with the works of Greek philosophers?', ['They hid them in caves', 'They sold them to kings', 'They burned them', 'They translated them into Arabic'], 3, 'They translated the works into Arabic and saved many of them. (p. 28)', 'Muslim scholars translated the works of Greek philosophers such as Plato, Aristotle, Galen, and many other great scholars into Arabic.')
Q('mc-5', 6, 'What was the astrolabe used for?', ['Navigation and astronomy', 'Cooking and baking', 'Weaving cloth', 'Painting tiles'], 0, 'The astrolabe was used for navigation and astronomy. (p. 28)')
Q('mc-6', 7, 'Which writings introduced the numerals 0 through 9?', ['Greek writings', 'Roman writings', 'Indian writings', 'Spanish writings'], 2, 'Indian writings introduced these numerals. (p. 28)', 'Indian writings introduced the numerals 0 through 9.')
Q('mc-7', 9, 'What new form of mathematics did al-Khwarizmi create?', ['Navigation', 'Algebra', 'Calligraphy', 'Astronomy'], 1, 'He created algebra. He built on the work of Greek mathematicians. (p. 29)', 'One mathematician, Muhammad al-Khwarizmi, created an entirely new form of mathematics—algebra.')
Q('mc-8', 10, 'Which diseases were Muslim doctors the first to describe accurately?', ['Colds and coughs', 'Broken bones', 'Toothaches', 'Measles and smallpox'], 3, 'They were the first to describe measles and smallpox accurately. (p. 30)', 'Muslim doctors were the first to describe measles and smallpox accurately.')
Q('mc-9', 12, 'What was the Canon of Medicine?', ['A medical encyclopedia', 'A poem about the sea', 'A map of Spain', 'A kind of plaster'], 0, 'Ibn Sina wrote this detailed medical encyclopedia. (p. 30)', 'As an adult he wrote a detailed medical encyclopedia, the Canon of Medicine, and a review of all the philosophical sciences of his day.')
Q('mc-10', 13, 'Which Spanish city became a center of Muslim art and learning?', ['Samarra', 'Alexandria', 'Córdoba', 'Baghdad'], 2, 'Córdoba had many mosques, libraries, and universities. (p. 31)', 'The Spanish city of Córdoba became a center of Muslim art and learning.')
Q('mc-11', 16, 'Where is the Great Mosque of Samarra?', ['In Spain', 'In Iraq', 'In Egypt', 'In India'], 1, 'The Great Mosque of Samarra is in Iraq. (p. 32)', 'The Great Mosque of Samarra, in Iraq, is one of these buildings.')
Q('mc-12', 18, 'What did Muslims often use calligraphy to write?', ['Shopping lists', 'Ship names', 'Tax records', 'Words from the Koran'], 3, 'They often used calligraphy to write words from the Koran. (p. 32)', 'Muslims often used calligraphy to write words from the Koran.')
Q('mc-13', 20, 'Which group took control of much of the Islamic Empire?', ['The Seljuk Turks', 'The Greek philosophers', 'The doctors of Europe', 'The scribes of Rome'], 0, 'The Seljuk Turks were a new group of Muslims. (p. 33)', 'During this time a new group of Muslims, the Seljuk (sel-jook) Turks, took control of much of the Islamic Empire.')
Q('mc-14', 15, 'By what year had Europeans been introduced to algebra?', ['784', '980', '1100', '1200'], 3, 'By 1200, Europeans had been introduced to algebra. (p. 31)', 'By 1200, Europeans had been introduced to algebra.')
Q('mc-unit-q9', 10, 'In the field of medicine, the Islamic Empire was', ['behind Europe.', 'ahead of Europe.', 'about the same as Europe.', 'without any doctors at all.'], 1, 'Muslim doctors were far ahead of those in western Europe. (p. 30)', unit=True)

F = c.fib
F(4, 'Alexandria, an ancient center of learning, was in Egypt.', True, 'The empire had conquered many ancient centers of learning. (p. 26)', 'The Islamic Empire had conquered many ancient centers of learning, such as Alexandria in Egypt.')
F(5, 'Muslim scholars saved many works of Greek and Roman thinkers.', True, 'Europeans rediscovered these works centuries later. (p. 28)', 'They saved many original works of Greek and Roman thinkers.')
F(7, 'In the 800s, Muslims called the new numerals “Roman numbers.”', False, 'They called them “Hindi numbers,” after the language of northern India. (p. 29)', 'In the 800s, Muslims called these numerals “Hindi numbers,” after the language of northern India.')
F(11, 'Ibn Sina was born in 980 CE.', True, 'He was a wonder child. (p. 30)', 'Ibn Sina was born in 980 CE.')
F(12, 'Ibn Sina’s encyclopedia was used to teach sailors.', False, 'It was used to teach doctors. (p. 30)', 'The encyclopedia was used to teach doctors throughout the Muslim world.')
F(14, 'The Great Mosque of Córdoba was later turned into a library.', False, 'It was turned into a Catholic cathedral. (p. 31)', 'Later, it was turned into a Catholic cathedral.')
F(17, 'Muslim artists put patterns on pottery, tile, and glass.', True, 'They also used wood, plaster, stucco, and brick. (p. 32)', 'They applied these patterns to all types of surfaces: pottery, tile, glass, wood, plaster, stucco, and even brick.')
F(20, 'By 1100, the Seljuk Turks had seized all of Spain.', False, 'They had seized more than half of the old Byzantine Empire. (p. 33)', 'By 1100, the Seljuk Turks had seized more than half of the old Byzantine Empire.')

c.bank('Book words 1', ['snow'], [(26, 'Baghdad became the ___ of a great empire.', 'center'), (28, 'They ___ many original works of Greek and Roman thinkers.', 'saved'), (28, 'Indian writings introduced the ___ 0 through 9.', 'numerals'), (30, 'They were the first to discover how some ___ spread.', 'diseases')])
c.bank('Book words 2', ['train'], [(30, 'He was a ___ child.', 'wonder'), (31, 'By 1200, Europeans had been introduced to ___.', 'algebra'), (32, 'Muslim artists created complex ___ and designs in bright colors.', 'patterns'), (32, 'Muslim ___ wrote poems of great beauty.', 'poets')])

A = c.ask
A(3, 'What contributions by Muslim scholars are described in this section?', 'Muslim scholars translated the works of ancient Greek and Roman thinkers. They also borrowed and spread the use of written numerals 0–9.', [('The works they translated.', 28), ('The numerals.', '28-29')], core=True)
A(4, 'Who was Ibn Sina?', 'He was a gifted Muslim doctor and philosopher who wrote a medical encyclopedia and books on philosophy, astronomy, and mathematics.', [('He was a doctor and philosopher.', 30), ('The books he wrote.', '30-31')], core=True)
A(5, 'Why is the Spanish city of Córdoba important in Islamic history?', 'It became a center of Muslim art and learning after the Muslim conquest of Spain in the 700s.', [('A center of art and learning.', 31), ('Its mosques, libraries, and universities.', 31)], core=True)
A(6, 'What were some of the characteristics of medieval Islamic art?', 'Muslim artists created complex patterns and designs in bright colors. They put them on many surfaces, such as pottery, tile, and glass. They also developed calligraphy, the art of elegant writing.', [('Patterns and bright colors.', 32), ('Calligraphy.', 32)], core=True, src='sample',
  ev=[(32, 'Muslim artists created complex patterns and designs in bright colors.'), (32, 'Islamic artists developed calligraphy, the art of elegant writing.')])
A(7, 'Who were the Seljuk Turks?', 'They were a group of Muslims who took control of much of the Islamic Empire. By 1100, they had seized more than half of the old Byzantine Empire.', [('They took control of much of the Islamic Empire.', 33), ('What they had seized by 1100.', 33)], src='sample',
  ev=[(33, 'During this time a new group of Muslims, the Seljuk (sel-jook) Turks, took control of much of the Islamic Empire.'), (33, 'By 1100, the Seljuk Turks had seized more than half of the old Byzantine Empire.')])

T = c.think
T('why', 'Why were Europeans able to rediscover old Greek and Roman works?', [('They saved many original works of Greek and Roman thinkers.', 28), ('Europeans rediscovered the ancient works, thanks to the work of Muslim scribes.', 28)],
  'Europeans could read the old works because...', [('Muslim scholars saved and translated the works.', 28), ('Muslim scribes did important work.', 28)], 'What would you save for people to read hundreds of years from now?')
T('compare', 'How were al-Khwarizmi and Ibn Sina alike, and how were they different?', [('One mathematician, Muhammad al-Khwarizmi, created an entirely new form of mathematics—algebra.', 29), ('As an adult he wrote a detailed medical encyclopedia, the Canon of Medicine.', 30)],
  'Both men... But al-Khwarizmi... and Ibn Sina...', [('Both added new learning.', '29-30'), ('One is known for algebra and the other for medicine.', '29-30')], 'Which kind of learning would you like to add to?')
T('whatif', 'What might math class be like without the numerals 0 through 9?', [('These numerals have been used since that time throughout the world.', 29), ('The mathematics in your textbooks today is based on these numerals and this place-value system.', 29)],
  'Without these numerals, math might...', [('Maybe we would need another way to write numbers.', 29), ('Maybe our textbooks would look different.', 29)], 'Can you invent a new symbol for a number?')
T('judge', 'Which helped the world more: saving old works or making new discoveries?', [('They saved many original works of Greek and Roman thinkers.', 28), ('They made great advances in many fields, including philosophy, astronomy, medicine, and mathematics.', 29)],
  'I think... helped more because...', [('Use a fact about the saved works.', 28), ('Use a fact about a new discovery. Either opinion can work.', '29-30')], 'Can you have new discoveries without old ones?')

c.extra = dict(
 bq=dict(question='How did the Islamic Empire contribute to the development of Western knowledge and culture?', placeholder='Think about old books, numbers, medicine, and math.', boardTitle='Gifts of learning',
  reasons=[['Saving old works', 'Muslim scholars translated and saved Greek and Roman works.', 5], ['Numbers and algebra', 'The whole world uses the numerals 0 through 9. By 1200, Europeans had been introduced to algebra.', 7], ['Medicine', 'European doctors read translations of Ibn Sina’s works.', 15]],
  summary='Muslim scholars translated and saved the works of Greek and Roman thinkers. They helped share the numerals 0 through 9. They made advances in mathematics, astronomy, and medicine, and their works were translated and shared with Europe.'),
 order=dict(title='Put the story of learning in order', prompt='Use the years in the book.', steps=[
  dict(id='o1', text='The Great Mosque of Córdoba is built.', year=784, yearText='784', evidence='La Mezquita—the Great Mosque of Córdoba—was built in 784.'),
  dict(id='o2', text='Ibn Sina is born.', year=980, yearText='980', evidence='Ibn Sina was born in 980 CE.'),
  dict(id='o3', text='European doctors are reading Ibn Sina’s works.', year=1150, yearText='by 1150', evidence='By 1150, European doctors were reading translations of Ibn Sina’s medical encyclopedia and philosophical works.'),
  dict(id='o4', text='Europeans have been introduced to algebra.', year=1200, yearText='by 1200', evidence='By 1200, Europeans had been introduced to algebra.')]),
 cause=[dict(id='c1', cause='The numerals were part of a translation into Arabic.', effect='They have been called “Arabic numbers.”', evidence='However, since their translation into Arabic, they have been called “Arabic numbers.”'),
  dict(id='c2', cause='Muslims often used calligraphy to write words from the Koran.', effect='The words were turned into works of art.', evidence='Muslims often used calligraphy to write words from the Koran. Thus, they turned the words into works of art.'),
  dict(id='c3', cause='Muslim scribes did their work.', effect='Europeans rediscovered the ancient works.', evidence='Centuries later, the same would happen for Europeans, who rediscovered the ancient works, thanks to the work of Muslim scribes.', effectFirst=True)],
 comicSays=dict(panels=[3, 5, 10, 12, 17, 20], alias={}),
 timeline=[dict(year='750–1200', text='Europeans became aware of Islamic knowledge, especially in medicine and mathematics.')])
c.write([('scribe', 'scribe', 'a person whose job is copying written information'), ('navigation', 'navigation', 'the act of planning and directing the movement of a ship, plane, or other vehicle'), ('algebra', 'algebra', 'a type of advanced mathematics'),
 ('stucco', 'stucco', 'a type of rough plaster; a material used to make walls'), ('calligraphy', 'calligraphy', 'artistic handwriting')],
 'House of Learning Explorer', 'These questions come from the Teacher Guide. The answers come from the guide or from the book. Say yours first, then compare.', 'One question is from the unit test. The practice questions were written for this comic from the book.')
cols = ['#8c2f1f', '#b98b4a', '#2f6f94', '#5b7a3a', '#7a4a86']
tiles = ''.join(f'<rect x="{110 + (i % 5) * 285}" y="{330 + (i // 5) * 265}" width="240" height="225" rx="18" fill="#fbf3da" stroke="{cols[i % 5]}" stroke-width="9"/><text x="{230 + (i % 5) * 285}" y="{505 + (i // 5) * 265}" fill="{cols[i % 5]}">{i}</text>' for i in range(10))
(c.C / '07-ten-numerals.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><style>text{{font-family:Georgia,serif;font-weight:700;font-size:180px;text-anchor:middle}}</style><rect width="1600" height="900" fill="#ecdcb4"/>{tiles}</svg>')
