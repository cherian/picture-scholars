from pathlib import Path
import json
import re

W = Path(__file__).resolve().parent
U = W.parent.parent
CH = U / 'ch09-days-of-a-knight'
CH.mkdir(exist_ok=True)
SUFFIX = ' Keep every face and the main action below the upper quarter; the same sky or room continues naturally to every edge. One continuous illustration, no frame, border, inset, white margin or blank band. ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.'
MAIL = 'The knight wears a chain-mail shirt, plain helmet and wool clothing, with no full plate armor.'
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


p('a', 'across-the-drawbridge', 64,
  'Imagine knights riding out of a castle. Their armor shines in the sun.',
  'Imagine a line of knights on horseback marching out of a castle across a drawbridge to fight an enemy. It’s a bright sunny day, and their armor glints in the sunshine, creating a dazzling sight.',
  'Exactly three adult knights ride exactly three horses in a short line across the lowered drawbridge of one medieval stone castle. Bright sunny day; each wears chain mail and a simple helmet, no full plate armor. No enemies, spectators, banners or distant buildings.',
  'These riders are trained soldiers.', ['armor'], core=True)
p('a', 'serving-lord-and-king', 64,
  'Knights were highly trained soldiers. They served a particular lord as well as the king.',
  'Knights were highly trained soldiers who served a particular noble, or lord, as well as the king.',
  'Exactly one adult knight stands attentively beside exactly one adult lord in a plain stone castle room. The lord stands with empty hands; no crown, throne or king is shown. '+MAIL,
  'A knight served a lord and the king.', core=True)
p('a', 'defending-people-and-land', 64,
  'Knights defended land, castles, and people.',
  'They defended land, castles, and people.',
  'Exactly one adult knight stands watch outside one stone castle gate, with a sheathed sword and plain shield. Exactly two unarmed adults stand safely inside the open gate. '+MAIL+' No battle, enemy, injury, horse or extra people.',
  'Defending people was part of the job.')
p('a', 'leaders-on-horseback', 64,
  'Knights usually led on the battlefield. Many brave, successful knights gained land and power.',
  'Knights rode on horses and were usually in positions of leadership on the battlefield. In military terms, a group of knights could change the outcome of a battle. Many brave and successful knights gained land and power.',
  'Exactly three adult knights sit on exactly three horses in an open field, the foremost knight gesturing forward while the other two listen. All wear chain mail and simple helmets, no full plate armor. No enemy, combat, wounds, dead bodies or buildings.',
  'A group of knights could change a battle’s outcome.')

p('b', 'leaving-home-to-train', 66,
  'Most knights were noblemen’s sons. At seven or eight, a lord’s son left home to begin his training.',
  'Most knights were the sons of noblemen. When a lord’s son was seven or eight years old, he was sent away from his home in a castle or manor to live with a relative or overlord—the person who had granted his father a fief.',
  'Exactly one boy about seven or eight years old, in a plain wool tunic, arrives at the doorway of one stone manor house with a small cloth bundle. Exactly one adult lord welcomes him with an open hand. No parents, servants, weapons, animals or other buildings.',
  'Training began away from home and lasted many years.', core=True)
p('b', 'a-page-at-table', 66,
  'A pageboy waited on tables and learned the manners expected of a nobleman.',
  'In the first stage of training, the young boy served as a pageboy. A pageboy had to wait on tables and learn the proper manners of a nobleman.',
  'Exactly one boy page in a plain wool tunic stands beside a wooden dining table, setting down a simple serving dish for exactly one seated adult nobleman. Plain stone manor dining room, no weapons, musicians, extra diners or lettering.',
  'Good manners were part of the training.')
p('b', 'learning-to-ride', 66,
  'Pages practiced riding often. Horse-riding skills were very important.',
  'Horse-riding skills were also very important. Pages practiced their riding skills all the time.',
  'Exactly one boy page rides exactly one calm horse slowly in an open grassy field. He wears a plain wool tunic and holds the reins. No adult, armor, jumping obstacle, weapons, buildings or extra animals.',
  'A future knight needed riding skills.')
p('b', 'first-fake-swords', 66,
  'Pages learned to use swords and other weapons. At first, their swords were fake.',
  'Pages also had to become skilled with a sword, as well as other weapons. At first they learned to fight with fake swords.',
  'Exactly two boy pages stand apart in a grassy practice area, each holding one clearly wooden blunt practice sword. They are practicing gently, with no contact, metal blades, armor, injury, adults, horses or buildings.',
  'At first, the swords were fake.', core=True)
p('b', 'a-squire-at-twelve', 66,
  'At about twelve, a page became a squire: a personal servant who went everywhere with a knight.',
  'When a page was about twelve, he would become a squire. A squire was a personal servant to a particular knight. He went everywhere with the knight.',
  'Exactly one young squire about twelve years old walks beside exactly one adult knight along a plain country path. The squire wears a wool tunic; both have empty hands. '+MAIL+' No horses, weapons in hands, other people or buildings.',
  'A squire learned while serving a knight.', core=True)
