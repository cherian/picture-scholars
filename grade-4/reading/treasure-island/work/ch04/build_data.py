#!/usr/bin/env python3
"""Author Treasure Island Chapter 4 from this lane's verified Reader and guide."""
import os
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch04-sea-chest'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. '
        'No animals, vessels, buildings, village, town or distant houses unless this scene names them. '
        'One continuous full-bleed illustration painted to every edge; the upper area is quiet continuation of this same setting. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, inset panel, margin or blank band. '
        'Keep every face and the main action below the upper 30 percent. No blood, exposed wounds, decomposing remains, cruel contact or supernatural figures.')
sections = {
    'a': 'Seeking help in the hamlet',
    'b': 'Back at the inn',
    'c': 'Inside the sea chest',
    'd': 'Sounds of danger',
    'e': 'Escape by moonlight',
}
# sec, printed page, slug, caption, verbatim Reader quotation, scene, speaker, bubble, alt
rows = [
('a', 23, 'dangerous-position',
 'Jim tells his mother what he knows. They realize they are in danger.',
 'I lost no time telling my mother all that I knew, and we saw ourselves in a dangerous position.',
 '{JIM} stands beside {MRS_HAWKINS} in a quiet corner of {ADMIRAL_BENBOW}, speaking urgently while she listens. Exactly these two living people. Keep the parlor floor and the captain outside the crop.',
 'Jim', 'Mother needs to know everything.', 'Jim tells his mother about the danger.'),
('a', 23, 'stay-together',
 'Riding for the doctor would leave Jim’s mother alone. Jim will not leave her unprotected.',
 'The captain’s order to ride for Dr. Livesey would have left my mother alone and unprotected, which was not to be thought of.',
 '{JIM} and {MRS_HAWKINS} stand together near the closed front door inside {ADMIRAL_BENBOW}, worried and deciding what to do. Exactly these two people. No doctor, horse, imagined attack or captain visible.',
 'Jim', 'I cannot leave her alone.', 'Jim stays close to his mother at the inn.'),
('a', '23-24', 'frosty-fog',
 'They run out into the frosty fog to seek help in the neighboring hamlet, a small village.',
 'We decided to seek help in the neighboring hamlet and ran out at once in the frosty fog.',
 '{JIM} and {MRS_HAWKINS} run together along a rural road through frosty evening fog. Exactly two people; no buildings visible in this close road scene. They carry no candle or chest.',
 'Jim', 'We must find help.', 'Jim and his mother hurry along the road in fog.'),
('a', 24, 'listening-on-road',
 'On the road they stop and hold each other. They listen, but hear only water rippling.',
 'On the road we sometimes stopped to hold onto each other and listen, but there was nothing but the wash of ripples.',
 '{JIM} and {MRS_HAWKINS} have stopped on the empty foggy coastal road, holding onto each other and listening. A small stretch of rippling water is visible low beside the road. Exactly two people, no pursuer or boats.',
 'Jim', 'Only the wash of ripples.', 'Jim and his mother stop to listen beside rippling water.'),
('a', 24, 'flints-name',
 'The name of Captain Flint frightens the villagers. Some think strangers on the road are smugglers.',
 'The name of Captain Flint carried a great weight of terror. Some of the men saw several strangers on the road, and taking them to be smugglers, had bolted away.',
 '{JIM} and {MRS_HAWKINS} listen to exactly two unnamed adult village men in plain eighteenth-century clothing at a simple hamlet doorway after dark. The men look afraid as they speak. These two men are a cropped part of the villagers, not an asserted total. No strangers, smugglers, Captain Flint, ship or flashback appears.',
 'Jim', 'Even Flint’s name frightened them.', 'Two worried villagers speak to Jim and his mother.'),
('a', 24, 'no-defenders',
 'Several villagers will ride to Dr. Livesey’s. None will return to defend the inn.',
 'While several were willing enough to ride to Dr. Livesey’s, not one would help defend the inn.',
 '{MRS_HAWKINS} and {JIM} face exactly two reluctant adult village men in plain country clothing at the same modest hamlet doorway after dark. One man gently holds up an empty palm in refusal. This is a cropped group, no horse or doctor shown.',
 'Jim', 'No one would defend the inn.', 'Villagers refuse to return to the inn with Jim and his mother.'),
('a', 24, 'mothers-resolve',
 'Jim’s mother will not lose money owed to her fatherless son. She declares that they will go back.',
 'She would not, she declared, lose money that belonged to her fatherless boy. “Back we will go, and small thanks to you chicken-hearted men.”',
 '{MRS_HAWKINS} stands firmly beside {JIM}, speaking to exactly two worried village men at the modest hamlet doorway after dark. Exactly these four people; no argument by touch, horse, money or weapon displayed.',
 'Jim’s mother', 'We will go back for what is owed.', 'Jim’s mother firmly announces her decision to return.'),
('b', '24-25', 'limited-help',
 'The villagers give Jim a loaded pistol and promise saddled horses if he and his mother are pursued.',
 'All they would do was give me a loaded pistol, in case we were attacked, and to promise to have horses saddled, in case we were pursued on our return.',
 'A close view at the hamlet doorway: {JIM} receives one old eighteenth-century flintlock pistol held low, muzzle pointed at bare ground away from everyone, from one unnamed adult villager. {MRS_HAWKINS} stands beside Jim. Exactly three people; no shooting, threat, ammunition detail or horses shown. This is a story event, not a demonstration of handling a firearm.',
 'Jim', 'They gave only limited help.', 'A villager gives Jim a pistol while his mother stands nearby.'),
('b', 25, 'lad-rides',
 'One lad rides to the doctor’s for help.',
 'One lad rode to the doctor’s for help.',
 'One unnamed village lad in plain eighteenth-century country clothing rides one horse along a quiet rural road after dark. Only this one rider and horse appear. No doctor, Jim, inn or other buildings visible.',
 'Jim', 'One lad went for the doctor.', 'A village lad rides away for the doctor.'),
('b', 25, 'rising-moon',
 'The rising full moon makes them hurry. Soon the road will be bright.',
 'A full moon was rising and this increased our haste, for soon it would be as bright as day.',
 '{JIM} and {MRS_HAWKINS} hurry beside roadside hedges under a rising full moon. Exactly these two people. Frosty fog is thinning enough to show the moon. No weapon visible, no horse, house, inn, pursuer or other figure.',
 'Jim', 'Soon the moon will light the road.', 'Jim and his mother hurry under a rising full moon.'),
('b', 25, 'candle-in-parlor',
 'Back inside, Jim bolts the door. His mother gets a candle, and they enter the parlor holding hands.',
 'I slipped the bolt, and we stood in the dark, alone in the house with the captain’s body. My mother got a candle, and holding hands, we went into the parlor.',
 '{MRS_HAWKINS} holds one candle in one hand and {JIM}’s hand in the other as they enter the dim parlor of {ADMIRAL_BENBOW}. Exactly these two living people visible. The dead captain lies beyond the edge of the close crop, entirely unseen. No extra candle, writing or weapon visible.',
 'Jim', 'We entered the parlor together.', 'Jim and his mother enter the dim parlor by candlelight.'),
('b', 25, 'round-black-paper',
 'Near the captain’s hand, Jim finds a round paper. One side is black; the other reads, “You have till ten tonight.”',
 'Close to his hand was a round of paper, black on one side. Taking it up, I found written on the other side, in a clear hand, “You have till ten tonight.”',
 'Close floor-level object view inside {ADMIRAL_BENBOW}: {JIM}’s small hand picks up a round piece of paper with its solid BLACK face toward the viewer. At the edge is the motionless weathered hand and blue coat cuff of {BILLY_BONES}, who is already dead; no head or body in the crop. No injury. The opposite written side of the paper is hidden: no letters or numbers anywhere.',
 'Jim', 'The paper gave a deadline.', 'Jim picks up a black paper disk beside the captain’s hand.'),
('b', 25, 'clock-strikes-six',
 'The old clock strikes six. The paper’s deadline is ten that night.',
 'Just then, our old clock struck six.',
 'Inside {ADMIRAL_BENBOW}, {JIM} pauses on one knee and looks toward an old wooden clock case at the far edge of the crop. {MRS_HAWKINS} stands nearby holding the candle. Exactly these two living people; the captain remains outside the crop. The clock is viewed from its wooden side with its dial hidden, so no numbers, symbols or invented time markings appear.',
 'Jim', 'Our old clock struck six.', 'Jim listens as the old inn clock strikes.'),
('b', '25-26', 'empty-search',
 'Jim searches the captain’s pockets. He finds small belongings, but the key is elsewhere.',
 'I felt in his pockets. A few coins, a thimble, thread and needles, tobacco, a knife, a compass, and a tinder box were all they held.',
 'Close still life of objects from the captain’s pockets lying on the inn’s wooden floor: a few plain coins, one thimble, thread and needles, a little tobacco, one closed knife, a small compass with blank unmarked face, and a tinder box. Only {JIM}’s small empty hand at edge of crop; no key, people’s faces or body parts of the captain.',
 'Jim', 'The key was not in his pockets.', 'The captain’s small pocket belongings lie on the floor.'),
('b', 26, 'key-on-string',
 'His mother suggests the captain’s neck. Jim finds the key on a tarry string and cuts the string with the knife.',
 '“Perhaps it’s round his neck,” suggested my mother. Overcoming a strong repugnance, I tore open his shirt, and there, sure enough, hanging to a bit of tarry string, which I cut with his knife, we found the key.',
 'Tight object view after the search: {JIM}’s hand holds up one old metal key with a short cut tar-darkened string still attached. The dull wooden inn floor and a small edge of the captain’s blue coat form the background. No knife, neck, face, chest, blood or other person visible. Show the found key, not the act of cutting.',
 'Jim', 'We found the key!', 'Jim holds the key with its cut piece of tarry string.'),
('c', 26, 'worn-sea-chest',
 'They hurry upstairs with hope. The sea chest’s corners show long, rough use.',
 'We were filled with hope, and hurried upstairs to his room. His box had the initial “B” burned on the top of it, and the corners were smashed and broken by long, rough use.',
 'Low close-up of one battered lower corner of the captain’s wooden sea chest on the upstairs room floor at {ADMIRAL_BENBOW}. Show broken worn corner boards and rough old wood. No people, no exposed contents. The chest lid top is entirely outside the crop so its letter is not depicted.',
 'Jim', 'The chest was worn from long use.', 'A damaged corner of the captain’s old wooden sea chest.'),
('c', 26, 'lid-open',
 'Jim’s mother quickly throws back the lid.',
 'My mother threw back the lid in a twinkling.',
 '{MRS_HAWKINS} bends beside the sea chest upstairs at {ADMIRAL_BENBOW}, holding its lid open from behind, while {JIM} looks on beside her. Exactly two people. The open lid’s inner surface is blank, and the contents are hidden below the high front rim. No lockbreaking, writing or treasure pile.',
 'Jim', 'Mother opened the chest quickly.', 'Jim’s mother opens the sea chest while Jim looks on.'),
('c', 26, 'unused-clothes',
 'A suit of unworn clothes lies on top. Tobacco and tar smell strongly inside.',
 'A strong smell of tobacco and tar rose from the interior. On the top was a suit of clothes, never worn.',
 'Close object view inside the open wooden sea chest upstairs at {ADMIRAL_BENBOW}: one neatly folded plain eighteenth-century suit of clothes rests on top. No person, floating smell marks, text, visible gold, packet or lower-layer objects. The lid top and its initial are outside the crop.',
 'Jim', 'A suit of clothes lay on top.', 'An unworn suit of clothes sits at the top of the open chest.'),
('c', 26, 'chest-belongings',
 'Under the clothes are instruments, pistols, silver, a watch, and shells. Jim notices many different belongings.',
 'Under that were a quadrant, a tin, tobacco, pistols, a bar of silver, a Spanish watch, compasses, and some West Indian shells.',
 'Overhead close view into the sea chest after the clothes have been lifted away: a period wooden quadrant, plain tin, small tobacco bundle, old flintlock pistols, one silver bar, one closed Spanish pocket watch, small compasses with no readable markings, and several sea shells. Only objects; no people, clothes, cloak, coins or packet visible yet. No marks or engravings.',
 'Jim', 'There was much more underneath.', 'Instruments, pistols, a silver bar, a watch, and shells fill a layer of the chest.'),
('c', 26, 'salt-white-cloak',
 'Below these belongings lies an old cloak whitened by sea salt.',
 'Underneath was an old cloak, whitened with sea salt.',
 'Close view into the wooden sea chest at {ADMIRAL_BENBOW}: an old folded cloak with pale sea-salt patches covers the bottom layer. No hands, people, other contents, coins or packet visible. No writing or marks on the chest.',
 'Jim', 'An old sea-salt cloak lay below.', 'An old cloak with pale salt patches lies in the chest.'),
('c', 26, 'bundle-and-bag',
 'When his mother lifts the cloak, they find an oilcloth bundle and a canvas bag that jingles with gold.',
 'My mother pulled it up, and at the bottom lay a bundle tied up in oilcloth and a canvas bag that gave forth the jingle of gold.',
 'Close view into the bottom of the sea chest: the hands of {MRS_HAWKINS} lift away one salt-whitened cloak, revealing exactly one tied oilcloth bundle and one closed canvas bag. Only her hands and sleeves visible. The bag is closed; no gold pile, map, papers, letters or bundle contents are exposed.',
 'Jim', 'A bundle and a jingling bag!', 'Two wrapped objects are revealed beneath the cloak.'),
('c', 26, 'honest-dues',
 'His mother says she will take only what is owed, not one farthing more.',
 '“I’m an honest woman,” said my mother. “I’ll have my dues, and not a farthing over.” And she began to count the money into a bag.',
 '{MRS_HAWKINS} sits beside the open sea chest upstairs at {ADMIRAL_BENBOW}, carefully moving a plain coin toward a bag. {JIM} watches. Exactly two people. Only a small working scatter of unmarked coins is visible; no giant treasure mound. One candle lights the room.',
 'Jim’s mother', 'I will take only what we are owed.', 'Jim’s mother carefully counts the money owed to her.'),
('c', 28, 'scarce-guineas',
 'The coins come from many countries and vary in size. She can count only the scarce guineas.',
 'It was difficult, for the coins were of all countries and sizes – doubloons, and louis-d’ors, and guineas, and pieces of eight. The guineas were the scarcest, and it was with these only that my mother knew how to make her count.',
 'Close view of {MRS_HAWKINS}’s hands sorting a small scatter of differently sized plain old coins beside a canvas bag and the open sea chest. Only hands and sleeves, no faces. Coins have no writing, symbols, labels or portraits. Show careful sorting without pretending their plain illustrated surfaces teach the currencies.',
 'Jim', 'She had to search for guineas.', 'Jim’s mother sorts coins of several sizes.'),
('d', 28, 'tapping-nears',
 'Jim hears the blind man’s stick tapping along the frozen road. The sound draws nearer.',
 'Suddenly I heard the tap-tapping of the blind man’s stick upon the frozen road. It drew nearer, while we held our breath.',
 'Close reaction view upstairs at {ADMIRAL_BENBOW}: {JIM} and {MRS_HAWKINS} freeze beside the open chest and look toward the room’s doorway as they listen. Exactly two people. One candle beside the chest. The blind man is outside the image; no sound symbols or letters.',
 'Jim', 'His tapping was coming nearer.', 'Jim and his mother stop counting and listen in fear.'),
('d', 28, 'rattling-bolt',
 'The stick reaches the inn door. Jim hears the bolt rattle as the blind man tries to enter.',
 'Then it struck the inn door, and we could hear the bolt rattling as he tried to enter.',
 '{PEW} stands alone outside the closed front door of {ADMIRAL_BENBOW}, one hand trying the door latch and the other holding his stick low near the door. Full moon light, frozen rural road, no other people. His green shade covers both eyes and nose. No broken door, open entrance, knock symbols or injury.',
 'Jim', 'The bolt kept the door closed.', 'The blind man tries the closed door of the inn.'),
('d', 28, 'tapping-fades',
 'After a long silence, the tapping starts again. To their relief, it slowly fades away.',
 'There was a long silence. At last the tapping began again, and, to our joy, died slowly away until it ceased to be heard.',
 '{PEW} alone walks away from the closed door of {ADMIRAL_BENBOW} on the frozen moonlit road, feeling ahead with his stick. Keep him an ordinary person with the green shade over eyes and nose. No companions, animals, lantern or extra buildings.',
 'Jim', 'At last the tapping faded away.', 'The blind man walks away along the road.'),
('d', 28, 'jims-warning',
 'Jim urges his mother to take all the money. He fears the bolted door will bring more danger.',
 '“Mother,” said I, “take it all.” I was sure the bolted door seemed suspicious, and would bring the whole hornet’s nest about our ears.',
 '{JIM} speaks urgently to {MRS_HAWKINS} beside the open sea chest upstairs at {ADMIRAL_BENBOW}. She is still beside the coins and bag. Exactly two people, one candle. This is Jim’s fear: no hornets, nest, pirates or imagined figures appear.',
 'Jim', 'Please, take it all so we can go.', 'Jim urgently asks his mother to stop counting.'),
('d', 28, 'mother-insists',
 'Frightened as she is, his mother refuses to take more or less than the amount owed.',
 'My mother, frightened as she was, would not take a fraction more or less than was due her.',
 '{MRS_HAWKINS} sits beside the open sea chest upstairs at {ADMIRAL_BENBOW}, looking frightened but determined as she continues sorting plain coins. {JIM} stands beside her, anxious to leave. Exactly two people, one candle; no strangers or weapons.',
 'Jim’s mother', 'The count must be right.', 'Jim’s mother keeps counting despite her fear.'),
('d', 28, 'low-whistle',
 'A low whistle sounds on the hill while they argue. That is enough to make his mother stop.',
 'She was arguing with me when a low whistle sounded on the hill. That was enough.',
 '{JIM} and {MRS_HAWKINS} look sharply toward the upstairs doorway at {ADMIRAL_BENBOW}, listening to a new sound. Mother has paused with empty hands above the coins and bag. Exactly two people and one candle. Do not show who whistled, a whistle instrument, sound symbols or imagined hill figures.',
 'Jim', 'A low whistle changed her mind.', 'Jim and his mother react to a whistle outside.'),
('e', 28, 'take-what-i-have',
 'His mother jumps to her feet. She decides to leave with the money already counted.',
 '“I’ll take what I have,” she said, jumping to her feet.”',
 '{MRS_HAWKINS} rises quickly from beside the open sea chest upstairs at {ADMIRAL_BENBOW}, taking her money bag. {JIM} stands close beside her. Exactly these two people. One candle still stands beside the chest; no escape outdoors yet.',
 'Jim’s mother', 'I will take what I have.', 'Jim’s mother gets up with the money she has counted.'),
('e', 28, 'oilskin-packet',
 'Jim picks up the oilskin packet to “square the count.” Its contents are still hidden.',
 '“And I’ll take this to square the count,” said I, picking up the oilskin packet.',
 'Close view of {JIM}’s small hands lifting one tied oilskin packet from the wooden sea chest. Only his hands and shirt cuffs appear. The packet stays tightly wrapped and opaque; no map, papers, markings or contents visible. One corner of the open chest sets the scene.',
 'Jim', 'I will take this to square the count.', 'Jim picks up the closed oilskin packet.'),
('e', '28-29', 'leave-the-candle',
 'They feel their way downstairs, leaving the candle by the chest. Then they open the door and retreat.',
 'We groped downstairs, leaving the candle by the chest. In a moment we had opened the door and were in full retreat.',
 '{JIM} and {MRS_HAWKINS} carefully descend the dark timber stairs inside {ADMIRAL_BENBOW}. Jim holds one closed oilskin packet; mother carries one money bag. Exactly two people. They carry NO candle or lantern; faint moonlight from a small downstairs window gives enough light to see their movement.',
 'Jim', 'We left the candle upstairs.', 'Jim and his mother descend the dark stairs with packet and money.'),
('e', 29, 'footsteps-and-light',
 'Outside, the fog clears and the moon shines. They hear running feet and see a light coming quickly toward them.',
 'The fog was dispersing and the moon shone clear. We could hear the sound of running footsteps and, looking back, saw a light rapidly advancing.',
 '{JIM} and {MRS_HAWKINS} hurry along the rural road, both looking back toward one small distant approaching light partly obscured by thinning fog. Full moon above. Mother carries her money bag; Jim carries the closed oilskin packet. Exactly the two named people visible; the light bearer is hidden in fog, with no invented number of pursuers. No buildings or horses.',
 'Jim', 'Footsteps and a light were following.', 'Jim and his mother look back at an approaching light.'),
('e', 29, 'mother-feels-faint',
 'His mother suddenly feels faint. She tells Jim to run on with the money.',
 '“My dear,” said my mother suddenly, “run on with the money. I am going to faint.”',
 '{MRS_HAWKINS} falters beside {JIM} on the moonlit rural road, speaking weakly. Jim turns toward her, still close enough to help. Exactly two people; the money bag and closed oilskin packet stay with the pair without a staged handover. No falling injury, pursuers or buildings.',
 'Jim’s mother', 'Run on. I am going to faint.', 'Jim’s mother falters and tells him she feels faint.'),
('e', 29, 'bridge-and-bank',
 'Jim stays with her. They cross the little bridge, and he helps her to the bank before she falls on his shoulder.',
 'We crossed the little bridge and I helped her to the bank, where she gave a sigh and fell on my shoulder.',
 'Beside a small arched bridge over a narrow stream, {JIM} supports {MRS_HAWKINS} at the bank as she leans heavily onto his shoulder. Exactly two people, under clear moonlight. Keep mother clothed, alive and faint; no injuries. Their closed packet and money bag remain near their bodies. No pursuers, inn, village or extra bridge.',
 'Jim', 'I helped her to the bank.', 'Jim supports his fainting mother beside the little bridge.'),
('e', 29, 'under-the-arch',
 'Jim drags her a little way under the bridge’s arch. They hide close enough to hear the inn.',
 'I managed to drag her down a little way under the arch. There we stayed, within earshot of the inn.',
 '{JIM} crouches beside {MRS_HAWKINS}, who rests faint on the dry bank just under the arch of one small bridge. Exactly two people; mother is alive, no injury or water danger. Their money bag and closed oilskin packet lie close beside them. Moonlight reaches the arch entrance, with quiet dark space above. No other person, horse, inn or village visible.',
 'Jim', 'We could still hear the inn.', 'Jim and his mother shelter beneath the bridge arch.'),
]
core = {1, 3, 5, 7, 10, 12, 15, 21, 22, 23, 25, 29, 31, 36}
panel_vocab = {3: ['hamlet'], 5: ['smugglers'], 7: ['foolhardiness'], 15: ['repugnance'], 19: ['quadrant'], 22: ['dues', 'farthing'], 23: ['guineas'], 31: ['oilskin'], 33: ['dispersing'], 36: ['earshot']}
panels, scenes = [], []
for n, (sec, pg, slug, caption, book, scene, who, bubble, alt) in enumerate(rows, 1):
    b = dict(who=who, text=bubble, kind='speech', x=4, y=4, w=66, sx=30)
    if who == 'Jim':
        b['notail'] = True
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=alt, caption=caption, book=book, bubbles=[b])
    if n in core:
        p['core'] = True
    if n in panel_vocab:
        p['vocab'] = panel_vocab[n]
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0], scene + EDGE))

