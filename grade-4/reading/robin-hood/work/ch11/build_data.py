#!/usr/bin/env python3
"""Reproducible Chapter 11 authoring, printed pp. 127–139.

Read-only sources: read.txt, sr.txt, tg.txt. Writes only Chapter 11 assets.
Teacher Guide study questions are verbatim; model answers are authored samples.
No official scored exercise is used and no official answer is inferred.
"""
import os
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH = HERE.parent.parent / 'ch11-queen-eleanor'
SCENES = []
EDGE = (' ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them.'
        ' Full-bleed painting to every edge: no border, frame line, white margin or text. Faces and action below upper quarter; same scene continues above.'
        ' No gore, blood, wounds, bodies, cruel contact or visible injuries.')
DISGUISE = ('{ROBIN}, but with his face stained a darker muddy brown as a disguise and wearing a sorry-looking, tattered long brown cloak over his ordinary clothes')
GREEN_FOUR = ('{JOHN}, {STUTELY}, {WILL}, and {ALLAN}; all four now wear fresh Lincoln-green tunics and black hats with white feathers, overriding Will Scarlet’s and Allan’s usual scarlet clothes')

def t(text, who='Robin Hood', x=3, y=4, w=44):
    return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)

def s(text, who, x=3, y=4, w=44, sx=25):
    return dict(who=who, kind='speech', text=text, x=x, y=y, w=w, sx=sx)

def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    n = len(SCENES) + 1
    img = f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(img)[0], scene + EDGE))
    out = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, caption=caption, bubbles=bubbles, book=book)
    if vocab:
        out['vocab'] = vocab
    if core:
        out['core'] = True
    return out

sections = {
    'a': 'A familiar voice in Sherwood',
    'b': 'A fierce little page',
    'c': 'The golden arrow and the Queen’s message',
    'd': 'The outlaws prepare for London',
    'e': 'A surprise for Queen Eleanor',
    'f': 'The Queen’s welcome',
}