p('b', 'caring-for-equipment-and-horse', '66-67',
  'A squire cleaned the knight’s armor and weapons and cared for his horse.',
  'He cleaned the knight’s armor and weapons, and cared for his horse.',
  'Exactly one adolescent squire sits beside a low wooden bench, carefully wiping a chain-mail shirt. A sheathed sword rests on the bench, and exactly one calm horse stands beside a plain wooden rail nearby. No knight, full plate armor, extra people, sharp blade in use or buildings.',
  'Armor, weapons, and a horse all needed care.')
p('b', 'helping-with-armor', 67,
  'Helping the knight get into heavy armor was one of a squire’s most important jobs.',
  'One of his most important jobs was to help the knight get into his heavy armor.',
  'Exactly one adolescent squire helps exactly one standing adult knight pull on a heavy chain-mail shirt in a plain stone room. The squire holds the lower edge of the mail while the knight puts an arm into a sleeve. Thick leather garment underneath; no full plate armor, weapons or extra people.',
  'The knight depended on his squire’s help.')

p('c', 'when-a-squire-was-ready', 67,
  'Depending on his rank, a squire might be knighted between sixteen and twenty. Some high nobles were knighted earlier.',
  'Depending on his rank, the squire might be knighted anytime between the ages of sixteen and twenty. Sometimes a young man who was a member of the highest level of the nobility was knighted at an earlier age.',
  'Exactly one late-teen squire stands quietly in a plain stone manor room, wearing a simple wool tunic and holding a plain helmet at waist height. No full plate armor, sword, ceremony, other people or writing.',
  'The age could vary with a young man’s rank.', core=True)
p('c', 'a-night-of-prayer', 67,
  'Before the usual knighting ceremony, the young man stayed up all night praying to be a worthy knight.',
  'Normally, a young man was knighted in a solemn ceremony. He stayed up all night, praying that he would be a worthy knight.',
  'Exactly one young adult man kneels alone with hands together in a plain stone prayer room at night. One candle lights him and a dark window suggests night. He wears a simple wool tunic; no weapons, armor, clergy, miraculous light or extra people.',
  'This was a solemn religious preparation.')
p('c', 'gifts-for-a-new-knight', 67,
  'The young man was presented with spurs, a sword, a shield, and a helmet.',
  'Then he would be presented with spurs, a sword, a shield, and a helmet.',
  'A still life on a low wooden bench inside a plain stone room: one pair of spurs, one sheathed sword, one plain shield and one simple helmet. Exactly these objects, no people, animals, full suit of armor, crown, writing or modern hardware.',
  'These objects marked his new role.')
p('c', 'the-sponsor-dubs-a-knight', 67,
  'The sponsor lightly tapped the young man’s shoulder with a sword and dubbed him a knight.',
  'His sponsor, usually the lord who had taken him in as a page, would tap him lightly on the shoulder with a sword and dub him Sir Something-or-Other.',
  'Exactly one adult lord stands at left and gently touches the flat of one sword to the shoulder of exactly one young adult man kneeling at right in a plain stone manor hall. The lord holds the sword; the young man has empty hands. No king, crown, priest, full plate armor, onlookers or injury.',
  'The sponsor gave him the title “Sir.”', core=True)
p('c', 'bravery-could-bring-knighthood', 67,
  'Not every knight came from nobility. A soldier who showed bravery could occasionally be knighted as a reward.',
  'Not all knights were born into noble families. The rank of a knight was one of the few positions of nobility that a commoner could hope to attain. Since nobles were usually desperate for brave fighting men, a soldier who showed bravery in battle would occasionally be knighted as a reward.',
  'Exactly one adult lord faces exactly one adult common-born soldier in an open field after battle, calmly acknowledging him with an open hand. The soldier wears a plain chain-mail shirt, no full plate armor. No ceremony details, active combat, wounds, bodies, horses, extra people or buildings.',
  'Occasionally, bravery opened another path.')

p('d', 'armor-in-battle', '67-68',
  'A knight’s armor protected him from swords and lances. Arrows could bounce off steel plates.',
  'Arrows from enemy archers could bounce off the steel plates. The armor also protected him from an enemy’s sword and lance.',
  'Explicitly around 1400: exactly one adult knight wearing fitted head-to-foot steel plate armor sits on exactly one horse in an open field, holding a lance upright and a plain shield. No arrows in flight, enemy, battle impact, wounds, extra people or buildings. This is a late-medieval illustration, not early armor.',
  'This steel-armored knight belongs around 1400.', ['lance'], core=True)
p('d', 'linked-rings-of-mail', 68,
  'Early armor used chain mail: linked metal rings, with steel reinforcing key areas. A mail shirt weighed about twenty-five pounds.',
  'In the early Middle Ages, armor was made of sheets of chain mail—metal rings— reinforced with plates of steel in key areas. A shirt of chain mail weighed about twenty-five pounds.',
  'Close-up of a loose chain-mail shirt draped over a low wooden bench, clearly showing many linked metal rings in the lower part of the image. Focus on the shirt alone, not a diagram or a full suit. Exactly zero people and animals; no full plate armor, helmet, weapons, labels or scales.',
  'Look closely at the linked metal rings.', core=True)
