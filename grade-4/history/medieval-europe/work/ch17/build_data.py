from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch17-magna-carta'
CH.mkdir(exist_ok=True)
SUFFIX = (' For scenes showing John, use late-twelfth- or early-thirteenth-century clothing and architecture; no full plate armor.'
          ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge.'
          ' One continuous illustration, no frame, border, inset, white margin or blank band.'
          ' ONLY the people this scene names appear: no extra onlookers.'
          ' No town, castle, houses or bridge anywhere unless this scene names them.'
          ' ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels, captions or readable writing.')
panels, scenes = [], []


def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    slug = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=slug+'.webp', alt=caption, caption=caption,
               book=book, vocab=list(vocab),
               bubbles=[dict(who='Guide', kind='speech', text=bubble, x=6, y=5, w=88, notail=True)])
    if n in (21, 30):
        row['bubbles'][0]['y'] = {21: 1, 30: 2}[n]
    if core:
        row['core'] = True
    panels.append(row)
    scenes.append((slug, scene + SUFFIX))


p('a', 'the-youngest-son', 124,
  'John was the youngest child of Eleanor of Aquitaine and Henry II. He would become Henry’s favorite son.',
  'The youngest child of Eleanor of Aquitaine and Henry II was a boy named John. Although John would become Henry’s favorite son, Henry had already given his most valuable fiefs to his other sons.',
  'Exactly one boy John with short brown hair in a plain muted blue wool tunic stands beside exactly one adult Henry II {HENRYII} in a simple stone room. No crown on the boy, other children, mother, family tree, map or writing.',
  'John was the youngest child.', core=True)
p('a', 'john-lackland', 124,
  'Henry had already given his most valuable fiefs to his other sons. Young John had no land of his own.',
  'As a young man, John was given the nickname “John Lackland” because he did not have any land of his own.',
  'Exactly one young adult John {JOHN} without a crown stands alone beside an empty wooden chair in a modest stone room, thoughtful expression and empty hands. No land grant, map, documents or other people.',
  'His nickname was John Lackland.', core=True)
p('a', 'older-brothers-first', 124,
  'No one expected John to become king. The throne usually went to the oldest living son.',
  'No one expected John to become king because he had so many older brothers. The throne of England was usually given to the oldest living son.',
  'Exactly one young adult John {JOHN} without a crown stands off to one side of a plain empty wooden throne in a stone hall. John is not sitting on the throne. No brothers, family portraits, symbols or documents.',
  'Older brothers stood ahead of John.')
p('a', 'raised-in-a-monastery', 124,
  'When John was very young, he was sent to a monastery. He was supposed to dedicate his life to God.',
  'In fact, when John was very young, he was sent to be raised in a monastery. Like Hildegard of Bingen, he was supposed to dedicate his life to God.',
  'Exactly one young boy John with short brown hair in a plain muted blue tunic stands quietly beside exactly one monk {MONK} inside a modest monastery room with round stone arches. No crown, throne, weapons, Hildegard, books open to writing or extra people.',
  'John’s life was expected to follow a different path.')
p('a', 'john-becomes-king', 124,
  'John’s older brothers died. When Richard died, John was Henry II’s only surviving son, so John became king.',
  'Except for Richard, all of John’s older brothers died before reaching the throne. When Richard died, the thirty-two-year-old John was the sole surviving son of Henry II, so he became king of England.',
  'Exactly one adult King John {JOHN} sits alone on a simple wooden throne inside a stone hall, wearing a plain gold circlet. No coronation officiant, Richard, body, funeral, crowd or heraldic symbols.',
  'The unexpected son became king.', core=True)
p('a', 'a-mixed-judgment', 126,
  'For centuries, historians judged John very harshly. Many now take a different view. He was intelligent and hardworking, but made mistakes.',
  'For hundreds of years, historians considered John to be one of the worst kings in English history. Today, many historians say that he wasn’t such a terrible king after all. John did make mistakes, though. Like other Plantagenet kings, he was intelligent and hardworking, with a strong sense of justice.',
  'Exactly one adult King John {JOHN} sits alone at a plain wooden table in a medieval stone room, looking thoughtfully at a closed plain book. No villainous pose, devil imagery, modern historian, open text or extra people.',
  'A ruler can have strengths and still make mistakes.')

p('b', 'lands-under-attack', 126,
  'Five years after John became king, the king of France attacked Normandy and Anjou.',
  'Five years after John took the throne, the king of France attacked Normandy and Anjou.',
  'Exactly one generic French king in a plain gold circlet and muted dark red mantle stands with exactly two soldiers in chain-mail shirts and plain helmets on an open field before a battle. Swords sheathed, no combat, injury, John, map, flags, heraldry or buildings.',
  'John faced an attack from the king of France.', core=True)
