from pathlib import Path
import json
import hashlib
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch16-eleanor-of-aquitaine'
CH.mkdir(exist_ok=True)
SUFFIX = ' Twelfth-century European setting and clothing; use round-arched stone rooms, no late medieval plate armor or elaborate Gothic spires. Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear, no extra onlookers. No town, castle, houses or bridge unless named. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
panels, scenes = [], []

def p(sec, slug, pg, caption, book, scene, bubble, vocab=(), core=False):
    n = len(panels) + 1
    image = f'{n:02d}-{slug}'
    row = dict(n=n, sec=sec, pg=pg, img=image+'.webp', alt=caption, caption=caption,
               book=book, vocab=list(vocab), bubbles=[dict(who='Guide', kind='speech', text=bubble,
               x=6, y=5, w=88, notail=True)])
    if core: row['core'] = True
    panels.append(row)
    scenes.append((image, scene+SUFFIX))

p('a','an-extraordinary-woman',116,
  'Eleanor lived when women had little power. She came from a powerful family and could read and write.',
  'Eleanor of Aquitaine (/ak*wit*aen/) was an extraordinary woman, especially in an age when women had very little power. She was beautiful, charming, and intelligent, and came from a powerful family. She could read and write (unusual for a woman in the 1100s), play the harp, and ride a horse as well as any man.',
  'Exactly one young Eleanor sits at a plain wooden table, studying an open book angled so only blank page backs are visible. {ELEANOR} She is a young woman, no crown, no other people. Modest twelfth-century stone chamber, no visible writing.',
  'Reading and writing were unusual skills for a woman then.', core=True)
p('a','music-on-the-harp',116,
  'Eleanor could play the harp.',
  'She could read and write (unusual for a woman in the 1100s), play the harp, and ride a horse as well as any man.',
  'Exactly one young Eleanor sits on a wooden bench playing a small medieval harp held in her lap in a stone room. {ELEANOR} No crown, sheet music, writing, servants or other people.',
  'Eleanor’s skills included music.')
p('a','a-skilled-rider',116,
  'Eleanor could ride a horse as well as any man.',
  'She could read and write (unusual for a woman in the 1100s), play the harp, and ride a horse as well as any man.',
  'Exactly one young Eleanor rides exactly one calm horse on a grassy path. {ELEANOR} Simple medieval saddle, no crown, weapons, other riders, buildings, banners or symbols.',
  'She was a skilled rider, too.')
p('a','the-rich-land-of-aquitaine',116,
  'Eleanor was duchess of Aquitaine, a rich region with rivers, olive groves, vineyards, wheat fields, orchards, and forests.',
  'She was the duchess of Aquitaine, one of the largest and richest regions of what is now France. Aquitaine was a region rich in rivers (its name came from the Roman word for “land of waters”), olive groves, vineyards, wheat fields, orchards, and forests.',
  'A natural landscape representing rich Aquitaine: one winding river beside a wheat field, grape vines, an olive grove, fruit orchard and distant woodland. No people, animals, buildings, map, labels or invented landmarks.',
  'Land was Eleanor’s greatest source of power.', ['duchess'], core=True)
p('a','a-vassal-with-more-land',118,
  'Eleanor was a vassal of the king of France. She controlled more land than he did, but had to obey him.',
  'As duchess, she was a vassal of the king of France, but she controlled more land than he did. Still, she had to do what the king said.',
  'Exactly one teenage Eleanor stands listening to exactly one older king of France in a plain stone hall. {ELEANOR} Eleanor has no crown. The older king wears a plain gold circlet and a muted wool mantle. No Louis, map, kneeling ceremony, written order or extra people.',
  'Her land did not free her from the king’s commands.')
p('a','marriage-to-louis','117-118',
  'Eleanor married Louis, the king of France’s son, when she was fifteen.',
  'Eleanor of Aquitaine married Louis, the son of the king of France, when she was fifteen.',
  'Exactly two teenagers, Eleanor aged fifteen and Louis aged sixteen, stand calmly side by side inside a simple twelfth-century stone hall. {ELEANOR} {LOUIS} Both look youthful and wear no crown. No romantic embrace, priest, wedding rings, servants or other people.',
  'The marriage was based on land rather than love.', core=True)
p('a','queen-of-france',118,
  'Shortly after the marriage, the old king died. Louis became king of France, and Eleanor became queen.',
  'Shortly after her marriage, the old king died, and Louis became king of France. Eleanor became the queen.',
  'Exactly two young rulers, Eleanor and Louis, stand beside two plain wooden chairs in a modest royal hall. {ELEANOR} {LOUIS} Both already wear simple gold circlets. No coronation action, dead king, crown-giver, coffin or other people.',
  'Eleanor became queen through her marriage.')
p('a','two-daughters',118,
  'Eleanor and Louis had two daughters. Louis needed a son to follow him on the throne.',
  'Eleanor gave birth to two girls instead of the son the king needed to follow him on the throne.',
  'Exactly one adult Eleanor sits calmly with exactly two young daughters in a quiet stone chamber. {ELEANOR} One daughter stands beside her and one sits on a low stool. No baby delivery, Louis, sons, nurse, written genealogy or other people.',
  'The lack of a son became a serious issue.')