p('d', 'leather-under-the-mail', 68,
  'Under the chain mail, the knight wore thick, hard leather.',
  'Under the mail, the knight wore a shell of thick, hard leather.',
  'Exactly one adult knight stands in a simple stone room while lifting the lower edge of his chain-mail shirt just enough to reveal the thick plain leather garment underneath. No bare skin, full plate armor, helpers, weapons, horses or extra people.',
  'The leather layer went underneath.')
p('d', 'steel-plates-by-1400', 68,
  'By 1400, fitted steel plates had replaced chain mail, covering a knight from head to foot.',
  'By 1400, chain mail was replaced by hinged and fitted steel plates that covered a knight from head to foot.',
  'Explicitly around 1400: exactly one standing adult knight wears a complete fitted and hinged steel plate suit from head to foot, clearly visible in the lower two-thirds of a plain stone room. Hands relaxed, no horse, weapon, other person, signs, labels or diagram features.',
  'Armor changed during the Middle Ages.', core=True)
p('d', 'heavy-suit-and-a-helper', 68,
  'A suit could weigh as much as sixty-five pounds. Moving was difficult, so squires helped knights prepare for battle.',
  'A suit of armor could weigh as much as sixty-five pounds. It was not easy to move around in these metal suits. That’s why knights needed squires to help prepare them for battle.',
  'Explicitly around 1400: exactly one adolescent squire fastens one arm plate on exactly one standing adult knight in fitted steel armor inside a plain stone room. The knight holds his arm still; the squire does the fastening. No horse, weapons, lift, crane, extra people or labels.',
  'A squire helped the knight get ready.')

p('e', 'tournaments-in-peacetime', 68,
  'Knights needed to stay in shape for battle. During peacetime, they held tournaments.',
  'Knights had to stay in shape to face the challenges of battle. During peacetime, knights held tournaments.',
  'Exactly two adult knights on exactly two horses wait apart on open grassy tournament grounds, holding upright lances. They wear chain mail and simple helmets, no full plate armor. A single plain fabric banner stands nearby. No combat contact, spectators, buildings or lettering.',
  'Peacetime contests kept battle skills in use.', ['tournament'], core=True)
p('e', 'designs-on-shields-and-banners', 68,
  'Colorful shield and banner designs identified knights and their families.',
  'Colorful banners would blow in the breeze on the tournament grounds. Knights painted colorful designs on shields and banners to identify themselves and their families.',
  'Exactly one adult knight in a plain wool tunic paints one simple colored geometric shape on a shield resting on a low support on grassy tournament grounds. One nearby fabric banner bears the same simple shape. No lettering, symbols resembling letters, horses, armor, spectators or buildings.',
  'A design helped people recognize a knight.')
p('e', 'guests-in-fine-robes', '68-70',
  'Guests came from surrounding castles. Lords and ladies wore fine robes as they watched the knights compete.',
  'A tournament would often attract knights and guests from surrounding castles. Lords and ladies wore their finest robes as they watched their favorite knights charge toward each other on horseback.',
  'Exactly one adult lord and exactly one adult lady in fine medieval robes sit on a simple wooden bench at the edge of grassy tournament grounds, watching toward the right outside the picture. No knights, horses, crowds, canopies, buildings, jewelry close-ups or writing.',
  'A tournament was a festive event.')
p('e', 'jousting-with-lances', 70,
  'In jousting, opponents rode toward each other and tried to knock the other knight off his horse with a lance.',
  'The goal of the competition was to use a lance to knock the opposing knight off his horse. This was called jousting.',
  'Exactly two adult knights on exactly two horses approach each other across an open grassy tournament ground, each holding one long lance toward the other. They are still separated, before any contact. Chain mail and simple helmets, no full plate armor, fence, fall, blood, spectators or buildings.',
  'The contest was called jousting.', ['jousting'], core=True)
p('e', 'watching-a-favorite-knight', 70,
  'Both nobles and serfs bet money on the knights they wanted to win.',
  'Nobles and serfs alike would bet money on their favorite knight to win the competition.',
  'Exactly one adult noble in a fine wool robe and exactly one adult serf in a plain wool tunic stand at the edge of grassy tournament grounds, watching off-screen. Each holds a small closed coin purse at waist height. No coin markings, children, exchange of money, knights, horses, crowd or buildings.',
  'This describes a custom of the Middle Ages.')

p('f', 'lords-could-feel-threatened', 70,
  'Knights could threaten the very lords they served. They were armed and trained to settle arguments violently.',
  'From time to time, knights became a problem for their lords. After all, they were armed men who were trained to settle arguments violently with their swords. Even though they were the lord’s vassals, and their job was to protect the lord from enemies, there were times when the lords felt threatened by their own knights.',
  'Exactly one adult lord stands with a concerned expression across a plain stone room from exactly two adult knights with stern expressions and sheathed swords. Both knights wear chain mail, no full plate armor. Empty hands; no attack, drawn blade, injury, extra people or writing.',
  'Powerful soldiers could become a problem.')