p('b', 'john-loses-lands', 126,
  'Henry II had brought Normandy and Anjou to his marriage with Eleanor. John could not defend these lands.',
  'These were the lands that John’s father, Henry II, had brought to his marriage with Eleanor. John was unable to defend these lands.',
  'Exactly one adult King John {JOHN} stands alone on an open grassy field looking worried, with his hands empty. No maps, battlefield bodies, flames, active fighting, other people, animals or buildings.',
  'John lost important lands to the French king.')
p('b', 'higher-war-taxes', 126,
  'After losing land, John asked his nobles for higher taxes to pay the costs of war.',
  'If it wasn’t bad enough that John lost important lands to the French king, now he had to ask his nobles to pay higher taxes to cover the costs of the war.',
  'Exactly one adult King John {JOHN} sits at a wooden table facing exactly one adult noble in a muted wool mantle. A small plain coin pouch lies on the table. The noble looks displeased. No weapons, guards, scales, writing or extra people.',
  'The war left costs for the nobles to pay.', core=True)
p('b', 'hostages-for-payment', 126,
  'If nobles refused or could not pay, John took hostages. He might hold a relative or important servant prisoner.',
  'If nobles refused to pay, or could not pay, King John took hostages. In other words, he might hold a relative or important servant prisoner until someone paid up.',
  'Exactly one unharmed adult servant in plain wool clothing sits on a bench in a plain stone room, with exactly one adult guard standing at the doorway. The guard wears a mail shirt and plain helmet, sword fully sheathed. The servant is a prisoner but has no bonds, chains, wounds or visible distress. No child, John, torture, money transfer or extra people.',
  'A hostage could be held until someone paid.', ['hostage'])
p('b', 'merchants-and-nobles', 126,
  'John also taxed people in cities, especially wealthy merchants. This put merchants on the angry nobles’ side.',
  'John also demanded taxes from people who lived in cities, especially wealthy merchants. This put the merchants on the same side as the angry nobles.',
  'Exactly one adult wealthy merchant and exactly one adult noble stand together in a plain stone meeting room. The merchant wears a simple good-quality wool coat; the noble wears a muted mantle. Both have empty hands and concerned faces. No king, customers, trade goods, documents or extra people.',
  'The taxes brought two angry groups together.', core=True)

p('c', 'a-dispute-with-the-pope', '126-127',
  'John disagreed with the pope’s choice for archbishop of Canterbury.',
  'Then John disagreed with the pope.',
  'Exactly one adult King John {JOHN} stands alone in a plain stone room, looking dissatisfied with his empty hands at his sides. No pope physically present, documents, weapons, church attack or extra people.',
  'John’s next enemy was the pope.')
p('c', 'a-powerful-pope', 127,
  'Pope Innocent III was probably the most powerful man in Europe at this time.',
  'Pope Innocent III was probably the most powerful man in Europe at this time. It was not a good idea to disagree with him. The pope decided to challenge John.',
  'Exactly one Pope Innocent III, an adult man with short dark hair and a short dark beard, wearing an ivory robe and muted red mantle with bare head, sits alone in a plain church room with stone arches. No papal triple crown, halo, John, soldiers, writing or extra people.',
  'The Reader says probably the most powerful.')
p('c', 'closed-churches', 127,
  'When John seized Church property, the pope ordered England’s churches to close.',
  'When John seized property that belonged to the Church, the pope responded by sending out an order to close the churches in England.',
  'A single modest medieval stone church exterior with heavy wooden doors closed, on an empty patch of ground. The upper scene continues as natural stone walls and sky. Zero people and zero animals. No barricade, posted notice, lettering, flames, castle, town or other buildings.',
  'The pope answered by closing the churches.', core=True)
p('c', 'duties-put-on-hold', 127,
  'With churches closed, priests could not perform many duties. People could not receive a Christian burial.',
  'With the churches closed, priests could not perform many of their duties. People could not receive a Christian burial.',
  'Exactly one adult priest in a plain ivory robe stands outside the closed wooden door of a modest stone church, with empty hands and a worried expression. No people waiting, graves, coffin, body, funeral, cross being carried, text or extra buildings.',
  'The dispute affected people across England.')
p('c', 'john-gives-in', 127,
  'The pope excommunicated John. John gave in and recognized the pope’s choice for archbishop.',
  'Then the pope excommunicated the king. John had no choice but to give in. He agreed to recognize the pope’s choice for archbishop.',
  'Exactly one adult King John {JOHN} sits alone in a plain stone room, head lowered slightly in reluctant thought and empty hands resting on his knees. No kneeling oath, pope, bishop, ceremony, crown removal, papers or extra people.',
  'John finally accepted the pope’s choice.', core=True)

p('d', 'barons-still-angry', 127,
  'John’s agreement with the pope did not satisfy the angry barons and townspeople.',
  'This was not enough to satisfy the demands of the angry barons and townspeople.',
  'Exactly two adult barons in simple muted wool mantles and exactly one adult town merchant meet in a plain stone room. They look serious and dissatisfied, with hands empty. No king, pope, weapons, crowd or documents.',
  'Another dispute was still waiting.', ['baron'], core=True)