quiz = [
(3, 'Where do Jim and his mother go to seek help?', ['The neighboring hamlet', 'Bristol docks', 'A ship at sea', 'The squire’s hall'], 0, 'They go to the neighboring hamlet.'),
(5, 'Whose name frightens the villagers?', ['Dr. Livesey’s', 'Captain Flint’s', 'Jim Hawkins’s', 'The gardener’s'], 1, 'The name of Captain Flint carries a great weight of terror.'),
(5, 'What do some men take the strangers on the road to be?', ['Farmers', 'Doctors', 'Smugglers', 'Gardeners'], 2, 'They take the strangers to be smugglers.'),
(7, 'Why does Jim’s mother insist on going back?', ['To find a new coat', 'To meet the doctor', 'To sing with the captain', 'To get money belonging to her fatherless boy'], 3, 'She will not lose money that belongs to her fatherless boy.'),
(8, 'What do the villagers give Jim in case they are attacked?', ['A loaded pistol', 'A brass telescope', 'A tin of tobacco', 'A gold watch'], 0, 'They give Jim a loaded pistol.'),
(9, 'Who rides to the doctor’s for help?', ['The captain', 'One lad', 'Jim’s mother', 'The blind man'], 1, 'One lad rides to the doctor’s for help.'),
(10, 'What makes Jim and his mother hurry on their return?', ['A storm breaking', 'A ship sailing', 'A full moon rising', 'A bell at the hamlet'], 2, 'The rising full moon increases their haste because it will soon be bright as day.'),
(12, 'What is one side of the round paper like?', ['Covered with gold', 'Striped with red', 'Folded into a boat', 'Black'], 3, 'The round paper is black on one side.'),
(13, 'What hour does the old clock strike?', ['Six', 'Two', 'Four', 'Eight'], 0, 'The old clock strikes six.'),
(15, 'Where is the key found?', ['In a tobacco tin', 'Hanging to a bit of tarry string at his neck', 'Under a table', 'Inside a sea shell'], 1, 'The key hangs from tarry string round the captain’s neck.'),
(18, 'What lies on top inside the sea chest?', ['A canvas bag', 'A loaf of bread', 'A suit of clothes, never worn', 'An old fishing net'], 2, 'A suit of clothes, never worn, lies on top.'),
(20, 'What has whitened the old cloak?', ['Flour', 'Snow', 'Chalk', 'Sea salt'], 3, 'The old cloak is whitened with sea salt.'),
(21, 'What makes a jingling sound at the bottom of the chest?', ['A canvas bag of gold', 'A broken clock', 'A shell filled with pebbles', 'An iron chain'], 0, 'A canvas bag gives forth the jingle of gold.'),
(23, 'Which coins does Jim’s mother know how to count?', ['Doubloons', 'Guineas', 'Pieces of eight', 'Louis-d’ors'], 1, 'The guineas are the only coins with which she knows how to make her count.'),
(24, 'What sound does Jim hear from the frozen road?', ['A drum beating', 'A bell ringing', 'The tap-tapping of the blind man’s stick', 'A child singing'], 2, 'Jim hears the tap-tapping of the blind man’s stick.'),
(25, 'What rattles as the blind man tries to enter?', ['A chest lid', 'A watch chain', 'A window blind', 'The bolt'], 3, 'They hear the bolt rattling as he tries to enter.'),
(29, 'What new sound comes from the hill?', ['A low whistle', 'A church bell', 'A barking dog', 'A sea song'], 0, 'A low whistle sounds on the hill.'),
(31, 'What does Jim take from the chest?', ['The silver bar', 'The oilskin packet', 'The Spanish watch', 'The old cloak'], 1, 'Jim picks up the oilskin packet.'),
(32, 'What do they leave by the chest?', ['Their money', 'Jim’s mother', 'The candle', 'Their shoes'], 2, 'They leave the candle by the chest as they go downstairs.'),
(36, 'Where do Jim and his mother stay at the end of the chapter?', ['In the hamlet', 'On the ship', 'In the captain’s room', 'Under the arch'], 3, 'They stay under the arch, within earshot of the inn.'),
]
# Focus long panel passages to the single fact tested, keeping verbatim evidence.
evidence_overrides = {
  5: 'The name of Captain Flint carried a great weight of terror.',
  10: 'A full moon was rising and this increased our haste, for soon it would be as bright as day.',
  12: 'Close to his hand was a round of paper, black on one side.',
  15: panels[14]['book'],
  18: 'On the top was a suit of clothes, never worn.',
  23: 'The guineas were the scarcest, and it was with these only that my mother knew how to make her count.',
  24: 'Suddenly I heard the tap-tapping of the blind man’s stick upon the frozen road.',
  32: 'We groped downstairs, leaving the candle by the chest.',
}
mc, checkpoint_counts = [], {}
for i, (pn, q, options, answer, why) in enumerate(quiz, 1):
    p = panels[pn - 1]
    evidence = evidence_overrides.get(pn, p['book'])
    if i == 3:
        evidence = 'Some of the men saw several strangers on the road, and taking them to be smugglers, had bolted away.'
    it = dict(id=f'mc-{i}', q=q, o=options, a=answer, src='Practice', evidence=evidence,
              why=why + f' (p. {p["pg"]}).', pg=p['pg'], panel=pn)
    count = checkpoint_counts.get(p['sec'], 0)
    if count < 2:
        it['sec'] = p['sec']
    checkpoint_counts[p['sec']] = count + 1
    mc.append(it)

