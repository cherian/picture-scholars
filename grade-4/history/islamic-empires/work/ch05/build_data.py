import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); from build_lib import Chapter
c = Chapter(__file__, 'ch05-crusades', '34 to 43', dict(a='A Call for Help', b='War', c='Richard and Saladin', d='After the Crusades'))
P = c.panel
NOONE = ' Absolutely no people, no figures and no silhouettes anywhere.'
P('a', 34, 'the-emperor-needs-help', 'Near the end of the 1000s, Seljuk Turks were conquering parts of the Byzantine Empire. The emperor, Alexius I, asked Pope Urban II for help.',
  'Near the end of the 1000s, the Byzantine emperor, Alexius I, asked Pope Urban II for help. Seljuk Turks were conquering parts of the Byzantine Empire.',
  'In a palace room with plain marble walls, {ALEXIUS_I} stands and gives urgent instructions to exactly one messenger in a plain brown travel cloak, who bows his head and listens. No letters or papers.',
  [('Alexius', 'Ask the pope to help us!')], 'Emperor Alexius gives urgent instructions to a messenger.', core=True)
P('a', 34, 'holy-land-map', 'Muslims controlled Jerusalem and Palestine, known as the Holy Land. Jesus had once lived there. The emperor asked Christians to unite and conquer it.',
  'Muslims also had control of Jerusalem and Palestine, known as the Holy Land. The Holy Land (present-day Israel and Palestine) was the place in the Middle East where Jesus had once lived.', None,
  [('Map guide', 'Find Jerusalem at pin 1.')], 'A map with the Holy Land shaded and pins for Jerusalem and Constantinople.', map='holyland', core=True)
c.panels[-1]['img'] = '02-holy-land-map.svg'
P('a', 34, 'a-difficult-journey', 'For hundreds of years, Christian pilgrims had traveled to the Holy Land to pray. Now Turkish conquests made the journey difficult.',
  'During most of that time, many Christian pilgrims traveled to the Holy Land to pray and to visit the places sacred to Christianity. But Turkish conquests had made traveling to the Holy Land difficult.',
  'Exactly four tired medieval Christian pilgrims, two men and two women in plain brown and gray wool cloaks with walking sticks and small bags, pause on a rocky, dusty road in dry hills and look ahead with worry. No weapons.',
  [('Pilgrim', 'This journey is much harder now.')], 'Four tired pilgrims pause on a rocky road.')
P('a', 36, 'the-popes-speech', 'In 1095, Pope Urban II gave a stirring speech in a field. He urged all Christians to free the Holy Land. It was a powerful call for war.',
  'He delivered a stirring speech in 1095, urging all Christians to free the Holy Land. The Christians, assembled in a field, listened to Urban’s powerful call for war against the Muslims.',
  'In an open green field under a wide sky, {URBAN_II} stands on a low wooden platform with one arm raised, speaking to a large crowd of medieval European men and women in plain wool clothes and a few knights in mail, all seen from behind.',
  [('Pope Urban II', 'I call on all Christians to free the Holy Land!')], 'Pope Urban II speaks to a crowd in a field.', core=True, vocab=['cause'])
P('a', '36-37', 'marching-off', 'Many people were eager to take up this cause. Within a month, crusaders from western Europe were marching off to war.',
  'Within a month, crusaders from western Europe were marching off to war.',
  'A long column of medieval European crusaders marches away along a country road between green fields: knights in mail on horseback and men on foot with plain shields and spears held upright. Nobody is fighting. Shields and cloth have no emblems.',
  [('Crusader', 'It is a long march to the Holy Land.')], 'A long line of crusaders marches down a country road.', core=True, vocab=['crusader'])
P('b', 37, 'a-word-for-the-wars', 'In Europe, these wars were called the Crusades. The word comes from crux, the Latin word for “cross.”',
  'In Europe, these wars were called the Crusades. The word “crusade” comes from the Latin word crux meaning “cross.”',
  'In a simple medieval European cottage, one woman in a plain gray wool dress and white head cloth sits by a window, sewing a plain red cloth cross onto a folded white cloak. Exactly one person.',
  [('Seamstress', 'The word crusade comes from the word for cross.')], 'A woman sews a red cloth cross onto a white cloak.', core=True)