p('d', 'demands-in-a-document', 127,
  'In 1215, the barons and townspeople prepared a list of demands called Magna Carta.',
  'In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”',
  'Exactly two adult barons in plain wool mantles and exactly one adult town merchant sit around a wooden table, considering one unrolled parchment whose visible surface is blank. No quill in a king’s hand, John, seal, swords or extra people.',
  'Their demands became Magna Carta.', core=True)
p('d', 'the-great-charter', 127,
  'Magna Carta is Latin for “Great Charter.” A charter is the document at the center of this story.',
  'In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”',
  'A close view of a single plain unrolled parchment resting on a wooden table in a medieval room. Both parchment and table fill the lower scene; the wall continues naturally above. Zero people, zero animals. No text, pseudo-writing, seal, pen, letter forms or decorative symbols.',
  'Its name means Great Charter.')
p('d', 'limits-on-a-king', 127,
  'Magna Carta set rules for what the king could and could not do to nobles, freemen, and the Church.',
  'It laid out rules for what the king could and could not do to nobles, freemen, and the Church.',
  'Exactly one adult noble in a plain mantle, one free adult townsman in a wool coat, and one priest in an ivory robe stand calmly beside a wooden table holding a blank unrolled parchment in a stone hall. No king, crowd, weapons, written text or extra people.',
  'The charter put limits on royal power.', core=True)
p('d', 'the-threat-of-war', 127,
  'The barons said they would go to war against John if he refused their document.',
  'The barons said they would go to war against John if he did not accept the document.',
  'Exactly two adult barons in chain-mail shirts under muted wool mantles stand firmly on an open grassy field. Each has a sheathed sword at the belt; hands empty, no combat. No John, soldiers, animals, buildings, document, injuries or heraldry.',
  'The barons backed their demands with a threat.')
p('d', 'john-accepts', 127,
  'John saw that he could not defeat the barons. He agreed to meet their demands.',
  'When he saw he could not defeat the barons, John agreed to meet their demands.',
  'Exactly one adult King John {JOHN} stands opposite exactly two adult barons in muted wool mantles on an open meadow. John looks reluctant and the barons look serious; hands empty and swords sheathed. No kneeling, bowing, paper exchange, battle, horse, tent or building.',
  'John accepted the demands because he could not win.', core=True)

p('e', 'the-seal-in-the-meadow', 128,
  'In a meadow outside London, John placed his seal of approval on Magna Carta.',
  'At a meeting in a meadow outside London, John placed his seal of approval on the document.',
  'Exactly one adult King John {JOHN} sits at a simple wooden table in an open grassy meadow, with exactly two adult barons standing to the right and behind the table. John himself presses a plain seal stamp into a small round wax seal attached to the lower edge of a single blank parchment. His other hand steadies the parchment. This is sealing with wax, NOT writing or signing: no quill, pen, ink, letters or readable marks. No pope, priest, kneeling people, crown placement, tents, river, town or buildings.',
  'John used his seal of approval.', core=True)
p('e', 'copies-made-by-hand', 128,
  'Copies of Magna Carta were made by hand.',
  'Copies of Magna Carta were made by hand and carried all over the kingdom.',
  'Exactly one adult medieval scribe in a plain wool tunic sits at a wooden table making a copy with a quill. Two sheets of parchment lie mostly edge-on, tilted away so no surface writing is visible. One hand holds the quill and the other steadies the sheet. No printing press, seal stamp, John, modern pens or extra people.',
  'Each copy had to be made by hand.')
p('e', 'copies-across-the-kingdom', 128,
  'The copies were carried all over the kingdom.',
  'Copies of Magna Carta were made by hand and carried all over the kingdom.',
  'Exactly one adult messenger in a plain wool tunic walks along an open country path carrying one rolled parchment tied with a plain cord. No horse, map, town, castle, bridge, text, coat of arms, weapons or extra people.',
  'The document traveled beyond the meadow.')
p('e', 'the-next-year', 128,
  'John died the next year of a fever. A new war was raging through his kingdom.',
  'John died the next year of a fever as a new war raged through his kingdom.',
  'An empty simple wooden throne in a quiet medieval stone hall, with a plain crown resting on the seat. Zero people and zero animals. No body, bed, funeral, skull, weapon, battle, flames, text or emblems. A restrained symbolic empty room after a ruler’s death.',
  'John’s death did not end the charter’s story.')
p('e', 'revised-versions', 128,
  'Magna Carta was revised several times over the next eleven years.',
  'Over the next eleven years, Magna Carta was revised several times.',
  'A close view of three separate plain parchment sheets with slightly different curled edges on a simple wooden table in a medieval room. This is a symbolic illustration of several drafts, not an exact count of the historical versions. Zero people and zero animals. No visible writing, dates, numbers, pen or seal.',
  'The document changed through several versions.', ['version'])