panels = [
    P('a', 127, 'hunting-disguise', 'Robin sets out with a stained face and a tattered cloak.',
      'Robin set out to hunt. He did not know whom he might meet, so he stained his face and wore a sorry-looking cloak.',
      [t('Who might I meet today?')],
      'One day not long after his meeting with the beggar, Robin decided to go hunting and, not knowing whom he might meet in his rambles, he stained his face and put on a sorry-looking cloak before he set out.',
      DISGUISE + ' walks alone along a quiet path in {SHERWOOD}, carrying his longbow. His face is recognizably Robin beneath the stain; do not add a mask.', core=True),
    P('a', '127-128', 'thinking-of-marian', 'Robin walks with his head drooping, remembering Marian.',
      'The peaceful morning reminded Robin of the days when he and Marian roamed these glades. Would he ever see her again?',
      [t('Will I hear Marian laugh again?')],
      'As he walked, the peacefulness of the morning brought back to his memory the early days, so long ago, when he had roamed these same glades with Marian.',
      DISGUISE + ' walks alone through a sun-dappled glade in {SHERWOOD}, head drooping thoughtfully. No imaginary Marian or flashback figures appear.', core=True),
    P('a', 128, 'stag-in-glade', 'A living stag grazes in the glade while Robin draws his bow.',
      'Then a stag stepped into the glade and grazed peacefully. Robin drew his bow.',
      [t('A stag in the glade!')],
      'Presently a stag entered the glade in full view, grazing peacefully, and instantly Robin’s bow was drawn.',
      DISGUISE + ' stands at the left edge of a glade in {SHERWOOD}, drawing his longbow. One healthy living stag grazes at a distance on the right. Freeze before any arrow is released; no injury.'),
    P('a', 128, 'page-appears', 'A page steps out of the trees, holding a bow high.',
      'Before Robin could shoot, an arrow from the far side struck the stag, which fell. A little page sprang from cover, waving a bow.',
      [t('Someone else shot first!')],
      'Then a handsome little page sprang from cover and ran towards the dying animal. This was plainly the archer, for he waved his bow above his head and also bore a sword at his side, though he looked a mere lad.',
      '{MARIAN_PAGE} steps briskly from leafy cover in {SHERWOOD}, holding her longbow raised above her head, small sword sheathed at her side. Robin and the stag are entirely outside this cropped view. Her dark hair remains tucked inside the cap; no golden arrow or ring visible yet.', vocab=['page']),
    P('a', 129, 'bold-answer', 'Robin questions the page, who answers without fear.',
      'Robin scolded the stranger for shooting the King’s beasts. The page boldly claimed as much right to shoot them as the King!',
      [s('How dare you shoot the King’s beasts?', 'Robin Hood'), s('How dare you question me?', 'The page', x=53, sx=75)],
      '“I have as much right to shoot them as the King himself,” answered the page. “How dare you question me?”',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' on the left faces {MARIAN_PAGE} on the right. The page stands straight and unafraid, bow lowered and sword sheathed. No stag in view.'),
    P('a', 129, 'familiar-voice', 'Robin looks closely at the page as the voice stirs a memory.',
      'That voice stirred Robin’s memories. He looked sharply at the page. The stranger met his gaze, straight and unafraid.',
      [t('Why does that voice seem familiar?')],
      'The voice stirred Robin strongly. It seemed to chime into his memories of the old days. He looked at the page sharply, and the page returned the glance, straight and unafraid.',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' studies {MARIAN_PAGE} with a puzzled, searching expression. The page looks directly back. Keep her page disguise intact and her golden arrow hidden.'),
    P('b', 129, 'defend-yourself', 'The page draws a sword and challenges Robin.',
      'The page refused to give a name. When Robin threatened to teach the stranger manners, the page drew a sword. “Defend yourself!”',
      [s('Defend yourself!', 'The page', x=53, sx=75)],
      '“Not if you stand for the forest!” cried the page, whipping out his sword. “Defend yourself!”',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' stands on the left, surprised, while {MARIAN_PAGE} on the right draws her small sword and takes a fencing stance. Their weapons do not touch bodies. Bows are lowered out of the way.'),
    P('b', 129, 'parrying', 'Robin blocks the page’s sword while holding back his greater strength.',
      'The page knew many fencing tricks. Robin kept <b>parrying</b>—blocking the attacks with his sword. He would not use his greater strength against the stranger.',
      [t('I will block these blows.')],
      'Nonetheless, Robin contented himself with parrying and would not use his superior strength upon the lad.',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' on the left calmly blocks the raised blade of {MARIAN_PAGE} on the right with his own sword. Only the blades meet; no contact with skin, no injuries. The page is determined; Robin looks controlled.', vocab=['parrying'], core=True),
    P('b', '129-130', 'tired-page', 'The page pauses, exhausted after the long fencing match.',
      'The fight lasted a quarter of an hour. At last the page was exhausted, with flushed cheeks. Robin noticed the distress.',
      [t('The page is exhausted.')],
      'So the fight lasted for a quarter of an hour, at the end of which time the page was exhausted, and hot blood flushed his cheeks.',
      'Exactly two people in {SHERWOOD}: {MARIAN_PAGE} on the right pauses with her sword lowered, cheeks flushed from effort and shoulders drooping. ' + DISGUISE + ' watches from the left with concern, sword held clear of her. No injury or violent contact.'),
    P('b', 130, 'ending-fight', 'The two fighters stop and lower their swords.',
      'To end the fight, Robin let the page prick his wrist slightly. That is the reason the book gives. Now they could stop fencing and speak.',
      [s('Are you satisfied?', 'The page', x=53, sx=75), s('Aye, honestly.', 'Robin Hood')],
      'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the wrist.',
      'Exactly two people in {SHERWOOD}, immediately after their fencing match: ' + DISGUISE + ' on the left and {MARIAN_PAGE} on the right stand apart with swords lowered. Robin’s wrist is turned away and hidden by his sleeve. Show a calm pause, no prick, blood or wound.', core=True),
    P('b', 130, 'richard-partington', 'The page gives the name Richard Partington.',
      'The stranger gave a name: Richard Partington, page to Queen Eleanor. Again, that familiar voice troubled Robin.',
      [s('I am Richard Partington, page to Queen Eleanor.', 'The page', x=51, w=46, sx=75)],
      '“I am Richard Partington, page to Her Majesty Queen Eleanor,” answered the lad with dignity, and again the sound of his voice troubled Robin sorely.',
      'Exactly two people in {SHERWOOD}: {MARIAN_PAGE} stands upright on the right and speaks with dignity to ' + DISGUISE + ' on the left. Both swords are lowered safely. No written names and no Queen in the scene.'),
    P('b', 130, 'lace-handkerchief', 'The page holds a small lace handkerchief beside the sword.',
      'The page wiped the sword with a small lace handkerchief. The action stirred another dim memory in Robin. The stranger said the Queen had sent amnesty for Robin Hood.',
      [s('I seek Robin Hood.', 'The page', x=53, sx=75)],
      'The lad considered his answer while wiping his sword with a small lace handkerchief. The action brought a dim, confused memory to Robin.',
      'Exactly two people in {SHERWOOD}: {MARIAN_PAGE} on the right holds a clean small lace handkerchief around the flat of her safely lowered sword. ' + DISGUISE + ' looks thoughtful at left. No blood or stains on handkerchief or sword; no gold trophy revealed yet.', vocab=['amnesty']),
    P('c', '130-131', 'golden-arrow', 'A glimpse of the golden arrow makes Robin recognize Marian.',
      'As the handkerchief went away, Robin glimpsed a golden trophy. He knew that arrow from the Sheriff’s tournament. The page was Maid Marian!',
      [s('Now I know you—Maid Marian!', 'Robin Hood')],
      '“Ah! Now I know you! By the sight of that golden arrow won at the Sheriff’s tourney, you are none other than Maid Marian!”',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' on the left smiles in sudden recognition at {MARIAN_PAGE} on the right. The upper part of a small slender golden prize arrow glints from inside her page tunic as she tucks away her clean lace handkerchief. This trophy is an arrow, never a ring; no gold finger ring visible.', core=True),
    P('c', 131, 'happy-reunion', 'Robin and Marian embrace after recognizing each other.',
      'Marian had not recognized Robin either! His face was stained and his clothes were ragged. Now the old friends embraced happily.',
      [s('Robin himself!', 'Robin Hood'), s('I did not recognize you!', 'Maid Marian', x=53, sx=75)],
      '“Robin himself!” said he gaily, and instantly, clad as he was in rags, and his face stained, he clasped the dainty page close to his breast, and she smiled happily.',
      'Exactly two people in {SHERWOOD}: ' + DISGUISE + ' embraces {MARIAN_PAGE} warmly. Both smile in happy recognition. Marian still wears the page cap, tunic and hose, and Robin still has the stained face and ragged cloak. All weapons are sheathed or out of view.'),
    P('c', 131, 'handkerchief-bandage', 'Marian carefully ties a clean handkerchief around Robin’s wrist.',
      'Marian worried about Robin’s wrist. She tied her little handkerchief around it. Robin had never felt better in his life.',
      [s('Now it will get well!', 'Maid Marian', x=53, sx=75)],
      'She bound it with a little handkerchief and said: “Now it will get well!” and Robin never felt better in all his life.',
      'Exactly two people in {SHERWOOD}: {MARIAN_PAGE} gently finishes tying a clean white handkerchief around the fully covered wrist of ' + DISGUISE + '. Robin smiles. The bandage is clean; no skin injury or blood visible.'),
    P('c', 131, 'offered-cloak', 'Robin hands his tattered cloak to Marian to cover her page clothes.',
      'Marian felt uneasy in her boy’s <b>attire</b>, or clothing. Robin offered his long, tattered cloak. She put it on and felt more at ease.',
      [s('Here is my cloak.', 'Robin Hood')],
      'But Marian, while happy also, was ill at ease. Robin, with a man’s slow understanding, at last saw that it was because of her boy’s attire. He smilingly handed her his tattered long cloak, which she blushingly put on and recovered her spirits directly.',
      'Exactly two people in {SHERWOOD}: {ROBIN}, still with his face stained darker brown and a clean handkerchief around one wrist, hands his tattered long brown cloak to {MARIAN_PAGE}. Marian puts the cloak over her page tunic and hose. Robin’s green clothes are visible beneath the cloak he removes.', vocab=['attire']),
    P('c', 132, 'hours-of-stories', 'Robin and Marian talk in the glade as afternoon light lengthens.',
      'They had so much to tell each other! Hours passed, and the sun sank into the afternoon. Then Robin remembered that he had not invited Marian home.',
      [s('I have not invited you to my wild roof!', 'Robin Hood')],
      'Then they began to talk of each other’s fortunes and the many things that had parted them, and so much did they find to tell that the sun sank well into the afternoon before they realized hours had passed.',
      'Exactly two people seated together in an afternoon glade in {SHERWOOD}: {ROBIN}, face still stained and wrist wrapped in a clean handkerchief, and {MARIAN_PAGE} with Robin’s tattered long brown cloak wrapped around her page clothes. They talk happily beneath oak trees; long afternoon shadows cross the grass.'),
    P('c', 132, 'remembered-message', 'Marian remembers the message while she and Robin walk home.',
      'Marian remembered her errand too. She really did bring a message from Queen Eleanor! Robin asked her to tell it as they walked home.',
      [s('I forgot the Queen’s message!', 'Maid Marian', x=53, sx=75)],
      '“And I am a sorry page,” replied Marian. “I clean forgot that I really did bring you a message from Queen Eleanor!”',
      'Exactly two people walking through {SHERWOOD}: {ROBIN}, face stained and wrist wrapped in a clean handkerchief, listens to {MARIAN_PAGE}, who wears his tattered long cloak over her page clothes and lifts one hand as she remembers her errand. No written message or Queen shown.'),
    P('c', 132, 'queens-invitation', 'Marian explains the Queen’s invitation as Robin listens.',
      'The Queen wanted to see Robin’s archery. She promised <b>amnesty</b> if Robin and four archers came to London’s tournament. They would shoot against King Henry’s chosen men.',
      [s('The Queen wishes to see your skill at the longbow.', 'Maid Marian', x=50, w=47, sx=75)],
      'She promised him amnesty if he and four of his archers would come to London for the tournament the week following and shoot against King Henry’s picked men, of whom the King was very vain.',
      'Exactly two people on a path in {SHERWOOD}: {MARIAN_PAGE}, wearing Robin’s tattered cloak over her page clothes, explains the invitation to {ROBIN}, whose face remains stained and wrist bandaged. Robin listens with interest, holding his own longbow lowered. No imagined tournament scene.', vocab=['amnesty', 'tournament'], core=True),
    P('c', '132-133', 'queens-ring', 'Marian shows Robin the gold ring sent by the Queen.',
      'Marian had asked to find Robin. The Queen was pleased and sent a gold ring from her own finger as a sign of faith.',
      [s('The Queen sent this ring to you.', 'Maid Marian', x=53, sx=75)],
      'The Queen was right glad, and she sent this gold ring to you from off her finger as a sign of her faith.',
      'Exactly two people in {SHERWOOD}: {MARIAN_PAGE}, wearing Robin’s tattered long cloak, holds one small plain gold finger ring in her open palm toward {ROBIN}, whose face is still stained and wrist is wrapped. A close view clearly shows the circular ring. The golden arrow trophy stays hidden; it is a separate object.', core=True),
    P('d', 133, 'kissed-ring', 'Robin bows his head and kisses the Queen’s ring.',
      'Robin bowed his head and kissed the ring loyally. He promised to go to London and guard the Queen’s token.',
      [s('By this token I will go to London.', 'Robin Hood')],
      'Then Robin took the ring, bowed his head, and kissed it loyally.',
      'Exactly two people in {SHERWOOD}: {ROBIN}, face still stained and wrist wrapped in a clean handkerchief, bows his head and kisses a small circular gold finger ring held carefully in his hand. {MARIAN_PAGE}, in his tattered cloak, watches with a pleased expression. No golden arrow in this close view.', core=True),
    P('d', 133, 'welcome-in-camp', 'Will Scarlet welcomes Marian while Allan and his wife prepare their cottage.',
      'At the grove before the cave, the band welcomed Marian with respect. Will Scarlet greeted his old friend. Allan and his wife made her welcome in their tiny thatched cottage.',
      [s('Welcome, old friend!', 'Will Scarlet', x=53, sx=75)],
      'Will Scarlet was especially delighted to greet his old friend again, while Allan-a-Dale and his wife bustled about to make her welcome in their tiny thatched cottage.',
      'Exactly four people beside a tiny thatched cottage in the grove in {SHERWOOD}: {WILL} warmly greets {MARIAN_PAGE}, who still wears Robin’s tattered long cloak over her page clothes; {ALLAN} and {BRIDE} prepare to welcome her beside the cottage doorway. The bride wears her long gown without wedding flowers or a veil. No other buildings or people.'),
    P('d', 133, 'arrow-in-hair', 'Marian sits beside Robin with the golden arrow in her dark hair as Allan sings.',
      'After a feast on the stag, Allan sang for their guest. Marian sat beside Robin, the golden arrow gleaming in her dark hair. The others joined the chorus.',
      [t('At last, Marian is here.')],
      'That evening, after they had feasted royally upon the stag that Marian had slain, Allan sang sweet songs to their fair guest as she sat by Robin’s side, the golden arrow gleaming in her dark hair.',
      'Exactly three visible people at an evening gathering in {SHERWOOD}: {ROBIN} sits beside {MARIAN_PAGE}, whose cap is removed and dark hair is now loose with the slender golden prize arrow placed in it. She still has the long brown cloak around her shoulders. {ALLAN} sings nearby. No food carcass, no ring used as a hair ornament. Other singers are outside this close crop.'),
    P('d', 133, 'three-cheers', 'The band rises to cheer after Marian repeats the Queen’s message.',
      'Robin asked Marian to repeat the message. The yeomen rose, gave three cheers for the Queen and three for her page, and drank toasts to both.',
      [s('Three cheers for the Queen!', 'Robin Hood')],
      'The yeomen gave three cheers for the Queen, and three more for her page, and drank toasts to them both, rising to their feet.',
      'At a woodland feast in {SHERWOOD}, {ROBIN}, {JOHN}, {STUTELY}, {WILL}, and {ALLAN} stand cheerfully and raise plain cups. Marian is outside this cropped view. No drinking action or written slogans; just the cheerful raised cups.'),
    P('d', '133-134', 'chosen-archers', 'Robin names Little John, Will Stutely, Will Scarlet, and Allan-a-Dale.',
      'Robin chose <b>Little John, Will Stutely, Will Scarlet, and Allan-a-Dale</b>. Mistress Dale would join her husband and keep Marian company.',
      [s('Little John, Will Stutely, Will Scarlet, and Allan!', 'Robin Hood', w=48)],
      'Therefore, I choose Little John and Will Stutely, my two lieutenants; Will Scarlet, my cousin, and Allan-a-Dale, my minstrel. Mistress Dale, also, can go with her husband and be company for the Queen’s page.',
      'Exactly five men in the grove in {SHERWOOD}: {ROBIN} stands on the left, choosing four companions who listen at the right: {JOHN}, {STUTELY}, {WILL}, and {ALLAN}. They still wear their ordinary forest clothes on this evening before departure. Show all five distinct faces.', vocab=['lieutenants', 'minstrel'], core=True),
    P('d', 134, 'getting-ready', 'Robin’s chosen men inspect their bows, arrows, and swords for the journey.',
      'Robin asked for fresh tunics, bright swords, and bows and arrows fit for use. Much, Stout Will, Lester, and John would command the band while they were away.',
      [s('Let us be a credit to the Queen and the greenwood.', 'Robin Hood', w=48)],
      'And see that not only your tunics are fresh, but your swords bright and your bows and arrows fit. For we must be a credit to the Queen as well as to the greenwood. You, Much, with Stout Will, Lester, and John, shall have command of the band while we are away.',
      'Exactly five people preparing in {SHERWOOD}: {ROBIN} checks his longbow while {JOHN}, {STUTELY}, {WILL}, and {ALLAN} inspect their bows, arrows and safely lowered swords. They wear their usual forest clothing during preparation. No new leaders or other people in this crop.'),
    P('d', 134, 'seven-depart', 'The party of seven sets out, Robin in scarlet and his four men in green.',
      'Next morning, the party of seven set out. Robin wore scarlet red. His men wore Lincoln green, with black hats and white feathers. The band gave them a merry farewell.',
      [s('On to London!', 'Robin Hood')],
      'The next morning, as fine a summer’s day as ever you want to see, Robin Hood had clothed his men in Lincoln green and himself in scarlet red, with black hats and white feathers for each head. Thus the party of seven set forth, accompanied to the edge of the wood by the whole band, who gave them a merry parting.',
      'Exactly seven travelers walk away at the edge of {SHERWOOD}: {ROBIN_TOURNEY}; ' + GREEN_FOUR + '; {MARIAN_PAGE}; and {BRIDE} in a long travel gown, without bridal veil or flowers. The five men each have a black hat and white feather; Robin alone wears scarlet, all four male companions wear green. Marian remains in her page clothes. View the seven travelers after the farewell; the band is outside the crop.', core=True),
    P('e', 134, 'kings-high-road', 'The seven travelers proceed boldly along the King’s high road.',
      'The journey brought no trouble. The travelers went boldly along the King’s high road toward London.',
      [t('The Queen’s promise goes with us.')],
      'The journey to London was made without incident. They proceeded boldly along the King’s high road and met no trouble.',
      'Exactly seven travelers on a peaceful country road: {ROBIN_TOURNEY}; ' + GREEN_FOUR + '; {MARIAN_PAGE}; and {BRIDE} in a long travel gown without wedding ornaments. Five men in black hats with white feathers, Robin in scarlet and his four male companions in green. No buildings or other travelers.'),
    P('e', '134-135', 'london-gates', 'Robin holds the Queen’s token as the party reaches the gates of London.',
      'The Queen’s <b>warrant</b> and ring answered for them at London’s gates. Soon they reached the palace to await an <b>audience</b> with her.',
      [t('We have come to see the Queen.')],
      'Besides, the Queen’s warrant and ring would have answered for them, as, indeed, it did at the gates of London. So in due course they came to the palace itself and awaited an audience with the Queen.',
      'At the plain medieval stone gates of London, exactly seven travelers arrive: {ROBIN_TOURNEY} holds a small gold ring and a rolled warrant with no visible writing; ' + GREEN_FOUR + '; {MARIAN_PAGE}; and {BRIDE} in a travel gown without wedding ornaments. No guards or extra people. The gate has round arches, no Gothic spires or fantasy battlements.', vocab=['warrant', 'audience']),
    P('e', 135, 'king-at-field', 'King Henry watches his picked archers at Finsbury Field.',
      'King Henry had gone to Finsbury Field, where the tournament would be held. He expected his chosen archers to beat everyone.',
      [t('My picked men will win!', who='King Henry')],
      'Now, the King had gone that day to Finsbury Field, where the tourney was to be held, in order to see some of his picked men, whom he expected to win against all comers.',
      '{HENRY} stands at {FINSBURY}, observing a small group of his picked adult archers with longbows lowered. The stands are empty before the tournament. No Queen, outlaws, crowd or named archers introduced ahead of the story.'),
    P('e', 135, 'queens-wager', 'Queen Eleanor considers her plan in her private room.',
      'The King had boasted so much that the Queen secretly planned to win a <b>wager</b> from him. She had heard of Robin’s fame and hoped his archers would help.',
      [t('Let us see what Robin’s yeomen can do.', who='Queen Eleanor')],
      'So much had he boasted of these men that the Queen secretly resolved to win a wager from him. She had heard of the fame of Robin Hood and his yeomen, and Marian had been overjoyed to add a word in their favor and to set out in search of them.',
      '{QUEEN} sits alone in her private palace room, thoughtful and quietly amused. Warm light falls through a rounded window and plain rich hangings frame the room naturally. No King, tournament or imagined figures in view.', vocab=['wager']),
    P('e', 135, 'marian-at-palace', 'Marian, dressed as a lady-in-waiting again, curtsies to the Queen.',
      'Marian changed back into a lady-in-waiting’s dress. She curtsied to the Queen, who playfully asked whether this was Marian or Richard Partington.',
      [s('My lady Marian—or the page Richard Partington?', 'Queen Eleanor', x=53, w=44, sx=75)],
      'Today the Queen sat in her private room, chatting pleasantly with her ladies, when in came Mistress Marian Fitzwalter, dressed again as a lady-in-waiting. She curtsied to the Queen and awaited permission to speak.',
      'Exactly two visible people in the Queen’s private palace room: {MARIAN}, now wearing her fine blue lady-in-waiting gown with dark hair visible and no page cap, curtsies on the left before seated {QUEEN} on the right. Other ladies are outside this close crop.'),
    P('e', 135, 'marian-reports', 'Marian tells the Queen that Robin and his companions are waiting.',
      'Marian answered that Richard had found Robin and Marian had brought him! Robin, four men, and Mistress Dale were waiting to enter.',
      [s('Richard found him, and Marian brought him.', 'Maid Marian')],
      '“Both, Your Majesty. Richard found the man you sought and Marian brought him to you.”',
      'Exactly two people in the private palace room: {MARIAN} in her fine blue gown stands on the left and reports with a playful smile to seated {QUEEN} on the right. Robin’s party waits outside the room and is not shown.'),
    P('e', 136, 'unexpected-visitors', 'The Queen smiles in surprise as Robin’s well-dressed party enters.',
      'The Queen had expected <b>uncouth</b>, or rough-looking, men because they lived in the wild forest. Instead, she saw a splendid, <b>gallant</b> group. Marian glowed with pride.',
      [t('What a fine company!', who='Queen Eleanor')],
      'The Queen had expected the men to be uncouth in appearance because of their wild life in the forest, but she was delightfully disappointed. Indeed, she almost clapped her hands.',
      'In the private palace room, {QUEEN} smiles with delighted surprise as exactly six visitors enter: {ROBIN_TOURNEY}; ' + GREEN_FOUR + '; and {BRIDE} in an elegant long gown without wedding veil or flowers. {MARIAN} stands beside the Queen in her blue gown, looking proud. Exactly eight people, no other courtiers.', vocab=['uncouth', 'gallant'], core=True),
    P('f', 136, 'gentle-manners', 'Robin stands gracefully in his fine red velvet clothes.',
      'Robin remembered the gentle manners his mother had taught him. In red velvet, he carried himself with the grace of a <b>courtier</b>. His companions looked fine too.',
      [t('I remember my mother’s lessons.')],
      'Robin did not forget the gentle manners his mother taught him, and he wore his fine red velvet tunic and breeches with the grace of a courtier.',
      'A close view of {ROBIN_TOURNEY} standing respectfully in the Queen’s private palace room, dressed in fine scarlet-red velvet tunic and breeches. His face is clean and uncovered now, his posture graceful. He holds his black hat with white feather at his side. No other people visible.', vocab=['courtier']),
    P('f', '136-137', 'kneeling-before-queen', 'Robin kneels before the seated Queen and presents himself.',
      'Robin knelt before Queen Eleanor. He had come with his chosen men, bearing her ring of amnesty, and promised to protect her honor.',
      [s('Here I am, Robin Hood, and my chosen men!', 'Robin Hood', w=47)],
      'Robin advanced, knelt down before her, and said: “Here I am, Robin Hood, I and my chosen men! At Your Majesty’s bidding I’ve come, bearing the ring of amnesty, which I will protect—as I would protect Your Majesty’s honor—with my life!”',
      'Exactly two visible people in the palace room: {ROBIN_TOURNEY} kneels on one knee on the left before seated {QUEEN} on the right. Robin holds one small gold finger ring carefully in his hand, and his black hat with white feather rests beside him. The Queen remains seated; their roles must not reverse. No golden arrow.', core=True),
    P('f', 137, 'welcome-lockesley', 'Queen Eleanor welcomes Robin with a gracious smile.',
      '“Thou art welcome, Lockesley,” said the Queen. Robin had arrived in good time.',
      [s('Thou art welcome, Lockesley.', 'Queen Eleanor', x=53, sx=75)],
      '“Thou art welcome, Lockesley,” said the Queen, smiling graciously. “Thou art come in good time.”',
      'Exactly two people in the palace room: seated {QUEEN} on the right smiles graciously at kneeling {ROBIN_TOURNEY} on the left. She opens one hand in welcome; Robin holds his black hat with white feather at his side.'),
    P('f', 137, 'kind-greetings', 'The Queen greets Robin’s companions kindly.',
      'Robin introduced his men one by one. Each knelt and received kind words. The Queen also welcomed Mistress Dale and invited her to stay with the palace ladies.',
      [s('Welcome to the palace.', 'Queen Eleanor', x=53, sx=75)],
      'Then Robin presented each of his men in turn, and each fell on his knee and was greeted with kind words. The Queen kissed Mistress Dale on the cheek and asked her to remain in the palace with her ladies while she was in the city.',
      'Exactly three people in a close view of the palace room: {ROBIN_TOURNEY} stands respectfully at left and introduces {JOHN}, who kneels before seated {QUEEN} at right. Little John now wears fresh Lincoln green and holds his black hat with white feather. This depicts one introduction from the sequence; the other companions are outside the crop.'),
    P('f', 137, 'wear-her-colors', 'The Queen explains that the archers should wear her colors and shoot for her.',
      'Wine, cake, and rich food were brought. The Queen explained the tournament at Finsbury Field: the men were to wear her colors and shoot for her.',
      [s('Wear my colors and shoot for me.', 'Queen Eleanor', x=53, sx=75)],
      'And as they ate and drank, the Queen told them about the tournament to be held at Finsbury Field, and of how she desired them to wear her colors and shoot for her.',
      'Exactly two people in the palace room: {QUEEN} speaks on the right to {ROBIN_TOURNEY} on the left across a small table with cake, covered serving dishes and plain cups. Robin listens respectfully. Do not invent the Queen’s tournament colors or add colored badges; the book has not named them yet.', core=True),
    P('f', 137, 'quiet-promise', 'Robin and his men promise to stay quiet and out of sight.',
      'Until the tournament, the Queen wanted them to stay quiet and out of sight. Robin and his men agreed to all her requests.',
      [s('We pledge ourselves to this.', 'Robin Hood')],
      'Meantime, she said, they were to stay quiet and out of sight. To all of this Robin and his men pledged themselves.',
      'Exactly six people in the palace room: seated {QUEEN} at right speaks quietly to standing {ROBIN_TOURNEY} and his four companions at left: ' + GREEN_FOUR + '. The five men listen and nod respectfully, holding their hats at their sides. No hiding, secret passage or later event is depicted.'),
    P('f', '137-139', 'stories-for-queen', 'Marian tells the wedding story and makes the Queen laugh.',
      'The visitors told their adventures. Marian told the story of the wedding at Plympton Church so humorously that the Queen laughed until tears came. The Queen wanted to tease the Bishop about it.',
      [s('That was a comical business for the Bishop!', 'Queen Eleanor', x=51, w=46, sx=75)],
      'Then Marian, who had heard of the wedding at Plympton Church, told the story so humorously that tears stood in the Queen’s eyes.',
      'Exactly two visible people in the palace room: {MARIAN} in her blue gown tells a lively story on the left, using an expressive open-hand gesture; seated {QUEEN} on the right laughs warmly. No flashback, Bishop, church or wedding figures appear in this scene.'),
    P('f', 139, 'allans-songs', 'Allan plays a harp while the Queen and her ladies listen.',
      'The Queen asked Allan to play. He bowed, took a harp, and sang sweet songs of the North Country. The Queen and her ladies listened silently until he finished.',
      [t('What lovely songs.', who='Queen Eleanor')],
      'Allan bowed low, took a harp that was brought to him, and strummed the strings and sang sweetly the songs of the North Country. And the Queen and all her ladies listened in silence till all the songs were ended.',
      'In the private palace room, {ALLAN}, now dressed in fresh Lincoln green rather than his usual scarlet, plays a small medieval harp at left; his black hat with white feather rests nearby. {QUEEN}, {MARIAN} in blue, and two ladies-in-waiting sit at right, listening quietly. Exactly five people. No written music or floating music symbols.', core=True),
]