P('b', 37, 'invaders', 'Muslims had a different name for the wars: “the Frankish invasions.” They saw the Christian armies as invaders of their land.',
  'Among Muslims, these wars were called “the Frankish invasions.” Muslims saw the Christian armies as invaders of their land.',
  'On top of a plain pale stone city wall, exactly three worried Muslim townspeople, an older man in a white turban, a woman with a head covering and a young guard in a plain helmet with his spear resting upright, look out at a faint line of dust on the far horizon.',
  [('Guard', 'An army is coming. They want our land.')], 'Three people on a city wall watch dust rise on the horizon.', core=True)
P('b', 37, 'a-sad-chapter', 'The fighting lasted nearly two hundred years. The crusaders attacked Muslims, Jews, and eastern Christians, whom they called heretics. It was a sad chapter in history.',
  'These clashes, from 1095 to 1272, were a sad chapter in history. They attacked not only Muslims, but also Jews and eastern Christians, whom they also considered heretics. The result was nearly two hundred years of gruesome warfare.',
  'A silent, empty stone street in a medieval Middle Eastern town at dusk under gray clouds. All the doors and shutters are closed, and one small clay lamp burns on a doorstep.' + NOONE + ' No damage, no fire, no weapons.',
  [('Storyteller', 'So many people suffered in these wars.')], 'An empty town street at dusk with one small lamp burning.', core=True, vocab=['heretic'])
P('b', 38, 'eight-crusades', 'Europeans sent eight Crusades. Only the First Crusade brought them military success. They gained Jerusalem, but over time the Muslims gained back all the land they had lost.',
  'The Europeans sent eight Crusades from Europe. Only the First Crusade brought the Europeans military success. They gained some territory in Palestine, including Jerusalem. Over time, however, the Muslims gained back all the territory they had lost.',
  'A small fleet of medieval European wooden sailing ships with plain cream sails crosses a blue sea under a bright cloudy sky, seen from a distance. No flags or emblems, and no people can be made out.',
  [('Storyteller', 'Europe sent one Crusade after another.')], 'Wooden ships with plain sails cross the sea.')
P('c', '38-39', 'saladin', 'The Third Crusade had famous leaders on both sides. The Muslims were led by Saladin, the sultan, or ruler, of Egypt and Syria. He was courageous and skillful, and he united Muslims from many lands.',
  'The Muslims were led by Saladin, the sultan, or ruler, of Egypt and Syria. He was a courageous and skillful leader. He managed to unite Muslims from Egypt, Syria, Palestine, and Iraq.',
  'Outside a large plain cream tent in dry hills, {SALADIN} stands in the center and speaks calmly with exactly four Muslim leaders in plain robes of different colors and turbans, who listen with respect.',
  [('Saladin', 'We must stand together.')], 'Saladin speaks with four leaders outside a tent.', core=True)
P('c', 39, 'a-builder-too', 'Saladin did more than lead armies. He founded Islamic schools and universities.',
  'He founded Islamic schools and universities. He also strengthened the army.',
  'In the sunny courtyard of a new school of pale stone with plain arches, {SALADIN} looks on with a small smile as one teacher in a blue robe and white turban talks with exactly three young students who sit on a mat with closed plain books. No writing anywhere.',
  [('Saladin', 'I am glad to found new schools.')], 'Saladin visits a teacher and three students in a school courtyard.')
P('c', '39-40', 'jerusalem-unharmed', 'In 1187, a truce failed, and Saladin soon recaptured Jerusalem. He did not let his soldiers kill the people who lived there. He left its shrines and churches unharmed.',
  'Soon, he had recaptured Jerusalem. Saladin did not allow his soldiers to kill the inhabitants of Jerusalem. He left the holy city’s shrines and churches unharmed.',
  'On a calm street of {JERUSALEM} {SALADIN} stands with one palm held out to stop exactly two of his soldiers, whose swords are sheathed. Behind him, a small family, a mother, a father and a child, stand safe in the doorway of their home. A plain undamaged stone church rises in the background.',
  [('Saladin', 'Do not kill the people of this city.')], 'Saladin holds out his hand to stop his soldiers as a family stands safe in a doorway.', core=True)
