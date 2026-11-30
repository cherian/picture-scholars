"""Build Chapter 3 from the approved Reader and Teacher Guide extracts."""
from pathlib import Path
import base64
import io
import json
import re
from PIL import Image, ImageDraw

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch03-two-churches'
CH.mkdir(exist_ok=True)
(W / 'assets').mkdir(exist_ok=True)

SUFFIX = (' Keep all faces and action below the upper quarter, with sky or the same room continuing naturally to every edge.'
          ' No frame, border, inset, white margin or blank band.'
          ' ONLY the people this scene names appear: no extra onlookers.'
          ' No town, castle, houses or bridge anywhere unless this scene names them.'
          ' ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.')
EARLY = ' This is an early scene: no Gothic architecture, pointed arches, spires, pointed bishop mitres, papal triple crowns, plate armor or high-medieval castles.'
panels, scenes = [], []


def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False, mapkey=None, early=True):
    n = len(panels) + 1
    stem = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=stem + ('.svg' if mapkey else '.webp'),
               alt=caption, caption=caption, book=book,
               bubbles=[dict(who='Guide', kind='speech', text=bubble, x=6, y=5, w=88, notail=True)],
               vocab=list(vocab))
    if core:
        row['core'] = True
    if mapkey:
        row['map'] = mapkey
    else:
        scenes.append((stem, scene + (EARLY if early else '') + SUFFIX))
    panels.append(row)


# A. The Bishop of Rome: printed pages 16–17, six panels.
p('a', 'rome-still-a-city', 16,
  'Rome was smaller after the empire fell, but its people still needed food and supplies.',
  'Although the city of Rome was much smaller after the fall of the Western Roman Empire, it was still a city. People living in the city needed food and other supplies.',
  'A quiet street in {ROME_LATE}. Exactly two ordinary residents in plain wool tunics stand beside an empty wicker food basket. One adult woman and one adult man; no stalls or animals.',
  'An empire had fallen. A city still needed food.', core=True)
p('a', 'food-from-farms', 16,
  'Food for city people had to come from farming areas outside Rome.',
  'Food has to come from farming areas outside the city.',
  'A small early-medieval field outside Rome, without the city in view. Exactly one farmer in a simple brown wool tunic gathers grain beside a filled wicker basket. Open fields, no animals or buildings.',
  'City life depended on food from farms.')
p('a', 'who-would-organize', 16,
  'After the empire fell, no one was in charge of arranging supplies for Rome.',
  'After the fall of the empire, however, there was no one to take charge and arrange to bring these kinds of supplies into Rome. Who would perform those duties now?',
  'An empty late-Roman administrative room with a plain wooden chair behind a bare table and empty shelves. The room has round-arched openings and a timber ceiling. No people, food, coins or scrolls.',
  'Who would take charge now?', core=True)
p('a', 'leo-and-attila', 16,
  'The Reader recalls Pope Leo I, Rome’s bishop, talking Attila out of attacking Rome.',
  'Remember when Attila the Hun almost attacked Rome? The person who talked him out of doing that was Pope Leo I, Rome’s bishop.',
  '{LEO} faces {ATTILA} in open Italian countryside. Both men stand calmly with empty hands; exactly two people. No soldiers, horses, halo, angels, weapons or buildings. A quiet conversation, no battle.',
  'Rome’s bishop was already an important figure.', ['bishop'])
p('a', 'two-titles-growing-power', 16,
  'Pope means bishop of Rome. As the emperor’s power faded, the bishop’s power grew.',
  'The term pope is another title given to the bishop of Rome. There was still an emperor at that time, but the power of the emperor was fading fast. The power of Rome’s bishop, on the other hand, was growing.',
  '{LEO} stands alone in a plain late-Roman stone hall with round arches. Calm, serious expression and open empty hands; exactly one person. No throne, crown, papers or religious visions.',
  'Two titles: pope and bishop of Rome.', ['bishop'], core=True)
p('a', 'gregory-an-example', 17,
  'Pope Gregory I was one example of a powerful pope in the Middle Ages.',
  'Popes in the Middle Ages, such as Pope Gregory I, shown here, often had a lot of power.',
  'Pope Gregory I, a middle-aged man with a receding hairline and short brown beard, wears a plain cream robe and muted brown mantle. He sits alone in a simple wooden chair inside a stone room with round arches. Bare head, exactly one person, no crown, writing or attendants.',
  'The Reader gives Gregory I as another example.')

# B. The Victors Convert: printed page 18, six panels.
p('b', 'germanic-victors', 18,
  'Many Germanic groups conquered Roman lands.',
  'Many Germanic groups conquered the Roman lands.',
  'Exactly two Germanic travelers in plain wool tunics, trousers and cloaks stand beside a worn late-Roman stone road in open countryside. No battle, weapons, animals or buildings. A quiet arrival in former Roman lands.',
  'The victors had taken Roman lands.', ['victor'])
p('b', 'converts-to-christianity', 18,
  'Many people who took Rome’s lands eventually converted to Christianity.',
  'Rome was a Christian empire when it fell in 476, and many of the people who took Rome’s lands eventually converted to Christianity.',
  'Inside a modest early-medieval Christian church with round arches, exactly two Germanic adults in simple wool clothing listen to one {BISHOP_WEST}. No baptism, physical ritual, raised weapons, writing or ornate furnishings. Three people in total.',
  'Many conquerors adopted Rome’s religion.', ['Christian', 'convert'], core=True)
p('b', 'customs-and-traditions', 18,
  'The newcomers also adopted Roman customs, or traditions.',
  'They also adopted Rome’s customs, or traditions.',
  'Exactly one Roman adult and one Germanic adult, both in modest late-antique wool clothing, sit talking at a plain wooden table in a stone room. Their gestures show a calm exchange. No food ritual, religious ceremony or visible writing.',
  'A custom is a way of doing something.', ['custom'])