AUTHORED = 'Meaning written for this comic from the Reader’s context.'
TGDEF = 'Teacher’s Guide, Vocabulary List 2 (Judy Gardner, 2003); word occurs in this Reader chapter. Meaning written for this comic.'
V = {
    'page': {'w': 'page', 'd': 'A youth who is being trained for knighthood by serving a knight.', 'src': 'Reader sidebar, p. 128.'},
    'parrying': {'w': 'parrying', 'd': 'Blocking an opponent’s attack with a weapon.', 'src': AUTHORED},
    'amnesty': {'w': 'amnesty', 'd': 'A pardon or forgiveness.', 'src': 'Reader sidebar, p. 130.'},
    'attire': {'w': 'attire', 'd': 'Clothing.', 'src': TGDEF},
    'tournament': {'w': 'tournament', 'd': 'A contest in skills such as archery. The book also calls it a tourney.', 'src': AUTHORED},
    'lieutenants': {'w': 'lieutenants', 'd': 'Leaders who help the person in command.', 'src': AUTHORED},
    'minstrel': {'w': 'minstrel', 'd': 'A singer and musician who entertains people.', 'src': AUTHORED},
    'warrant': {'w': 'warrant', 'd': 'An official document giving permission or authority.', 'src': AUTHORED},
    'audience': {'w': 'audience', 'd': 'A formal meeting with a ruler or other important person.', 'src': AUTHORED},
    'wager': {'w': 'wager', 'd': 'A bet about what will happen.', 'src': AUTHORED},
    'uncouth': {'w': 'uncouth', 'd': 'Rough or awkward in appearance or manners.', 'src': TGDEF},
    'gallant': {'w': 'gallant', 'd': 'Fine and noble in appearance and manner.', 'src': TGDEF},
    'courtier': {'w': 'courtier', 'd': 'A person who attends a royal court.', 'src': AUTHORED},
}