fib_specs = [
(3, 'Jim and his mother seek help in the neighboring hamlet.', True, 'They decide to seek help in the neighboring hamlet.'),
(6, 'Several villagers offer to defend the inn.', False, 'Several will ride to the doctor’s, but not one will defend the inn.'),
(9, 'One lad rides to the doctor’s for help.', True, 'One lad rides to the doctor’s.'),
(13, 'The old clock strikes eight.', False, 'The old clock strikes six.'),
(18, 'An unworn suit of clothes lies on top in the chest.', True, 'The suit of clothes has never been worn.'),
(20, 'The old cloak is whitened with flour.', False, 'The cloak is whitened with sea salt.'),
(24, 'Jim hears the blind man’s stick tapping on the frozen road.', True, 'He hears the tap-tapping of the stick.'),
(29, 'A loud drum sounds on the hill.', False, 'A low whistle sounds on the hill.'),
(31, 'Jim takes the oilskin packet.', True, 'Jim picks up the oilskin packet.'),
(32, 'Jim and his mother carry the candle downstairs.', False, 'They leave the candle by the chest.'),
]
tf = []
for i, (pn, statement, answer, why) in enumerate(fib_specs, 1):
    p = panels[pn - 1]
    evidence = evidence_overrides.get(pn, p['book'])
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {p["pg"]}).',
               dict(id=f'tf-{i}', src='Practice', evidence=evidence, pg=p['pg'], panel=pn)])