p('a','missing-aquitaine',118,
  'Eleanor disliked the cold castle in Paris and missed sunny Aquitaine. Louis became more interested in religion.',
  'Eleanor hated the royal castle in Paris. It was cold and dreary. She missed sunny Aquitaine. Louis was not as bold and dashing as Eleanor’s father and grandfather had been. To make things worse, Louis got more and more interested in religion.',
  'Exactly one adult Eleanor stands thoughtfully beside a small window in a cold-looking plain stone castle room in Paris. {ELEANOR} A simple closed book rests on a stool. No map, fantasy scene of Aquitaine, Henry, Louis or extra people.',
  'The marriage became unhappy.')

p('b','henry-of-anjou',118,
  'Eleanor met Henry of Anjou, who controlled land north of Aquitaine. He was not yet king of England.',
  'When Eleanor first met him, he wasn’t yet king of England. He was Henry of Anjou (/on*joo/), and he controlled the lands north of Aquitaine.',
  'Exactly one adult Eleanor and one young adult Henry of Anjou stand facing each other at a respectful distance in a stone hall in Paris. {ELEANOR} {HENRYII} Henry has no crown; Eleanor has a simple circlet. No romantic embrace, Louis, map, servants or other people.',
  'Louis saw Henry as his chief rival for power.', core=True)
p('b','asking-for-an-annulment',119,
  'Shortly after meeting Henry, Eleanor asked to have her marriage to Louis canceled.',
  'Shortly after she met Henry, Eleanor asked for an annulment, or a cancellation of her marriage to Louis.',
  'Exactly one adult Eleanor stands speaking seriously to exactly one adult Louis in a plain stone room. {ELEANOR} {LOUIS} Both stand, empty hands; no priest, document, torn paper, Henry or other people.',
  'An annulment would end the marriage.', ['annul'], core=True)
p('b','the-marriage-ends',119,
  'Louis was sad. He wondered whether their lack of a son was a sign of God’s displeasure, as Eleanor claimed.',
  'Although King Louis was sad that she wanted to end the marriage, their failure to produce a son was a serious issue. The religious king wondered whether the failure was a sign of God’s displeasure, as Eleanor claimed. After fifteen years of marriage, the marriage was annulled, and Louis and Eleanor went their separate ways.',
  'Exactly one adult Louis sits alone on a plain wooden chair in a stone room, looking sad and thoughtful. {LOUIS} A simple crown rests beside him, no divine figure, glowing sign, priest, child, Eleanor or other people.',
  'After fifteen years, their marriage was annulled.')
p('b','returning-to-aquitaine',119,
  'Eleanor returned to Aquitaine. The Reader says she needed the protection of a husband.',
  'Eleanor returned to Aquitaine. Even if she had wanted to remain unmarried for a while, Eleanor soon saw that it was impossible. Eleanor needed the protection of a husband.',
  'Exactly one adult Eleanor stands beside a river and orchard in sunny Aquitaine, looking thoughtful. {ELEANOR} No crown, Henry, attack, threatening men, mounted escort, buildings, maps or other people.',
  'Returning home did not settle everything.')

p('c','a-second-marriage',119,
  'Two months after the annulment, Eleanor married Henry. No one knows who made the first proposal.',
  'No one knows for sure when or how Henry and Eleanor agreed to marry or who made the first proposal. Yet, two months after the annulment of her marriage to Louis, Eleanor and Henry were married.',
  'Exactly one adult Eleanor and one young adult Henry stand side by side in a plain twelfth-century stone hall. {ELEANOR} {HENRYII} Neither wears a crown. Both stand at equal height in the scene, empty hands; no kneeling proposal, priest, rings, letters or other people.',
  'The Reader leaves the proposal uncertain.', ['proposal'], core=True)
p('c','a-better-match',119,
  'Eleanor and Henry were intelligent, bold, and spirited. They shared an interest in learning, literature, and power.',
  'Henry and Eleanor were both intelligent, bold, and spirited people who admired learning, literature, and power.',
  'Exactly one adult Eleanor and one young adult Henry sit in thoughtful conversation beside a closed plain book in a stone chamber. {ELEANOR} {HENRYII} No crown, visible writing, servant, map or other people.',
  'They shared many interests.')
p('c','eight-children',119,
  'In their first thirteen years of marriage, Eleanor and Henry had eight children, including five sons.',
  'In the first thirteen years of their marriage, Henry and Eleanor had eight children, including five sons.',
  'Exactly ten people in a modest medieval family room: adult Eleanor and adult Henry seated with their eight children, exactly five boys in tunics and three girls in simple gowns. {ELEANOR} {HENRYII} All children at differing young ages, no crown, no baby delivery, servants, additional adults or extra children. The total is exactly two parents plus eight children.',
  'Their family included five sons.')
p('c','lands-wealth-and-support',119,
  'Eleanor and Henry became Europe’s most powerful couple. Their lands and wealth won support from powerful nobles.',
  'Together, they were the most powerful couple in Europe. Their lands and wealth ensured the support of powerful nobles.',
  'Exactly one adult Eleanor and one adult Henry meet exactly two adult nobles in a plain stone hall. {ELEANOR} {HENRYII} No crowns yet, all standing with empty hands, no oath document, treasure, soldiers or other people.',
  'Their land and wealth brought powerful supporters.')
p('c','across-the-channel',119,
  'Henry had the knights, ships, and power needed to cross the Channel and claim England’s throne.',
  'Henry had the knights, ships, and power he needed to sail across the Channel and claim the throne of England.',
  'Exactly one young adult Henry and two knights stand on the deck of one simple twelfth-century wooden sailing ship on the sea. {HENRYII} Henry wears no crown; all three wear simple wool clothing with mail shirts, no plate armor. No Eleanor, flags, other ships, attack, coast map or extra people.',
  'Henry could now claim the English throne.', core=True)