p('f', 'rules-for-knightly-behavior', 70,
  'Lords created the Code of Chivalry to control knights. Knights were supposed to be generous, courteous, loyal, and honorable.',
  'To control the knights and their potentially dangerous behavior, lords created a set of rules that knights should follow. These rules were called the Code of Chivalry. Knights were supposed to be generous, courteous, loyal, and honorable.',
  'Exactly one adult lord speaks calmly to exactly two adult knights standing attentively in a plain stone castle room. The lord has empty hands; the knights wear chain mail with sheathed swords, no full plate armor. No document, writing, crown, other people or symbols.',
  'The code said how knights should behave.', ['chivalry'], core=True)
p('f', 'fair-fighting-and-surrender', 70,
  'The code required fair fighting. A knight who surrendered could not try to escape or cheat.',
  'The Code of Chivalry required knights to follow certain rules of fighting. For instance, if a knight surrendered, he couldn’t try to escape. He had to fight fairly. He could not cheat.',
  'Exactly two adult knights in chain mail stand several steps apart in an open grassy field. One knight has open empty hands and a lowered shield resting at his feet, peacefully indicating surrender; the other stands still with sword sheathed. No full plate armor, chase, chains, injury, horses, extra people or buildings.',
  'Rules applied even after surrender.')
p('f', 'a-ladys-scarf', 70,
  'Knights were to be kind and thoughtful to women. Sometimes a knight wore his lady’s scarf on his helmet.',
  'Chivalry also required knights to be kind and thoughtful to women. A part of the code called for knights to show loyalty to the lady they served. Sometimes a knight who fought in a tournament would tie his lady’s scarf to his helmet to show that he was fighting on her behalf.',
  'Exactly one adult knight sits on a low wooden bench at the edge of grassy tournament grounds, tying a plain scarf onto his simple helmet held in his lap. He wears a chain-mail shirt, no full plate armor. No woman, horse, weapon, other people, buildings or lettering.',
  'The scarf showed whom he was fighting for.')
p('f', 'songs-of-knights-and-ladies', 71,
  'Troubadours, also called minstrels, wrote long songs about knights and ladies.',
  'People loved to hear romantic stories about the adventures of knights and their ladies. Troubadours, or minstrels, wrote long songs about knights and ladies.',
  'Exactly one adult minstrel sits thoughtfully with a simple wooden stringed instrument in a plain stone room, composing a song by softly singing. Plain medieval wool clothing, no written music, book, knights, ladies, extra people or symbols.',
  'Stories of adventure became songs.', ['troubadour'])
p('f', 'traveling-entertainers', 71,
  'Minstrels traveled, singing and performing for people who paid to listen.',
  'Minstrels traveled about, singing and performing these songs for those who would pay to listen.',
  'Exactly one adult minstrel stands singing with a simple wooden stringed instrument beside a country path. Exactly two seated adult listeners face the singer; one small closed coin purse rests beside a listener. No children, armor, horses, crowd, buildings, music notes or lettering.',
  'Songs traveled with their singers.')
p('f', 'mounted-soldiers-remained', 71,
  'Medieval knights slowly disappeared, but mounted soldiers were still needed in battle.',
  'Medieval knights, as we think of them, slowly disappeared, but mounted soldiers did not. Mounted soldiers were still needed in battle.',
  'Exactly two adult mounted soldiers ride exactly two horses across an open field. Plain tunics, simple helmets and sheathed swords; no complete plate suits, noble heraldry, crowns, guns, enemy, battle contact, other people or buildings. Focus on horses and riders, without claiming a precise later century.',
  'Soldiers on horseback continued to matter.', core=True)
p('f', 'skills-that-lasted', 71,
  'Mounted soldiers could lead a charge or a surprise attack. Their riding and weapon skills mattered for hundreds more years.',
  'They could lead a charge, or launch a surprise attack. Their horse-riding skills and ability to use a range of weapons meant that they were essential on the battlefield. In the end, mounted soldiers, although no longer noble knights bound to a Code of Chivalry, remained a key part of warfare for hundreds of years more.',
  'Exactly two adult mounted soldiers on exactly two horses ride briskly across an empty open field, each carrying an upright lance and a sheathed sword. Plain tunics and simple helmets, no full plate armor, noble heraldry, guns, enemy, injury, other people, buildings or extra animals.',
  'Riding and weapon skills outlasted medieval knighthood.')

# Keep narration in empty wall space, clear of the figures' heads.
panels[10]['bubbles'][0].update(x=6, y=5, w=40)
panels[14]['bubbles'][0].update(x=48, y=5, w=46)
panels[18]['bubbles'][0].update(x=53, y=5, w=41)
panels[19]['bubbles'][0].update(x=5, y=5, w=39)

vocab = {
    'armor': dict(w='armor', d='metal outer covering worn to protect the body in battle'),
    'lance': dict(w='lance', d='a long weapon with a pointed metal tip, used by horsemen when charging an opponent'),
    'tournament': dict(w='tournament', d='a series of contests among more than two competitors competing for an overall prize'),
    'jousting': dict(w='jousting', d='a tournament in which two opponents on horseback fight with lances'),
    'chivalry': dict(w='Code of Chivalry', d='a set of rules of behavior for knights'),
    'troubadour': dict(w='troubadour', d='a person who writes and performs poetry set to music'),
}
mc = []