vdefs = [
('hamlet', 'hamlet', 'A small village.', '23-24'),
('smugglers', 'smugglers', 'People who secretly bring goods past the law’s controls.', 24),
('foolhardiness', 'foolhardiness', 'Taking a risk without enough care for the danger.', 24),
('repugnance', 'repugnance', 'A strong feeling of disgust or dislike.', 26),
('quadrant', 'quadrant', 'An instrument a sailor used to measure angles in finding a position at sea.', 26),
('dues', 'dues', 'Money that is owed to someone.', 26),
('farthing', 'farthing', 'An old British coin worth one quarter of a penny.', 26),
('guineas', 'guineas', 'Old British gold coins.', 28),
('oilskin', 'oilskin', 'Cloth treated with oil to keep water out.', 28),
('dispersing', 'dispersing', 'Spreading apart and clearing away.', 29),
('earshot', 'earshot', 'Close enough to hear a sound.', 29),
]
vocab = {key: dict(w=word, d=definition, src=f'Meaning written for this comic from the Reader context (p. {pg}).')
         for key, word, definition, pg in vdefs}
fill_specs = [
[(3, 'hamlet', 'We decided to seek help in the neighboring hamlet and ran out at once in the frosty fog.'),
 (13, 'six', 'Just then, our old clock struck six.'),
 (15, 'key', 'Overcoming a strong repugnance, I tore open his shirt, and there, sure enough, hanging to a bit of tarry string, which I cut with his knife, we found the key.'),
 (20, 'salt', 'Underneath was an old cloak, whitened with sea salt.')],
[(24, 'stick', 'Suddenly I heard the tap-tapping of the blind man’s stick upon the frozen road.'),
 (29, 'whistle', 'She was arguing with me when a low whistle sounded on the hill.'),
 (31, 'oilskin', '“And I’ll take this to square the count,” said I, picking up the oilskin packet.'),
 (36, 'earshot', 'There we stayed, within earshot of the inn.')],
]
fill = dict(title='Fill in the book’s words', intro='Practice written for this comic. Complete each book sentence with its exact word. One word in each bank is extra.', banks=[])
for bi, group in enumerate(fill_specs, 1):
    bank = dict(id=f'fill-bank-{bi}', title=f'Book words {bi}', extra=['tobacco' if bi == 1 else 'candle'], items=[])
    for pn, answer, sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}', src='book', practice=True, pg=panels[pn - 1]['pg'],
                                  s=re.sub(r'\b' + re.escape(answer) + r'\b', '___', sentence, count=1), a=[answer]))
    fill['banks'].append(bank)