p('c','ruling-together',120,
  'Henry and Eleanor ruled together for fourteen years. Their kingdom stretched from Scotland to Spain.',
  'For fourteen years, Henry and Eleanor ruled together over their kingdom, which stretched from Scotland to Spain.',
  'Exactly one adult Eleanor and one adult Henry sit side by side as rulers in a plain stone hall. {ELEANOR} {HENRYII} Simple gold circlets, no maps, borders, written decrees, attendants or extra people.',
  'Their lands covered a vast area.')
p('c','back-home-with-her-children',120,
  'This marriage began to fail, too. Eleanor returned to Aquitaine with her children.',
  'Sadly, this marriage began to fail, too. Eleanor returned to Aquitaine with her children.',
  'Exactly one adult Eleanor walks beside exactly two of her children on a sunny path beside an Aquitaine orchard. {ELEANOR} These two children are a close view of part of the family, not all her children. No Henry, servants, carriage, buildings or other people.',
  'Eleanor went back to Aquitaine.')
p('c','titles-without-power',120,
  'Eleanor’s sons wanted power. Henry gave them titles, but no power. Eleanor encouraged them to think about opposing him.',
  'The young sons were impatient for power of their own. Henry gave them titles but no power. Eleanor encouraged her sons to think about the day when they could oppose their father.',
  'Exactly one adult Eleanor speaks calmly with exactly two teenage sons in a plain stone room in Aquitaine. {ELEANOR} The boys wear simple tunics, no crowns, weapons or named heraldry. No Henry, map, oath, document or extra people.',
  'The sons wanted more than titles.')
p('c','poets-and-troubadours',120,
  'Eleanor held court in Aquitaine. She hired poets and troubadours and favored stories of courtly love.',
  'Meanwhile, Eleanor held court in Aquitaine. She hired the best poets and troubadours to entertain her and her children. She favored stories of courtly love in which brave young knights performed feats of courage for their ladies.',
  'Exactly one adult Eleanor and two of her teenage children listen to exactly one poet speaking and one troubadour playing a small medieval string instrument in a stone hall. {ELEANOR} No imagined scene of knights, speech text, open manuscript, extra audience or other people.',
  'Stories and music filled her court.', ['hold-court'], core=True)
p('c','interesting-conversation',120,
  'Eleanor encouraged interesting, witty conversation. Her court was considered the most civilized place in Europe.',
  'She also encouraged interesting and witty conversation. Her court was considered to be the most civilized place in Europe.',
  'Exactly one adult Eleanor and exactly two adult court guests sit in lively but dignified conversation in a stone hall. {ELEANOR} Empty hands, no performance, feast, written text, other people or modern objects.',
  'Good conversation helped make her court famous.')

p('d','a-new-weakness',121,
  'Many nobles blamed Henry for Becket’s murder. Eleanor encouraged her sons to rebel during this weakness.',
  'Many powerful nobles in England blamed Henry for Becket’s murder. Eleanor saw an opportunity and encouraged her sons to take advantage of the king’s new weakness by rebelling against him.',
  'Exactly one adult Eleanor speaks seriously with exactly two young adult sons in a plain stone chamber. {ELEANOR} Concerned expressions, no weapons drawn, no image of Becket’s death, Henry, letters, extra people or religious symbols.',
  'Eleanor saw a chance for her sons.', core=True)
p('d','sons-and-nobles-rebel',121,
  'With Eleanor’s help, the sons gained support from powerful nobles. They rebelled against their father.',
  'With their mother’s help, the sons were able to get the support of several powerful nobles. Remember, it was King Henry who had just recently stripped them of their power. The sons, with the help of certain nobles, did lead a rebellion against their father.',
  'Exactly two young adult sons of Henry and exactly two adult nobles stand together in an open field before any fighting. Plain mail shirts and wool cloaks, sheathed swords, no crowns, banners, horses, Henry, Eleanor, casualties or extra people.',
  'Some nobles joined the sons against Henry.')
p('d','henry-wins',121,
  'Henry was still a skilled warrior. He put down the rebellion.',
  'But Henry was still a masterful warrior. Henry put down the rebellion and placed Eleanor under house arrest, making her a prisoner in one of his castles.',
  'Exactly one middle-aged Henry stands in an empty field after the rebellion, his sword sheathed and shield lowered. {HENRYII} Add some gray to the same reddish-brown hair and beard. Simple mail shirt, no defeated bodies, prisoners, active battle, Eleanor, other people or buildings.',
  'The rebellion failed.')
p('d','a-prisoner-in-a-castle',121,
  'Henry held Eleanor under house arrest in a castle. She remained there until his death, some fifteen years later.',
  'Henry put down the rebellion and placed Eleanor under house arrest, making her a prisoner in one of his castles. There she stayed until his death some fifteen years later.',
  'Exactly one middle-aged Eleanor sits alone inside a plain stone castle chamber with a closed heavy wooden door. {ELEANOR} Add gray at her hairline and a more mature face. No bars, chains, guards, torture, written orders, Henry or other people.',
  'House arrest made Eleanor a prisoner.', core=True)

p('e','richard-frees-his-mother',121,
  'After Henry died, Richard became king. He immediately freed his mother.',
  'When Henry died, their eldest son, Richard, became king. Richard immediately had his mother freed.',
  'Exactly one older Eleanor and one adult Richard stand together beside an open doorway in a stone chamber. {ELEANOR} {RICHARD} Eleanor has gray hair visible beneath her veil. Richard wears a simple gold circlet. No chains, guards, dead Henry, keys or other people.',
  'Richard’s first actions included freeing Eleanor.', core=True)
