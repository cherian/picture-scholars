from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch15-thomas-becket'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
MAIL = 'All knights wear plain twelfth-century chain-mail shirts, simple rounded iron helmets and wool tunics; no plate armor or heraldic symbols.'
panels, scenes = [], []

def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    image = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=image+'.webp', alt=caption, caption=caption,
               book=book, vocab=list(vocab), bubbles=[dict(who='Guide', kind='speech', text=bubble,
               x=6, y=5, w=88, notail=True)])
    # Keep Guide bubbles clear of high heads in the accepted artwork.
    layout = {8: dict(x=5, y=5, w=47), 17: dict(x=48, y=5, w=46), 18: dict(x=46, y=5, w=48), 32: dict(x=46, y=5, w=48)}
    row['bubbles'][0].update(layout.get(n, {}))
    if core:
        row['core'] = True
    panels.append(row)
    scenes.append((image, scene + SUFFIX))

# A Hard-Working Man: eight panels.
p('a', 'a-trusted-advisor', 108,
  'Henry II relied on Thomas Becket more than on any other advisor.',
  'Henry II depended on a group of trusted advisors to help him run his large kingdom. The one he relied on most of all was named Thomas Becket.',
  'Exactly two adult men, {HENRYII} and {BECKET_EARLY}, sit together at a plain wooden table in a twelfth-century stone royal chamber. Henry listens attentively while Becket advises him with one open hand. No papers, maps, extra people or animals.',
  'Henry depended on Becket’s advice.', core=True)
p('a', 'a-merchants-son', 108,
  'Becket was a merchant’s son. Hard work and intelligence helped him rise in the Church and in politics.',
  'Becket was not born into a noble household. He was the son of a merchant. Becket became a priest, and through hard work and intelligence he began to rise through the ranks of the Church. At the same time, he also began to work his way up in the world of politics.',
  'Exactly one adult Thomas Becket, with the same brown eyes, brown hair and short beard as {BECKET}, sits studying one closed plain book in a simple church room. Plain early-career brown priest’s robe. No other people, noble insignia, writing or maps.',
  'Becket’s work helped him rise.', core=True)
p('a', 'the-kings-chancellor', 108,
  'In 1154, Henry appointed Becket chancellor, the king’s highest advisor.',
  'In 1154, one of the first acts of the newly crowned King Henry II was to appoint Thomas Becket to the job of chancellor. The chancellor was the king’s highest advisor.',
  'Exactly two men stand facing each other in a plain twelfth-century royal chamber: {HENRYII} and {BECKET_EARLY}. Henry gestures respectfully toward Becket. Both stand, empty hands; no crown ceremony, document, seal or other people.',
  'Chancellor meant the king’s highest advisor.', core=True)
p('a', 'a-grand-household', 110,
  'Becket worked hard and enjoyed his position. His London household became grand and famous for its feasts.',
  'Becket worked hard, but he also enjoyed his hard-earned position. His household soon became as grand as any in the kingdom. In fact, Becket’s house in London became known as the place to be.',
  'Exactly one {BECKET_EARLY} stands inside his spacious twelfth-century London banquet hall, beside a long wooden table with plain cups, bread and closed serving dishes. Warm timber ceiling and stone walls. No guests, attendants, animals, writing or weapons.',
  'His home became a place for grand feasts.')
p('a', 'guests-at-the-feast', 110,
  'Henry disliked hosting fancy feasts. He and the queen joined the guests at Becket’s banquet hall.',
  'King Henry didn’t care much for hosting fancy feasts. But everyone, including the king and queen, went to Becket’s for a good time. He had a grand banquet hall.',
  'Exactly three seated adults at a banquet table: {BECKET_EARLY}, {HENRYII}, and {ELEANOR}. Becket is the host. Plain cups, bread and closed dishes; no servants, musicians, extra guests, writing, birds or animals.',
  'Becket hosted the king and queen.')
p('a', 'rich-peoples-meals', 110,
  'Rich people ate meat, poultry, and bread. People then thought raw fruit unhealthy and vegetables food for the poor.',
  'In those days, people thought that eating raw fruit was unhealthy and that vegetables were for the poor. So, for the rich, meals consisted of meat, poultry, and bread.',
  'A close view of a twelfth-century banquet table with plain bread, modest boneless cooked meat portions and closed pottery serving dishes. Zero people and zero living animals. No whole animal carcasses, bones, raw fruit, vegetables, written menu or modern cutlery.',
  'These were beliefs people held then.')
p('a', 'a-devout-priest', 110,
  'Behind the grand parties, Becket remained a serious, devout priest.',
  'Thomas Becket knew how to entertain. But in his personal life, he remained a serious, devout priest.',
  'Exactly one {BECKET_EARLY} kneels quietly in private prayer inside a modest stone chapel. His elaborate outer mantle is set aside beside him; a simple under-robe remains. No other people, writing, food, weapons or halos.',
  'Devout means deep religious feelings.', ['devout'], core=True)
p('a', 'working-for-order', 110,
  'Becket also worked hard to help Henry bring order to the kingdom.',
  'He also worked hard at his job, helping King Henry bring order to the kingdom.',
  'Exactly two adults, {BECKET_EARLY} and {HENRYII}, discuss their work in a plain twelfth-century royal room. Henry sits and listens while Becket stands beside a closed plain book. No writing, maps, guards or other people.',
  'He worked to help Henry bring order.')