p('e', 'henry-approves-a-version', 128,
  'John’s son Henry III approved the final version in 1225.',
  'The final version was approved in 1225 by John’s son, Henry III.',
  'Exactly one young adult Henry III with short brown hair, a clean-shaven face, plain gold circlet and muted green wool mantle sits at a wooden table in a stone room. One blank parchment rests on the table. Hands rest calmly beside it. No John, quill, writing, seal-press action, other people or heraldic symbols.',
  'John’s son approved the final version.', core=True)

p('f', 'part-of-english-law', 128,
  'In 1297, Magna Carta officially became part of English law.',
  'In 1297, it officially became part of English law.',
  'One plain rolled parchment lies beside a closed unmarked book on a wooden table in a medieval stone room, symbolizing a charter becoming law. Zero people and zero animals. No judge’s gavel, scales, dates, lettering, crown or coat of arms.',
  'The charter became part of English law.', core=True)
p('f', 'the-king-and-the-law', 129,
  'Magna Carta mattered because a king agreed that he had to rule according to laws.',
  'It is an important document in the history of the rule of law. In Magna Carta, a king agreed that he had to rule according to laws.',
  'Exactly one adult King John {JOHN} sits thoughtfully beside one blank parchment on a wooden table in a simple stone hall. Crown is a plain circlet, hands at rest. No court hearing, chains, prison, writing, modern legal symbols or other people. A reflective image of the king and the charter.',
  'Even a king had to follow laws.', core=True)
p('f', 'rules-that-lasted', 129,
  'Many of Magna Carta’s rules or laws lasted through the years that followed.',
  'Many of Magna Carta’s rules or laws lasted through the years that followed.',
  'A single rolled parchment carefully stored on a simple wooden shelf in a medieval stone room. The parchment is intact and tied with a plain cord. Zero people and zero animals. No dates, writing, symbols, archive labels or modern shelves.',
  'Many of its rules lasted for years.')
p('f', 'ideas-with-a-long-reach', 129,
  'A few ideas in the United States Constitution can be traced directly to Magna Carta.',
  'A few ideas in the United States Constitution can be traced directly to Magna Carta.',
  'Close view of a single plain medieval parchment resting on a simple wooden table, softly lit in a quiet stone room. This image represents Magna Carta itself, not the later Constitution or a later event. Zero people and zero animals. No American flag, modern objects, writing, dates, maps, invented symbols or arrows.',
  'The Reader says a few ideas, not every idea.')
p('f', 'an-early-step', 129,
  'Modern democracy was still far in the future. The Reader calls Magna Carta one of the first steps toward it.',
  'Modern democracy, with its emphasis on freedoms and rights, was still a long way in the future. But one of the first steps was taken when a group of barons forced King John to accept Magna Carta in a meadow outside the city of London.',
  'Exactly one adult King John {JOHN} and exactly two adult barons stand quietly beside a simple wooden table in an open grassy meadow. A single blank parchment with a small plain wax seal rests on the table. No writing action, voting, ballot boxes, modern crowd, flags, river, buildings or extra people. Calm return to the medieval meeting.',
  'An early step was not yet modern democracy.', ['democracy', 'right'])

vocab = {
    'hostage': dict(w='hostage', d='a person taken by force and held prisoner, then often later exchanged for money or other demands'),
    'baron': dict(w='baron', d='a lord; a lower rank in the British nobility'),
    'version': dict(w='version', d='a draft; a form of something, like a document, that is different from other forms of the same thing'),
    'democracy': dict(w='democracy', d='a form of government in which people choose their leaders; a country with this form of government'),
    'right': dict(w='right', d='a legal promise'),
}

mc = []


def q(key, sec, pg, question, options, answer, evidence, why, src='Practice'):
    mc.append(dict(id='mc-'+key, sec=sec, pg=pg, q=question, o=options, a=answer,
                   src=src, evidence=evidence, why=why+' (p. '+str(pg)+')'))


q('lackland', 'a', 124, 'Why was John called “John Lackland”?',
  ['He had no land of his own.', 'He lived only in cities.', 'He had lost a book.', 'He refused a crown.'], 0,
  'As a young man, John was given the nickname “John Lackland” because he did not have any land of his own.',
  'John did not have any land of his own.')
q('monastery', 'a', 124, 'Where was John sent to be raised when he was very young?',
  ['A merchant’s shop', 'A monastery', 'A French army camp', 'A royal law court'], 1,
  'In fact, when John was very young, he was sent to be raised in a monastery.',
  'John was sent to a monastery.')