keyfile = json.loads((W / 'keys.json').read_text())
qa = dict(title='Answer in your own words', intro='These five questions are word for word from Alice R. Marshall’s Teacher’s Guide. Models follow the guide except question 4, whose sample answer is written for this comic from the Reader. Reading notes separate guide interpretations from what Jim knows.', items=[])
qa_checks = {
 1: [('The fear caused by Captain Flint’s name.', 24), ('The strangers the villagers take for smugglers.', 24)],
 2: [('The key hangs from tarry string round the captain’s neck.', 26), ('Jim cut the string with the captain’s knife.', 26)],
 3: [('A round paper, black on one side.', 25), ('The paper says ten that night.', 25)],
 4: [('Coins from many countries and in different sizes.', 28), ('She knows how to count only the scarce guineas.', 28)],
 5: [('Jim picks up the oilskin packet.', 28), ('He says it will square the count.', 28)],
}
qae = {
 'qa-1': [[24, panels[4]['book']]],
 'qa-2': [[26, panels[14]['book']]],
 'qa-3': [[25, panels[11]['book']]],
 'qa-4': [[28, panels[22]['book']]],
 'qa-5': [[28, panels[30]['book']]],
}
for i in range(1, 6):
    record = keyfile['studyResponses'][f'tg-ch04-q{i}']
    it = dict(id=f'qa-{i}', tgq=i, tgSection='Questions on Chapter 4: "The Sea Chest"', q=record['question'],
              model=record['response'], modelSrc='tg', look=[dict(point=t, pg=p) for t, p in qa_checks[i]])
    if i in [1, 2, 4, 5]:
        it['core'] = True
    if i == 1:
        it['note'] = 'Reader note written for this comic: the men take the strangers to be smugglers. Jim does not confirm the strangers’ work here.'
    if i == 4:
        it['model'] = 'The coins come from many countries and are different sizes. The guineas are the scarcest, and they are the only coins she knows how to count.'
        it['modelSrc'] = 'sample'
        it['note'] = 'This sample follows the Reader’s exact description of the coins. The guide’s printed answer says she can count only the English coins; the Reader names them as guineas.'
    if i == 5:
        it['note'] = 'Reader note written for this comic: the guide infers that Jim thinks the packet valuable. Jim says he takes it to square the count. This chapter does not reveal its contents.'
    qa['items'].append(it)