# Archbishop of Canterbury: seven panels.
p('b', 'good-friends', 110,
  'Working together made Henry and Becket good friends. Becket was fifteen years older and advised the young king.',
  'Working closely together, Becket and Henry became good friends. Becket was fifteen years older than Henry, but they got along well. Becket gave the young king lots of advice.',
  'Exactly two men, {BECKET_EARLY} and {HENRYII}, walk together through a quiet stone hall, speaking warmly. Becket appears visibly older than the young adult king. No people in the distance, weapons, text, paintings or maps.',
  'They worked together and became friends.', core=True)
p('b', 'church-court-loopholes', '110-111',
  'Henry wanted to get rid of loopholes in the Church courts. A loophole is a way around a law or rule.',
  'This included getting rid of the loopholes in the Church courts.',
  'Exactly one {HENRYII} stands thoughtfully in a simple stone courtroom beside an empty bench and table. No legal diagrams, writing, symbolic scales, gavel, prison bars or other people.',
  'Henry wanted to change the legal system.', ['loophole'])
p('b', 'henrys-choice', 111,
  'When the archbishop of Canterbury died, Henry suggested Becket for the position.',
  'When the man who was the archbishop of Canterbury died, Henry suggested to the pope that his good friend Thomas Becket should become the next archbishop of Canterbury.',
  'Exactly one {BECKET_EARLY} stands alone inside a twelfth-century English cathedral with plain stone walls and round arches, looking thoughtful. No coronation, throne, pope, king, funeral, body, pointed mitre or other people.',
  'Henry wanted his friend to become archbishop.', core=True)
p('b', 'an-unwanted-honor', 111,
  'Becoming archbishop was a great honor, but Becket did not want the job. He saw trouble ahead.',
  'Being the archbishop of Canterbury was a great honor and a big promotion. There was only one problem: Becket didn’t want the job. It may have been a great honor, but Becket saw the trouble that would lie ahead.',
  'Exactly one {BECKET_EARLY} sits thoughtfully on a plain wooden bench in a quiet stone chamber, hands folded, concerned expression. No other people, ceremony, symbols, maps or writing.',
  'A great honor could bring hard choices.')
p('b', 'two-sides', 111,
  'Becket knew Church officials might see him as the king’s man. Doing his job well could mean disagreeing with Henry.',
  'Since the king and the Church were often in conflict, he knew that Church officials would see him as being on the king’s side, instead of theirs. He also knew that if he were going to do his job well, there would be times when he would have to disagree with the king.',
  'Exactly two adults stand apart in a single plain stone chamber: {BECKET_EARLY} and {HENRYII}. Becket has a sober, thoughtful expression and an open hand; Henry faces him. No argument, weapons, third person, symbolic balance, diagram or text.',
  'Friendship would not settle every question.', core=True)
p('b', 'a-simpler-life', 111,
  'Becket became archbishop. The banquets ended, and he replaced fancy robes and furs with simple clothes.',
  'Becket became archbishop of Canterbury. At first, he and King Henry got along despite some minor conflicts about the Church courts. However, to everyone’s surprise, Becket took his new job very seriously. Most people did not know about the serious side of Thomas Becket. Now they saw who he really was. The big parties and banquets came to an end. Becket put aside his fancy robes and furs and wore simple clothes and coarsely woven shirts.',
  'Exactly one {BECKET} stands in a plain stone room wearing his coarse gray-brown robe. His earlier burgundy mantle and fur trim lie folded on a low chest beside him. No ceremony, ornate mitre, food, other people or text.',
  'People now saw his serious side.', core=True)
p('b', 'prayer-and-study', 111,
  'Becket spent much of his time praying, meditating, and studying the Bible.',
  'He spent a lot of time praying, meditating, and studying the Bible.',
  'Exactly one {BECKET} sits at a small wooden desk, quietly studying a plain book whose page surface is angled away and contains no visible marks. A small window lights the stone chamber. No writing, other people, food or weapons.',
  'His new work was a serious duty.')

# Trouble and Tragedy: five panels.
p('c', 'power-over-courts', 112,
  'Henry proposed a law moving power from Church courts to the king. He expected Becket’s support, but Becket opposed him.',
  'King Henry proposed a new law that took a great deal of power away from the Church courts and gave it to the king. Henry let Becket know that he expected him to support the new law. Instead, the archbishop opposed the king.',
  'Exactly two men face one another in a plain stone royal chamber: {HENRYII} and {BECKET}. Henry gestures firmly toward an empty court bench, while Becket stands calmly with one open palm. No physical conflict, weapons, documents, additional people or text.',
  'The two friends disagreed about power.', core=True)
p('c', 'a-bitter-feud', 112,
  'Henry was enraged. His bad temper made their feud worse.',
  'Hot-tempered King Henry was enraged at the actions of his former friend. This was the beginning of a feud that, thanks to Henry’s bad temper, kept getting worse.',
  'Exactly one {HENRYII} stands in a stone chamber with a tense face and clenched hands held low. No weapons, damaged objects, violence, other people or writing.',
  'A feud is a long, bitter argument.', ['feud'])
p('c', 'becket-leaves-england', 113,
  'Henry charged Becket with breaking the law and took some of his lands. Feeling threatened, Becket secretly left England.',
  'Henry charged Becket with disobeying the law. He took some of Becket’s lands away. Becket felt so threatened that he left England secretly and spent a few years living outside the country.',
  'Exactly one {BECKET} walks alone on an empty coastal path under a subdued sky, carrying a small plain cloth bundle. He looks worried. No ship, guards, pursuit, fighting, other people, animals, houses or castles.',
  'Becket spent a few years outside England.', core=True)