q('becomes-king', 'a', 124, 'Why did John become king after Richard died?',
  ['He was the oldest child from birth.', 'The merchants chose him in a vote.', 'He was Henry II’s sole surviving son.', 'The pope gave him French lands.'], 2,
  'When Richard died, the thirty-two-year-old John was the sole surviving son of Henry II, so he became king of England.',
  'John became king because he was Henry II’s sole surviving son.')
q('lands-attacked', 'b', 126, 'Which lands did the king of France attack?',
  ['London and Canterbury', 'England and Scotland', 'Aquitaine and Rome', 'Normandy and Anjou'], 3,
  'Five years after John took the throne, the king of France attacked Normandy and Anjou.',
  'The king of France attacked Normandy and Anjou.')
q('hostages', 'b', 126, 'What did John do if nobles refused or could not pay?',
  ['He took hostages if nobles refused or could not pay.', 'He freed all prisoners.', 'He stopped collecting taxes.', 'He gave away his throne.'], 0,
  'If nobles refused to pay, or could not pay, King John took hostages.',
  'John took hostages if nobles refused to pay or could not pay.')
q('merchants', 'b', 126, 'Who ended up on the same side as the angry nobles?',
  ['The king of France', 'The merchants', 'John’s older brothers', 'Henry II'], 1,
  'This put the merchants on the same side as the angry nobles.',
  'John’s taxes put the merchants on the same side as the nobles.')
q('churches-close', 'c', 127, 'How did the pope respond when John seized Church property?',
  ['He gave John more land.', 'He made John an archbishop.', 'He ordered the churches in England to close.', 'He chose John’s oldest brother as king.'], 2,
  'When John seized property that belonged to the Church, the pope responded by sending out an order to close the churches in England.',
  'The pope sent an order to close the churches in England.')
q('pope-power', 'c', 127, 'How does the Reader describe Pope Innocent III’s power?',
  ['He had less power than any merchant.', 'He was a powerless prisoner.', 'He had already lost his place in the Church.', 'He was probably the most powerful man in Europe.'], 3,
  'Pope Innocent III was probably the most powerful man in Europe at this time.',
  'The Reader says he was probably the most powerful man in Europe.')
q('archbishop', 'c', 127, 'What did John finally agree to recognize?',
  ['The pope’s choice for archbishop', 'The king of France as pope', 'The merchants’ choice for king', 'The barons’ choice for a monastery'], 0,
  'He agreed to recognize the pope’s choice for archbishop.',
  'John agreed to recognize the pope’s choice for archbishop.')
q('charter-name', 'd', 127, 'What does Magna Carta mean in Latin?',
  ['Royal War', 'Great Charter', 'Church Property', 'Landless Son'], 1,
  'In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”',
  'Magna Carta means Great Charter.')
q('charter-groups', 'd', 127, 'What rules did Magna Carta lay out?',
  ['Where John should hunt', 'Which older brother should rule', 'What the king could and could not do to nobles, freemen, and the Church', 'How people should build monasteries'], 2,
  'It laid out rules for what the king could and could not do to nobles, freemen, and the Church.',
  'The rules said what the king could and could not do to nobles, freemen, and the Church.')
q('war-threat', 'd', 127, 'What did the barons threaten if John refused the document?',
  ['They would give him more taxes.', 'They would close every monastery.', 'They would leave the kingdom.', 'They would go to war if he did not accept.'], 3,
  'The barons said they would go to war against John if he did not accept the document.',
  'The barons threatened war if John did not accept the document.')
q('seal', 'e', 128, 'How did John show his approval of the document in the meadow?',
  ['He placed his seal of approval on it.', 'He burned every copy.', 'He gave it to the French king.', 'He put a crown on it.'], 0,
  'At a meeting in a meadow outside London, John placed his seal of approval on the document.',
  'John placed his seal of approval on the document.')
q('copies', 'e', 128, 'How were copies of Magna Carta made?',
  ['By a printing press', 'By hand', 'By carving stone', 'By weaving cloth'], 1,
  'Copies of Magna Carta were made by hand and carried all over the kingdom.',
  'The copies were made by hand.')
q('final-version', 'e', 128, 'Who approved the final version in 1225?',
  ['Pope Innocent III', 'Richard', 'John’s son, Henry III', 'The king of France'], 2,
  'The final version was approved in 1225 by John’s son, Henry III.',
  'John’s son Henry III approved the final version.')
q('english-law', 'f', 128, 'When did Magna Carta officially become part of English law?',
  ['1215', '1225', 'The year John became king', '1297'], 3,
  'In 1297, it officially became part of English law.',
  'It officially became part of English law in 1297.')
q('future-democracy', 'f', 129, 'Where was modern democracy in the story of Magna Carta?',
  ['Still a long way in the future', 'Already used to choose John', 'Already used by all the barons', 'Only part of John’s childhood'], 0,
  'Modern democracy, with its emphasis on freedoms and rights, was still a long way in the future.',
  'Modern democracy was still a long way in the future.')