def q(key, sec, pg, question, options, answer, evidence, why):
    mc.append(dict(id='mc-'+key, sec=sec, pg=pg, src='Practice', q=question,
                   o=options, a=answer, evidence=evidence, why=why+f' (p. {pg})'))


q('service', 'a', 64, 'Whom did knights serve?',
  ['A particular lord, as well as the king', 'Only traveling minstrels', 'Only the enemy’s archers', 'No one but themselves'], 0,
  'Knights were highly trained soldiers who served a particular noble, or lord, as well as the king.',
  'Knights were highly trained soldiers who served a lord and the king.')
q('defense', 'a', 64, 'What did knights defend?',
  ['Only songs and stories', 'Land, castles, and people', 'Only tournament prizes', 'Only their own meals'], 1,
  'They defended land, castles, and people.', 'Their job included defending land, castles, and people.')
q('leadership', 'a', 64, 'What position did knights usually hold on the battlefield?',
  ['Singers for the guests', 'Servants waiting on tables', 'Positions of leadership', 'Farmers harvesting crops'], 2,
  'Knights rode on horses and were usually in positions of leadership on the battlefield.',
  'Knights were usually leaders on the battlefield.')
q('page-manners', 'b', 66, 'What did a pageboy have to learn while waiting on tables?',
  ['How to build a bridge', 'How to compose long songs', 'How to collect a prize', 'The proper manners of a nobleman'], 3,
  'A pageboy had to wait on tables and learn the proper manners of a nobleman.',
  'Serving at tables helped a page learn noble manners.')
q('fake-swords', 'b', 66, 'What did pages use when they first learned to fight?',
  ['Fake swords', 'Steel plates', 'Musical instruments', 'Colorful scarves'], 0,
  'At first they learned to fight with fake swords.', 'Pages began with fake swords.')
q('squire', 'b', 66, 'What was a squire?',
  ['A traveling singer', 'A personal servant to a particular knight', 'The ruler of a kingdom', 'A guest at a tournament'], 1,
  'A squire was a personal servant to a particular knight.', 'A squire served a particular knight.')
q('knighting-age', 'c', 67, 'What could affect the age when a squire was knighted?',
  ['His favorite song', 'The color of his scarf', 'His rank', 'The weather that morning'], 2,
  'Depending on his rank, the squire might be knighted anytime between the ages of sixteen and twenty.',
  'His rank could affect when he was knighted.')
q('ceremony', 'c', 67, 'What was a young man presented with at his knighting?',
  ['A crown, a throne, and a castle', 'A song, a robe, and a prize', 'A table, a cup, and a banner', 'Spurs, a sword, a shield, and a helmet'], 3,
  'Then he would be presented with spurs, a sword, a shield, and a helmet.',
  'These were the objects presented at the ceremony.')
q('commoner', 'c', 67, 'What could occasionally earn a soldier knighthood?',
  ['Showing bravery in battle', 'Winning a singing contest', 'Wearing the finest robes', 'Owning a colorful scarf'], 0,
  'Since nobles were usually desperate for brave fighting men, a soldier who showed bravery in battle would occasionally be knighted as a reward.',
  'Bravery in battle could occasionally be rewarded with knighthood.')
q('mail', 'd', 68, 'What was chain mail made from?',
  ['Wooden boards', 'Metal rings', 'Woven grass', 'Pieces of cloth'], 1,
  'In the early Middle Ages, armor was made of sheets of chain mail—metal rings— reinforced with plates of steel in key areas.',
  'Chain mail was made of metal rings, with steel reinforcing key areas.')
q('leather', 'd', 68, 'What did a knight wear under his chain mail?',
  ['A colorful banner', 'A wooden shield', 'A shell of thick, hard leather', 'A lady’s scarf'], 2,
  'Under the mail, the knight wore a shell of thick, hard leather.', 'The thick leather went under the chain mail.')
q('plates', 'd', 68, 'By 1400, what had replaced chain mail?',
  ['Wooden armor', 'Only thin cloth', 'Painted banners', 'Hinged and fitted steel plates'], 3,
  'By 1400, chain mail was replaced by hinged and fitted steel plates that covered a knight from head to foot.',
  'Steel plates covered a knight from head to foot.')
q('peacetime', 'e', 68, 'When did knights hold tournaments?',
  ['During peacetime', 'Only during a siege', 'Only during a prayer vigil', 'While serving a meal'], 0,
  'During peacetime, knights held tournaments.', 'Tournaments were held during peacetime.')
q('designs', 'e', 68, 'Why did knights paint designs on shields and banners?',
  ['To make the armor heavier', 'To identify themselves and their families', 'To teach pages table manners', 'To replace their weapons'], 1,
  'Knights painted colorful designs on shields and banners to identify themselves and their families.',
  'The designs identified knights and their families.')
q('jousting', 'e', 70, 'What was the goal of jousting?',
  ['To sing the longest song', 'To prepare the finest meal', 'To use a lance to knock the opposing knight off his horse', 'To paint a banner fastest'], 2,
  'The goal of the competition was to use a lance to knock the opposing knight off his horse.',
  'The goal was to knock the opposing knight off his horse using a lance.')