p('c', 'the-quarrel-continues', 113,
  'Twice Henry and Becket tried to end the conflict, but they kept quarreling.',
  'Twice they tried to end their conflict, but again and again they quarreled.',
  'Exactly two adult men, {HENRYII} and {BECKET}, face one another across a small empty wooden table in a plain stone room. Both look tense but calm enough to talk. No mediator, guards, documents, text or weapons.',
  'Their attempts at peace did not last.')
p('c', 'the-popes-warning', 113,
  'The pope told Henry to end the quarrel or face excommunication. Henry gave in because he could not risk the pope’s anger.',
  'Eventually, the pope ordered the king to end his quarrel with the archbishop or face excommunication. Henry gave in because he could not risk the anger of the pope.',
  'Exactly one {HENRYII} sits thoughtfully in a plain stone chamber, subdued expression and hands resting on his knees. No pope physically present, messenger, scroll, writing, weapons or other people.',
  'Henry did not risk being put out of the Church.', ['excommunication'], core=True)

# Becket Returns: eight panels.
p('d', 'return-and-renewed-anger', 113,
  'Becket returned to England and excommunicated some powerful nobles who were Henry’s friends. The feud continued.',
  'Eventually Becket felt it was safe to return to England. The feuding was not over, though. Shortly after he returned to England, Becket excommunicated some powerful nobles who were friends of the king.',
  'Exactly one {BECKET} stands firmly inside a simple cathedral room. His hands rest calmly at his sides. No nobles, king, physical expulsion, broken chains, writing or symbols of magical power.',
  'His return did not end the feud.', core=True)
p('d', 'angry-words-in-normandy', 113,
  'In December 1170, Henry angrily spoke about Becket at a castle in Normandy.',
  'Henry was furious. One night in December of 1170, Henry was at a castle in Normandy. In a fit of anger, he cried out, “Will no one rid me of this upstart priest?”',
  'Exactly one {HENRYII}, now visibly older than at the chapter’s beginning, stands angrily in a twelfth-century Norman castle hall at night, mouth open as he speaks, one hand raised below shoulder level. No other people, sword, attack, letters or speech marks.',
  'Angry words would have terrible results.', core=True)
p('d', 'what-did-henry-mean', 113,
  'Was Henry only expressing anger, or did he really want Becket gone? The Reader says no one really knows.',
  'No one really knows what Henry meant by these words. Were his words simply an expression of anger, or did Henry really want to be rid of Becket?',
  'Exactly one {HENRYII}, an older adult with the same reddish-brown hair and beard, sits in shadow in a plain castle chamber at night, face turned away in a thoughtful mood. No thought symbols, writing, weapons, planned attack or other people.',
  'We cannot be certain what Henry meant.', core=True)
p('d', 'four-knights-hear', 113,
  'Four young knights heard Henry. Eager for his favor, they took his words as a serious call for action.',
  'It so happened that four young knights, hotheaded and eager for the king’s favor, heard the king speak. They took his words as a serious call for action.',
  'Exactly FOUR young adult knights stand together inside a twelfth-century castle hall, glancing urgently at one another. The king is entirely off screen. '+MAIL+' Every weapon remains sheathed. No fifth person, servants, animals, writing or diagrams.',
  'The knights wanted to win the king’s favor.', core=True)
p('d', 'across-the-channel', 113,
  'That night the knights slipped out of the castle and found a boat to cross the English Channel.',
  'Slipping out of the castle that night, the knights found a boat to take them across the English Channel.',
  'Exactly FOUR young adult knights sit aboard a plain small wooden boat on dark calm water near an empty shore at night. '+MAIL+' No boatman, sail symbols, map, buildings, other passengers, other boats or text.',
  'They crossed from Normandy to England.')
p('d', 'a-service-in-canterbury', 113,
  'At Canterbury Cathedral, the knights found Becket conducting a religious service.',
  'At the cathedral in Canterbury, they found Becket conducting a religious service.',
  'Exactly five people inside twelfth-century Canterbury Cathedral: {BECKET} stands beside a plain stone altar conducting a service, and exactly FOUR young adult knights stand some distance behind him near the doorway. '+MAIL+' Weapons remain sheathed. No crowd, assistants, king, blood, injury or writing.',
  'They found Becket in the cathedral.')
p('d', 'becket-does-not-run', 114,
  'Becket did not run. He began to struggle only when the four men tried to drag him out of the cathedral.',
  'Becket did not run. He only began to struggle when the four men tried to drag him out of the cathedral.',
  'Exactly five adults inside a twelfth-century cathedral: {BECKET} stands firmly beside a plain altar, looking resolute; exactly FOUR young knights approach him, one reaching toward his sleeve without touching or injuring him. '+MAIL+' No swinging weapons, blood, wounds, collapse, dead body, extra people or text.',
  'Becket resisted being taken from the cathedral.')
p('d', 'murder-in-the-cathedral', 114,
  'Becket said he was ready to die for his Lord. The knights killed him there in the cathedral.',
  'He declared himself “ready to die for my Lord,” and then the knights killed him, right there in the cathedral.',
  'A solemn non-graphic moment BEFORE the killing at the altar of twelfth-century Canterbury Cathedral. Exactly FIVE adults: {BECKET} alive and standing firmly beside the plain stone altar, one hand resting on it; exactly FOUR young knights stand nearby with stern faces, swords lowered and away from his body. '+MAIL+' Becket remains standing, alive and uninjured, never kneeling or begging. No attack in progress, blood, wound, impact, corpse, extra people, halo or text.',
  'Becket was killed in the cathedral.', core=True)