P('c', '38-40', 'richard-the-lionhearted', 'The pope called for a new Crusade. King Richard I of England answered. People called him Richard the Lionhearted. He was brave, and men were willing to follow him into battle.',
  'The pope called for a new Crusade after the Muslim capture of Jerusalem. King Richard responded to the call. He was brave in warfare, a fearless leader whom men were willing to follow into battle.',
  '{RICHARD_I} sits on a brown horse on a green hill in England and looks back over his shoulder to encourage a group of knights in mail riding behind him. Swords are sheathed. No flags or emblems.',
  [('Richard', 'Who will follow me?')], 'King Richard sits on his horse in front of his knights.', core=True)
P('c', 40, 'everything-for-sale', 'A Crusade cost a lot of money. It is said that Richard put everything he owned up for sale to pay for it.',
  'It is said that he put everything he owned up for sale to raise money for the Third Crusade.',
  'In a medieval English stone hall, {RICHARD_I} stands beside a long table piled with his silver cups, plain rolled cloth, candlesticks and a carved wooden chest, while exactly two merchants in plain wool robes look over the goods with interest.',
  [('Richard', 'Sell it all! We need money for the Crusade.')], 'Merchants look over King Richard’s cups, cloth, and chest.')
P('c', 40, 'brave-enemies', 'Each leader thought the other was an infidel. Each believed the Holy Land should be his. But they admired each other’s bravery and skill.',
  'They were both convinced that the other was an infidel and that the Holy Land should be theirs. But they admired each other’s bravery and skill in battle.',
  'At dusk, {SALADIN} stands alone on a rocky hill and looks thoughtfully across a wide valley toward the tiny campfires and tents of a distant army. Exactly one person.',
  [('Saladin', 'Richard is my enemy, but he is brave.', 'thought')], 'Saladin looks across a valley at the campfires of a distant army.', core=True, vocab=['infidel'])
P('c', 41, 'an-agreement', 'Richard never did retake Jerusalem. But the two sides came to an agreement. Christians could make pilgrimages to the Holy Land if they came unarmed, without weapons.',
  'The crusaders under Richard never did retake Jerusalem. However, the two sides came to an agreement. Saladin permitted Christians to make pilgrimages to the Holy Land, provided they came unarmed.',
  'At an open stone gate of {JERUSALEM} exactly four Christian pilgrims, two men and two women in plain brown and gray wool cloaks with walking sticks and no weapons, walk in past one calm Muslim guard in a white turban, who gestures for them to enter.',
  [('Pilgrim', 'We carry no weapons. We came to pray.')], 'Unarmed pilgrims walk through a gate of Jerusalem past a calm guard.', core=True)
P('d', 41, 'learning-from-each-other', 'The wars left Muslims and Christians distrustful of each other. But they also learned from each other. By 1140, universities in western Europe taught the Arabic language.',
  'Years of brutal warfare left Muslims and Christians suspicious and distrustful of each other. Nevertheless, the Crusades allowed European nobles and Muslim leaders to learn from each other. By 1140, universities in western Europe taught the Arabic language.',
  'In a stone classroom in medieval western Europe, one teacher, an older man in a long dark robe, speaks to exactly four young male students in plain wool robes who sit on wooden benches and listen eagerly. Closed plain books lie on the benches. No boards and no writing.',
  [('Professor', 'Today we will learn a new word in Arabic.')], 'A teacher speaks to four students in a stone classroom.', core=True)
P('d', '41-43', 'constantinople-falls', 'Another group of Turks, the Ottomans, grew powerful. They gathered many ships and warriors. On May 29, 1453, they captured Constantinople and changed its name to Istanbul.',
  'The Ottomans gathered a large fleet of ships and many warriors for an attack on Constantinople. On May 29, 1453, the Ottomans captured this prize of the Byzantine Empire. They changed its name to Istanbul, from a Greek word meaning “into the city.”',
  'A large fleet of plain wooden ships with cream sails and oars spreads across a blue sea in front of {CONSTANTINOPLE} It is seen from far away on a hazy morning before any fighting. No smoke, no flags and no emblems.',
  [('Storyteller', 'So many ships! The Ottomans are ready.')], 'A large fleet of ships gathers in front of the walls of Constantinople.', core=True)