p('b', 'speaking-latin', 18,
  'Many newcomers began speaking Rome’s language, Latin.',
  'Many also began to speak the language of Rome.',
  'Exactly two early-medieval adults in plain wool tunics talk face to face beside a low round-arched stone doorway. One speaks while the other listens. No scrolls, signs, symbols or other buildings.',
  'Rome’s language lived on.', core=True)
p('b', 'romance-languages', 18,
  'Over hundreds of years, Latin developed into related languages, including French, Italian, and Spanish.',
  'That is why modern French, Italian, and Spanish are called Romance languages. These languages developed from the Latin language of Rome over hundreds of years.',
  'A close, natural view of exactly three ordinary early-medieval adults in plain wool clothing talking together in a quiet stone courtyard. No national costumes, flags, written words or map. This is an illustration of spoken language, not a scene of modern France, Italy or Spain.',
  'Languages changed slowly over hundreds of years.')
p('b', 'roman-laws-survive', 18,
  'The conquerors admired Rome and kept many Roman laws and customs.',
  'Even though newcomers had conquered Rome, they admired what it stood for. It had been the center of the most powerful empire for hundreds of years. Rome’s conquerors respected and held on to many Roman laws and customs. They also kept the Latin language and the Roman religion.',
  'Exactly two early Germanic adults in plain wool tunics and trousers talk inside a simple late-Roman hall with round arches and stone columns. One holds a closed unmarked scroll; the other listens. No crowns, guards or open writing.',
  'Conquest did not erase everything Roman.', ['custom'])

# C. Rome's bishop claims wider power: printed pages 19–20, seven panels.
p('c', 'no-western-emperor', 19,
  'Without a western emperor, the bishop of Rome became the city’s most important official.',
  'When there was no longer a western emperor, the bishop of Rome became the most important official in the city.',
  'One {BISHOP_WEST} stands alone in an unadorned late-Roman stone hall, hands empty, facing the viewer. Exactly one person. No imperial crown, throne, soldiers, food distribution or documents.',
  'The emperor was gone. The bishop’s importance grew.', core=True)
p('c', 'leos-wider-claim', 19,
  'Leo claimed that the bishop of Rome’s power reached beyond the city.',
  'Pope Leo said that the bishop of Rome was the most important official in the Christian Church. He claimed that his power as bishop of Rome reached far beyond the city of Rome itself.',
  '{LEO} speaks to exactly one adult listener in a plain brown wool tunic in a quiet stone room with round arches. Leo gestures with one open hand; the listener stands. No throne, kneeling, map, crown or writing.',
  'This was Leo’s claim about Church leadership.')
p('c', 'leos-peter-argument', 20,
  'Leo said his authority came from Jesus through Saint Peter, whom Jesus chose to head the Church.',
  'He claimed that the power of the bishop of Rome came from Jesus himself, through Saint Peter. Leo said that Jesus chose Peter to be the head of the Church.',
  '{LEO} stands alone speaking thoughtfully in a simple late-antique stone room with a timber ceiling. Exactly one person, empty hands. Do not depict Jesus, Peter, a vision, halo, supernatural light or a transfer of power; the written caption attributes Leo’s belief.',
  'Leo’s argument rested on a religious belief.', core=True)
p('c', 'belief-about-peter', 20,
  'According to Christian belief, Peter went from Jerusalem to Rome. Leo’s supporters believed he became Rome’s first bishop.',
  'According to Christian belief, Peter left Jerusalem after Jesus was killed and went to Rome. Leo and his supporters believed that Peter became the first bishop of Rome.',
  '{LEO} talks with exactly one adult supporter in a plain gray wool tunic. Both sit on simple wooden stools in a stone room. No book, map, travel montage, halo, image of Peter or supernatural scene. Their discussion illustrates a belief, not a witnessed event.',
  'The Reader keeps these beliefs clearly attributed.')
p('c', 'heirs-and-papa', 20,
  'Leo’s argument made later bishops heirs to Peter’s position. Papa, meaning father, gave us the word pope.',
  'The bishops of Rome that followed him were heirs to Peter’s position as head of the Christian Church. Using this argument, Leo and those who followed him claimed that they were the papa (from which we get the word pope), or father, of the Christian Church.',
  'A single {BISHOP_WEST} sits thoughtfully in a plain wooden chair inside an early church with round arches. Exactly one person, bare head and empty hands. No throne, crown, family, inheritance objects, writing or pictured predecessor.',
  'Heir means someone who receives a position or property.', ['heir'])
p('c', 'power-across-kingdoms', 20,
  'The former empire broke into smaller kingdoms. Rome’s bishop claimed Church leadership across those regions.',
  'With the former Western Roman Empire broken up into many smaller kingdoms and territories, the bishop of Rome, as leader of the Church in all these regions, claimed power throughout Europe.',
  'One {BISHOP_WEST} stands in a simple round-arched church doorway looking out over an empty country path and low grassy hills. Only this church building is visible. Exactly one person, no kingdoms drawn as a map, royal crowns, towns or armed forces.',
  'Church leadership could reach across different kingdoms.')
p('c', 'later-notre-dame', 20,
  'Much later, Notre-Dame Cathedral in Paris was built in the 1100s. It symbolized the Church’s power.',
  'Notre-Dame Cathedral in Paris was built in the 1100s. It is a fine example of Gothic architecture, which became popular in the Western Church of the Middle Ages. It is also a symbol of the power of the Church in the Middle Ages.',
  'A later medieval view of Notre-Dame Cathedral in Paris, the cathedral the Reader dates to the 1100s. Show its stone Gothic exterior with pointed arches and a circular window, from a low side angle. This is explicitly the later cathedral illustration, not an early scene with Leo. The cathedral is the only building, with quiet bare ground and sky; no people, modern restoration, construction machinery or modern city.',
  'This later cathedral shows the Church’s lasting power.', early=False)