q('unit-q21', 'f', 129, 'In what way did Magna Carta change the monarchy in England?',
  ['It made everyone equal to the king.', 'It freed the English king from loyalty to France.',
   'It forced the king to respect the laws concerning certain rights of the nobles.', 'It turned England into a democracy.'], 2,
  'In Magna Carta, a king agreed that he had to rule according to laws.',
  'Magna Carta limited the king’s power. A king agreed to rule according to laws.', src='Unit test')

tf_specs = [
    ('youngest', 'John was Eleanor and Henry II’s youngest child.', True, 124,
     'The youngest child of Eleanor of Aquitaine and Henry II was a boy named John.', 'John was their youngest child.'),
    ('oldest-son', 'The throne of England usually went to the youngest living son.', False, 124,
     'The throne of England was usually given to the oldest living son.', 'The throne usually went to the oldest living son.'),
    ('hardworking', 'John was intelligent and hardworking.', True, 126,
     'Like other Plantagenet kings, he was intelligent and hardworking, with a strong sense of justice.', 'John was intelligent and hardworking, but he made mistakes.'),
    ('merchants-tax', 'John demanded taxes from wealthy merchants in cities.', True, 126,
     'John also demanded taxes from people who lived in cities, especially wealthy merchants.', 'John taxed people in cities, especially wealthy merchants.'),
    ('churches-open', 'The pope ordered the churches in England to open when John seized Church property.', False, 127,
     'When John seized property that belonged to the Church, the pope responded by sending out an order to close the churches in England.', 'The pope ordered the churches to close.'),
    ('charter-date', 'The list of demands called Magna Carta was prepared in 1225.', False, 127,
     'In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”', 'The list of demands was prepared in 1215.'),
    ('meadow', 'John placed his seal on Magna Carta in a meadow outside London.', True, 128,
     'At a meeting in a meadow outside London, John placed his seal of approval on the document.', 'John used his seal in a meadow outside London.'),
    ('copies-london', 'Copies of Magna Carta stayed only in London.', False, 128,
     'Copies of Magna Carta were made by hand and carried all over the kingdom.', 'Copies were made by hand and carried across the kingdom.'),
    ('revised', 'Magna Carta was revised several times.', True, 128,
     'Over the next eleven years, Magna Carta was revised several times.', 'The document was revised several times.'),
    ('henry-son', 'The final version was approved by John’s father, Henry II.', False, 128,
     'The final version was approved in 1225 by John’s son, Henry III.', 'John’s son, Henry III, approved the final version.'),
    ('law', 'In Magna Carta, a king agreed that he had to rule according to laws.', True, 129,
     'In Magna Carta, a king agreed that he had to rule according to laws.', 'The king had to rule according to laws.'),
    ('democracy-immediate', 'Modern democracy began as soon as John accepted Magna Carta.', False, 129,
     'Modern democracy, with its emphasis on freedoms and rights, was still a long way in the future.', 'Modern democracy was still a long way in the future.'),
]
tf = [[statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})', dict(id='tf-'+key, evidence=evidence)]
      for key, statement, answer, pg, evidence, why in tf_specs]