P('d', 43, 'stopped-in-europe', 'The Ottomans pushed into southeastern Europe. They were halted at Vienna in 1529. In 1571, the navies of western Europe defeated them. They stopped expanding into Europe.',
  'They were halted first in 1529 at Vienna, in present-day Austria. In 1571 the navies of western Europe dealt the Ottomans a decisive defeat. The Ottomans stopped expanding into Europe.',
  'Seen from a distance on a cold, rainy autumn day, the strong stone walls and church spire of the city of Vienna in the 1500s stand beyond a muddy plain. On the plain, rows of plain round tents are being packed onto wagons by tiny distant figures. Nobody is fighting.',
  [('Storyteller', 'The army had to stop at Vienna.')], 'Tents are packed up on a muddy plain outside the walls of Vienna.')
P('d', 43, 'gifts-that-last', 'Islam influenced people around the world. We still use its advances in science and mathematics. We still marvel at its art.',
  'Islam influenced people around the world. We still benefit from its scientific and mathematical advances. We still marvel at the riches of its art.',
  'A warm still-life on a wooden table beside an arched window: a smooth plain round brass astrolabe without markings, a closed leather book with a plain cover, a blue and white bowl painted with geometric stars, and a few bright star-shaped tiles.' + NOONE,
  [('Storyteller', 'We still enjoy these gifts today.')], 'An astrolabe, a book, a painted bowl, and star-shaped tiles on a table.', core=True)