# Reaction: six panels.
p('e', 'henrys-sorrow', 115,
  'The murder shocked Europe. Henry was among those most upset by it.',
  'The murder shocked all of Europe, but few were more upset by the crime than Henry himself.',
  'Exactly one older adult {HENRYII} sits alone on a plain bench in a stone room, head bowed with deep sorrow. No messengers, body, weapons, written news, other people or animals.',
  'Henry had lost a close friend.', core=True)
p('e', 'sackcloth-and-ashes', 115,
  'Henry replaced his fine clothes with rough sackcloth and poured ashes over his head to show sorrow.',
  'Just as Becket himself had done on becoming archbishop, Henry removed his fine clothing and dressed in sackcloth, an uncomfortable cloth made of coarse fibers. He poured ashes over his head. Like dressing in sackcloth, this was a way to show sorrow.',
  'Exactly one older adult Henry II with the same reddish-brown hair and short beard as {HENRYII}, but wearing ONLY a rough gray-brown sackcloth tunic: no crown, fine mantle or royal jewelry. He bows his head with a few pale ashes on his hair, beside a plain small bowl in a simple stone chamber. No other people, fire, smoke, weapons or writing.',
  'His rough clothes and ashes showed sorrow.')
p('e', 'no-food-or-sleep', 115,
  'Henry refused to eat or sleep.',
  'He refused to eat or sleep.',
  'Exactly one older Henry II, same face and reddish-brown beard as {HENRYII}, wearing a rough gray-brown sackcloth tunic with NO crown or fine clothing, sits awake at a small empty table in a plain stone chamber. One untouched loaf sits at the table’s edge. No bed occupant, other people, weapons or text.',
  'Henry was deeply upset.')
p('e', 'barefoot-pilgrimage', 115,
  'Henry made a pilgrimage to Canterbury. He left his horse and walked the last three miles barefoot.',
  'Finally he made a pilgrimage to Canterbury. When he was three miles from the cathedral, he got off his horse and removed his shoes. The king walked the last three miles barefoot.',
  'Exactly one older Henry II with the same reddish-brown hair and beard as {HENRYII}, wearing a rough gray-brown sackcloth tunic and NO crown, mantle or shoes, walks barefoot along an empty country path. Show his feet uninjured. No horse in this moment, attendants, other people, buildings, blood, wounds, text or maps.',
  'A pilgrimage is a journey for a religious purpose.', ['pilgrimage'], core=True)
p('e', 'becket-becomes-a-saint', 115,
  'Three years after his murder, the Church made Becket a saint.',
  'Three years after his murder, Becket was made a saint by the Church.',
  'An empty quiet stone chapel inside twelfth-century Canterbury Cathedral, softly lit, with a plain stone altar and one closed undecorated book. ZERO people and animals. No imagined canonization ceremony, apparition, ghost, halo, body, written memorial or royal objects.',
  'The Church honored Becket after his death.')
p('e', 'a-shrine-and-a-loss', 115,
  'Becket’s tomb became England’s most popular shrine. Henry was rid of Becket, but had lost a close friend.',
  'His tomb in Canterbury Cathedral became the most popular shrine in England. Henry was rid of his “upstart priest,” but he had also lost one of his closest friends.',
  'An empty twelfth-century cathedral interior with a modest closed stone tomb below a round arch. Zero people and zero animals. Respectful quiet scene with no visible body, effigy, carved figure, inscription, letters, crown, halo or extra objects.',
  'The feud ended in a terrible loss.', ['shrine'], core=True)

vocab = {
    'devout': dict(w='devout', d='showing deep religious feelings'),
    'loophole': dict(w='loophole', d='a way around a law or rule'),
    'feud': dict(w='feud', d='a long and bitter argument'),
    'excommunication': dict(w='excommunication', d='a punishment given by a high-ranking religious official saying that a person can no longer be part of the Church'),
    'pilgrimage': dict(w='pilgrimage', d='a journey undertaken for a religious purpose'),
    'shrine': dict(w='shrine', d='a place considered holy because it is associated with a religious person or saint'),
}
mc = []
def q(key, sec, pg, question, options, answer, evidence, why, checkpoint=True):
    row = dict(id='mc-'+key, pg=pg, q=question, o=options, a=answer, src='Practice', evidence=evidence, why=why+f' (p. {pg})')
    if checkpoint:
        row['sec'] = sec
    mc.append(row)

q('merchant', 'a', 108, 'Whose son was Thomas Becket?',
  ['A merchant’s son', 'A king’s son', 'A knight’s son', 'A pope’s son'], 0,
  'He was the son of a merchant.', 'Becket was a merchant’s son.')
q('chancellor', 'a', 108, 'What job did Henry give Becket in 1154?',
  ['Cathedral builder', 'Chancellor', 'Boat captain', 'King of Normandy'], 1,
  'In 1154, one of the first acts of the newly crowned King Henry II was to appoint Thomas Becket to the job of chancellor.', 'Henry appointed Becket chancellor.')
q('private-life', 'a', 110, 'What was Becket like in his personal life?',
  ['He disliked all religion.', 'He worked only as a cook.', 'He remained a serious, devout priest.', 'He wanted to be a knight.'], 2,
  'But in his personal life, he remained a serious, devout priest.', 'He remained a serious, devout priest.')