p('e','richards-strengths-and-weakness','121-122',
  'Richard was adventurous and energetic, like Henry. But he lacked his father’s gift for governing.',
  'Eleanor saw many of the same qualities in Richard that she had first admired in Henry. He was dashing, handsome, adventurous, and energetic. Richard would have been a great king, except for one problem: he did not have his father’s gift for governing.',
  'Exactly one adult Richard stands thoughtfully beside a plain wooden chair in a stone hall. {RICHARD} A simple gold circlet, no map, written law, weapons drawn, Eleanor or other people.',
  'Being adventurous was different from governing well.')
p('e','richard-away-on-crusades',122,
  'Richard the Lionhearted hardly visited England during his ten years as king. He was busy leading crusades overseas.',
  'During his ten years as king, Richard the Lionhearted, as he was called, hardly set foot in England. He was too busy leading crusades overseas.',
  'Exactly one adult Richard and exactly two adult soldiers walk across a dry open landscape overseas. {RICHARD} Richard wears a plain chain-mail shirt with his blue mantle, no crown. Soldiers in simple mail and helmets. No fighting, captives, symbols, banners, named city, mosque, church, horses or extra people.',
  'Crusades were religious wars in the Middle Ages.', ['crusade'])
p('e','money-for-richards-release',122,
  'Richard was taken prisoner and held for ransom. Eleanor raised money for his release.',
  'At one point he was taken prisoner and held for ransom. Eleanor raised the money to get him released.',
  'Exactly one older Eleanor stands alone at a plain wooden table with several small cloth money pouches and a few unmarked metal coins. {ELEANOR} Gray hair beneath her veil. No Richard in the same scene, guards, ransom letter, chains, writing or other people.',
  'A ransom is payment to release a prisoner.', ['ransom'], core=True)
p('e','ruling-while-richard-was-away',123,
  'While Richard was away, his brother John and Queen Eleanor ruled England. Eleanor worked on solving problems.',
  'If the king was away so much, who ruled England while he was gone? His younger brother, John, and his mother, Queen Eleanor, that’s who! John was not as popular as Richard, but his mother was. Just as her husband Henry II had done, she worked on solving problems in England.',
  'Exactly one older Eleanor and one adult John sit together at a plain wooden table in an English stone hall. {ELEANOR} {JOHN} Eleanor has gray hair and a simple circlet; John has no crown because Richard is still king. No Richard, petitioners, maps, open books, writing or extra people.',
  'Eleanor helped govern England.', core=True)
p('e','coins-weights-and-measures',123,
  'Eleanor introduced standard coins and a system of weights and measures. These changes made business easier.',
  'She introduced standard coins, and a system of weights and measures, making it easier to conduct business.',
  'Close view of a medieval wooden market table holding plain unmarked metal coin discs, a simple balance scale with plain weights, and two plain measuring vessels. No text, numerals, symbols, invented standard names, people, animals or modern equipment.',
  'Common coins and measures helped trade.')
p('e','ending-unfair-laws',123,
  'Eleanor also ended a number of unfair laws. Her reforms made her popular with her subjects.',
  'She also did away with a number of unfair laws. These reforms made her popular with her subjects.',
  'Exactly one older Eleanor listens attentively to exactly one adult woman and one adult man in simple wool clothing in a plain stone hall. {ELEANOR} Gray hair beneath her veil. Calm friendly expressions, empty hands, no written law, courts, chains, officials or extra people.',
  'A reform is an improvement.', ['reform'], core=True)
p('e','john-becomes-king',123,
  'Richard was killed during an adventure, and Eleanor was heartbroken. John became king of England.',
  'When Richard was killed during one of his adventures, Eleanor was heartbroken. John became king of England.',
  'Exactly one elderly Eleanor sits sadly beside one adult John, who stands already wearing a simple gold circlet in a quiet stone hall. {ELEANOR} {JOHN} Eleanor has gray hair and a lined face. No Richard, body, funeral, weapons, crown-giver or extra people.',
  'Eleanor lived to see another son become king.')
p('e','a-book-in-her-hands',123,
  'Eleanor retired to a convent and died at eighty-two. Her tomb’s statue shows her holding a book.',
  'She retired to a convent, where she died at the age of eighty-two. The statue of Queen Eleanor on her tomb shows her holding a book. This emphasizes just how unusual a woman she was for her time.',
  'Close view of a dignified carved stone statue of Queen Eleanor lying on a simple tomb, holding a closed plain book in both carved hands. The figure is unmistakably a carved statue, not a body. Quiet stone church interior, no living people, skeletons, coffins, inscriptions, letters or labels.',
  'The book reminds us of her unusual learning.')

# Keep Guide captions clear of the final pictures' crowns, hairlines, and faces.
for panel_number, position in {
    6: dict(x=68, y=5, w=27),
    11: dict(x=6, y=5, w=48),
    26: dict(x=50, y=5, w=44),
    31: dict(x=6, y=5, w=44),
    35: dict(x=6, y=5, w=48),
}.items():
    panels[panel_number - 1]['bubbles'][0].update(position)

vocab = {
 'duchess':dict(w='duchess',d='a female noble who is the wife or widow of a duke or who rules a small territory herself'),
 'annul':dict(w='annul',d='to cancel; to make no longer legal or true'),
 'proposal':dict(w='proposal',d='an offer of marriage'),
 'hold-court':dict(w='hold court',d='be the center of attention, be surrounded by people who want to talk, listen, and entertain'),
 'crusade':dict(w='crusade',d='religious wars during the Middle Ages in which Christians from Europe attempted to recover territory from Muslims in the Middle East'),
 'ransom':dict(w='ransom',d='payment for the release of a prisoner'),
 'reform':dict(w='reform',d='an improvement')}