# D. The Eastern Empire: printed pages 21–22, eleven panels.
p('d', 'four-eastern-bishops', 21,
  'Four other bishops also saw themselves as Church leaders: Constantinople, Alexandria, Antioch, and Jerusalem.',
  'In fact, there were four other bishops who also viewed themselves as leaders of the Christian Church. These were the bishops of Constantinople, Alexandria, Antioch, and Jerusalem. These cities were all located in the Eastern Roman Empire.',
  'An illustrative group of exactly four eastern bishops standing in an early Byzantine stone hall with round arches. Each follows {BISHOP_EAST}; vary age and beard length so they are four distinct people. They represent the bishops of Constantinople, Alexandria, Antioch and Jerusalem, not a documented meeting. No fifth person, western bishop, emperor, pointed hats or writing.',
  'Rome’s bishop was not the only leader.', core=True)
p('d', 'eastern-capital', 21,
  'In the early 300s, Constantine built a new eastern capital at Byzantium and named it Constantinople.',
  'In the early 300s, Emperor Constantine, the first Christian emperor of the Roman Empire, built a new eastern capital at the site of the ancient Greek city of Byzantium. He named this new capital Constantinople.',
  'A quiet coastal view of the early city of {CONSTANTINOPLE}, illustrating the eastern capital established in the early 300s. Low stone and tiled-roof buildings, round arches and calm water. No people, boats, giant domed cathedral, minarets or visible writing.',
  'Byzantium became the site of a new capital.')
p('d', 'eastern-empire-survives', 21,
  'The Eastern Roman Empire, also called the Byzantine Empire, survived the fall of the western part.',
  'The other part was the Eastern Roman Empire, also known as the Byzantine Empire. In the early 300s, Emperor Constantine, the first Christian emperor of the Roman Empire, built a new eastern capital at the site of the ancient Greek city of Byzantium. He named this new capital Constantinople. While the Western Empire was weakened by internal problems and eventually destroyed by invaders, the Eastern Empire survived.',
  'A broad view of {CONSTANTINOPLE} from the water in clear daylight. Its early Byzantine walls and round-arched stone buildings stand intact, with simple tiled roofs. No people, ships, war, minarets or cathedral from a later period.',
  'The eastern empire continued.')
p('d', 'greek-and-latin', 21,
  'The eastern region was more Greek than Roman. Eastern and western Christians had different languages and cultures.',
  'The eastern part of the empire was more Greek than Roman. Most of its people did not speak Latin or languages that were influenced by Latin.',
  'Exactly two ordinary eastern Roman adults in simple cream and blue wool tunics talk in a plain Byzantine stone room. Round arches and a timber ceiling; no written Greek or Latin, books, flags, royal clothing or extra people.',
  'Eastern culture was more Greek; western culture more Roman.', core=True)
p('d', 'constantinoples-influence', 21,
  'The bishops of Alexandria, Antioch, and Jerusalem were more influenced by Constantinople than by Rome.',
  'Do you think the bishops of Alexandria, Antioch, and Jerusalem were more influenced by the bishop of Constantinople or by the bishop of Rome? If you said Constantinople, you were right.',
  'Exactly four eastern bishops in a quiet round-arched Byzantine hall, each following {BISHOP_EAST} with distinct ages and beard lengths. One gestures as three listen. This is an illustrative conversation among eastern bishops, not a specific historical council. No fifth person, western bishop, crown, voting objects or writing.',
  'The eastern bishops looked toward Constantinople.')
p('d', 'western-flat-bread', 22,
  'Western Christians used flat bread made without yeast in their holy ceremonies.',
  'For example, Christians in the former Western Empire used flat bread made without yeast in their holy ceremonies.',
  'A close view of a single piece of plain flat bread on a simple shallow wooden plate on an unadorned table inside an early western church. A round-arched stone wall behind it. No people, hands, chalice, wine, other food, religious symbols or writing. The bread is visibly thin and flat.',
  'A holy ceremony follows a religious tradition.', ['holy ceremony'])
p('d', 'eastern-yeast-bread', 22,
  'Eastern Christians used bread made with yeast in their holy ceremonies.',
  'Christians in the Eastern Empire used bread made with yeast in their holy ceremonies.',
  'A close view of a single small rounded loaf of plain risen bread on a simple shallow wooden plate on an unadorned table inside an early eastern church. A round-arched stone wall behind it. No people, hands, chalice, wine, other food, religious symbols, stamped patterns or writing.',
  'The two traditions used different kinds of bread.', ['holy ceremony'])
p('d', 'each-bishop-a-vote', 22,
  'Eastern bishops preferred cooperative rule, with each bishop having a vote.',
  'More important was the larger issue of who was in charge of the Church. Bishops in the Eastern Empire did not like accepting the rule of the bishop of Rome as the final word on all Church matters. They were used to ruling in a more cooperative manner, in which each bishop had a vote.',
  'Exactly four eastern bishops, each following {BISHOP_EAST} with distinct faces, sit as equals around a plain low wooden table in a round-arched Byzantine room. One speaks while the others listen. Same-sized seats, no throne, emperor, pope, ballots, counters, papers, extra people or writing. Illustrative discussion, not a named council.',
  'The bigger disagreement was about who should decide.', core=True)
p('d', 'belief-and-authority', 22,
  'Eastern bishops accepted the belief that Rome’s bishop was Peter’s heir, yet followed different traditions of government.',
  'Over time the bishops in the Eastern Church developed a very different tradition of governing the Church and its religious customs. They did, however, accept the belief that the bishop of Rome was the heir of Saint Peter.',
  'Exactly one {BISHOP_EAST} sits thoughtfully in a plain wooden chair inside a Byzantine room with round arches. Empty hands, bare head, no symbols of rejecting Christianity, book, crown, pope, Peter or supernatural vision.',
  'A shared belief did not settle who had the final word.', ['heir'])