Q = c.quiz
Q('mc-1', 1, 'Whom did Emperor Alexius I ask for help?', ['Saladin', 'King Richard', 'Pope Urban II', 'Ibn Sina'], 2, 'The Byzantine emperor asked Pope Urban II for help. (p. 34)', 'Near the end of the 1000s, the Byzantine emperor, Alexius I, asked Pope Urban II for help.')
Q('mc-2', 2, 'Who does the book say had once lived in the Holy Land?', ['Jesus', 'Richard', 'Urban II', 'Alexius I'], 0, 'The Holy Land was the place where Jesus had once lived. (p. 34)', 'The Holy Land (present-day Israel and Palestine) was the place in the Middle East where Jesus had once lived.')
Q('mc-3', 4, 'In what year did Pope Urban II give his speech?', ['1140', '1095', '1453', '1187'], 1, 'He delivered a stirring speech in 1095. (p. 36)', 'He delivered a stirring speech in 1095, urging all Christians to free the Holy Land.')
Q('mc-4', 6, 'What does the Latin word crux mean?', ['King', 'Ship', 'Desert', 'Cross'], 3, 'The word “crusade” comes from crux, meaning “cross.” (p. 37)', 'The word “crusade” comes from the Latin word crux meaning “cross.”')
Q('mc-5', 7, 'How did Muslims see the Christian armies?', ['As teachers of Arabic', 'As invaders of their land', 'As friendly traders', 'As lost travelers'], 1, 'Muslims saw them as invaders of their land. (p. 37)', 'Muslims saw the Christian armies as invaders of their land.')
Q('mc-6', 9, 'Which Crusade brought the Europeans military success?', ['The First Crusade', 'The Third Crusade', 'The Fifth Crusade', 'The Eighth Crusade'], 0, 'Only the First Crusade brought the Europeans military success. (p. 38)', 'Only the First Crusade brought the Europeans military success.')
Q('mc-7', 10, 'Who led the Muslims in the Third Crusade?', ['Alexius I', 'Urban II', 'Saladin', 'Richard I'], 2, 'Saladin was the sultan of Egypt and Syria. (p. 39)', 'The Muslims were led by Saladin, the sultan, or ruler, of Egypt and Syria.')
Q('mc-8', 12, 'What did Saladin do with Jerusalem’s shrines and churches?', ['He sold them', 'He moved them to Egypt', 'He turned them into markets', 'He left them unharmed'], 3, 'He left the holy city’s shrines and churches unharmed. (p. 40)', 'He left the holy city’s shrines and churches unharmed.')
Q('mc-9', 14, 'How is it said that Richard raised money for the Third Crusade?', ['He found buried gold', 'He put everything he owned up for sale', 'He borrowed it from Saladin', 'He taught at a university'], 1, 'It is said that he put everything he owned up for sale. (p. 40)')
Q('mc-10', 16, 'How did Christian pilgrims have to come to the Holy Land after the agreement?', ['Unarmed', 'By ship', 'On horseback', 'At night'], 0, 'Saladin permitted pilgrimages, provided the Christians came unarmed. (p. 41)', 'Saladin permitted Christians to make pilgrimages to the Holy Land, provided they came unarmed.')
Q('mc-11', 17, 'What does the book say universities in western Europe taught by 1140?', ['The history of China', 'How to build ships', 'The Arabic language', 'How to make tiles'], 2, 'By 1140, they taught the Arabic language. (p. 41)', 'By 1140, universities in western Europe taught the Arabic language.')
Q('mc-12', 18, 'What new name did the Ottomans give Constantinople?', ['Vienna', 'Baghdad', 'Damascus', 'Istanbul'], 3, 'They changed its name to Istanbul. (p. 43)', 'They changed its name to Istanbul, from a Greek word meaning “into the city.”')
Q('mc-13', 19, 'Where were the Ottomans halted first in 1529?', ['Vienna', 'Jerusalem', 'Mecca', 'England'], 0, 'They were halted at Vienna, in present-day Austria. (p. 43)', 'They were halted first in 1529 at Vienna, in present-day Austria.')
Q('mc-unit-q10', 4, 'Who urged Christians to free the shrines of the Holy Land from the Muslims?', ['Saladin', 'Avicenna', 'Pope Urban II', 'Genghis Khan'], 2, 'Pope Urban II urged all Christians to free the Holy Land. (p. 36)', unit=True)
Q('mc-unit-q11', 18, 'In 1453, the Ottoman Turks succeeded in capturing', ['Medina.', 'Constantinople.', 'Spain.', 'Mecca.'], 1, 'The Ottomans captured Constantinople on May 29, 1453. (pp. 41–43)', unit=True)
BANK = ['to change from one belief or religion to another', 'a high tower on a mosque, from which Muslims may be called to prayer', 'related to religion; holy', 'to think quietly or carefully about something',
        'a religious official who calls Muslims to prayer', 'a place of worship for Muslims', 'a journey undertaken for a religious purpose', 'a person who does not accept or follow the ideas of a particular religion', 'someone chosen by God to bring a message to people']
Q('mc-unit-q15', 8, 'Match the word to its meaning: heretic', BANK, 7, 'The crusaders considered Jews and eastern Christians heretics. (p. 37)', unit=True)

F = c.fib
F(3, 'Turkish conquests made traveling to the Holy Land difficult.', True, 'Many Christian pilgrims had traveled there to pray. (p. 34)', 'But Turkish conquests had made traveling to the Holy Land difficult.')
F(5, 'It took ten years for the first crusaders to march off to war.', False, 'They were marching within a month. (p. 37)', 'Within a month, crusaders from western Europe were marching off to war.')
F(9, 'The Europeans sent eight Crusades.', True, 'Only the First Crusade brought them military success. (p. 38)', 'The Europeans sent eight Crusades from Europe.')
F(11, 'Saladin founded schools and universities.', True, 'He also strengthened the army. (p. 39)', 'He founded Islamic schools and universities.')
F(13, 'King Richard I was the king of France.', False, 'He was King Richard I of England. (pp. 38–39)', 'King Richard I of England, known as Richard the Lionhearted.')
F(15, 'Richard and Saladin admired each other’s bravery.', True, 'They admired each other’s bravery and skill in battle. (p. 40)', 'But they admired each other’s bravery and skill in battle.')
F(16, 'The crusaders under Richard captured Jerusalem.', False, 'They never did retake Jerusalem. (p. 41)', 'The crusaders under Richard never did retake Jerusalem.')
F(19, 'The navies of western Europe defeated the Ottomans in 1453.', False, 'That defeat was in 1571. (p. 43)', 'In 1571 the navies of western Europe dealt the Ottomans a decisive defeat.')