mc.append(dict(id='mc-code', sec='f', pg=70, src='Practice',
               q='What was the Code of Chivalry?',
               o=['the rules that allowed knights to cheat during tournaments',
                  'the rules that forced nobles to respect knights',
                  'the rules of behavior that knights had to live by',
                  'the rules that kept serfs working in the fields and producing'],
               a=2, evidence='To control the knights and their potentially dangerous behavior, lords created a set of rules that knights should follow. These rules were called the Code of Chivalry.',
               why='The Code of Chivalry was a set of rules of behavior for knights. (p. 70)'))
q('troubadours', 'f', 71, 'What did troubadours, or minstrels, write?',
  ['Long songs about knights and ladies', 'Instructions for building castles', 'Lists of rules for farmers', 'Plans for making steel armor'], 0,
  'Troubadours, or minstrels, wrote long songs about knights and ladies.',
  'Their long songs told stories about knights and ladies.')
q('mounted', 'f', 71, 'Why were mounted soldiers essential on the battlefield?',
  ['They always became nobles.', 'They had horse-riding skills and could use a range of weapons.', 'They wrote every song about knights.', 'They served meals during battles.'], 1,
  'Their horse-riding skills and ability to use a range of weapons meant that they were essential on the battlefield.',
  'Their riding and weapon skills remained important.')

tf = []


def fib(key, statement, answer, pg, why, evidence):
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ')+why+f' (p. {pg})',
               dict(id='tf-'+key, evidence=evidence)])


fib('noble-sons', 'Most knights were the sons of noblemen.', True, 66,
    'Most came from noble families.', 'Most knights were the sons of noblemen.')
fib('page-songs', 'A pageboy’s main table duty was writing songs.', False, 66,
    'A pageboy waited on tables and learned noble manners.',
    'A pageboy had to wait on tables and learn the proper manners of a nobleman.')
fib('squire-horse', 'Squires cared for their knights’ horses.', True, '66-67',
    'A squire cleaned armor and weapons and cared for the horse.',
    'He cleaned the knight’s armor and weapons, and cared for his horse.')
fib('vigil', 'Before knighting, a young man normally stayed up all night singing at a feast.', False, 67,
    'He stayed up praying that he would be a worthy knight.',
    'He stayed up all night, praying that he would be a worthy knight.')
fib('mail-weight', 'A shirt of chain mail weighed about twenty-five pounds.', True, 68,
    'That is the weight the Reader gives for a mail shirt.',
    'A shirt of chain mail weighed about twenty-five pounds.')
fib('under-mail', 'A knight wore thin paper underneath his chain mail.', False, 68,
    'He wore thick, hard leather.', 'Under the mail, the knight wore a shell of thick, hard leather.')
fib('tournaments', 'Knights held tournaments during peacetime.', True, 68,
    'They needed to stay in shape for battle.', 'During peacetime, knights held tournaments.')
fib('code-serfs', 'The Code of Chivalry was a set of rules for troubadours.', False, 70,
    'It was a set of rules that knights should follow.',
    'To control the knights and their potentially dangerous behavior, lords created a set of rules that knights should follow. These rules were called the Code of Chivalry.')
fib('scarf', 'A knight sometimes tied his lady’s scarf to his helmet.', True, 70,
    'The scarf showed that he fought on her behalf.',
    'Sometimes a knight who fought in a tournament would tie his lady’s scarf to his helmet to show that he was fighting on her behalf.')
fib('minstrels', 'Minstrels stayed in one place instead of traveling from place to place to perform.', False, 71,
    'They traveled and performed for people who would pay to listen.',
    'Minstrels traveled about, singing and performing these songs for those who would pay to listen.')

qa = [
    dict(id='qa-role', core=True, q='What role did knights play in the Middle Ages?',
         model='Knights were highly trained soldiers who served a lord and the king. They defended land, castles, and people. They rode horses and usually held leadership positions on the battlefield. Stories about good and bad knights became the subject of songs.',
         modelSrc='sample', look=[dict(point='Explain whom knights served and defended.', pg=64),
                                   dict(point='Describe their role on horseback and in songs.', pg=64)]),
    dict(id='qa-squire', core=True, q='What did a squire do?',
         model='A squire was a personal servant to a knight. He accompanied the knight, cleaned his armor and weapons, helped the knight get into his armor, and looked after the knight’s horse.',
         modelSrc='tg', look=[dict(point='A squire accompanied a particular knight.', pg=66),
                               dict(point='Describe care for armor, weapons, and the horse.', pg='66-67')]),
    dict(id='qa-armor', core=True, q='What did knights wear in battle?',
         model='Early knights wore chain-mail (metal rings) armor with steel plates. Underneath, the knight would wear a thick leather undergarment. Later, chain mail was replaced entirely by steel plates covering a knight from head to toe.',
         modelSrc='tg', look=[dict(point='Describe early mail and the leather beneath it.', pg=68),
                               dict(point='Explain the later change to fitted steel plates.', pg=68)]),
    dict(id='qa-code', core=True,
         q='What was the Code of Chivalry, and what were its benefits for people in the Middle Ages?',
         model='The Code of Chivalry was a set of rules for knights. Lords created it to control knights’ potentially dangerous behavior. Knights were supposed to be generous, courteous, loyal, and honorable. The code required fair fighting and told knights to be kind and thoughtful to women. These rules were meant to control violence and guide knights’ behavior.',
         modelSrc='sample', look=[dict(point='Explain why lords wanted rules for knights.', pg=70),
                                   dict(point='Give examples of how knights were supposed to behave.', pg=70)]),
]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
tg = norm((W/'tg.txt').read_text())
for item in qa:
    assert norm(item['q']) in tg, item['id']+' question is not in Teacher Guide'
    if item['modelSrc'] == 'tg':
        assert norm(item['model']) in tg, item['id']+' model is not in Teacher Guide'