p('d', 'separation-in-1054', 22,
  'In 1054, disagreements between the bishops of Rome and Constantinople led to the Churches’ separation.',
  'In 1054, the differences between the bishops of Rome and Constantinople came to a head. After some major disagreements, the two churches separated.',
  'A symbolic continuous scene of exactly one {BISHOP_WEST} on the left and one {BISHOP_EAST} on the right, turned away from one another with space between them in a simple stone courtyard. This represents separation, not a recorded face-to-face meeting. Bare heads, empty hands, no torn document, battle, physical conflict, dividing line or extra people.',
  'Their disagreements led to a split.', core=True)
p('d', 'hagia-sophia', 22,
  'Hagia Sophia, built in Constantinople in the 500s, was the Eastern Empire’s main cathedral.',
  'Hagia Sophia, the Church of the Holy Wisdom, was built in the 500s in Constantinople as the main cathedral for the Eastern Empire.',
  'A view of medieval Hagia Sophia as a Byzantine Christian cathedral in Constantinople: a large low central dome, supporting half-domes and round-arched stone and brick exterior. This cathedral is the only building. Calm bare courtyard and sky, no people, minarets, later Ottoman additions, Arabic writing, modern buildings or signage.',
  'Hagia Sophia means Church of the Holy Wisdom.')

# E. Two Separate Churches: printed page 23, five panels.
p('e', 'joining-constantinople', 23,
  'Eastern bishops, including Bulgarians, Serbs, Russians, Syrians, and Egyptians, joined with the bishop of Constantinople.',
  'Christian bishops in the Eastern Empire, including Bulgarians, Serbs, Russians, Syrians, and Egyptians, chose to join with the bishop of Constantinople.',
  'Exactly three eastern bishops in a plain Byzantine hall, each following {BISHOP_EAST} but with distinct ages and faces. They stand together in calm agreement. An illustrative group rather than a complete count of bishops or named historical meeting. No western bishop, flags, national costumes, crowns, documents or writing.',
  'Many eastern bishops chose Constantinople.')
p('e', 'expected-temporary-division', 23,
  'People on both sides expected the division to be temporary.',
  'People on both sides of this argument expected that the division between the two parts of the Church was just temporary.',
  'A symbolic scene of exactly one {BISHOP_WEST} at the left and one {BISHOP_EAST} at the right of a quiet stone courtyard, facing toward one another across open space. Calm thoughtful expressions; no handshake, reunion, church council, bridge, dividing line, papers or extra people.',
  'They expected the disagreement to be resolved.', core=True)
p('e', 'division-continues', 23,
  'The two sides did not get back together. They found more reasons to disagree.',
  'Over time, however, the two sides did not get back together. In fact, they found more reasons to disagree.',
  'A symbolic continuous view of exactly one {BISHOP_WEST} near the left edge and one {BISHOP_EAST} near the right edge of a quiet stone courtyard, looking in different directions. Bare heads, hands at rest; no meeting, map, line dividing the image, war, documents or extra people.',
  'The split lasted longer than people expected.')
p('e', 'western-church-map', 23,
  'The Church headed by Rome’s bishop is known as the Roman Catholic Church.',
  'Today, the Church that is headed by the bishop of Rome (the pope) is known as the Roman Catholic Church.',
  '', 'Western Church: Latin-speaking and Catholic.', core=True, mapkey='western')
p('e', 'eastern-church-map', 23,
  'The Church in the region once ruled from Constantinople is generally known as the Eastern Orthodox Church.',
  'The Church in the region that was ruled by Constantinople (now Istanbul, Turkey,) is generally known as the Eastern Orthodox Church.',
  '', 'Eastern Church: Greek-speaking and Orthodox.', core=True, mapkey='eastern')

# Keep the cathedral spire and dome clear of the Guide bubbles.
for number in (19, 30):
    panels[number - 1]['bubbles'][0].update(x=3, w=45)

vocab = {key: dict(w=key, d=definition) for key, definition in [
    ('bishop', 'a high-ranking member of the church in some Christian religions'),
    ('victor', 'a person who defeats an opponent or enemy; winner'),
    ('Christian', 'related to beliefs based on the teachings of Jesus of Nazareth'),
    ('convert', 'to change religious beliefs; to switch from one religion to another'),
    ('custom', 'a tradition, or way of doing something, that belongs to a particular society, place, or time'),
    ('heir', 'a person who will legally receive the property of someone who dies; the person who will become king or queen after the current king or queen dies or steps down'),
    ('holy ceremony', 'a religious act or ritual performed according to tradition'),
]}

mc = []


def q(item, sec, pg, question, options, answer, evidence, why, official=False):
    mc.append(dict(id='mc-' + item, sec=sec, pg=pg, q=question, o=options, a=answer,
                   src='Unit test' if official else 'Practice', evidence=evidence, why=why))


q('food', 'a', 16, 'Where did food for people in Rome have to come from?',
  ['Farming areas outside the city', 'The emperor’s throne', 'The sea around Constantinople', 'The Church’s stone walls'],
  0, panels[1]['book'], 'Food had to come from farming areas outside the city. (p. 16)')
q('pope', 'a', 16, 'Pope is another title for whom?',
  ['The emperor of the East', 'The bishop of Rome', 'The king of the Germanic groups', 'The bishop of Alexandria'],
  1, 'The term pope is another title given to the bishop of Rome.', 'Pope is a title given to the bishop of Rome. (p. 16)')
q('leo', 'a', 16, 'Who does the Reader say talked Attila out of attacking Rome?',
  ['Emperor Constantine', 'The bishop of Antioch', 'Pope Leo I', 'Pope Gregory I'],
  2, panels[3]['book'], 'The Reader names Pope Leo I, Rome’s bishop. (p. 16)')
q('conversion', 'b', 18, 'What religion did many of the people who took Rome’s lands eventually adopt?',
  ['The Greek language', 'Roman law', 'Germanic customs', 'Christianity'],
  3, panels[7]['book'], 'Many of the people who took Rome’s lands eventually converted to Christianity. (p. 18)')