def Q(id, sec, q, o, a, why, ev):
    out = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec:
        out['sec'] = sec
    return out

mc = [
    Q('mc-1', 'a', 'Whom does the peaceful morning bring to Robin’s mind?',
      ['Marian, who once roamed these glades with him', 'The Bishop at a wedding', 'The Sheriff at his house', 'A beggar at a tavern'], 0,
      'The peaceful morning brought back the days when he roamed these glades with Marian (pp. 127–128).',
      'As he walked, the peacefulness of the morning brought back to his memory the early days, so long ago, when he had roamed these same glades with Marian.'),
    Q('mc-2', 'a', 'How does the page answer Robin’s complaint about shooting the King’s beasts?',
      ['By offering to pay the Sheriff', 'By claiming as much right to shoot them as the King himself', 'By begging to join the band', 'By promising to return to the palace'], 1,
      'The page claims as much right to shoot them as the King himself (p. 129).',
      '“I have as much right to shoot them as the King himself,” answered the page. “How dare you question me?”'),
    Q('mc-3', None, 'What does Robin hear that stirs his memories?',
      ['A horn from the cave', 'A song at the palace', 'The page’s voice', 'The King’s laughter'], 2,
      'The voice stirred Robin strongly and brought memories of the old days (p. 129).',
      'The voice stirred Robin strongly. It seemed to chime into his memories of the old days.'),
    Q('mc-4', 'b', 'Why does Robin allow his wrist to be pricked?',
      ['To win a wager', 'To prove his skill at the longbow', 'To take the Queen’s ring', 'To end the fight after seeing the page’s distress'], 3,
      'The book says he saw the page’s distress and allowed the prick to end the fight (p. 130).',
      'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the wrist.'),
    Q('mc-5', 'b', 'What name does the page give Robin?',
      ['Richard Partington', 'Allan-a-Dale', 'Will Stutely', 'King Henry'], 0,
      'The page says, “I am Richard Partington,” page to Queen Eleanor (p. 130).',
      '“I am Richard Partington, page to Her Majesty Queen Eleanor,” answered the lad with dignity, and again the sound of his voice troubled Robin sorely.'),
    Q('mc-6', None, 'What does the page use to wipe the sword?',
      ['A green tunic', 'A small lace handkerchief', 'A scarlet hat', 'A leather strap'], 1,
      'The lad was wiping his sword with a small lace handkerchief (p. 130).',
      'The lad considered his answer while wiping his sword with a small lace handkerchief.'),
    Q('mc-7', 'c', 'What finally makes Robin recognize Maid Marian?',
      ['The Queen’s gold ring', 'Her blue gown', 'The golden arrow won at the Sheriff’s tourney', 'Her place beside the Queen'], 2,
      'Robin recognizes the golden arrow from the Sheriff’s tourney (p. 131).',
      '“Ah! Now I know you! By the sight of that golden arrow won at the Sheriff’s tourney, you are none other than Maid Marian!”'),
    Q('mc-8', 'c', 'What does Queen Eleanor promise if Robin and four archers come to the tournament?',
      ['A cottage at Plympton', 'The Sheriff’s land', 'A new harp', 'Amnesty'], 3,
      'She promises amnesty if they come to London and shoot against King Henry’s picked men (p. 132).',
      'She promised him amnesty if he and four of his archers would come to London for the tournament the week following and shoot against King Henry’s picked men, of whom the King was very vain.'),
    Q('mc-9', None, 'What does the Queen send as a sign of her faith?',
      ['A gold ring from her finger', 'A silver horn', 'A red cloak', 'A golden arrow'], 0,
      'She sends a gold ring from her finger as a sign of her faith (p. 133).',
      'The Queen was right glad, and she sent this gold ring to you from off her finger as a sign of her faith.'),
    Q('mc-10', 'd', 'How does Robin first respond to the Queen’s ring?',
      ['He gives it to Much', 'He bows his head and kisses it loyally', 'He hides it in a tree', 'He asks the Sheriff to inspect it'], 1,
      'Robin takes the ring, bows his head, and kisses it loyally (p. 133).',
      'Then Robin took the ring, bowed his head, and kissed it loyally.'),
    Q('mc-11', 'd', 'Which four men does Robin choose for the journey?',
      ['Much, Stout Will, Lester, and John', 'The Sheriff, the Bishop, the King, and a page', 'Little John, Will Stutely, Will Scarlet, and Allan-a-Dale', 'Friar Tuck, the beggar, Guy, and Much'], 2,
      'Robin chooses Little John, Will Stutely, Will Scarlet, and Allan-a-Dale (p. 134).',
      'Therefore, I choose Little John and Will Stutely, my two lieutenants; Will Scarlet, my cousin, and Allan-a-Dale, my minstrel.'),
    Q('mc-12', None, 'How are Robin and his men dressed when they set out?',
      ['Robin in blue silk and his men in yellow robes', 'All in ragged brown cloaks', 'All in armor', 'Robin in scarlet red and his men in Lincoln green'], 3,
      'Robin dresses in scarlet red and his men in Lincoln green, with black hats and white feathers (p. 134).',
      'The next morning, as fine a summer’s day as ever you want to see, Robin Hood had clothed his men in Lincoln green and himself in scarlet red, with black hats and white feathers for each head.'),
    Q('mc-13', 'e', 'Where has King Henry gone to see his picked men?',
      ['Finsbury Field', 'Plympton Church', 'Sherwood Forest', 'Nottingham market'], 0,
      'The King has gone to Finsbury Field, where the tourney will be held (p. 135).',
      'Now, the King had gone that day to Finsbury Field, where the tourney was to be held, in order to see some of his picked men, whom he expected to win against all comers.'),
    Q('mc-14', 'e', 'Why had the Queen expected the men to look uncouth?',
      ['They had sent her a rude message', 'Because of their wild life in the forest', 'They had refused her invitation', 'They had lost all their clothing'], 1,
      'She expected them to look uncouth because of their wild life in the forest (p. 136).',
      'The Queen had expected the men to be uncouth in appearance because of their wild life in the forest, but she was delightfully disappointed.'),
    Q('mc-15', None, 'From whom had Robin learned gentle manners?',
      ['The Sheriff', 'The Bishop', 'His mother', 'The beggar'], 2,
      'Robin did not forget the gentle manners his mother taught him (p. 136).',
      'Robin did not forget the gentle manners his mother taught him, and he wore his fine red velvet tunic and breeches with the grace of a courtier.'),
    Q('mc-16', 'f', 'What does the Queen want the archers to wear and do?',
      ['Wear the Sheriff’s hats and guard his house', 'Wear armor and fight the Bishop', 'Wear page clothes and carry messages', 'Wear her colors and shoot for her'], 3,
      'She wants them to wear her colors and shoot for her at Finsbury Field (p. 137).',
      'And as they ate and drank, the Queen told them about the tournament to be held at Finsbury Field, and of how she desired them to wear her colors and shoot for her.'),
    Q('mc-17', 'f', 'What should the men do before the tournament?',
      ['Stay quiet and out of sight', 'Announce themselves to the Sheriff', 'Challenge the King in the street', 'Return to Sherwood that evening'], 0,
      'The Queen said they were to stay quiet and out of sight (p. 137).',
      'Meantime, she said, they were to stay quiet and out of sight.'),
    Q('mc-18', None, 'What does Allan do at the end of the chapter?',
      ['He leads the band back to the cave', 'He plays a harp and sings songs of the North Country', 'He wins the tournament', 'He gives the Queen a golden arrow'], 1,
      'Allan plays a harp and sings sweet songs of the North Country (p. 139).',
      'Allan bowed low, took a harp that was brought to him, and strummed the strings and sang sweetly the songs of the North Country.'),
]