mc=[]
def q(i,pg,question,options,answer,evidence,why,sec=None):
 item=dict(id='mc-'+i,pg=pg,q=question,o=options,a=answer,src='Practice',evidence=evidence,why=why+f' (p. {pg})')
 if sec:item['sec']=sec
 mc.append(item)
q('duchess',116,'Of which region was Eleanor the duchess?',
 ['Aquitaine','Paris','Anjou','England'],0,
 'She was the duchess of Aquitaine, one of the largest and richest regions of what is now France.',
 'Eleanor was the duchess of Aquitaine.','a')
q('skills',116,'Which instrument could Eleanor play?',
 ['A flute','A drum','The harp','A bell'],2,
 'She could read and write (unusual for a woman in the 1100s), play the harp, and ride a horse as well as any man.',
 'Eleanor could play the harp.','a')
q('first-husband',117,'Whom did Eleanor marry when she was fifteen?',
 ['Henry','Richard','John','Louis'],3,
 'Eleanor of Aquitaine married Louis, the son of the king of France, when she was fifteen.',
 'She married Louis, the king of France’s son.','a')
q('missing-home',118,'Which place did Eleanor miss while she lived in Paris?',
 ['Sunny Aquitaine','Northern England','The Channel','Jerusalem'],0,
 'She missed sunny Aquitaine.','Eleanor missed sunny Aquitaine.')
q('henrys-land',118,'Which lands did Henry of Anjou control when Eleanor first met him?',
 ['Lands in North Africa','Lands north of Aquitaine','Lands east of Jerusalem','Lands in Scotland'],1,
 'He was Henry of Anjou (/on*joo/), and he controlled the lands north of Aquitaine.',
 'Henry controlled the lands north of Aquitaine.','b')
q('annul',119,'What does it mean to annul something?',
 ['To make it richer','To give it a title','To cancel; to make no longer legal or true','To send it overseas'],2,
 'annul, v. to cancel; to make no longer legal or true',
 'Annul means to cancel or make no longer legal or true.','b')
q('marriage-years',119,'How long had Eleanor and Louis been married when their marriage was annulled?',
 ['Five years','Eight years','Two years','Fifteen years'],3,
 'After fifteen years of marriage, the marriage was annulled, and Louis and Eleanor went their separate ways.',
 'The marriage was annulled after fifteen years.','b')
q('proposal',119,'What is a proposal in this chapter?',
 ['An offer of marriage','A payment for a prisoner','A system of coins','A noble’s territory'],0,
 'proposal, n. an offer of marriage','Proposal means an offer of marriage.')
q('children',119,'How many children did Henry and Eleanor have in their first thirteen years of marriage?',
 ['Two children','Eight children, including five sons','Four children, including one son','Five children, all daughters'],1,
 'In the first thirteen years of their marriage, Henry and Eleanor had eight children, including five sons.',
 'They had eight children, including five sons.','c')
q('sons-power',120,'What did Henry give his young sons?',
 ['Ships and the whole kingdom','All the nobles’ lands','Titles but no power','The throne of France'],2,
 'Henry gave them titles but no power.','He gave them titles but no power.','c')
mc.append(dict(id='mc-unit-q20',sec='c',pg=120,src='Unit test',
 q='Why was Eleanor’s court in Aquitaine called the most civilized place in Europe?',
 o=['Eleanor controlled Europe’s most powerful army.','Eleanor hired poets and encouraged interesting conversation.','Eleanor was the most beautiful woman in Europe.','Eleanor ruled land stretching from Scotland to Spain.'],a=1,
 why='She hired poets and troubadours and encouraged interesting and witty conversation. (p. 120)'))
q('court-stories',120,'What kinds of stories did Eleanor favor at her court?',
 ['Stories of merchants counting coins','Stories of castle repairs','Stories of legal trials','Stories of courtly love and brave knights'],3,
 'She favored stories of courtly love in which brave young knights performed feats of courage for their ladies.',
 'She favored stories of courtly love and brave young knights.')
q('blame',121,'Whom did many powerful nobles blame for Becket’s murder?',
 ['Henry','Richard','Louis','John'],0,
 'Many powerful nobles in England blamed Henry for Becket’s murder.',
 'Many nobles blamed Henry.','d')
q('rebellion-help',121,'Who helped Henry’s sons in their rebellion?',
 ['All the merchants of Paris','Certain nobles','The poets of France','Every ruler in Europe'],1,
 'The sons, with the help of certain nobles, did lead a rebellion against their father.',
 'Certain nobles helped the sons rebel.','d')
q('house-arrest',121,'What did Henry do to Eleanor after putting down the rebellion?',
 ['Made her queen of France','Sent her overseas on a crusade','Placed her under house arrest','Gave her the English throne'],2,
 'Henry put down the rebellion and placed Eleanor under house arrest, making her a prisoner in one of his castles.',
 'Henry made Eleanor a prisoner in one of his castles.','d')
q('freedom',121,'Who had Eleanor freed after Henry died?',
 ['Louis','John','A poet','Richard'],3,
 'Richard immediately had his mother freed.','Richard immediately freed his mother.','e')
q('ransom',122,'What did Eleanor raise to get Richard released?',
 ['Money','A new army','A fleet of ships','A group of poets'],0,
 'Eleanor raised the money to get him released.','Eleanor raised money for Richard’s release.','e')