q('romance', 'b', 18, 'From which language did French, Italian, and Spanish develop?',
  ['The Latin language of Rome', 'The Greek language of Byzantium', 'The language of the Huns', 'The language of the Bulgarians'],
  0, panels[10]['book'], 'The Romance languages developed from Latin over hundreds of years. (p. 18)')
q('customs', 'b', 18, 'What did Rome’s conquerors respect and hold on to?',
  ['The emperor’s title for every leader', 'Many Roman laws and customs', 'Only the traditions of Byzantium', 'The rule of Attila'],
  1, 'Rome’s conquerors respected and held on to many Roman laws and customs.', 'They kept many Roman laws and customs. (p. 18)')
q('unit-q4', 'c', 19, 'What led to the increasing power of the bishop of Rome?',
  ['The German invaders made the bishop the new emperor.',
   'The fall of the Roman emperor increased the authority of Rome’s bishop.',
   'The Eastern Church elected Rome’s bishop as the head of Christianity.',
   'The bishop of Rome also controlled Jerusalem.'],
  1, panels[12]['book'], 'Without a western emperor, the bishop of Rome became the city’s most important official. (p. 19)', official=True)
q('peter-claim', 'c', 20, 'According to Leo’s claim, the bishop of Rome’s power came from Jesus through whom?',
  ['Attila', 'Constantine', 'Saint Peter', 'Odoacer'],
  2, 'He claimed that the power of the bishop of Rome came from Jesus himself, through Saint Peter.', 'Leo claimed that this power came through Saint Peter. (p. 20)')
q('papa', 'c', 20, 'What does papa mean in the Reader’s explanation of the word pope?',
  ['Winner', 'Emperor', 'Kingdom', 'Father'],
  3, 'Using this argument, Leo and those who followed him claimed that they were the papa (from which we get the word pope), or father, of the Christian Church.', 'Papa means father. (p. 20)')
q('notre-dame', 'c', 20, 'Which cathedral does the Reader give as a later example of Gothic architecture?',
  ['Notre-Dame Cathedral in Paris', 'Hagia Sophia in Constantinople', 'The emperor’s palace in Rome', 'A farming area outside Rome'],
  0, panels[18]['book'], 'Notre-Dame Cathedral is the Reader’s example of Gothic architecture. (p. 20)')
q('four-cities', 'd', 21, 'Which four cities had bishops who also saw themselves as Church leaders?',
  ['Rome, Paris, Byzantium, and France', 'Constantinople, Alexandria, Antioch, and Jerusalem', 'Rome, Italy, Spain, and France', 'Paris, Rome, Alexandria, and Italy'],
  1, 'These were the bishops of Constantinople, Alexandria, Antioch, and Jerusalem.', 'The four cities were all in the Eastern Roman Empire. (p. 21)')
q('byzantine', 'd', 21, 'What is another name for the Eastern Roman Empire?',
  ['The Romance Empire', 'The Western Church', 'The Byzantine Empire', 'The Germanic Church'],
  2, 'The other part was the Eastern Roman Empire, also known as the Byzantine Empire.', 'The Eastern Roman Empire was also known as the Byzantine Empire. (p. 21)')
q('greek', 'd', 21, 'The eastern part of the empire was more influenced by which culture?',
  ['The Huns', 'The Spanish', 'The French', 'The Greek'],
  3, 'The eastern part of the empire was more Greek than Roman.', 'The eastern part was more Greek than Roman. (p. 21)')
q('western-bread', 'd', 22, 'What bread did western Christians use in their holy ceremonies?',
  ['Flat bread made without yeast', 'Round loaves made with yeast', 'Bread from Constantinople only', 'Bread made by an emperor'],
  0, panels[24]['book'], 'Western Christians used flat bread made without yeast. (p. 22)')
q('eastern-bread', 'd', 22, 'What bread did eastern Christians use in their holy ceremonies?',
  ['Flat bread made without yeast', 'Bread made with yeast', 'Bread from Rome only', 'Bread chosen by Attila'],
  1, panels[25]['book'], 'Eastern Christians used bread made with yeast. (p. 22)')
q('votes', 'd', 22, 'How were eastern bishops used to ruling?',
  ['Only a king could decide Church matters', 'Each city’s farmers chose the pope', 'In a cooperative manner, with each bishop having a vote', 'Only the bishop of Rome had the final word'],
  2, 'They were used to ruling in a more cooperative manner, in which each bishop had a vote.', 'Each bishop had a vote in their cooperative way of ruling. (p. 22)')
q('unit-q3', 'd', 22, 'What led to the split of the Eastern and Western Churches?',
  ['Church leaders in the Western and Eastern Empires had different ideas about who should be in charge.',
   'The Western Church remained Christian, but the Eastern Church followed a new religion.',
   'The Germanic invaders refused to convert to Christianity.',
   'Pope Leo I and Emperor Constantine went to war.'],
  0, panels[26]['book'], 'The larger issue was who was in charge of the Church. (p. 22)', official=True)
q('temporary', 'e', 23, 'What did people on both sides expect about the division?',
  ['It would bring back the western emperor', 'It would change Greek into Latin', 'It would end all holy ceremonies', 'It was just temporary'],
  3, panels[31]['book'], 'People on both sides expected a temporary division. (p. 23)')
q('catholic', 'e', 23, 'What is the Church headed by the bishop of Rome known as?',
  ['The Roman Catholic Church', 'The Eastern Orthodox Church', 'The Byzantine Empire', 'The Church of the Holy Wisdom'],
  0, panels[33]['book'], 'The Church headed by the pope is the Roman Catholic Church. (p. 23)')
q('orthodox', 'e', 23, 'What is the Church in the region once ruled from Constantinople generally known as?',
  ['The Roman Catholic Church', 'The Eastern Orthodox Church', 'The Western Roman Empire', 'Notre-Dame Cathedral'],
  1, panels[34]['book'], 'It is generally known as the Eastern Orthodox Church. (p. 23)')

tf = []