qa_evidence = {
    'qa-role': [[64, 'Knights were highly trained soldiers who served a particular noble, or lord, as well as the king.'],
                [64, 'They defended land, castles, and people.'],
                [64, 'Knights rode on horses and were usually in positions of leadership on the battlefield.'],
                [64, 'Over time, stories about knights, good and bad, became the subject of many songs of the Middle Ages.']],
    'qa-squire': [[66, 'A squire was a personal servant to a particular knight. He went everywhere with the knight.'],
                  [67, 'One of his most important jobs was to help the knight get into his heavy armor.']],
    'qa-armor': [[68, 'In the early Middle Ages, armor was made of sheets of chain mail—metal rings— reinforced with plates of steel in key areas.'],
                 [68, 'Under the mail, the knight wore a shell of thick, hard leather.'],
                 [68, 'By 1400, chain mail was replaced by hinged and fitted steel plates that covered a knight from head to foot.']],
    'qa-code': [[70, 'To control the knights and their potentially dangerous behavior, lords created a set of rules that knights should follow. These rules were called the Code of Chivalry.'],
                [70, 'Knights were supposed to be generous, courteous, loyal, and honorable.'],
                [70, 'The Code of Chivalry required knights to follow certain rules of fighting.'],
                [70, 'He had to fight fairly. He could not cheat.'],
                [70, 'Chivalry also required knights to be kind and thoughtful to women.']],
}
fill_specs = [
    ('pageboy', 66, 'In the first stage of training, the young boy served as a pageboy.', 'pageboy'),
    ('fake', 66, 'At first they learned to fight with fake swords.', 'fake'),
    ('squire', 66, 'When a page was about twelve, he would become a squire.', 'squire'),
    ('spurs', 67, 'Then he would be presented with spurs, a sword, a shield, and a helmet.', 'spurs'),
    ('praying', 67, 'He stayed up all night, praying that he would be a worthy knight.', 'praying'),
    ('leather', 68, 'Under the mail, the knight wore a shell of thick, hard leather.', 'leather'),
    ('plates', 68, 'By 1400, chain mail was replaced by hinged and fitted steel plates that covered a knight from head to foot.', 'steel plates'),
    ('peacetime', 68, 'During peacetime, knights held tournaments.', 'peacetime'),
    ('fairly', 70, 'He had to fight fairly.', 'fairly'),
    ('songs', 71, 'Troubadours, or minstrels, wrote long songs about knights and ladies.', 'songs'),
]
fills = [dict(id='fill-'+key, s=sentence.replace(answer, '____', 1), a=[answer], src='book', pg=pg)
         for key, pg, sentence, answer in fill_specs]