deep = [
 dict(id='deep-why', level='why', q='Why does counting the money slow Jim’s mother down?',
      starter='The count is difficult because...',
      premises=[dict(text=panels[22]['book'], pg=28), dict(text=panels[27]['book'], pg=28)],
      look=[dict(point='The different coins and the scarce guineas.', pg=28), dict(point='Her wish to take exactly what is due.', pg=28)],
      talk='How do both the kinds of coins and her choice affect the time she takes?'),
 dict(id='deep-compare', level='compare', q='How do Jim’s mother and the villagers respond differently to danger?',
      starter='The villagers... while Jim’s mother...',
      premises=[dict(text=panels[5]['book'], pg=24), dict(text=panels[6]['book'], pg=24)],
      look=[dict(point='The help villagers offer and the help they refuse.', pg=24), dict(point='Her decision to return for money owed to her son.', pg=24)],
      talk='Explain each choice before giving your view of it.'),
 dict(id='deep-whatif', level='whatif', q='What might change if Jim’s mother could quickly count every kind of coin?',
      starter='If she could count every kind quickly, they might...',
      premises=[dict(text=panels[22]['book'], pg=28), dict(text=panels[28]['book'], pg=28)],
      look=[dict(point='You used the difficult count to explain what might change.', pg=28), dict(point='You considered whether they might leave before the whistle.', pg=28)],
      talk='Keep your prediction separate from the events the book actually tells.'),
 dict(id='deep-judge', level='judge', q='Was Jim’s mother right to insist on the exact amount owed? Support your view with two details.',
      starter='I think her choice was... because...',
      premises=[dict(text=panels[21]['book'], pg=26), dict(text=panels[23]['book'], pg=28), dict(text=panels[27]['book'], pg=28)],
      look=[dict(point='Her wish to be honest about the money.', pg=26), dict(point='The danger as the tapping draws nearer.', pg=28)],
      talk='Either view can work. Explain how you weigh honesty and danger.'),
]
order = dict(title='Put the escape in order', prompt='Follow this continuous sequence at the chest and on the road. These events have no exact dates.', steps=[])
for i, (pn, text) in enumerate([
 (24, 'The blind man’s tapping draws nearer.'),
 (25, 'He tries the bolted inn door.'),
 (26, 'The tapping fades away.'),
 (29, 'A low whistle sounds on the hill.'),
 (31, 'Jim picks up the oilskin packet.'),
 (32, 'Jim and his mother go downstairs, leaving the candle.'),
 (36, 'They stay under the bridge arch.'),
], 1):
    it = dict(id=f'event-{i}', text=text, evidence=panels[pn - 1]['book'])
    if i > 1:
        it['after'] = f'event-{i - 1}'
    order['steps'].append(it)