def F(id, sec, statement, answer, why, evidence):
    item = dict(id=id, evidence=evidence)
    if sec:
        item['sec'] = sec
    return [statement, answer, why, item]

tf = [
    F('tf-1', 'a', 'Robin stains his face and puts on a sorry-looking cloak before hunting.', True,
      'True. He stains his face and puts on a sorry-looking cloak (p. 127).',
      'he stained his face and put on a sorry-looking cloak before he set out.'),
    F('tf-2', None, 'Robin recognizes Marian as soon as he sees the page.', False,
      'Fib. He recognizes Marian when he sees the golden arrow from the Sheriff’s tourney (p. 131).',
      '“Ah! Now I know you! By the sight of that golden arrow won at the Sheriff’s tourney, you are none other than Maid Marian!”'),
    F('tf-3', 'b', 'The page says the name is Richard Partington.', True,
      'True. The page gives the name Richard Partington and says he serves Queen Eleanor (p. 130).',
      '“I am Richard Partington, page to Her Majesty Queen Eleanor,” answered the lad with dignity, and again the sound of his voice troubled Robin sorely.'),
    F('tf-4', 'c', 'Marian binds Robin’s wrist with a little handkerchief.', True,
      'True. She binds it with a little handkerchief (p. 131).',
      'She bound it with a little handkerchief and said: “Now it will get well!” and Robin never felt better in all his life.'),
    F('tf-5', None, 'The gold ring comes from the Sheriff.', False,
      'Fib. The Queen sends the gold ring from her own finger (p. 133).',
      'The Queen was right glad, and she sent this gold ring to you from off her finger as a sign of her faith.'),
    F('tf-6', 'd', 'Mistress Dale joins the journey with her husband.', True,
      'True. She may go with her husband and keep the Queen’s page company (p. 134).',
      'Mistress Dale, also, can go with her husband and be company for the Queen’s page.'),
    F('tf-7', None, 'Robin wears Lincoln green and his men wear scarlet red on the journey.', False,
      'Fib. Robin wears scarlet red and his men wear Lincoln green (p. 134).',
      'The next morning, as fine a summer’s day as ever you want to see, Robin Hood had clothed his men in Lincoln green and himself in scarlet red, with black hats and white feathers for each head.'),
    F('tf-8', 'e', 'Marian is dressed as a lady-in-waiting when she reports to the Queen.', True,
      'True. She is dressed again as a lady-in-waiting (p. 135).',
      'Today the Queen sat in her private room, chatting pleasantly with her ladies, when in came Mistress Marian Fitzwalter, dressed again as a lady-in-waiting.'),
    F('tf-9', None, 'The Queen is disappointed because Robin’s party has poor manners.', False,
      'Fib. She is delighted by their appearance, and Robin did not forget his gentle manners (p. 136).',
      'The Queen had expected the men to be uncouth in appearance because of their wild life in the forest, but she was delightfully disappointed.'),
    F('tf-10', 'f', 'The Queen and her ladies listen in silence until Allan’s songs end.', True,
      'True. They listen in silence until all the songs have ended (p. 139).',
      'And the Queen and all her ladies listened in silence till all the songs were ended.'),
]