def fib(item, sec, statement, answer, pg, explanation, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + explanation + f' (p. {pg})',
               dict(id='tf-' + item, sec=sec, evidence=evidence)])


fib('food', 'a', 'Food for Rome’s people had to come from farming areas outside the city.', True, 16,
    'Food had to come from outside the city.', panels[1]['book'])
fib('title', 'a', 'Pope is another title for the bishop of Constantinople.', False, 16,
    'Pope is another title for the bishop of Rome.', 'The term pope is another title given to the bishop of Rome.')
fib('conversion', 'b', 'Many people who took Rome’s lands eventually converted to Christianity.', True, 18,
    'Many of the conquerors converted to Christianity.', panels[7]['book'])
fib('languages', 'b', 'The Romance languages developed from Greek.', False, 18,
    'They developed from the Latin language of Rome.', 'These languages developed from the Latin language of Rome over hundreds of years.')
fib('peter', 'c', 'Leo and his supporters believed that Peter became Rome’s first bishop.', True, 20,
    'Leo and his supporters believed this.', 'Leo and his supporters believed that Peter became the first bishop of Rome.')
fib('papa', 'c', 'The word papa meant emperor.', False, 20,
    'Papa meant father.', 'Using this argument, Leo and those who followed him claimed that they were the papa (from which we get the word pope), or father, of the Christian Church.')
fib('votes', 'd', 'Eastern bishops were used to a cooperative system in which each bishop had a vote.', True, 22,
    'Each bishop had a vote.', 'They were used to ruling in a more cooperative manner, in which each bishop had a vote.')
fib('bread', 'd', 'Eastern Christians used flat bread made without yeast in their holy ceremonies.', False, 22,
    'Eastern Christians used bread made with yeast.', panels[25]['book'])
fib('temporary', 'e', 'People on both sides expected the division to be temporary.', True, 23,
    'They expected the conflict to be resolved.', panels[31]['book'])
fib('reunited', 'e', 'Over time, the two sides got back together.', False, 23,
    'They did not get back together and found more reasons to disagree.', panels[32]['book'])

# Keep the section checkpoints short; every item remains in its full study bank.
checkpoint_ids = {
    'mc-food', 'mc-pope', 'mc-leo',
    'mc-conversion', 'mc-romance', 'mc-customs',
    'mc-unit-q4', 'mc-peter-claim', 'mc-papa',
    'mc-four-cities', 'mc-western-bread', 'mc-unit-q3',
    'mc-temporary', 'mc-catholic', 'mc-orthodox',
}
for item in mc:
    if item['id'] not in checkpoint_ids:
        item.pop('sec')
for item in tf:
    item[3].pop('sec')

qa = [
    dict(id='qa-impact', core=True,
         q='What was the impact of the conquest of Rome by Germanic groups from northern Europe?',
         model='They adopted the religion and customs of Rome. Many also adopted the language of Rome: Latin.', modelSrc='tg',
         look=[dict(point='They adopted Roman religion and customs.', pg=18), dict(point='Many adopted Latin.', pg=18)]),
    dict(id='qa-power', core=True,
         q='When did the bishop of Rome gain more power?',
         model='The bishop became more powerful when there was no longer a Western emperor.', modelSrc='tg',
         look=[dict(point='There was no longer a western emperor.', pg=19), dict(point='The bishop became the city’s most important official.', pg=19)]),
    dict(id='qa-four-cities', core=True,
         q='What are the four cities, besides Rome, whose bishops viewed themselves as leaders of the Christian Church?',
         model='Constantinople, Alexandria, Antioch, and Jerusalem.', modelSrc='tg',
         look=[dict(point='Name Constantinople and Alexandria.', pg=21), dict(point='Name Antioch and Jerusalem.', pg=21)]),
    dict(id='qa-eastern-rule', core=True,
         q='How did the bishops in the Eastern Empire react to the claim by the bishop of Rome that he was the supreme authority of the Christian Church?',
         model='The Eastern Empire bishops did not want to acknowledge the bishop of Rome’s supremacy because they were used to working together in a more cooperative fashion, in which each bishop was given one vote.', modelSrc='tg',
         look=[dict(point='They did not want Rome’s bishop to have the final word.', pg=22), dict(point='Each bishop had a vote in their cooperative rule.', pg=22)]),
    dict(id='qa-1054',
         q='What happened in 1054?',
         model='After many years of disagreements between the bishops of Rome and Constantinople, the Church officially split in 1054 into the Roman Catholic Church in the West and the Eastern Orthodox Church in the East.', modelSrc='tg',
         look=[dict(point='The Churches separated after major disagreements.', pg=22), dict(point='Name the Roman Catholic and Eastern Orthodox Churches.', pg=23)]),
]

# The TG prompts are unnumbered. Check their complete wording against the
# supplied source instead of assigning question numbers from another exercise.
normalize = lambda text: re.sub(r'[^a-z0-9]', '', text.lower())
tg_text = normalize((W / 'tg.txt').read_text())
for item in qa:
    assert normalize(item['q']) in tg_text, f"{item['id']}: question is not in the Teacher Guide"
    assert normalize(item['model']) in tg_text, f"{item['id']}: copied model is not in the Teacher Guide"

qa_ev = {
    'qa-impact': [[18, panels[7]['book']], [18, panels[8]['book']], [18, panels[9]['book']],
                  [18, 'They also kept the Latin language and the Roman religion.']],
    'qa-power': [[19, panels[12]['book']]],
    'qa-four-cities': [[21, panels[19]['book']]],
    'qa-eastern-rule': [[22, panels[26]['book']]],
    'qa-1054': [[22, panels[28]['book']], [23, panels[33]['book']], [23, panels[34]['book']]],
}