q('reforms',123,'What did Eleanor introduce to make business easier?',
 ['More unfair laws','Standard coins and a system of weights and measures','A new court of poets','Titles for all merchants'],1,
 'She introduced standard coins, and a system of weights and measures, making it easier to conduct business.',
 'Standard coins and weights and measures made business easier.','e')
q('rulers',123,'Who ruled England while Richard was away?',
 ['Louis and Henry','The poets and troubadours','John and Queen Eleanor','Only the king of France'],2,
 'His younger brother, John, and his mother, Queen Eleanor, that’s who!',
 'John and Queen Eleanor ruled while Richard was away.')
q('statue',123,'What does the statue on Eleanor’s tomb show her holding?',
 ['A sword','A coin','A harp','A book'],3,
 'The statue of Queen Eleanor on her tomb shows her holding a book.',
 'The statue shows Eleanor holding a book.')

tf=[]
def f(i,statement,answer,why,pg,evidence):
 tf.append([statement,answer,why+f' (p. {pg})',dict(id='tf-'+i,evidence=evidence)])
f('duchess','Eleanor was the duchess of Aquitaine.',True,'True. Aquitaine was one of the largest and richest regions of what is now France.',116,'She was the duchess of Aquitaine, one of the largest and richest regions of what is now France.')
f('marriage-age','Eleanor married Louis when she was sixteen.',False,'Fib. Eleanor was fifteen when she married Louis.',117,'Eleanor of Aquitaine married Louis, the son of the king of France, when she was fifteen.')
f('daughters','Eleanor and Louis had two daughters.',True,'True. Eleanor gave birth to two girls.',118,'Eleanor gave birth to two girls instead of the son the king needed to follow him on the throne.')
f('annulment','Eleanor and Louis’s marriage was annulled after five years.',False,'Fib. Their marriage was annulled after fifteen years.',119,'After fifteen years of marriage, the marriage was annulled, and Louis and Eleanor went their separate ways.')
f('shared-interests','Henry and Eleanor admired learning, literature, and power.',True,'True. They were intelligent, bold, and spirited people.',119,'Henry and Eleanor were both intelligent, bold, and spirited people who admired learning, literature, and power.')
f('sons','Henry and Eleanor had five sons among their eight children.',True,'True. They had eight children, including five sons.',119,'In the first thirteen years of their marriage, Henry and Eleanor had eight children, including five sons.')
f('court','Eleanor held court in Paris after leaving Henry.',False,'Fib. Eleanor held court in Aquitaine.',120,'Meanwhile, Eleanor held court in Aquitaine.')
f('rebellion','Henry’s sons led a rebellion against him.',True,'True. Certain nobles helped them.',121,'The sons, with the help of certain nobles, did lead a rebellion against their father.')
f('prisoner','Henry made Eleanor a prisoner in one of his castles.',True,'True. He placed her under house arrest.',121,'Henry put down the rebellion and placed Eleanor under house arrest, making her a prisoner in one of his castles.')
f('ransom','A ransom is payment for the release of a prisoner.',True,'True. Eleanor raised money to have Richard released.',122,'ransom, n. payment for the release of a prisoner')
f('laws','Eleanor did away with a number of unfair laws.',True,'True. These reforms made her popular with her subjects.',123,'She also did away with a number of unfair laws. These reforms made her popular with her subjects.')
f('tomb','Eleanor’s tomb statue shows her holding a sword.',False,'Fib. The statue shows her holding a book.',123,'The statue of Queen Eleanor on her tomb shows her holding a book.')

fill_specs=[
 ('land',116,'But the most important thing that Eleanor had was land.','land'),
 ('queen',118,'Eleanor became the queen.','queen'),
 ('son',119,'Although King Louis was sad that she wanted to end the marriage, their failure to produce a son was a serious issue.','son'),
 ('eight',119,'In the first thirteen years of their marriage, Henry and Eleanor had eight children, including five sons.','eight'),
 ('power',120,'Henry gave them titles but no power.','power'),
 ('poets',120,'She hired the best poets and troubadours to entertain her and her children.','poets'),
 ('freed',121,'Richard immediately had his mother freed.','freed'),
 ('money',122,'Eleanor raised the money to get him released.','money'),
 ('laws',123,'She also did away with a number of unfair laws.','laws'),
 ('book',123,'The statue of Queen Eleanor on her tomb shows her holding a book.','book')]
fills=[dict(id='fill-'+i,s=sentence.replace(answer,'____',1),a=[answer],src='book',pg=pg) for i,pg,sentence,answer in fill_specs]

qa=[];qa_evidence={}
def talk(i,question,model,evidence,look,core=False):
 qa.append(dict(id='qa-'+i,core=core,q=question,model=model,modelSrc='sample',look=[dict(point=t,pg=p) for p,t in look]))
 qa_evidence['qa-'+i]=evidence

talk('who','Who was Eleanor? Why was she called Eleanor of Aquitaine?',
 'Eleanor was the duchess of Aquitaine, one of the largest and richest regions of what is now France. She came from a powerful family and could read and write.',
 [[116,'She was the duchess of Aquitaine, one of the largest and richest regions of what is now France.'],[116,'She was beautiful, charming, and intelligent, and came from a powerful family.'],[116,'She could read and write (unusual for a woman in the 1100s), play the harp, and ride a horse as well as any man.']],
 [(116,'Name her title and the region she ruled.'),(116,'Mention her reading or her powerful family.')])