order = {'title': 'Put it in order', 'prompt': 'Follow the meeting in Sherwood and the welcome in London.', 'steps': [
    {'id': 'o1', 'text': 'Robin sets out in a stained face and a sorry-looking cloak.',
     'evidence': 'he stained his face and put on a sorry-looking cloak before he set out.'},
    {'id': 'o2', 'text': 'The page gives the name Richard Partington.', 'after': 'o1',
     'evidence': '“I am Richard Partington, page to Her Majesty Queen Eleanor,” answered the lad with dignity, and again the sound of his voice troubled Robin sorely.'},
    {'id': 'o3', 'text': 'The golden arrow reveals Maid Marian to Robin.', 'after': 'o2',
     'evidence': '“Ah! Now I know you! By the sight of that golden arrow won at the Sheriff’s tourney, you are none other than Maid Marian!”'},
    {'id': 'o4', 'text': 'Robin kisses the Queen’s ring.', 'after': 'o3',
     'evidence': 'Then Robin took the ring, bowed his head, and kissed it loyally.'},
    {'id': 'o5', 'text': 'The party of seven sets forth.', 'after': 'o4',
     'evidence': 'Thus the party of seven set forth, accompanied to the edge of the wood by the whole band, who gave them a merry parting.'},
    {'id': 'o6', 'text': 'Robin kneels before the Queen.', 'after': 'o5',
     'evidence': 'Robin advanced, knelt down before her, and said:'},
    {'id': 'o7', 'text': 'Allan plays a harp and sings.', 'after': 'o6',
     'evidence': 'Allan bowed low, took a harp that was brought to him, and strummed the strings and sang sweetly the songs of the North Country.'},
]}

cause = [
    {'id': 'c1', 'cause': 'The morning was peaceful.', 'effect': 'Robin remembered roaming the glades with Marian.',
     'evidence': 'As he walked, the peacefulness of the morning brought back to his memory the early days, so long ago, when he had roamed these same glades with Marian.'},
    {'id': 'c2', 'cause': 'Robin saw the page’s distress.', 'effect': 'He allowed a slight prick on his wrist to end the fight.',
     'evidence': 'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the wrist.'},
    {'id': 'c3', 'cause': 'The King boasted so much of his men.', 'effect': 'The Queen secretly resolved to win a wager from him.',
     'evidence': 'So much had he boasted of these men that the Queen secretly resolved to win a wager from him.'},
]

bookQuotes = [
    {'id': 'quote-marian', 'quote': 'I clean forgot that I really did bring you a message from Queen Eleanor!', 'who': 'Maid Marian',
     'options': ['Maid Marian', 'Robin Hood', 'Queen Eleanor', 'Allan-a-Dale'], 'pg': 132,
     'attribution': '“And I am a sorry page,” replied Marian. “I clean forgot that I really did bring you a message from Queen Eleanor!”'},
    {'id': 'quote-robin', 'quote': 'By this token I will go to London', 'who': 'Robin Hood',
     'options': ['Maid Marian', 'Robin Hood', 'Queen Eleanor', 'Allan-a-Dale'], 'pg': 133,
     'attribution': 'Then Robin took the ring, bowed his head, and kissed it loyally. “By this token I will go to London,” said he,'},
    {'id': 'quote-queen', 'quote': 'Thou art welcome, Lockesley', 'who': 'Queen Eleanor',
     'options': ['Maid Marian', 'Robin Hood', 'Queen Eleanor', 'Allan-a-Dale'], 'pg': 137,
     'attribution': '“Thou art welcome, Lockesley,” said the Queen, smiling graciously.'},
]

deep = [
    {'id': 'deep-why', 'level': 'why', 'q': 'Why does Robin allow the page to prick his wrist instead of using his greater strength?',
     'premises': [{'text': 'Robin contented himself with parrying and would not use his superior strength upon the lad.', 'pg': 129},
                  {'text': 'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the wrist.', 'pg': 130}],
     'starter': 'The book says Robin allows the prick because...',
     'look': [{'point': 'You used the page’s exhaustion and distress as evidence.', 'pg': '129-130'},
              {'point': 'You named the reason the book gives: to end the fight.', 'pg': 130}],
     'talk': 'What might holding back his strength show about Robin? Keep your idea separate from the reason the book states.'},
    {'id': 'deep-compare', 'level': 'compare', 'q': 'The Queen expects to see a group of rough, crude men when Robin and his companions are brought before her. Why is this? What assumptions is she making, and why do you think she makes them?',
     'source': 'Teacher’s Guide, Chapter 11, Questions for Further Discussion 2; question copied word for word.',
     'premises': [{'text': 'The Queen expected the men to be uncouth in appearance because of their wild life in the forest.', 'pg': 136},
                  {'text': 'Robin did not forget the gentle manners his mother taught him and wore his red velvet clothes with the grace of a courtier.', 'pg': 136}],
     'starter': 'The Queen expects... But when the men arrive, she sees...',
     'look': [{'point': 'You compared the Queen’s expectation with the party’s appearance and manners.', 'pg': 136},
              {'point': 'You explained her assumption about people who live in the forest, using the book.', 'pg': 136}],
     'talk': 'Why might where a person lives tell us little about that person’s manners?'},
    {'id': 'deep-whatif', 'level': 'whatif', 'q': 'If Robin Hood and his men beat the King’s men in the tournament, what do you think might happen?',
     'source': 'Teacher’s Guide, Chapter 11, Questions for Further Discussion 3; question copied word for word.',
     'premises': [{'text': 'The King expected his picked men to win against all comers.', 'pg': 135},
                  {'text': 'The Queen secretly resolved to win a wager from him.', 'pg': 135},
                  {'text': 'The Queen wanted Robin and his men to wear her colors and shoot for her.', 'pg': 137}],
     'starter': 'If Robin’s men win, the King might... and the Queen might...',
     'look': [{'point': 'You used the King’s confidence to explain how he might react.', 'pg': 135},
              {'point': 'You used the Queen’s wager to explain how she might react. This is a prediction.', 'pg': '135-137'}],
     'talk': 'What could happen that would surprise both the King and the Queen?'},
    {'id': 'deep-judge', 'level': 'judge', 'q': 'Was the Queen fair to expect the men to look uncouth because they lived in the forest? Use two facts from the chapter.',
     'premises': [{'text': 'The Queen expected the men to look uncouth because of their wild life in the forest.', 'pg': 136},
                  {'text': 'Robin had learned gentle manners from his mother and knelt before the Queen.', 'pg': 136}],
     'starter': 'I think the Queen’s expectation was fair / unfair because...',
     'look': [{'point': 'You gave an opinion and supported it with two facts.', 'pg': 136},
              {'point': 'You considered both her expectation and how the visitors actually behaved. Either view can be supported.', 'pg': '136-137'}],
     'talk': 'How does the Queen respond when the visitors surprise her?'},
    {'id': 'deep-loyalty', 'level': 'judge', 'q': 'Robin mocks, tricks, and steals from the Sheriff, but he kisses the Queen’s ring and swears loyalty to her. Why do you think this is?',
     'source': 'Teacher’s Guide, Chapter 11, Questions for Further Discussion 1; question copied word for word.',
     'premises': [{'text': 'The Queen promised Robin amnesty if he and four archers came to London.', 'pg': 132},
                  {'text': 'She sent her ring as a sign of her faith, and Robin kissed it loyally.', 'pg': 133},
                  {'text': 'Robin knelt before the Queen and promised to protect her honor.', 'pg': '136-137'}],
     'starter': 'I think Robin treats the Queen this way because...',
     'look': [{'point': 'You used her promise of amnesty and her ring as evidence for your view.', 'pg': '132-133'},
              {'point': 'You explained an idea about Robin’s loyalty. The book shows his actions but does not directly explain this contrast.', 'pg': '133-137'}],
     'talk': 'Can a person respect one ruler’s actions while opposing another official’s actions?'},
]