fill_specs = [
    ('farms', 16, panels[1]['book'], 'farming'),
    ('title', 16, 'The term pope is another title given to the bishop of Rome.', 'pope'),
    ('religion', 18, panels[7]['book'], 'Christianity'),
    ('language', 18, 'These languages developed from the Latin language of Rome over hundreds of years.', 'Latin'),
    ('peter', 20, 'Leo said that Jesus chose Peter to be the head of the Church.', 'Peter'),
    ('papa', 20, 'Using this argument, Leo and those who followed him claimed that they were the papa (from which we get the word pope), or father, of the Christian Church.', 'papa'),
    ('bread', 22, panels[25]['book'], 'yeast'),
    ('division', 23, panels[31]['book'], 'temporary'),
]
fills = [dict(id='fill-' + key, s=sentence.replace(word, '____', 1), a=[word], src='book', pg=pg)
         for key, pg, sentence, word in fill_specs]

cause = [
    dict(id='cause-emperor', cause='There was no longer a western emperor.',
         effect='The bishop of Rome became the city’s most important official.', evidence=panels[12]['book']),
    dict(id='cause-languages', cause='The Roman language developed into different but related languages.',
         effect='French, Italian, and Spanish are called Romance languages.',
         evidence='Over time, the Roman language in the different parts of the old empire began to develop into different but related languages. That is why modern French, Italian, and Spanish are called Romance languages.'),
    dict(id='cause-disagreements', cause='The bishops had major disagreements.',
         effect='The two churches separated.',
         evidence='In 1054, the differences between the bishops of Rome and Constantinople came to a head. After some major disagreements, the two churches separated.'),
]

deep = [
    dict(id='deep-why', level='why', q='Why did the end of western imperial rule help Rome’s bishop gain power?',
         premises=[dict(text='When there was no longer a western emperor, the bishop of Rome became the most important official in the city.', pg=19),
                   dict(text='Many of the people who took Rome’s lands eventually converted to Christianity.', pg=18)],
         starter='Rome’s bishop gained power because… Another part of the explanation is…',
         look=[dict(point='Explain what changed when there was no western emperor.', pg=19),
               dict(point='Connect the bishop’s Church leadership with Germanic conversions to Christianity.', pg=18)],
         talk='Why could a Church leader matter in more than one kingdom?'),
    dict(id='deep-compare', level='compare', q='How did the eastern bishops’ way of ruling differ from Rome’s claim to authority?',
         premises=[dict(text='Pope Leo said that the bishop of Rome was the most important official in the Christian Church.', pg=19),
                   dict(text='They were used to ruling in a more cooperative manner, in which each bishop had a vote.', pg=22)],
         starter='Rome’s bishop claimed… The eastern bishops were used to…',
         look=[dict(point='Describe Rome’s claim to the final word on Church matters.', pg=22),
               dict(point='Describe the eastern tradition of each bishop having a vote.', pg=22)],
         talk='Why might these different ideas make agreement difficult?'),
    dict(id='deep-whatif', level='whatif', q='Suppose the bishops agreed about bread. What disagreement might still divide them?',
         premises=[dict(text='Christians in the former Western Empire used flat bread made without yeast in their holy ceremonies.', pg=22),
                   dict(text='More important was the larger issue of who was in charge of the Church.', pg=22)],
         starter='Even if they agreed about bread, they might still…',
         look=[dict(point='They might still disagree about Rome’s bishop having the final word.', pg=22),
               dict(point='The eastern bishops might still prefer a vote for each bishop.', pg=22)],
         talk='Would agreement on one custom necessarily settle a disagreement about authority?'),
    dict(id='deep-judge', level='judge', q='Was it reasonable for people to expect the split to be temporary? Support either view.',
         premises=[dict(text='People on both sides of this argument expected that the division between the two parts of the Church was just temporary.', pg=23),
                   dict(text='Even though both groups were Christians, they spoke different languages and had different cultures.', pg=21)],
         starter='I think their expectation was… because… Another fact is…',
         look=[dict(point='Use the fact that both groups were Christian to support your view.', pg=21),
               dict(point='Use a disagreement about government or customs. Either view can be supported.', pg=22)],
         talk='How does knowing that the Churches stayed apart affect your judgment of people’s hopes?'),
]