talk('france','After she was duchess of Aquitaine, Eleanor became queen of France. How did this happen?',
 'The king of France told Eleanor to marry his son Louis. Shortly after the marriage, the old king died. Louis became king, and Eleanor became queen.',
 [[118,'So when the king told the fifteen-year-old Eleanor that she was going to marry Louis, his sixteen-year-old son, whom she had never met, she didn’t question it.'],[118,'Shortly after her marriage, the old king died, and Louis became king of France. Eleanor became the queen.']],
 [(118,'Explain whom Eleanor married.'),(118,'Explain what happened when the old king died.')],True)
talk('end','How did this marriage come to an end?',
 'Eleanor asked for an annulment shortly after she met Henry. Eleanor and Louis had two girls, and their failure to have a son was a serious issue. After fifteen years, the marriage was annulled.',
 [[118,'Eleanor gave birth to two girls instead of the son the king needed to follow him on the throne.'],[119,'Shortly after she met Henry, Eleanor asked for an annulment, or a cancellation of her marriage to Louis.'],[119,'Although King Louis was sad that she wanted to end the marriage, their failure to produce a son was a serious issue.'],[119,'After fifteen years of marriage, the marriage was annulled, and Louis and Eleanor went their separate ways.']],
 [(119,'Explain what Eleanor asked for.'),(119,'Explain why the lack of a son was a serious issue.')],True)
talk('henrys-role','How much of a role do you think Henry played in the ending of the marriage between Eleanor and Louis?',
 'Henry might have played a role because Eleanor asked for an annulment shortly after she met him. But the Reader says no one knows for sure whether she had been looking for a new husband.',
 [[118,'Was she looking around for a new husband? No one really knows for sure, but one day a young nobleman named Henry came to Paris.'],[119,'Shortly after she met Henry, Eleanor asked for an annulment, or a cancellation of her marriage to Louis.']],
 [(119,'Explain when she asked for the annulment.'),(118,'Say that no one knows for sure what she wanted.')])
talk('england','How did Eleanor go from being queen of France to being queen of England?',
 'The annulment ended her marriage to Louis. Two months later, she married Henry. Their lands and wealth ensured support from powerful nobles. Henry had the knights, ships, and power needed to claim the English throne. When Henry became king of England, Eleanor became queen.',
 [[119,'After fifteen years of marriage, the marriage was annulled, and Louis and Eleanor went their separate ways.'],[119,'Yet, two months after the annulment of her marriage to Louis, Eleanor and Henry were married.'],[119,'Their lands and wealth ensured the support of powerful nobles.'],[119,'Henry had the knights, ships, and power he needed to sail across the Channel and claim the throne of England.'],[120,'For fourteen years, Henry and Eleanor ruled together over their kingdom, which stretched from Scotland to Spain.']],
 [(119,'Describe the annulment and the marriage to Henry.'),(119,'Explain how the couple’s land and wealth helped Henry.'),('119-120','Explain that Henry became king of England and Eleanor became queen.')])
talk('court','What adjectives would you use to describe Eleanor’s court at Aquitaine?',
 'I would call her court interesting and intelligent. She hired poets and troubadours, enjoyed stories of courtly love, and encouraged witty conversation. The Reader says it was considered the most civilized place in Europe.',
 [[120,'She hired the best poets and troubadours to entertain her and her children.'],[120,'She favored stories of courtly love in which brave young knights performed feats of courage for their ladies.'],[120,'She also encouraged interesting and witty conversation. Her court was considered to be the most civilized place in Europe.']],
 [(120,'Choose words that describe her court.'),(120,'Describe the poetry, stories, or conversation.')],True)
talk('richard','Describe the rule of King Richard the Lionhearted and the role Eleanor played in it.',
 'Richard hardly set foot in England during his ten years as king because he led crusades overseas. Eleanor raised money when he was held for ransom. John and Eleanor ruled while he was away. Eleanor introduced standard coins and weights and measures, and ended some unfair laws.',
 [[122,'During his ten years as king, Richard the Lionhearted, as he was called, hardly set foot in England. He was too busy leading crusades overseas.'],[122,'At one point he was taken prisoner and held for ransom. Eleanor raised the money to get him released.'],[123,'If the king was away so much, who ruled England while he was gone? His younger brother, John, and his mother, Queen Eleanor, that’s who!'],[123,'She introduced standard coins, and a system of weights and measures, making it easier to conduct business. She also did away with a number of unfair laws.']],
 [(122,'Describe Richard’s time away and Eleanor’s help with the ransom.'),(123,'Name John and Eleanor and explain her reforms.')],True)
talk('rivals','Explain the heading “Royal Rivals.”',
 'Henry’s sons rebelled against him with support from Eleanor and certain nobles. Henry put down the rebellion and made Eleanor a prisoner in one of his castles.',
 [[121,'Eleanor saw an opportunity and encouraged her sons to take advantage of the king’s new weakness by rebelling against him.'],[121,'The sons, with the help of certain nobles, did lead a rebellion against their father.'],[121,'Henry put down the rebellion and placed Eleanor under house arrest, making her a prisoner in one of his castles.']],
 [(121,'Identify the father and sons who opposed each other.'),(121,'Explain Eleanor’s role and what happened.')])