q('advisor', 'a', 108, 'What was the chancellor’s role?',
  ['The king’s horse trainer', 'The cathedral’s stone builder', 'The nobles’ army leader', 'The king’s highest advisor'], 3,
  'The chancellor was the king’s highest advisor.', 'The chancellor was the king’s highest advisor.', False)
q('archbishop-choice', 'b', 111, 'Whom did Henry suggest as the next archbishop of Canterbury?',
  ['Thomas Becket', 'One of the young knights', 'A rich boat owner', 'The queen'], 0,
  'When the man who was the archbishop of Canterbury died, Henry suggested to the pope that his good friend Thomas Becket should become the next archbishop of Canterbury.', 'Henry suggested his friend Thomas Becket.')
q('reluctant', 'b', 111, 'Why did Becket hesitate to take the new job?',
  ['He wanted to build boats.', 'He saw trouble ahead.', 'He disliked every kind of work.', 'He wanted to become a merchant.'], 1,
  'It may have been a great honor, but Becket saw the trouble that would lie ahead.', 'Becket saw trouble that would lie ahead.')
q('simple-clothes', 'b', 111, 'What did Becket wear after becoming archbishop?',
  ['Golden armor', 'A king’s crown', 'Simple clothes and coarsely woven shirts', 'Only fine robes and furs'], 2,
  'Becket put aside his fancy robes and furs and wore simple clothes and coarsely woven shirts.', 'Becket wore simple clothes and coarsely woven shirts.')
q('study', 'b', 111, 'After becoming archbishop of Canterbury, what did Becket spend much of his time doing?',
  ['Hosting grand banquets', 'Hunting birds', 'Leading knights across the sea', 'Praying, meditating, and studying the Bible'], 3,
  'He spent a lot of time praying, meditating, and studying the Bible.', 'He spent time praying, meditating, and studying the Bible.', False)
q('church-courts', 'c', 112, 'What did Henry’s proposed law do?',
  ['Took power from Church courts and gave it to the king', 'Made Becket the next king', 'Ended all courts in England', 'Gave every noble a cathedral'], 0,
  'King Henry proposed a new law that took a great deal of power away from the Church courts and gave it to the king.', 'The law took power from Church courts and gave it to the king.')
q('leaves', 'c', 113, 'Why did Becket leave England secretly?',
  ['He wanted to host a feast abroad.', 'He felt threatened.', 'He had been made king of Normandy.', 'He wanted to find hunting birds.'], 1,
  'Becket felt so threatened that he left England secretly and spent a few years living outside the country.', 'Becket felt threatened and left England secretly.')
q('pope-warning', 'c', 113, 'What punishment did the pope say Henry would face if he kept quarreling?',
  ['Losing his boat', 'Becoming a merchant', 'Excommunication', 'Hosting a grand feast'], 2,
  'Eventually, the pope ordered the king to end his quarrel with the archbishop or face excommunication.', 'The pope ordered Henry to end his quarrel or face excommunication.')
q('temper', 'c', 112, 'What made the feud keep getting worse?',
  ['Becket’s grand hall', 'The price of bread', 'A shortage of boats', 'Henry’s bad temper'], 3,
  'This was the beginning of a feud that, thanks to Henry’s bad temper, kept getting worse.', 'Henry’s bad temper made the feud worse.', False)
q('meaning-unknown', 'd', 113, 'What does the Reader say about the meaning of Henry’s angry words?',
  ['No one really knows what Henry meant.', 'Everyone knew Henry wanted a new feast.', 'Henry clearly asked for a boat.', 'The knights never heard Henry speak.'], 0,
  'No one really knows what Henry meant by these words.', 'No one really knows what Henry meant.')
q('four-knights', 'd', 113, 'Who heard Henry and took his words as a serious call for action?',
  ['Two merchants', 'Four young knights eager for the king’s favor', 'The king and queen at a feast', 'A group of Church court judges'], 1,
  'It so happened that four young knights, hotheaded and eager for the king’s favor, heard the king speak. They took his words as a serious call for action.', 'Four young knights took the words as a serious call for action.')
q('cathedral', 'd', 113, 'Where did the knights find Becket conducting a religious service?',
  ['In Henry’s castle in Normandy', 'At Becket’s London banquet hall', 'At the cathedral in Canterbury', 'In a boat on the English Channel'], 2,
  'At the cathedral in Canterbury, they found Becket conducting a religious service.', 'They found Becket at the cathedral in Canterbury.')
q('return-nobles', 'd', 113, 'What did Becket do shortly after returning to England?',
  ['He became king.', 'He hosted a feast for the four knights.', 'He gave his lands to the pope.', 'He excommunicated powerful nobles who were Henry’s friends.'], 3,
  'Shortly after he returned to England, Becket excommunicated some powerful nobles who were friends of the king.', 'Becket excommunicated some powerful nobles who were friends of the king.', False)
q('sorrow', 'e', 115, 'How did Henry show sorrow after the murder?',
  ['He wore sackcloth and poured ashes over his head.', 'He held a grand feast.', 'He ordered a new suit of fine clothes.', 'He had a festival for the knights.'], 0,
  'He poured ashes over his head. Like dressing in sackcloth, this was a way to show sorrow.', 'Henry wore sackcloth and poured ashes over his head to show sorrow.')