cause = [
    dict(id='cause-heavy-armor', cause='Moving in heavy metal suits was difficult.',
         effect='Knights needed squires to help prepare them for battle.',
         evidence='It was not easy to move around in these metal suits. That’s why knights needed squires to help prepare them for battle.'),
    dict(id='cause-designs', cause='Knights wanted to identify themselves and their families.',
         effect='Knights painted colorful designs on shields and banners.',
         evidence='Knights painted colorful designs on shields and banners to identify themselves and their families.', effectFirst=True),
    dict(id='cause-mounted', cause='Mounted soldiers had horse-riding skills and could use a range of weapons.',
         effect='They were essential on the battlefield.',
         evidence='Their horse-riding skills and ability to use a range of weapons meant that they were essential on the battlefield.'),
]
deep = [
    dict(id='deep-why', level='why', q='Why did lords create the Code of Chivalry?',
         premises=[dict(text='Lords sometimes felt threatened by their own knights.', pg=70),
                   dict(text='Lords created rules to control knights’ potentially dangerous behavior.', pg=70)],
         starter='The lords wanted… because…',
         look=[dict(point='Explain why armed knights could be dangerous.', pg=70),
               dict(point='Connect that danger with the purpose of the code.', pg=70)],
         talk='Why might rules for fighting matter even to trained soldiers?'),
    dict(id='deep-compare', level='compare', q='How were a page’s training and a squire’s work alike and different?',
         premises=[dict(text='Pages learned noble manners, riding, and sword skills.', pg=66),
                   dict(text='Squires served knights and cared for their equipment and horses.', pg='66-67')],
         starter='Both were learning… A page… A squire…',
         look=[dict(point='Describe something a page practiced.', pg=66),
               dict(point='Compare it with a squire’s service to a knight.', pg='66-67')],
         talk='How could serving a knight help someone learn to become one?'),
    dict(id='deep-whatif', level='whatif', q='Imagine a knight had no squire to help him prepare for battle. What might be harder?',
         premises=[dict(text='Squires cleaned armor and weapons and cared for horses.', pg='66-67'),
                   dict(text='Knights needed squires to help prepare them for battle in heavy metal suits.', pg=68)],
         starter='Without a squire, the knight might…',
         look=[dict(point='Maybe care for the armor or horse would take more of the knight’s time.', pg='66-67'),
               dict(point='Getting ready in heavy armor might be harder; explain why.', pg=68)],
         talk='Which of the squire’s jobs might the knight find hardest to do alone?'),
    dict(id='deep-judge', level='judge', q='Which mattered more for a good knight: fighting skill or honorable behavior? Support your opinion.',
         premises=[dict(text='Knights defended land, castles, and people.', pg=64),
                   dict(text='The Code of Chivalry said knights should be generous, courteous, loyal, and honorable.', pg=70)],
         starter='I think… mattered more because…',
         look=[dict(point='Use a fact about a knight’s job in battle.', pg=64),
               dict(point='Use a fact about the code. Either opinion can be supported.', pg=70)],
         talk='Why might someone choose the other answer?'),
]
lesson = dict(
    meta=dict(pages='64 to 71', standard=2),
    sections=dict(a='Knights at Work', b='Pages and Squires', c='Becoming a Knight',
                  d='Armor Changes', e='Tournaments', f='Honor, Songs, and Mounted Soldiers'),
    panels=panels,
    bq=dict(question='What was the life of a knight like?',
            placeholder='Think about training, service, tournaments, and the code.',
            boardTitle='Training, service, and rules',
            reasons=[['Years of training', 'Most began as pages and then served as squires.', 9],
                     ['Becoming a knight', 'A sponsor normally dubbed the young man in a ceremony.', 15],
                     ['Defending others', 'Knights served their lord and king, defending land, castles, and people.', 3],
                     ['Staying in shape', 'In peacetime, knights held tournaments.', 22],
                     ['Rules of behavior', 'Knights were supposed to follow the Code of Chivalry.', 28]],
            summary='Most knights trained as pages and squires. They served and defended, took part in tournaments, and were supposed to follow the Code of Chivalry.'),
    vocab=vocab, cards=list(vocab), matchWords=True,
    mc=dict(mode='boss', title='Boss Quiz', intro='Use the Reader’s facts. These questions are practice for this comic.', items=mc),
    tf=dict(mode='fib', title='Fact or Fib?', intro='Decide whether each statement agrees with the Reader.', items=tf),
    fill=dict(title='Words from the Reader', intro='Each completed sentence comes from the Reader.',
              banks=[dict(id='reader-words', title='Choose the missing word or phrase', items=fills)]),
    qa=dict(title='Talk it through', intro='These questions are copied from the Teacher Guide. Two models use its answers; two are sample answers based on the Reader.', items=qa),
    cause=cause, deep=deep, badge=dict(name='Knight’s Life Explorer'))
keys = dict(source='Bundled CKHG Medieval Europe Teacher Guide: Unit Assessment Q11, printed p. 192/PDF p. 198; answer key c, printed p. 214/PDF p. 220. Exact question/options/key visually verified and appended to tg.txt. Chapter 9 timeline and vocabulary are in report.txt; no chapter activity page exists.',
            answers={}, vocab=list(vocab), bqPoints=5,
            officialItems=[dict(id='unit-q11', q='What was the Code of Chivalry?',
                                options=['the rules that knights used during tournaments',
                                         'the rules that forced nobles to respect knights',
                                         'the rules of behavior that knights had to live by',
                                         'the rules that kept serfs working in the fields and producing'],
                                officialAnswer='c', officialIndex=2, scored=False,
                                reason='The first option partly overlaps the code’s fighting rules, so this exact official item is retained unscored. The lesson uses a separately labeled Reader practice item with a plainly false distractor.')],
            officialTimelineCards=[dict(year='1100s',
                                        text='In the 1100s, a set of rules called the Code of Chivalry was created. Knights had to promise to be loyal and honorable.',
                                        source='Chapter 9 Timeline Image Card, extract.py report.txt; TG printed p.102 places the card in the 1100s.',
                                        displayed=False,
                                        reason='The Reader does not state this date or require a promise; preserve the official card as a source record without teaching or scoring it.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson, ensure_ascii=False, indent=2)+';\n')
(W/'scenes.tsv').write_text(''.join(slug+'\t'+scene+'\n' for slug, scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qa_evidence, ensure_ascii=False, indent=2)+'\n')
(W/'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2)+'\n')
print(f'Wrote {len(panels)} pictures, {sum(bool(p.get("core")) for p in panels)} core panels, {len(mc)} Boss questions, {len(tf)} Fact/Fib, {len(fills)} fill-ins, {len(qa)} core Q&A')