fill = {'title': 'Fill in the blanks',
        'intro': 'Tap a word in the bank, then its blank. Use the exact word from the Reader. One word in each bank will not be used.',
        'banks': [
    {'id': 'meeting', 'title': 'The meeting in Sherwood', 'note': 'Each sentence comes from the Reader.', 'extra': ['crown'], 'items': [
        {'id': 'fill-bow', 'src': 'book', 'pg': 128, 'a': ['bow'], 's': 'Presently a stag entered the glade in full view, grazing peacefully, and instantly Robin’s ___ was drawn.'},
        {'id': 'fill-wrist', 'src': 'book', 'pg': 130, 'a': ['wrist'], 's': 'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the ___.'},
        {'id': 'fill-handkerchief', 'src': 'book', 'pg': 130, 'a': ['handkerchief'], 's': 'The lad considered his answer while wiping his sword with a small lace ___.'},
        {'id': 'fill-attire', 'src': 'book', 'pg': 131, 'a': ['attire'], 's': 'Robin, with a man’s slow understanding, at last saw that it was because of her boy’s ___.'},
        {'id': 'fill-ring', 'src': 'book', 'pg': 133, 'a': ['ring'], 's': 'Then Robin took the ___, bowed his head, and kissed it loyally.'},
    ]},
    {'id': 'palace', 'title': 'The visit to London', 'note': 'Each sentence comes from the Reader.', 'extra': ['silver'], 'items': [
        {'id': 'fill-road', 'src': 'book', 'pg': 134, 'a': ['road'], 's': 'They proceeded boldly along the King’s high ___ and met no trouble.'},
        {'id': 'fill-wager', 'src': 'book', 'pg': 135, 'a': ['wager'], 's': 'So much had he boasted of these men that the Queen secretly resolved to win a ___ from him.'},
        {'id': 'fill-uncouth', 'src': 'book', 'pg': 136, 'a': ['uncouth'], 's': 'The Queen had expected the men to be ___ in appearance because of their wild life in the forest, but she was delightfully disappointed.'},
        {'id': 'fill-gallant', 'src': 'book', 'pg': 136, 'a': ['gallant'], 's': 'To tell the truth, the yeomen made a brave sight, and in all the court no more ___ men could be found.'},
        {'id': 'fill-silence', 'src': 'book', 'pg': 139, 'a': ['silence'], 's': 'And the Queen and all her ladies listened in ___ till all the songs were ended.'},
    ]},
]}

def QQ(id, tgq, q, model, look, core=False, note=None):
    out = dict(id=id, tgq=tgq, q=q, model=model, modelSrc='sample', look=[dict(point=p, pg=g) for p, g in look])
    if core:
        out['core'] = True
    if note:
        out['note'] = note
    return out

qa = {'title': 'Answer in your own words',
      'intro': 'These nine questions come word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide gives no answers, so the sample answers were written for this comic. Its three Questions for Further Discussion appear word for word in Think deep. Write your answer, then compare it with the book facts.',
      'items': [
    QQ('qa-1', 1, 'What is Robin Hood thinking about as he walks along in the woods?',
       'The peaceful morning brought back Robin’s memory of the early days when he roamed the glades with Marian. He thought of her often, wishing he could hear her laugh and see her eyes light up. Would he ever see her again?',
       [('He thought of roaming these glades with Marian', '127-128'), ('He thought about whether he would ever see her again', 128)]),
    QQ('qa-2', 2, 'How does the page react when Robin scolds him for shooting the stag?',
       'The page answered boldly that he had as much right to shoot the King’s beasts as the King himself. He answered, “How dare you question me?” and returned Robin’s glance, straight and unafraid.',
       [('The page said he had as much right to shoot them as the King', 129), ('The page questioned Robin boldly and looked straight and unafraid', 129)]),
    QQ('qa-3', 3, 'Describe the fight between Robin and the page. Why does Robin allow himself to be wounded?',
       'The page fought fiercely and knew many tricks at fencing. Robin contented himself with parrying and would not use his superior strength. After a quarter of an hour, the page was exhausted. Robin saw the distress and allowed a slight prick on his wrist to end the fight.',
       [('The page fought fiercely; Robin parried and would not use his superior strength', 129), ('The page was exhausted after a quarter of an hour', '129-130'), ('The stated reason for the slight prick is to end the fight', 130)], core=True,
       note='The Reader explicitly says Robin does this to end the fight. Any further thought about his kindness is an interpretation, not an additional stated motive.'),
    QQ('qa-4', 4, 'What hints were there that the page was really Maid Marian in disguise?',
       'The page’s voice stirred Robin’s memories of the old days. Wiping the sword with a small lace handkerchief brought another dim memory. Finally, Robin saw the golden arrow won at the Sheriff’s tourney and recognized Maid Marian.',
       [('The voice stirred memories', '129-130'), ('The lace handkerchief brought a dim memory', 130), ('Robin saw the golden arrow and recognized Marian', 131)], core=True),
    QQ('qa-5', 5, 'What message for Robin does she bring?',
       'Queen Eleanor wants to see Robin’s skill at the longbow. She promises him amnesty if he and four of his archers come to London for the following week’s tournament and shoot against King Henry’s picked men. She sends a gold ring from her own finger as a sign of faith.',
       [('The Queen wants to see Robin’s archery', 132), ('She promised amnesty for Robin and four archers to come to the tournament', 132), ('Her gold ring is a sign of her faith', 133)], core=True),
    QQ('qa-6', 6, 'How does Robin react when Marian shows him the Queen’s ring?',
       'Robin took the ring, bowed his head, and kissed it loyally. He promised to go to London and said his hand could be cut off before he would part with the Queen’s ring.',
       [('He bows his head and kisses the ring loyally', 133), ('He promises to go to London and protect the ring', 133)]),
    QQ('qa-7', 7, 'Whom does Robin Hood pick to go with him to the Queen’s tournament?',
       'He chooses Little John and Will Stutely, his two lieutenants; Will Scarlet, his cousin; and Allan-a-Dale, his minstrel. Mistress Dale could also go with her husband to keep Marian company. With Robin and Marian, that makes the party of seven.',
       [('The four chosen archers are Little John, Will Stutely, Will Scarlet, and Allan-a-Dale', 134), ('Mistress Dale also joins her husband and Marian', 134)]),
    QQ('qa-8', 8, 'When Robin and his men are brought before the Queen, what surprises her?',
       'She expected them to look uncouth because of their wild life in the forest. Instead, they made a brave, gallant sight. Robin wore fine red velvet and did not forget the gentle manners his mother taught him, and his companions also looked fine.',
       [('She expected rough-looking men because of their forest life', 136), ('She saw a fine group with gallant appearance and gentle manners', 136)]),
    QQ('qa-9', 9, 'What does the Queen ask the men to do?',
       'She desired them to wear her colors and shoot for her at the tournament at Finsbury Field. Until then, they were to stay quiet and out of sight. Robin and his men pledged themselves to all of this.',
       [('They should wear her colors and shoot for her', 137), ('Until then they should stay quiet and out of sight', 137)], core=True),
]}