cause = [
 dict(id='cause-moon', cause='A full moon is rising.', effect='Their haste increases, for soon it will be bright as day.', evidence=panels[9]['book']),
 dict(id='cause-coins', cause='The coins are of all countries and sizes.', effect='The count is difficult.', effectFirst=True,
      evidence='It was difficult, for the coins were of all countries and sizes – doubloons, and louis-d’ors, and guineas, and pieces of eight.'),
 dict(id='cause-whistle', cause='A low whistle sounds on the hill.', effect='His mother jumps to her feet, taking what is already counted.',
      evidence='She was arguing with me when a low whistle sounded on the hill. That was enough. “I’ll take what I have,” she said, jumping to her feet.”'),
]
book_quotes = [
 dict(id='quote-mother-honest', quote='I’m an honest woman,', who='My mother', options=['My mother', 'Jim', 'The blind man'], pg=26,
      attribution='“I’m an honest woman,” said my mother.'),
 dict(id='quote-mother-key', quote='Perhaps it’s round his neck,', who='My mother', options=['Jim', 'My mother', 'The blind man'], pg=26,
      attribution='“Perhaps it’s round his neck,” suggested my mother.'),
 dict(id='quote-mother-faint', quote='run on with the money. I am going to faint.', who='My mother', options=['The blind man', 'Jim', 'My mother'], pg=29,
      attribution='“My dear,” said my mother suddenly, “run on with the money. I am going to faint.”'),
]
lesson = dict(meta=dict(standard=2, pages='23 to 29', requireRefs=True), sections=sections, panels=panels,
              vocab=vocab, cards=list(vocab), matchWords=True,
              mc=dict(mode='boss', intro='Practice written for this comic from the Reader. Follow the search for help, the sea chest, and the escape.', items=mc),
              tf=dict(mode='fib', intro='Practice written for this comic. Check each claim against the Reader.', items=tf),
              fill=fill, qa=qa, deep=deep, order=order, cause=cause, bookQuotes=book_quotes,
              comicSays=dict(panels=[7, 22, 27, 28, 30, 31, 34], alias={'Jim’s mother': 'Mrs. Hawkins'}),
              badge=dict(name='Careful Reader of the Sea Chest'))