cause=[
 dict(id='cause-support',cause='Their lands and wealth.',effect='The support of powerful nobles.',evidence='Their lands and wealth ensured the support of powerful nobles.'),
 dict(id='cause-business',cause='She introduced standard coins, and a system of weights and measures.',effect='It was easier to conduct business.',evidence='She introduced standard coins, and a system of weights and measures, making it easier to conduct business.'),
 dict(id='cause-popular',cause='She did away with a number of unfair laws.',effect='These reforms made her popular with her subjects.',evidence='She also did away with a number of unfair laws. These reforms made her popular with her subjects.')]
deep=[
 dict(id='deep-why',level='why',q='Why did Eleanor’s reforms make her popular?',premises=[dict(text='Standard coins and a system of weights and measures made it easier to conduct business.',pg=123),dict(text='Eleanor did away with a number of unfair laws.',pg=123)],starter='Her reforms helped because…',look=[dict(point='Explain how the coins and measures helped business.',pg=123),dict(point='Explain why ending unfair laws might please her subjects.',pg=123)],talk='Which change do you think people would notice most?'),
 dict(id='deep-compare',level='compare',q='How was Eleanor’s life in the Paris castle different from her court in Aquitaine?',premises=[dict(text='Eleanor hated the cold and dreary royal castle in Paris and missed sunny Aquitaine.',pg=118),dict(text='In Aquitaine, she hired poets and troubadours and encouraged interesting conversation.',pg=120)],starter='In Paris… In Aquitaine…',look=[dict(point='Use a fact about the castle in Paris.',pg=118),dict(point='Use a fact about entertainment or conversation in Aquitaine.',pg=120)],talk='What do these differences tell you about Eleanor’s interests?'),
 dict(id='deep-whatif',level='whatif',q='Suppose Eleanor had been unable to raise Richard’s ransom. What might have happened?',premises=[dict(text='Richard was taken prisoner and held for ransom.',pg=122),dict(text='Eleanor raised the money to get him released.',pg=122)],starter='Without the money, Richard might…',look=[dict(point='Maybe Richard would have stayed a prisoner longer.',pg=122),dict(point='Explain why a payment might matter when someone is held for ransom.',pg=122)],talk='What does this show about Eleanor’s help for Richard?'),
 dict(id='deep-judge',level='judge',q='Which best shows that Eleanor was extraordinary: her learning or her work as a ruler?',premises=[dict(text='Eleanor could read, write, play the harp, and ride a horse as well as any man.',pg=116),dict(text='Eleanor introduced standard coins and weights and measures, and did away with unfair laws.',pg=123)],starter='I think… shows this best because…',look=[dict(point='Use a fact about her learning or skills.',pg=116),dict(point='Use a fact about her reforms. Either choice can be supported.',pg=123)],talk='How could someone make a strong case for the other choice?')]
lesson=dict(meta=dict(pages='116 to 123',standard=2),
 sections=dict(a='Queen of France',b='The End of a Royal Marriage',c='Queen of England',d='Royal Rivals',e='King Richard I'),panels=panels,
 bq=dict(question='Why do you think the author describes Eleanor as extraordinary?',placeholder='Think about her skills, land, rule, and reforms.',boardTitle='What made Eleanor extraordinary?',
 reasons=[['Learning and skills','She could read, write, play the harp, and ride a horse.',1],['A woman with power','She controlled the rich region of Aquitaine.',4],['Ruling England','She helped rule while Richard was away.',32],['Useful reforms','She made business easier and ended unfair laws.',33]],
 summary='Eleanor had unusual learning and power for a woman of her time. She could read, write, play the harp, and ride well. She controlled Aquitaine and helped rule England. Her coins, weights and measures, and changes to unfair laws helped her subjects.'),
 vocab=vocab,cards=list(vocab),matchWords=True,
 mc=dict(mode='boss',title='Boss Quiz',intro='Use the Reader’s facts. The Unit test item keeps the Teacher Guide’s wording and answer.',items=mc),
 tf=dict(mode='fib',title='Fact or Fib?',intro='Decide whether each statement agrees with the Reader.',items=tf),
 fill=dict(title='Words from the Reader',intro='Every completed sentence comes from the Reader.',banks=[dict(id='reader-words',title='Choose the missing word',items=fills)]),
 qa=dict(title='Talk it through',intro='These questions come from the Teacher Guide. The sample answers follow the Reader.',items=qa),
 cause=cause,deep=deep,badge=dict(name='Eleanor History Explorer'))
keys=dict(source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q20, printed p. 194/PDF 200; official answer b at printed p. 214/PDF 220. Both pages visually verified and appended to tg.txt. Chapter 16 timeline supplies 1154. No activity page exists for this chapter. Core vocabulary follows the seven Reader entries; duke, duchy, and annulment are TG variations, not extra Reader cards.',
 answers={'mc-unit-q20':1},vocab=list(vocab),bqPoints=4,
 officialTimelineCards=[dict(year='1154',
  text='In 1154, Eleanor of Aquitaine became the queen of England. She ruled with her husband, Henry II. Eleanor was thought to be the most influential woman in Europe.',
  displayed=False,reason='date absent from this Reader chapter')])
split_quote = 'Richard would have been a great king, except for one problem: he did not have his father’s gift for governing.'
normalized = re.sub(r'[^a-z0-9]', '', split_quote.lower())
split_key = normalized[:24]+'-'+hashlib.sha1(normalized.encode()).hexdigest()[:8]
(W/'align-exceptions.txt').write_text('book|'+split_key+'|Exact Reader sentence checked across printed pp. 121–122 (PDF 127–128). Raw extraction inserts the illustration caption and page number between “one” and “problem.” No wording is changed.\n')
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence,ensure_ascii=False,indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys,ensure_ascii=False,indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} Q&A (4 core)')