q('barefoot', 'e', 115, 'How did Henry walk the last three miles to Canterbury Cathedral?',
  ['In boots', 'Barefoot', 'In armor', 'On a horse'], 1,
  'The king walked the last three miles barefoot.', 'Henry walked the last three miles barefoot.')
q('shrine', 'e', 115, 'What did Becket’s tomb become?',
  ['A market for raw fruit', 'A royal banquet hall', 'The most popular shrine in England', 'A store for the knights’ boats'], 2,
  'His tomb in Canterbury Cathedral became the most popular shrine in England.', 'His tomb became the most popular shrine in England.')
q('saint', 'e', 115, 'What happened three years after Becket’s murder?',
  ['He became king.', 'Henry appointed him chancellor.', 'The knights found him in a boat.', 'The Church made Becket a saint.'], 3,
  'Three years after his murder, Becket was made a saint by the Church.', 'The Church made Becket a saint.', False)

tf = []
def fib(key, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})', dict(id='tf-'+key, evidence=evidence)])
fib('noble-born', 'Becket was born into a noble household.', False, 108,
    'He was the son of a merchant.', 'Becket was not born into a noble household. He was the son of a merchant.')
fib('devout', 'Becket remained a devout priest even while he hosted grand parties.', True, 110,
    'In his personal life, he remained a serious, devout priest.', 'Thomas Becket knew how to entertain. But in his personal life, he remained a serious, devout priest.')
fib('older', 'Becket was fifteen years younger than Henry.', False, 110,
    'Becket was fifteen years older than Henry.', 'Becket was fifteen years older than Henry, but they got along well.')
fib('banquets-ended', 'The big parties and banquets ended after Becket became archbishop.', True, 111,
    'The big parties and banquets came to an end.', 'The big parties and banquets came to an end.')
fib('law-support', 'Becket supported Henry’s proposed new law about Church courts.', False, 112,
    'The archbishop opposed the king.', 'Henry let Becket know that he expected him to support the new law. Instead, the archbishop opposed the king.')
fib('left-england', 'Becket spent a few years living outside England.', True, 113,
    'He felt threatened and left England secretly.', 'Becket felt so threatened that he left England secretly and spent a few years living outside the country.')
fib('normandy', 'Henry spoke his angry words at a castle in London.', False, 113,
    'Henry was at a castle in Normandy.', 'One night in December of 1170, Henry was at a castle in Normandy.')
fib('knights', 'Four young knights heard Henry speak and took his words as a serious call for action.', True, 113,
    'The knights were eager for the king’s favor.', 'It so happened that four young knights, hotheaded and eager for the king’s favor, heard the king speak. They took his words as a serious call for action.')
fib('shoes', 'Henry walked the last three miles to Canterbury wearing his shoes.', False, 115,
    'The king walked the last three miles barefoot.', 'The king walked the last three miles barefoot.')
fib('saint', 'The Church made Becket a saint three years after his murder.', True, 115,
    'Becket was made a saint by the Church.', 'Three years after his murder, Becket was made a saint by the Church.')