fixes = W / 'layout-fixes.json'
if fixes.exists():
    layout = json.loads(fixes.read_text())
    for p in panels:
        for ix, values in layout.get(Path(p['img']).stem, {}).items():
            p['bubbles'][int(ix)].update(values)
CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(lesson, ensure_ascii=False, indent=1) + ';\n')
(W / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qae, ensure_ascii=False, indent=1) + '\n')
exceptions = [f'vocab|{key}|Meaning written for this comic and checked in Reader context, printed p. {pg}.'
              for key, word, definition, pg in vdefs]
exceptions += ['neg|mc-4|Will not lose money that belongs to her son explains her positive purpose: recovering what is owed.',
               'neg|mc-11|Never worn qualifies the suit of clothes. The positive answer repeats that exact qualification and correctly identifies the top layer.',
               'neg|tf-5|Never worn means unworn. The true statement preserves the qualification.']
(W / 'align-exceptions.txt').write_text('\n'.join(exceptions) + '\n')
(W / 'PANEL-PLAN.md').write_text('''# Chapter 4 panel plan

36 pictures in Reader order: A 7 seeking-help panels; B 8 return-and-key panels; C 8 chest-layer panels; D 6 danger-sound panels; E 7 escape panels. Fourteen core panels cover all five sections. No map is needed; a small bridge is a story setting, not a mapped geography lesson.

20 Boss practice questions; 10 Fact-or-Fib practice items; 2 checkpoints per section; 8 book-word fill-ins; 11 vocabulary cards; all 5 verbatim guide Q&A questions with 4 core; 4 deep questions; order, cause/effect, word match, comic-speaker and 3 real-book-quotation games.

All scored items are Reader-based Practice. Guide questions and four printed models remain word for word; Q4 uses an evidenced sample naming the scarce guineas. Explicit Reader notes are provided for the villagers’ inference about smugglers and the guide’s inference about Jim valuing the packet. The packet stays closed; no later map revelation appears. The captain is already dead, but art uses the surroundings, a hand crop, and the found key without gore. The letter on the chest and the message on the black spot are taught in text, never AI lettering. Group crops do not assert total villager counts.
''')
readme = ['# Chapter 4: panel-to-page rows', '', '| Panel | Picture | Printed Reader page | Main idea |', '|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['', '## Teacher Guide and Reader decisions', '',
 '- All five Q&A questions and four model answers are verbatim from guide PDF p.17. Four questions are core. Q4 uses a labeled sample: the guide says English coins, while the Reader specifically names the scarce guineas. The exact source model remains in keys.json; tg-edits.md records the change. No guide answer is turned into an official scoring key.',
 '- Guide Q1 says the villagers have seen smugglers. The Reader says they took strangers to be smugglers (p.24). The guide model is unchanged, but its visible Reader note explicitly preserves that inference. Captions and quizzes ask what the men believed.',
 '- Guide Q5 says Jim thinks the packet valuable though he does not know its contents. The visible note identifies this as the guide’s inference: Jim says he takes it to square the count (p.28). No map or later contents are revealed.',
 '- The guide Theme paragraph says chapter 3 although it follows Chapter 4, and the adjacent discussion mentions a map. Neither that chapter-number slip nor the later revelation is imported into the lesson.',
 '- The Reader’s p.28 closing quotation after feet is typographically unmatched. The verbatim quote retains it; authored prose and the bubble are normal sentences.',
 '- Cross-page evidence cites pp.23–24 for seeking help, pp.24–25 for the pistol and horses, pp.25–26 for pocket contents, and pp.28–29 for going downstairs. Printed p.27 contains no narrative text.',
 '- All Boss and Fact-or-Fib items are Practice. Fill-ins use src:book for the Reader’s own sentences and practice:true; no official scored MC/TF or vocabulary keys exist. keys.json is unchanged.',
 '- The sound sequence builds suspense without invented pursuers: the whistle’s maker and the approaching light’s bearer are not identified in this chapter.',
 '- Mrs. Hawkins’s exact clothing, hair and eyes are not book facts; scenes use the frozen shared profile. Cropped villager groups and plain coin surfaces do not imply factual counts or currency portraits.',
 '- The black spot’s message and the chest’s initial remain in the quoted book text, while art hides the written faces. The packet remains opaque. The loaded pistol is a non-instructional story prop kept pointed away from everyone.',
 '- All vocabulary definitions are labeled meanings written for this comic and documented as alignment exceptions. No map or shared-file changes are required.', '']
(W / 'readme-rows.md').write_text('\n'.join(readme))
(W / 'tg-edits.md').write_text('''# Chapter 4 guide model treatment

Q4 keeps the guide question word for word (`tgq: 4`). Its printed response in `keys.json` says: “The coins are from all the countries of the world. She can count only the English coins, so that she must search through the moneybag.”

The displayed model is labeled `modelSrc: sample`: “The coins come from many countries and are different sizes. The guineas are the scarcest, and they are the only coins she knows how to count.” This follows the precise Reader wording on printed p.28; the two sentences are recorded in `qa-evidence.json`. The guide original is preserved unchanged in the source files.
''')
print(f'Chapter 4: {len(panels)} pictures; {len(core)} core; {len(mc)} Boss; {len(tf)} Fact/Fib; 8 fills; 5 guide Q&A (4 core); 4 deep.')