QAE = {
    'qa-1': [[127, 'As he walked, the peacefulness of the morning brought back to his memory the early days, so long ago, when he had roamed these same glades with Marian.'],
             [128, 'Marian, too—would he ever see her again?'],
             [128, 'He had thought of her very often lately, wishing he could hear her musical laugh and see her eyes light up at his coming.']],
    'qa-2': [[129, '“I have as much right to shoot them as the King himself,” answered the page. “How dare you question me?”'],
             [129, 'He looked at the page sharply, and the page returned the glance, straight and unafraid.']],
    'qa-3': [[129, 'The page thereupon engaged him quite fiercely, and Robin found that the boy knew many tricks at fencing.'],
             [129, 'Nonetheless, Robin contented himself with parrying and would not use his superior strength upon the lad.'],
             [129, 'So the fight lasted for a quarter of an hour, at the end of which time the page was exhausted, and hot blood flushed his cheeks.'],
             [130, 'The outlaw saw his distress, and to end the fight allowed himself to be pricked slightly on the wrist.']],
    'qa-4': [[129, 'The voice stirred Robin strongly. It seemed to chime into his memories of the old days.'],
             [130, 'The lad considered his answer while wiping his sword with a small lace handkerchief. The action brought a dim, confused memory to Robin.'],
             [131, '“Ah! Now I know you! By the sight of that golden arrow won at the Sheriff’s tourney, you are none other than Maid Marian!”']],
    'qa-5': [[132, 'And the Queen had said: “I wish that I could see this bold yeoman and his skill at the longbow.”'],
             [132, 'She promised him amnesty if he and four of his archers would come to London for the tournament the week following and shoot against King Henry’s picked men, of whom the King was very vain.'],
             [133, 'The Queen was right glad, and she sent this gold ring to you from off her finger as a sign of her faith.']],
    'qa-6': [[133, 'Then Robin took the ring, bowed his head, and kissed it loyally.'],
             [133, '“By this token I will go to London,” said he, “and, before I part with the Queen’s ring, may the hand that bears it be cut off at the wrist!”']],
    'qa-7': [[134, 'Therefore, I choose Little John and Will Stutely, my two lieutenants; Will Scarlet, my cousin, and Allan-a-Dale, my minstrel.'],
             [134, 'Mistress Dale, also, can go with her husband and be company for the Queen’s page.'],
             [134, 'Thus the party of seven set forth, accompanied to the edge of the wood by the whole band, who gave them a merry parting.']],
    'qa-8': [[136, 'The Queen had expected the men to be uncouth in appearance because of their wild life in the forest, but she was delightfully disappointed.'],
             [136, 'To tell the truth, the yeomen made a brave sight, and in all the court no more gallant men could be found.'],
             [136, 'Robin did not forget the gentle manners his mother taught him, and he wore his fine red velvet tunic and breeches with the grace of a courtier.']],
    'qa-9': [[137, 'And as they ate and drank, the Queen told them about the tournament to be held at Finsbury Field, and of how she desired them to wear her colors and shoot for her.'],
             [137, 'Meantime, she said, they were to stay quiet and out of sight.'],
             [137, 'To all of this Robin and his men pledged themselves.']],
}

KEYS = {
    'source': 'Teacher’s Guide to the Core Classics Edition of Robin Hood (Judy Gardner, 2003), Chapter 11 study questions and Vocabulary List 2 (PDF p. 46). The verified words attire, uncouth, and gallant occur in this chapter. Definitions are authored. No official exercise is used, so no official exercise answer is scored; all fill-ins use exact Reader sentences. The guide supplies no study-question answers. All Q&A models are labeled samples; Boss and Fact-or-Fib items are practice backed by Reader evidence. Vocabulary List 2 official key is present in tg.txt (PDF p. 60) but is not used to infer other answers.',
    'answers': {},
    'vocab': ['attire', 'uncouth', 'gallant'],
}
EXCEPTIONS = '''# Each authored definition is supported by the named Reader context; no factual evidence is waived.
vocab|parrying|Child-level definition written for this comic; Reader p. 129 says Robin parries rather than using his greater strength.
vocab|attire|TG List 2 word and Reader p. 131 boy’s attire; clothing is the context-appropriate meaning, authored for this comic.
vocab|tournament|Child-level definition; Reader p. 132 describes archers shooting against King Henry’s picked men and p. 135 calls it a tourney.
vocab|lieutenants|Child-level definition; Reader p. 134 names Little John and Will Stutely as Robin’s two lieutenants.
vocab|minstrel|Child-level definition; Reader p. 134 calls Allan Robin’s minstrel and p. 139 shows him playing and singing.
vocab|warrant|Child-level definition; Reader p. 134 says the Queen’s warrant and ring answer for the travelers at London’s gates.
vocab|audience|Child-level definition of the formal meeting sense; Reader pp. 134–135 says they await an audience with the Queen.
vocab|wager|Child-level definition; Reader p. 135 says the Queen resolves to win a wager from the King.
vocab|uncouth|TG List 2 word; Reader p. 136 contrasts the Queen’s expectation from forest life with the visitors’ fine appearance and manners. Definition authored for this comic.
vocab|gallant|TG List 2 word; Reader p. 136 describes the visitors as gallant and immediately describes Robin’s gentle manners. Definition authored for this comic.
vocab|courtier|Child-level definition; Reader p. 136 describes Robin’s grace in the Queen’s court.
neg|mc-7|The evidence’s “none other than Maid Marian” confirms her identity; it does not negate the golden arrow that proves it.
neg|mc-15|The evidence says Robin did not forget his mother’s manners; the positive answer names the teacher of those manners.
neg|tf-4|The evidence’s “never felt better” describes Robin’s happiness; it does not negate Marian’s bandage.
'''

data = {
    'meta': {'standard': 2, 'pages': '127 to 139'},
    'sections': sections, 'panels': panels, 'vocab': V, 'cards': list(V), 'matchWords': True,
    'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 11?', 'items': mc},
    'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Choose fact or fib, then check the book’s evidence.', 'items': tf},
    'order': order, 'cause': cause, 'comicSays': {'panels': [7, 11, 18, 21, 25, 37, 39], 'alias': {'The page': 'Maid Marian'}},
    'bookQuotes': bookQuotes, 'deep': deep, 'fill': fill, 'qa': qa,
    'badge': {'name': 'Disguise Detective'},
}

layout_path = HERE / 'layout-fixes.json'
if layout_path.exists():
    layout = json.loads(layout_path.read_text())
    for panel in data['panels']:
        for index, placement in layout.get(Path(panel['img']).stem, {}).items():
            assert set(placement) <= {'x', 'y', 'w', 'sx', 'notail'}
            panel['bubbles'][int(index)].update(placement)

CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
(HERE / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in SCENES))
(HERE / 'qa-evidence.json').write_text(json.dumps(QAE, ensure_ascii=False, indent=1) + '\n')
(HERE / 'keys.json').write_text(json.dumps(KEYS, ensure_ascii=False, indent=1) + '\n')
(HERE / 'align-exceptions.txt').write_text(EXCEPTIONS)
counts = Counter(p['sec'] for p in panels)
plan = '# Chapter 11 panel plan\n\nHow Robin Hood Came Before Queen Eleanor; printed pp. 127–139 (PDF pp. 141–153).\n\n'
plan += '| Section | Panels | Count | Reader pages |\n|---|---|---|---|\n'
for sec, title in sections.items():
    group = [p for p in panels if p['sec'] == sec]
    plan += f'| {title} | {group[0]["n"]}–{group[-1]["n"]} | {len(group)} | {group[0]["pg"]} to {group[-1]["pg"]} |\n'
plan += f'\nTotal: **{len(panels)} panels**; **{sum(bool(p.get("core")) for p in panels)} Quick-path panels**. '
plan += '18 Boss questions, 10 Fact-or-Fib items, 10 exact Reader fill-ins, all nine TG study questions (four core), all three TG further-discussion questions within five Think deep questions. Three checkpoint questions per section.\n\n'
plan += 'Picture continuity: Robin stays in his stained-face/ragged-cloak disguise through recognition; Marian is the same person in page clothes, not a separate boy. The golden arrow reveals Marian; the gold ring is the Queen’s separate token. Robin wears scarlet for London; his four men wear green, all five with black hats and white feathers. Marian changes back into a lady-in-waiting’s gown at the palace. Injuries and the dead stag stay out of pictures. The final picture teaches the full chapter ending: Allan’s songs on printed p. 139.\n\n'
plan += 'Only the parent may generate pictures, after content review passes. No image generated or accepted by this author.\n'
(HERE / 'PANEL-PLAN.md').write_text(plan)
print(f'Wrote Ch11: {len(panels)} panels, {sum(bool(p.get("core")) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fact-or-Fib, 10 fill-ins, {len(qa["items"])} Q&A, {len(deep)} deep; sections {dict(counts)}.')