L = dict(
    meta=dict(pages='16 to 23', standard=2,
              creditExtra='. The scene illustrations were generated with Codex; the two maps were authored as SVG graphics'),
    sections=dict(a='The Bishop of Rome', b='The Victors Convert', c='Rome’s Claim to Power',
                  d='The Eastern Empire', e='Two Separate Churches'),
    panels=panels,
    bq=dict(question='Why did the collapse of the Western Roman Empire make it possible for the bishop of Rome to become more powerful?',
            placeholder='Think about the emperor, Christianity, and Leo’s claim about Peter.',
            boardTitle='Why the bishop’s power grew',
            reasons=[['Christianity’s influence', 'Rome was Christian, and its Church influenced many conquerors.', 8],
                     ['Converts and Roman customs', 'Many conquerors adopted Christianity and kept Roman customs.', 9],
                     ['Leo’s growing power', 'Leo was an important leader as the emperor’s power faded.', 5],
                     ['The belief about Peter', 'Leo claimed authority through Peter, whom he said Jesus chose to head the Church.', 15],
                     ['No western emperor', 'Without an emperor, the bishop became Rome’s most important official.', 13]],
            summary='Imperial power faded while Church influence grew. Many conquerors became Christian, and Leo claimed wider authority through Peter.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    tf=dict(mode='fib', title='Fact or Fib?', intro='Check each claim against the Reader.', items=tf),
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader to check facts, beliefs, and claims.', items=mc),
    timeline=[dict(year='500s', text='Pope Gregory I was one of the powerful popes of the Middle Ages.'),
              dict(year='1054', text='After major disagreements, the Eastern and Western Churches separated.')],
    order=dict(title='Put the changes in order', prompt='Use the time periods in the Reader, even when the book tells them in a different order.',
               steps=[dict(id='order-capital', text='Constantine built a new eastern capital.', year=300, yearText='Early 300s',
                           evidence='In the early 300s, Emperor Constantine, the first Christian emperor of the Roman Empire, built a new eastern capital at the site of the ancient Greek city of Byzantium.'),
                      dict(id='order-fall', text='The Christian Roman Empire fell in the West.', year=476,
                           evidence='Rome was a Christian empire when it fell in 476, and many of the people who took Rome’s lands eventually converted to Christianity.'),
                      dict(id='order-hagia', text='Hagia Sophia was built in Constantinople.', year=500, yearText='500s', evidence=panels[29]['book']),
                      dict(id='order-split', text='The bishops’ disagreements led to the separation of the two churches.', year=1054, evidence=panels[28]['book'])]),
    cause=cause,
    fill=dict(title='Words from the Reader', intro='Restore one word in each sentence from the book.',
              banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These guided-reading questions and model answers come from the Teacher Guide.', items=qa),
    deep=deep,
    badge=dict(name='Two Churches Explorer'),
)

keys = dict(
    source='CKHG Medieval Europe Teacher Guide, validated bundled PDF. Guided reading: printed pp. 46–48. Unit Assessment Q3 and Q4: printed p. 191; official Answer Key: printed p. 214. AP3.1 official key: printed p. 214, also copied in report.txt. Timeline placement: TG printed p. 48.',
    answers={'mc-unit-q3': 0, 'mc-unit-q4': 1},
    vocab=list(vocab), bqPoints=5, timelineYears=['500s', '1054'],
    activityKeys={'AP3.1': {'1': 'Rose Window', '2': 'Flying Buttress', '3': 'Spire', '4': 'Statues', '5': 'Pointed Arch', '6': 'Gargoyle'}},
    activityNotes={'AP3.1': 'The official exercise identifies pictures of architectural elements. Its key is preserved here; no substitute scorable exercise is invented from the Reader.'},
    timelineNotes='The Teacher Guide places Gregory’s card under the 500s and the split under the 1000s. The timeline card text in report.txt gives Gregory’s appointment as 590 CE and the split as 1054 CE. The lesson uses the TG placement period 500s and the Reader’s exact split year 1054.',
)

map_common = dict(bbox=[-13, 26, 43, 58], parallels=[30, 52], rotate=[-14, 0],
                  medallion='church-symbol', medPos=[130, 760, 58],
                  labels=[dict(t='EUROPE', x=740, y=380, cls='cty'),
                          dict(t='AFRICA', x=720, y=820, cls='cty'),
                          dict(t='Mediterranean Sea', x=900, y=690, cls='sea sm'),
                          dict(t='Atlantic Ocean', x=260, y=510, cls='sea sm')])
maps = [
    dict(map_common, name='34-western-church-map', key='western',
         title='Western Church, Latin-speaking and Catholic (Reader p. 23). Red shading follows the Reader’s approximate Church region, not an exact political boundary. Dashed country borders are modern reference lines.',
         outline=[[-8, 30], [-10, 32], [-6, 36], [-9, 37], [-9, 43], [-2, 44], [-5, 48], [-5, 50], [-3, 51], [-3, 55], [0, 55], [2, 52], [5, 51], [8, 50], [10, 49], [15, 48], [18, 48], [18, 45], [15, 44], [16, 41], [18, 40], [18, 36], [14, 36], [11, 37], [9, 34], [15, 32], [20, 31], [20, 30], [15, 31], [10, 33], [3, 35], [-3, 34], [-8, 30]],
         pins=[dict(n=1, lon=12.5, lat=41.9, text='Rome: the bishop of Rome is the pope, head of the Roman Catholic Church.', cap=True)]),
    dict(map_common, name='35-eastern-church-map', key='eastern',
         title='Eastern Church, Greek-speaking and Orthodox (Reader p. 23). Red shading follows the Reader’s approximate Church region, not an exact political boundary. Dashed country borders are modern reference lines. Numbers locate cities whose bishops are named on p. 21.',
         outline=[[18, 45], [23, 44], [29, 45], [31, 44], [34, 42], [42, 42], [43, 37], [40, 35], [36, 32], [35, 27], [30, 28], [25, 30], [20, 30], [20, 32], [25, 34], [24, 35], [21, 37], [20, 40], [18, 43], [18, 45]],
         pins=[dict(n=1, lon=28.97, lat=41.01, text='Constantinople: eastern bishops joined with its bishop.', cap=True),
               dict(n=2, lon=29.92, lat=31.20, text='Alexandria: one of the four eastern cities whose bishop saw himself as a Church leader.'),
               dict(n=3, lon=36.16, lat=36.20, text='Antioch: one of the four eastern cities whose bishop saw himself as a Church leader.'),
               dict(n=4, lon=35.23, lat=31.78, text='Jerusalem: one of the four eastern cities whose bishop saw himself as a Church leader.')]),
]

(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(L, ensure_ascii=False, indent=2) + ';\n')
(W / 'scenes.tsv').write_text(''.join(slug + '\t' + scene + '\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qa_ev, ensure_ascii=False, indent=2) + '\n')
(W / 'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2) + '\n')
(W / 'maps.json').write_text(json.dumps(maps, ensure_ascii=False, indent=2) + '\n')

# A small geometric church silhouette for the map medallion; no AI artwork.
icon = Image.new('RGB', (180, 180), '#ecdcb4')
draw = ImageDraw.Draw(icon)
draw.rectangle((47, 80, 133, 151), fill='#b1976f', outline='#5a4528', width=4)
draw.polygon([(39, 81), (90, 41), (141, 81)], fill='#8b6745', outline='#5a4528')
draw.rectangle((80, 109, 100, 151), fill='#5a4528')
buffer = io.BytesIO()
icon.save(buffer, format='PNG')
(W / 'assets' / 'church-symbol.b64').write_text(base64.b64encode(buffer.getvalue()).decode())

print(f'Wrote {len(panels)} panels, {len(scenes)} Codex scenes, {len(maps)} SVG maps, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(qa)} Q&A')