fill_specs = [
    ('son', 108, 'He was the son of a merchant.', 'son'),
    ('advisor', 108, 'The chancellor was the king’s highest advisor.', 'advisor'),
    ('devout', 110, 'But in his personal life, he remained a serious, devout priest.', 'devout'),
    ('friends', 110, 'Working closely together, Becket and Henry became good friends.', 'friends'),
    ('furs', 111, 'Becket put aside his fancy robes and furs and wore simple clothes and coarsely woven shirts.', 'furs'),
    ('Bible', 111, 'He spent a lot of time praying, meditating, and studying the Bible.', 'Bible'),
    ('away', 113, 'He took some of Becket’s lands away.', 'away'),
    ('boat', 113, 'Slipping out of the castle that night, the knights found a boat to take them across the English Channel.', 'boat'),
    ('ashes', 115, 'He poured ashes over his head.', 'ashes'),
    ('saint', 115, 'Three years after his murder, Becket was made a saint by the Church.', 'saint'),
]
fills = [dict(id='fill-'+key.lower(), s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]

qa, qa_evidence = [], {}
def qa_item(key, question, model, facts, checks):
    qa.append(dict(id='qa-'+key, core=True, q=question, model=model, modelSrc='sample',
                   look=[dict(point=point, pg=pg) for point, pg in checks]))
    qa_evidence['qa-'+key] = [[pg, sentence] for pg, sentence in facts]
qa_item('career', 'How did Becket’s career progress?',
    'Becket was a merchant’s son. He became a priest and rose in the Church and in politics through hard work and intelligence. In 1154, Henry appointed him chancellor, the king’s highest advisor.',
    [(108, 'He was the son of a merchant.'), (108, 'Becket became a priest, and through hard work and intelligence he began to rise through the ranks of the Church.'), (108, 'At the same time, he also began to work his way up in the world of politics.'), (108, 'In 1154, one of the first acts of the newly crowned King Henry II was to appoint Thomas Becket to the job of chancellor.'), (108, 'The chancellor was the king’s highest advisor.')],
    [('Start with Becket’s family and work as a priest.', 108), ('Explain the job Henry gave him.', 108)])
qa_item('private-life', 'How was Becket’s private life different from his public life?',
    'Becket hosted grand banquets and knew how to entertain. In his personal life, he remained a serious, devout priest.',
    [(110, 'He had a grand banquet hall.'), (110, 'Thomas Becket knew how to entertain.'), (110, 'But in his personal life, he remained a serious, devout priest.')],
    [('Describe his public feasts.', 110), ('Describe his private religious life.', 110)])
qa_item('reluctant', 'Why didn’t Becket want to become archbishop of Canterbury? Why did he do it anyway?',
    'Becket knew the king and Church were often in conflict. Church officials might see him as being on Henry’s side, but to do his job well he might have to disagree with Henry. He took the job because it was difficult to say no when the king asked.',
    [(111, 'Since the king and the Church were often in conflict, he knew that Church officials would see him as being on the king’s side, instead of theirs.'), (111, 'He also knew that if he were going to do his job well, there would be times when he would have to disagree with the king.'), (111, 'But when a king asks you to do something, it’s difficult to say no.'), (111, 'Becket became archbishop of Canterbury.')],
    [('Explain why the job could put Becket in a hard position.', 111), ('Explain why he accepted the job.', 111)])
qa_item('surprise', 'How did Becket surprise people after becoming archbishop of Canterbury?',
    'Becket took his new job seriously. His parties and banquets ended. He wore simple clothes and coarsely woven shirts, and spent much time praying, meditating, and studying the Bible.',
    [(111, 'However, to everyone’s surprise, Becket took his new job very seriously.'), (111, 'The big parties and banquets came to an end.'), (111, 'Becket put aside his fancy robes and furs and wore simple clothes and coarsely woven shirts.'), (111, 'He spent a lot of time praying, meditating, and studying the Bible.')],
    [('Name a change in his clothes or parties.', 111), ('Name his work as archbishop.', 111)])
qa_item('feud', 'Why did King Henry and Becket start to feud?',
    'Henry proposed a law that took power from the Church courts and gave it to the king. He expected Becket to support it. Becket opposed him, and Henry was enraged. Henry’s bad temper made the feud worse.',
    [(112, 'King Henry proposed a new law that took a great deal of power away from the Church courts and gave it to the king.'), (112, 'Henry let Becket know that he expected him to support the new law.'), (112, 'Instead, the archbishop opposed the king.'), (112, 'Hot-tempered King Henry was enraged at the actions of his former friend.'), (112, 'This was the beginning of a feud that, thanks to Henry’s bad temper, kept getting worse.')],
    [('Explain what Henry wanted to change.', 112), ('Explain Becket’s response and Henry’s anger.', 112)])
qa_item('return', 'How did Becket make King Henry angry after he returned to England?',
    'Becket excommunicated some powerful nobles who were friends of the king. Henry was furious.',
    [(113, 'Shortly after he returned to England, Becket excommunicated some powerful nobles who were friends of the king.'), (113, 'Henry was furious.')],
    [('Say what Becket did to Henry’s friends.', 113), ('Describe Henry’s anger.', 113)])
qa_item('meaning', 'What are the two possible meanings of Henry’s exclamation, “Will no one rid me of this upstart priest?”',
    'Henry might have been simply expressing anger, or he might have really wanted to be rid of Becket. The Reader says no one really knows what he meant.',
    [(113, 'No one really knows what Henry meant by these words.'), (113, 'Were his words simply an expression of anger, or did Henry really want to be rid of Becket?')],
    [('Give both possible meanings.', 113), ('Say that no one really knows Henry’s meaning.', 113)])
qa_item('knights', 'Why did the knights think it would be a good idea to kill Becket?',
    'The four young knights were hotheaded and eager for the king’s favor. They heard Henry speak and took his words as a serious call for action.',
    [(113, 'It so happened that four young knights, hotheaded and eager for the king’s favor, heard the king speak.'), (113, 'They took his words as a serious call for action.')],
    [('Explain what the knights wanted from Henry.', 113), ('Explain how they understood his words.', 113)])
qa_item('reaction', 'How did Henry react to hearing about Becket’s death?',
    'Henry was deeply upset. He wore sackcloth, poured ashes over his head, and refused to eat or sleep. He made a pilgrimage to Canterbury and walked the last three miles barefoot.',
    [(115, 'The murder shocked all of Europe, but few were more upset by the crime than Henry himself.'), (115, 'Just as Becket himself had done on becoming archbishop, Henry removed his fine clothing and dressed in sackcloth, an uncomfortable cloth made of coarse fibers.'), (115, 'He poured ashes over his head.'), (115, 'He refused to eat or sleep.'), (115, 'Finally he made a pilgrimage to Canterbury.'), (115, 'The king walked the last three miles barefoot.')],
    [('Describe how Henry showed sorrow.', 115), ('Describe his pilgrimage.', 115)])
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    item['core'] = item['id'] in {'qa-career', 'qa-reluctant', 'qa-feud', 'qa-reaction'}
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'

cause = [
    dict(id='cause-threat', cause='Becket felt so threatened.', effect='He left England secretly.',
         evidence='Becket felt so threatened that he left England secretly and spent a few years living outside the country.'),
    dict(id='cause-pope', cause='Henry could not risk the anger of the pope.', effect='Henry gave in.',
         evidence='Henry gave in because he could not risk the anger of the pope.', effectFirst=True),
    dict(id='cause-call', cause='Four young knights heard the king speak.', effect='They took his words as a serious call for action.',
         evidence='It so happened that four young knights, hotheaded and eager for the king’s favor, heard the king speak. They took his words as a serious call for action.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did Becket expect trouble when Henry wanted him to become archbishop?',
         premises=[dict(text='The king and the Church were often in conflict.', pg=111), dict(text='Becket knew he might have to disagree with the king to do his job well.', pg=111)],
         starter='Becket expected trouble because…',
         look=[dict(point='Explain why Church officials might see him as the king’s man.', pg=111), dict(point='Explain why doing his job could mean disagreeing with Henry.', pg=111)],
         talk='Can two friends have duties that lead them to disagree?'),
    dict(id='deep-compare', level='compare', q='How did Becket’s life change when he became archbishop, and what stayed the same?',
         premises=[dict(text='Becket hosted grand banquets but remained a serious, devout priest.', pg=110), dict(text='As archbishop, he ended the big banquets, wore simple clothes, and spent time praying.', pg=111)],
         starter='Before he was archbishop… Afterward… In both parts of his life…',
         look=[dict(point='Compare his clothing and banquets.', pg='110-111'), dict(point='Explain how he was devout before and after the change.', pg='110-111')],
         talk='Why were people surprised if Becket had always been devout?'),
    dict(id='deep-whatif', level='whatif', q='What might have happened if the four knights had asked Henry what he meant before acting?',
         premises=[dict(text='No one really knows what Henry meant by his angry words.', pg=113), dict(text='The knights took his words as a serious call for action.', pg=113)],
         starter='If the knights had asked, they might…',
         look=[dict(point='Maybe asking would have helped them understand Henry’s words.', pg=113), dict(point='Explain what might have changed without claiming to know Henry’s meaning.', pg=113)],
         talk='Why is asking for a clear meaning useful when someone is angry?'),
    dict(id='deep-judge', level='judge', q='Should Becket have supported Henry’s new law to protect their friendship, or opposed it as he did?',
         premises=[dict(text='Henry and Becket became good friends while working closely together.', pg=110), dict(text='Henry expected Becket to support a law that took power from Church courts, but Becket opposed him.', pg=112)],
         starter='I think Becket should have… because…',
         look=[dict(point='Use the friendship to explain one part of the choice.', pg=110), dict(point='Use Becket’s job and the law to explain the other part. Either view can be supported.', pg='111-112')],
         talk='What might someone who takes the other side say?'),
]
for row in panels:
    if row['n'] in {1, 11, 21}:
        row.pop('core', None)

lesson = dict(
    meta=dict(pages='108 to 115', standard=2),
    sections=dict(a='A Hard-Working Man', b='Archbishop of Canterbury', c='Trouble and Tragedy', d='Becket Returns', e='Reaction'),
    panels=panels,
    bq=dict(question='Why did Henry II regret the words he spoke about Thomas Becket?',
            placeholder='Think about the knights, the murder, and the friend Henry lost.',
            boardTitle='Anger, action, and sorrow',
            reasons=[['A bitter feud', 'Henry and Becket disagreed about power over Church courts.', 16],
                     ['Angry words', 'Henry spoke angrily; no one really knows what he meant.', 23],
                     ['Four knights acted', 'The knights took the words as a serious call for action.', 24],
                     ['Murder in the cathedral', 'The knights killed Becket in Canterbury Cathedral.', 28],
                     ['Deep sorrow', 'Henry showed sorrow in sackcloth and ashes, then made a pilgrimage.', 30],
                     ['A close friend lost', 'Henry had lost one of his closest friends.', 34]],
            summary='The knights took Henry’s angry words as a serious call for action and killed Becket. Henry was deeply upset and had lost one of his closest friends. The Reader says no one really knows what Henry meant by his words.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Answer from the Reader. Its uncertainty about Henry’s words matters.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Every completed sentence comes from the Reader.', banks=[dict(id='reader-words', title='Choose the missing word', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. The sample answers follow the Reader.', items=qa),
    timeline=[dict(year='1170', text='Thomas Becket, archbishop of Canterbury, was murdered.')],
    cause=cause, deep=deep, badge=dict(name='Thomas Becket History Explorer'))
keys = dict(
    source='Bundled CKHG Medieval Europe Teacher Guide: Chapter 15 report and Timeline Image Card; Unit Assessment Q19, printed p. 193/PDF 199, official c at printed p. 214/PDF 220. Full Q19 and key appended to tg.txt. No activity page exists for this chapter.',
    answers={}, vocab=list(vocab), bqPoints=6, timelineYears=['1170'],
    officialAssessment=[dict(id='unit-q19', q='What led to the murder of Thomas Becket?',
        o=['Henry went after Becket because Becket wanted to become the next king.',
           'Henry’s friends sent soldiers to stop Becket from becoming pope.',
           'Henry’s angry words were probably misunderstood, and this led to the death of Becket.',
           'Becket angered the powerful king of England by excommunicating him.'],
        officialAnswer='c', officialIndex=2, scored=False,
        reason='The official option calls Henry’s words probably misunderstood. Reader p. 113 explicitly leaves Henry’s meaning unknown. Keep the official item as a source record; Reader-supported practice mc-meaning-unknown and mc-four-knights teach the uncertainty and the knights’ response.')],
    sourceConflicts=[dict(source='Teacher Guide Check for Understanding, printed p. 144/PDF 150',
        teacher='he didn’t actually want Becket to be killed',
        reader='No one really knows what Henry meant by these words.', pg=113,
        resolution='Keep the Reader’s uncertainty; do not claim Henry’s intention as fact.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {sum(item['core'] for item in qa)} core Q&A + {sum(not item['core'] for item in qa)} more')
print('Checkpoint counts:', {s:sum(i.get('sec')==s for i in mc) for s in lesson['sections']})