c.bank('Book words 1', ['garden'], [(36, 'He delivered a stirring ___ in 1095, urging all Christians to free the Holy Land.', 'speech'), (37, 'These clashes, from 1095 to 1272, were a sad ___ in history.', 'chapter'), (39, 'He was a courageous and skillful ___.', 'leader'), (39, 'He founded Islamic ___ and universities.', 'schools')])
c.bank('Book words 2', ['winter'], [(41, 'However, the two sides came to an ___.', 'agreement'), (41, 'By 1140, universities in western Europe taught the Arabic ___.', 'language'), (43, 'The Ottomans stopped expanding into ___.', 'Europe'), (43, 'We still marvel at the riches of its ___.', 'art')])

A = c.ask
A(1, 'Why did Pope Urban II call for war against the Muslims?', 'The Byzantine emperor asked for help in turning back the Seljuk Turks, who were conquering parts of the Byzantine Empire and making it difficult for Christians to visit the Holy Land.', [('The emperor asked for help.', 34), ('Traveling to the Holy Land was difficult.', 34)], core=True)
A(3, 'Who were the Crusaders?', 'The Crusaders were European Christians who went to the Middle East to try to take back control of the Holy Land and other territories from the Muslims.', [('Where they came from.', 37), ('What they wanted to control.', 37)])
A(5, 'Did the Crusades succeed in freeing the Holy Land from Muslim rule?', 'The Crusades succeeded for only a short time. By the time they ended, the Muslims had regained control of the Holy Land.', [('The success of the First Crusade.', 38), ('What the Muslims gained back.', 38)], core=True)
A(6, 'Who were Richard the Lionhearted and Saladin?', 'In the Third Crusade, Richard was the leader of the Crusaders (Christians). Saladin was leader of the Muslims. Richard was king of England, and Saladin was the Sultan of Egypt and Syria.', [('Who Richard was.', '38-39'), ('Who Saladin was.', 39)], core=True)
A(7, 'What was the outcome of the Third Crusade?', 'The Crusaders did not recapture Jerusalem, but Christian pilgrims were allowed to visit Jerusalem as long as they did not carry any weapons.', [('The crusaders never did retake Jerusalem.', 41), ('Pilgrims came unarmed.', 41)], core=True)
A(9, 'What did the Ottoman Turks accomplish in 1453?', 'They captured Constantinople, which had been the center of the Byzantine Empire for more than 1,100 years.', [('The city they captured.', '41-43'), ('It had been the center of the Byzantine Empire.', 41)])

T = c.think
T('why', 'Why did the emperor ask Christians from the west to help?', [('Seljuk Turks were conquering parts of the Byzantine Empire.', 34), ('He cleverly stressed the need for all Christians, whether they were from the west or the east, to unite against Muslims.', 34)],
  'The emperor asked for help because...', [('The Seljuk Turks were conquering parts of his empire.', 34), ('He wanted all Christians to unite.', 34)], 'When is it smart to ask for help?')
T('compare', 'How were Richard and Saladin alike, and how were they different?', [('Both Richard and Saladin were men of courage and were willing to fight for their religions.', 40), ('They admired each other’s bravery and skill in battle.', 40)],
  'Both leaders... But Richard... and Saladin...', [('Both were men of courage.', 40), ('They led different sides and followed different religions.', '39-40')], 'Can you admire someone you disagree with?')
T('whatif', 'What might have happened if Richard and Saladin had not come to an agreement?', [('The two sides came to an agreement.', 41), ('Saladin permitted Christians to make pilgrimages to the Holy Land, provided they came unarmed.', 41)],
  'Without an agreement, the two sides might...', [('Maybe the fighting would go on.', 41), ('Maybe pilgrims could not visit the Holy Land.', 41)], 'What does each side give up in a fair agreement?')