fill_specs = [
    ('land', 124, 'As a young man, John was given the nickname “John Lackland” because he did not have any land of his own.', 'land'),
    ('oldest', 124, 'The throne of England was usually given to the oldest living son.', 'oldest'),
    ('taxes', 126, 'John also demanded taxes from people who lived in cities, especially wealthy merchants.', 'taxes'),
    ('seal', 128, 'At a meeting in a meadow outside London, John placed his seal of approval on the document.', 'seal'),
    ('hand', 128, 'Copies of Magna Carta were made by hand and carried all over the kingdom.', 'hand'),
    ('fever', 128, 'John died the next year of a fever as a new war raged through his kingdom.', 'fever'),
    ('laws', 129, 'In Magna Carta, a king agreed that he had to rule according to laws.', 'laws'),
    ('future', 129, 'Modern democracy, with its emphasis on freedoms and rights, was still a long way in the future.', 'future'),
]
fills = [dict(id='fill-'+key, s=re.sub(r'\b'+re.escape(answer)+r'\b', '____', sentence, count=1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]

qa = [
    dict(id='qa-lackland', core=True, q='Why was John called “Lackland”?',
         model='John did not have any land of his own. Henry II had already given his most valuable fiefs to his other sons. John was the youngest child, and no one expected him to become king.', modelSrc='sample',
         look=[dict(point='Explain what John lacked.', pg=124), dict(point='Say what Henry had already given to his other sons.', pg=124)]),
    dict(id='qa-same-side', core=True, q='How did the nobles and the merchants end up on the same side?',
         model='John asked his nobles to pay higher taxes to cover the costs of war. He also demanded taxes from people in cities, especially wealthy merchants. This put the merchants on the same side as the angry nobles.', modelSrc='sample',
         look=[dict(point='Describe what John asked the nobles to pay.', pg=126), dict(point='Explain why merchants were on their side.', pg=126)]),
    dict(id='qa-charter', core=True, q='What was Magna Carta?',
         model='Magna Carta was a list of demands prepared in 1215. Its name means Great Charter. It laid out rules for what the king could and could not do to nobles, freemen, and the Church. In it, a king agreed to rule according to laws.', modelSrc='sample',
         look=[dict(point='Name the groups covered by its rules.', pg=127), dict(point='Explain how the rules limited the king.', pg=129)]),
    dict(id='qa-seal', core=True, q='Why did King John seal Magna Carta? In other words, why did he accept it?',
         model='The barons said they would go to war against John if he did not accept the document. John saw that he could not defeat them, so he agreed to meet their demands. He placed his seal of approval on the document in a meadow outside London.', modelSrc='sample',
         look=[dict(point='Explain the barons’ threat.', pg=127), dict(point='Explain why John agreed to their demands.', pg=127)]),
]
qa_evidence = {
    'qa-lackland': [[124, 'The youngest child of Eleanor of Aquitaine and Henry II was a boy named John.'],
                   [124, 'Although John would become Henry’s favorite son, Henry had already given his most valuable fiefs to his other sons.'],
                   [124, 'As a young man, John was given the nickname “John Lackland” because he did not have any land of his own.'],
                   [124, 'No one expected John to become king because he had so many older brothers.']],
    'qa-same-side': [[126, 'If it wasn’t bad enough that John lost important lands to the French king, now he had to ask his nobles to pay higher taxes to cover the costs of the war.'],
                     [126, 'John also demanded taxes from people who lived in cities, especially wealthy merchants.'],
                     [126, 'This put the merchants on the same side as the angry nobles.']],
    'qa-charter': [[127, 'In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”'],
                   [127, 'It laid out rules for what the king could and could not do to nobles, freemen, and the Church.'],
                   [129, 'In Magna Carta, a king agreed that he had to rule according to laws.']],
    'qa-seal': [[127, 'The barons said they would go to war against John if he did not accept the document.'],
                [127, 'When he saw he could not defeat the barons, John agreed to meet their demands.'],
                [128, 'At a meeting in a meadow outside London, John placed his seal of approval on the document.']],
}

cause = [
    dict(id='cause-monarch', cause='John was the sole surviving son of Henry II.', effect='He became king of England.',
         evidence='When Richard died, the thirty-two-year-old John was the sole surviving son of Henry II, so he became king of England.'),
    dict(id='cause-merchants', cause='John demanded taxes from wealthy merchants.', effect='The merchants were on the same side as the angry nobles.',
         evidence='John also demanded taxes from people who lived in cities, especially wealthy merchants. This put the merchants on the same side as the angry nobles.'),
    dict(id='cause-churches', cause='John seized property that belonged to the Church.', effect='The pope sent an order to close the churches in England.',
         evidence='When John seized property that belonged to the Church, the pope responded by sending out an order to close the churches in England.'),
]
order = dict(title='The Charter Through Time', prompt='Put these events in order. Use the years as clues.', steps=[
    dict(id='order-demands', text='The barons and townspeople prepare their demands.', year=1215, yearText='1215',
         evidence='In 1215, they prepared a list of demands known as Magna Carta, which is Latin for “Great Charter.”'),
    dict(id='order-version', text='Henry III approves the final version.', year=1225, yearText='1225',
         evidence='The final version was approved in 1225 by John’s son, Henry III.'),
    dict(id='order-law', text='Magna Carta officially becomes part of English law.', year=1297, yearText='1297',
         evidence='In 1297, it officially became part of English law.'),
])
deep = [
    dict(id='deep-why', level='why', q='Why did John agree to the barons’ demands?',
         premises=[dict(text='The barons said they would go to war against John if he did not accept the document.', pg=127),
                   dict(text='John saw that he could not defeat the barons.', pg=127)],
         starter='John agreed because…',
         look=[dict(point='Explain the barons’ threat.', pg=127), dict(point='Connect John’s choice to his chances in a war.', pg=127)],
         talk='Would a demand without that threat have put the same pressure on him? Explain your thinking.'),
    dict(id='deep-compare', level='compare', q='Compare the pope’s way of challenging John with the barons’ way.',
         premises=[dict(text='The pope ordered the churches to close and excommunicated John.', pg=127),
                   dict(text='The barons said they would go to war if John did not accept their document.', pg=127)],
         starter='The pope… The barons… Both…',
         look=[dict(point='Describe the pope’s actions.', pg=127), dict(point='Describe the barons’ threat and what John did.', pg=127)],
         talk='How did each group make John change his actions?'),
    dict(id='deep-whatif', level='whatif', q='What might have happened if copies of Magna Carta had stayed in the meadow?',
         premises=[dict(text='Copies of Magna Carta were made by hand and carried all over the kingdom.', pg=128),
                   dict(text='The document laid out rules for nobles, freemen, and the Church.', pg=127)],
         starter='If the copies had stayed there, people might…',
         look=[dict(point='Maybe people far away would have found it harder to learn the rules.', pg=128),
               dict(point='Explain why that might matter to a group named in the charter.', pg=127)],
         talk='How might carrying copies help the people who lived far from London?'),
    dict(id='deep-judge', level='judge', q='Which seems more important to you: making the king follow laws, or the charter’s influence in later years?',
         premises=[dict(text='In Magna Carta, a king agreed that he had to rule according to laws.', pg=129),
                   dict(text='Many rules lasted, and a few ideas in the United States Constitution can be traced directly to Magna Carta.', pg=129)],
         starter='I think… matters more because…',
         look=[dict(point='Use a fact about the king and laws, or about later ideas.', pg=129),
               dict(point='Explain your reason. Either choice can be supported.', pg=129)],
         talk='What is a good reason for the other choice?'),
]

lesson = dict(
    meta=dict(pages='124 to 129', standard=2),
    sections=dict(a='The Landless Son', b='Lost Lands and Taxes', c='John and the Pope',
                  d='The Great Charter', e='The Seal and the Copies', f='The Rule of Law'),
    panels=panels,
    bq=dict(question='Why is Magna Carta so important?',
            placeholder='Think about the king, the groups named in the charter, and ideas that lasted.',
            boardTitle='Why the Great Charter mattered',
            reasons=[['Limits on kings', 'A king agreed to rule according to laws.', 30],
                     ['Rules for named groups', 'The charter set rules concerning nobles, freemen, and the Church.', 20],
                     ['Ideas that lasted', 'A few ideas in the United States Constitution can be traced to Magna Carta.', 32]],
            summary='Magna Carta limited royal power: a king agreed to follow laws. Its rules concerned nobles, freemen, and the Church. Some ideas lasted, and a few ideas in the United States Constitution can be traced directly to it. Modern democracy was still far in the future.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts. The marked Unit test question keeps the Teacher Guide’s wording and answer.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Does each statement agree with the Reader?', items=tf),
    fill=dict(title='Words from the Reader', intro='Every completed sentence comes from the Reader.', banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. The sample answers follow the Reader.', items=qa),
    timeline=[dict(year='1215', text='The barons and townspeople prepared Magna Carta. John accepted their demands and placed his seal of approval on the document.')],
    order=order, cause=cause, deep=deep, badge=dict(name='Magna Carta History Explorer'))
keys = dict(
    source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q21, printed p. 194/PDF 200; official answer c at printed p. 214/PDF 220. Full assessment page and key appended to tg.txt. Chapter 17 Timeline Image Card in report.txt supplies 1215. No activity page exists for this chapter.',
    answers={'mc-unit-q21': 2}, vocab=list(vocab), bqPoints=3, timelineYears=['1215'],
    officialTimelineCards=[dict(year='1215', text='In 1215, King John was forced to sign a list of demands known as Magna Carta.', displayed=False,
                               reason='The Reader says John placed his seal of approval on the document, and the Teacher Guide explains sealing. The displayed timeline follows the Reader and says seal, not sign.')])

(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
(W/'source-notes.md').write_text('''# Chapter 17 source notes

- Student Reader printed pp. 124–129 (PDF pp. 130–135); Teacher Guide chapter at PDF pp. 158–165. `read.txt` preserves the heading-trimmed Reader chapter with printed page markers.
- The Teacher Guide model answer calls John’s predecessor “King Richard II”; the Reader says Richard. This chapter uses Richard, preserving the Reader without importing that typo.
- The Timeline Image Card says John was forced to “sign” Magna Carta. The Reader says he placed his seal on it; the Teacher Guide explicitly explains sealing. Text, questions, timeline and scene prompts use seal.
- The Teacher Guide Big Question answer says many ideas in the U.S. Constitution; the Reader says “A few ideas.” This chapter preserves “a few.”
- The Reader calls the meeting place a meadow outside London. It does not name Runnymede. The chapter uses the Reader’s wording.
- No activity page exists. Fact or Fib, fill-ins, order and cause games are Reader-based practice. Unit Assessment Q21 is the one scored official item and retains its four original options; official key c.
- The Teacher Guide offers reasons for John’s inability to win and for circulating copies that add details not stated in this Reader chapter. These are not presented as Reader facts; the hypothetical deep question invites the child’s reasoning about copies.
''')
counts = {s: sum(p['sec'] == s for p in panels) for s in lesson['sections']}
print(f'Wrote {len(panels)} pictures: {counts}; {sum(bool(p.get("core")) for p in panels)} core panels; {len(mc)} Boss questions; {len(tf)} Fact/Fib; {len(fills)} fill-ins; {len(qa)} core Q&A')