T('judge', 'Which effect of the Crusades mattered more: the distrust or the learning?', [('Years of brutal warfare left Muslims and Christians suspicious and distrustful of each other.', 41), ('The Crusades allowed European nobles and Muslim leaders to learn from each other.', 41)],
  'I think... mattered more because...', [('Use a fact about the distrust.', 41), ('Use a fact about learning. Either opinion can work.', 41)], 'How can people learn from each other without a war?')

c.extra = dict(
 bq=dict(question='What events caused the First Crusade?', placeholder='Think about the Seljuk Turks, the emperor, and the pope.', boardTitle='What led to the First Crusade',
  reasons=[['The emperor asked for help', 'Seljuk Turks were conquering parts of the Byzantine Empire.', 1], ['The journey was difficult', 'Turkish conquests made it hard for pilgrims to reach the Holy Land.', 3], ['The pope’s speech', 'In 1095, Pope Urban II urged all Christians to free the Holy Land.', 4]],
  summary='Seljuk Turks were conquering parts of the Byzantine Empire. Muslims also controlled the Holy Land, and traveling there had become difficult. The Byzantine emperor asked the pope for help, and Pope Urban II called on Christians to go to war.'),
 order=dict(title='Put the Crusades and the Ottomans in order', prompt='Use the years in the book.', steps=[
  dict(id='o1', text='Pope Urban II gives his speech.', year=1095, yearText='1095', evidence='He delivered a stirring speech in 1095, urging all Christians to free the Holy Land.'),
  dict(id='o2', text='Saladin becomes sultan of Egypt and Syria.', year=1169, yearText='1169', evidence='Saladin became sultan of Egypt and Syria in 1169.'),
  dict(id='o3', text='A truce fails, and Saladin begins to reconquer the Holy Land.', year=1187, yearText='1187', evidence='After a truce with the crusaders failed in 1187, Saladin began to reconquer areas of the Holy Land.'),
  dict(id='o4', text='The Ottomans capture Constantinople.', year=1453, yearText='1453', evidence='On May 29, 1453, the Ottomans captured this prize of the Byzantine Empire.'),
  dict(id='o5', text='The navies of western Europe defeat the Ottomans.', year=1571, yearText='1571', evidence='In 1571 the navies of western Europe dealt the Ottomans a decisive defeat.')]),
 cause=[dict(id='c1', cause='Turkish conquests', effect='Traveling to the Holy Land was difficult.', evidence='But Turkish conquests had made traveling to the Holy Land difficult.'),
  dict(id='c2', cause='A truce with the crusaders failed.', effect='Saladin began to reconquer areas of land.', evidence='After a truce with the crusaders failed in 1187, Saladin began to reconquer areas of the Holy Land.'),
  dict(id='c3', cause='Years of brutal warfare', effect='Muslims and Christians were suspicious and distrustful of each other.', evidence='Years of brutal warfare left Muslims and Christians suspicious and distrustful of each other.')],
 comicSays=dict(panels=[1, 4, 7, 10, 13, 16], alias={}),
 timeline=[dict(year='1096–1099', text='The First Crusade. Pope Urban II had called for it in 1095.'), dict(year='1187', text='Saladin reclaimed Jerusalem.'),
  dict(year='1192', text='At the end of the Third Crusade, Richard the Lionhearted and Saladin arrived at a compromise regarding the Holy Land.'), dict(year='1453', text='The Ottoman Turks captured Constantinople and renamed it Istanbul.')])
c.write([('cause', 'cause', 'something that a group of people believe in or fight for'), ('crusader', 'crusader', 'someone who participated in religious wars during the Middle Ages in which Christians from Europe attempted to take back the Holy Land and other territories from Muslims in the Middle East'),
 ('heretic', 'heretic', 'a person who does not accept or follow the ideas of a particular religion'), ('infidel', 'infidel', 'someone who does not believe in a certain religion or rejects its teachings')],
 'Crusades History Explorer', 'These questions and answers come from the Teacher Guide. Say yours first, then compare.', 'Some questions are from the unit test. The practice questions were written for this comic from the book.')
