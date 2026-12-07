#!/usr/bin/env python3
"""Author Treasure Island Chapter 6; all writes remain inside this chapter's lane paths."""
import os
import json
import re
from pathlib import Path
W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch06-captains-papers'
EDGE = (' ONLY the people, animals, vessels and buildings named in this scene appear; no extra onlookers. '
        'One continuous full-bleed illustration painted edge to edge; the quiet upper area continues the same setting. '
        'Keep every face and the main action below the upper 30 percent. '
        'ABSOLUTELY NO TEXT, letters, numbers, symbols, labels, frame, border, inset panel, blank band or margin. '
        'No maps, coastlines, diagrams, chart marks or written pages visible; keep every paper’s written face turned away or outside the crop. '
        'No blood, exposed wound, battle, pirates, treasure pile or supernatural figure.')
HALL_SQUIRE = ('Squire Trelawney, a very tall white gentleman with a ruddy rough-and-ready clean-shaven face, bushy lively dark eyebrows and curly light-grey hair, '
               'in a burgundy-red coat, pale yellow waistcoat and white cravat')
sections = {'a': 'An evening at the Hall', 'b': 'Opening the captain’s packet', 'c': 'Reading the account book',
            'd': 'The island map', 'e': 'Plans and a warning'}
map_details = 'The doctor opened the paper with great care, and there fell out the map of an island, with latitude and longitude, soundings, names of hills, bays, and inlets, and every particular needed to bring a ship to a safe anchorage upon its shores.'
island_shape = 'It was about nine miles long and five across, shaped like a fat dragon standing up, had two fine landlocked harbors, and a hill in the center marked the Spyglass.'
red_crosses = 'There were several additions of a later date, but above all, three crosses of red ink – two on the north part of the island, one in the southwest, and, beside this last, in the same red ink, and in a small, neat hand, very different from the captain’s tottery characters, these words: Bulk of treasure here.'
# sec, page, slug, caption, Reader quotation, scene, speaker, bubble, alt
rows = [
('a', 37, 'doctor-at-hall',
 'At the doctor’s door, Jim and Dance learn that Dr. Livesey has gone to the Hall to visit the squire.',
 'We rode hard till we drew up before Dr. Livesey’s door. His maid told us that he had gone to the Hall to pass the evening with the squire.',
 '{JIM} and {DANCE} listen to one adult maid in plain eighteenth-century household clothing at the open doorway of Dr. Livesey’s modest house after dark. Exactly these three people. Close view excludes horses and street scenery. No doctor appears here.',
 'Jim', 'The doctor is at the Hall.', 'The doctor’s maid directs Jim and Dance to the Hall.'),
('a', 37, 'library-fire',
 'A servant shows them into the Hall’s library. The squire and doctor sit on either side of a bright fire.',
 'When we arrived there, the servant showed us into the library where the squire and Dr. Livesey sat on either side of a bright fire.',
 'In the Hall library, {SQUIRE_TRELAWNEY} and {DR_LIVESEY} sit on opposite sides of one bright fireplace. {JIM} and {DANCE} have just entered with one unnamed adult servant in ordinary household clothing. Exactly five people. Shelved books have plain unlettered spines. No map or nautical props.',
 'Jim', 'They were beside a bright fire.', 'A servant brings Jim and Dance into the library.'),
('a', 37, 'moving-eyebrows',
 'The tall squire has a rough-and-ready face. His moving eyebrows give him a look of temper.',
 'The squire was a tall man and he had a rough-and-ready face. His eyebrows moved readily, and this gave him a look of temper.',
 'Close seated portrait of {SQUIRE_TRELAWNEY} in the Hall library, eyebrows lifted in an expressive, slightly stern look. His face is entirely below the upper 30 percent with quiet library wall above. No other person, nautical costume or objects.',
 'Jim', 'His eyebrows gave him a look of temper.', 'The squire’s moving eyebrows give his face an expressive look.'),
('a', 38, 'dance-tells-story',
 'Dance stands straight and stiff to tell his story. The two gentlemen lean forward, absorbed in listening.',
 'The supervisor stood straight and stiff and told his story. The two gentlemen leaned forward and forgot to smoke their pipes in their interest.',
 '{DANCE} stands straight and stiff in the Hall library, speaking to seated {SQUIRE_TRELAWNEY} and {DR_LIVESEY}, who lean forward in interest with their period pipes lowered and unsmoked. {JIM} listens nearby. Exactly four people; servant no longer visible. No events from the story are drawn as flashbacks.',
 'Jim', 'They leaned forward to listen.', 'Dance tells his story to the interested doctor and squire.'),
('a', 38, 'bravo-for-mother',
 'They approve of Jim’s mother returning to the inn. The doctor slaps his own thigh, and the squire cries “Bravo!”',
 'When they heard how my mother went back to the inn, Dr. Livesey slapped his thigh, and the squire cried, “Bravo!”',
 'Close view in the Hall library of seated {DR_LIVESEY} slapping his OWN thigh in approval while seated {SQUIRE_TRELAWNEY} beside him exclaims warmly. Exactly these two adults. Their hands never touch each other; Jim’s mother does not appear. No text, letters or depicted flashback.',
 'The squire', 'Bravo!', 'The doctor and squire warmly approve of Jim’s mother’s courage.'),
('a', 38, 'jim-has-packet',
 'Dr. Livesey asks whether Jim has what the men wanted. Jim answers that he does.',
 '“And so, Jim,” said the doctor, “you have what they were after, have you?” “Here it is, sir,” said I.',
 '{JIM} stands beside seated {DR_LIVESEY} in the Hall library and shows him one closed opaque oilskin packet. Exactly two people in the crop. The packet has no exposed contents, writing or marks. No map or book yet visible.',
 'Jim', 'Here it is, sir.', 'Jim shows the doctor the closed packet.'),
('a', 38, 'pigeon-pie',
 'Jim eats a hearty supper of pigeon pie. Dance is praised again and dismissed.',
 'A big pigeon pie was brought in and I made a hearty supper, while Mr. Dance was further complimented and dismissed.',
 '{JIM} sits eating from a large plain baked pigeon pie at a small table in the Hall library. {DANCE} stands near the doorway preparing to leave while seated {SQUIRE_TRELAWNEY} and {DR_LIVESEY} acknowledge him. Exactly four people. Pie is ordinary food with a pastry crust: no live bird, feathers, gore or modern tableware.',
 'Jim', 'I made a hearty supper.', 'Jim eats pie while Dance prepares to leave.'),
('b', 39, 'flints-reputation',
 'The squire has heard of Flint and calls him the most bloodthirsty buccaneer that sailed. He says even Blackbeard was a child beside him.',
 '“Heard of him!” cried the squire. “He was the bloodthirstiest buccaneer that sailed. Blackbeard was a child to Flint.”',
 '{SQUIRE_TRELAWNEY} speaks forcefully to {DR_LIVESEY} in the Hall library while {JIM} listens from nearby. Exactly these three people. Show only their present conversation, no pirates, Blackbeard, Flint, ship, battle or imagined child.',
 'The squire', 'Flint was a terrible buccaneer.', 'The squire tells Jim and the doctor about Flint’s reputation.'),
('b', 39, 'offer-of-a-ship',
 'If the packet holds a clue, the squire promises to fit out a ship in Bristol and seek the treasure.',
 '“If we have the clue you talk about,” said the squire, “I will fit out a ship in Bristol, and take you and Hawkins along, and have that treasure if I search a year.”',
 '{SQUIRE_TRELAWNEY} eagerly explains a plan to {DR_LIVESEY} and {JIM} beside the library table at the Hall. Exactly three people. The oilskin packet is out of sight in the doctor’s coat pocket; nothing lies on the table. No ship, dock, money pile or future journey shown; this is a promise spoken indoors.',
 'The squire', 'If we have the clue, I will fit out a ship.', 'The squire eagerly promises a ship if they have the clue.'),
('b', 39, 'cutting-stitches',
 'The packet is sewn shut. The doctor uses his medical scissors to cut the stitches.',
 'The doctor laid the bundle before him on the table. It was sewn together, and the doctor had to cut the stitches with his medical scissors.',
 'Close view of the hands and cuffs of {DR_LIVESEY} at the library table, using simple period medical scissors to cut thread stitches on an opaque oilskin bundle. Only hands, scissors, thread and bundle in view; no faces, writing, map or injury.',
 'Jim', 'The doctor cut the stitches.', 'The doctor cuts the packet’s stitches with scissors.'),
('b', 39, 'book-and-paper',
 'Inside are two things: a book and a sealed paper.',
 'It contained two things – a book and a sealed paper.',
 'Close object view on the Hall library table: exactly one small CLOSED plain book and one folded SEALED paper rest beside the opened oilskin wrapping. No visible writing, map, symbol, wax emblem, coins or other packet contents. No people.',
 'Jim', 'A book and a sealed paper.', 'The packet contains a closed book and one sealed paper.'),
('b', 39, 'over-the-shoulder',
 'The doctor opens the book. Jim and the squire peer over his shoulder.',
 'The squire and I peered over the doctor’s shoulder as he opened the book.',
 '{DR_LIVESEY} sits at the Hall library table holding a small book open toward himself, while {SQUIRE_TRELAWNEY} and {JIM} lean behind his shoulder to look. Camera faces the three people; the open written pages face AWAY from viewer and only the book’s plain cover and page edges are visible. Exactly three people.',
 'Jim', 'We peered over his shoulder.', 'Jim and the squire look over the doctor’s shoulder at the book.'),
('b', 39, 'scraps-of-writing',
 'The first page has scraps of writing, including “Billy Bones his fancy.” Most words are hard to understand.',
 'On the first page there were scraps of writing, one the same as the tattoo, “Billy Bones his fancy.” Most words were unintelligible.',
 'Close reaction view of {JIM} concentrating on the book held by {DR_LIVESEY} at the Hall library table. The book is entirely below the bottom crop except a plain page edge. Exactly Jim and the doctor, no tattooed body, written words or readable book surface.',
 'Jim', 'Most words were hard to understand.', 'Jim studies the captain’s difficult writing.'),
('c', 39, 'dates-and-sums',
 'The following pages contain dates, sums of money, and crosses between them.',
 'The next ten or twelve pages were filled with a curious series of entries. There was a date at one end of the line and at the other a sum of money, with a varying number of crosses between the two.',
 'In the Hall library, {DR_LIVESEY} carefully turns one page of the book while {JIM} watches. View from the front of their faces with the book open toward them, its written pages hidden from the viewer; only plain cover and page edges show. Exactly two people. No diagram of accounts, digits or crosses.',
 'Jim', 'Dates, sums, and crosses filled the pages.', 'The doctor turns a page while Jim studies the account book.'),
('c', '39-40', 'one-account-entry',
 'One entry is dated June 12, 1745. It records seventy pounds and six crosses; this is an old account date.',
 'On the 12th of June, 1745, for instance, a sum of seventy pounds had become due to someone, and there was nothing but six crosses to explain the cause.',
 'Close view of {DR_LIVESEY} indicating one place in an open book to {JIM} at the Hall library table. Camera sees faces and the plain outer cover; the written page is fully turned away. Exactly two people. No calendar, written date, numbers, crosses, coins or literal scene from the old record.',
 'Jim', 'One entry had six crosses.', 'The doctor points to one entry in the account book.'),
('c', 40, 'places-and-positions',
 'A few entries name a place, such as “Off Caracas.” Others include latitude and longitude.',
 'In a few cases, the name of a place would be added, as “Off Caracas,” or an entry of latitude and longitude.',
 '{SQUIRE_TRELAWNEY} studies the open book held by seated {DR_LIVESEY} in the Hall library. Exactly two people. The book faces them and is viewed from its plain cover side. No actual map, globe, ship, coastline, distant place or writing appears.',
 'Jim', 'Some entries gave a place or position.', 'The squire and doctor study the place information in the record.'),
('c', 40, 'nearly-twenty-years',
 'The record covers nearly twenty years. The separate amounts grow larger over time.',
 'The record lasted over nearly twenty years, the amount of the separate entries growing larger as time went on, and at the end a grand total had been made out and these words appended: “Bones, his pile.”',
 '{DR_LIVESEY} holds a small book partly open at the Hall library table while {JIM} follows the turning pages. A close view shows their attentive faces and the thick page edges, never the written surfaces. Exactly two people; no growing treasure piles, charts or time labels.',
 'Jim', 'The record covered nearly twenty years.', 'Jim watches the doctor examine the long record.'),
('c', 40, 'bones-his-pile',
 'At the end is a grand total with the words “Bones, his pile.”',
 'The record lasted over nearly twenty years, the amount of the separate entries growing larger as time went on, and at the end a grand total had been made out and these words appended: “Bones, his pile.”',
 'Close view of the hands of {DR_LIVESEY} holding a book at its final pages on the Hall library table. Only the blank outer cover and page edges face the viewer; all written surfaces face away and below crop. No people’s faces, coins, treasure heap, numbers or actual lettering.',
 'Jim', 'A grand total ended the record.', 'The doctor reaches the end of the account book.'),
('c', 40, 'squires-explanation',
 'The squire calls it an account book. He says the crosses stand for ships or towns they sank or plundered.',
 '“This is his account book,” cried the squire. “These crosses stand for the ships or towns they sank or plundered. The sums are the scoundrel’s share.',
 '{SQUIRE_TRELAWNEY} explains his reading of the account book to {DR_LIVESEY} and {JIM} in the Hall library. Exactly three people. The book’s written surface faces away. Show only this interpretation being discussed; no battle, ship, ruined town, pirate or actual account marks.',
 'The squire', 'I take the crosses to mean raids.', 'The squire explains what he thinks the account crosses mean.'),
('c', 40, 'rank-and-money',
 'The squire thinks the rising sums show Bones rising in rank. Then he is ready for the other thing in the packet, the sealed paper.',
 'As the amounts increase, he rose in rank. And now, the other.”',
 '{SQUIRE_TRELAWNEY} gestures from the closed book toward the still sealed paper on the Hall library table while {DR_LIVESEY} listens. Exactly two people. Plain book cover, opaque paper, no map, words, rank badges, coins or illustrated past events.',
 'The squire', 'And now, the other.', 'The squire turns attention from the book to the sealed paper.'),
('d', 40, 'paper-opened',
 'The doctor carefully opens the paper. An island map falls out.', map_details,
 'At the Hall library table, {DR_LIVESEY} carefully opens a folded paper enclosure while {JIM} and {SQUIRE_TRELAWNEY} watch. One folded chart slips onto the table with a plain outer fold facing the viewer; the actual chart surface remains fully hidden. Exactly three people. No coastlines, islands, chart labels or drawing visible.',
 'Jim', 'An island map fell out.', 'The doctor carefully opens the sealed paper.'),
('d', 40, 'safe-anchorage',
 'The map gives positions, depths, and coastal features. It has details for bringing a ship to a safe anchorage.', map_details,
 'Close view in the Hall library of {DR_LIVESEY} studying a large paper angled toward himself while {JIM} looks attentively beside him. Keep the entire paper below the image crop so neither written side is visible. Exactly two people. No written map surface, visible lines, symbols, coast, compass, ship or diagram.',
 'Jim', 'The map could guide a ship safely.', 'The doctor examines the map’s navigation information.'),
('d', 40, 'shape-and-size',
 'Jim describes the island as about nine miles long and five across, shaped like a fat dragon standing up.', island_shape,
 '{JIM} looks with surprise and interest toward the map at the Hall library table while {DR_LIVESEY} holds it below the image crop. Exactly two people. The actual map and all written surfaces are entirely outside view. No literal dragon, island landscape, coastline, scale or distance labels.',
 'Jim', 'About nine miles long and five across.', 'Jim considers the island’s shape and size.'),
('d', 40, 'harbors-and-spyglass',
 'It has two fine landlocked harbors and a central hill marked the Spyglass.', island_shape,
 '{SQUIRE_TRELAWNEY} and {DR_LIVESEY} look closely toward the map on the Hall library table. Exactly two people, shown from the chest upward; map lies entirely below the crop. No actual harbor, hill, coastline, ship or imaginary island scene.',
 'Jim', 'Two harbors and the Spyglass hill.', 'The two gentlemen study the island’s main features.'),
('d', '40-42', 'three-red-crosses',
 'There are three red crosses: two in the north and one in the southwest. The southwest one marks the bulk of the treasure.', red_crosses,
 '{JIM} watches {DR_LIVESEY} point toward the map below the bottom edge of a close crop in the Hall library. {SQUIRE_TRELAWNEY} leans in eagerly beside them. Exactly three people. The pointing target and the entire map surface stay outside view: no red marks, map lines, lettering, treasure or invented coordinates.',
 'Jim', 'The southwest cross marked the main treasure.', 'Jim and the squire follow the doctor’s pointing hand.'),
('d', 42, 'directions-on-back',
 'Directions on the back refer to the north cache of silver and the arms in a sandhill. Jim cannot understand them.',
 'The bar silver is in the north cache. Find it by the trend of the east hummock, ten fathoms south of the crag with the face on it. The arms are in the sandhill, N. point of north inlet cape, bearing E. and a quarter N. —‘J.F.’',
 '{DR_LIVESEY} turns a large paper over toward himself at the Hall library table; {JIM} looks puzzled beside him. Only a narrow edge of the paper is visible, with BOTH written sides concealed by the camera angle. Exactly two people. No map, letters, silver, weapons, trees, rocks, cache, or island view.',
 'Jim', 'I could not understand the directions.', 'Jim looks puzzled as the doctor studies the paper’s reverse.'),
('e', 42, 'delight-and-confusion',
 'The writing is incomprehensible to Jim. It fills the squire and doctor with delight.',
 'Brief as it was, and to me, incomprehensible, it filled the squire and Dr. Livesey with delight.',
 'In one continuous Hall library scene, {JIM} looks puzzled at left while {SQUIRE_TRELAWNEY} and {DR_LIVESEY} look delighted at the table beside him. Exactly three people. The map is entirely below the crop, with no inset or split panel.',
 'Jim', 'They were delighted; I was puzzled.', 'Jim is puzzled while the doctor and squire are delighted.'),
('e', 42, 'bristol-tomorrow',
 'The squire plans to leave for Bristol tomorrow. He boasts that they will have the best ship and crew in ten days.',
 '“Tomorrow I start for Bristol,” said the squire. “In ten days we’ll have the best ship and crew in England.',
 '{SQUIRE_TRELAWNEY} eagerly speaks to {DR_LIVESEY} and {JIM} in the Hall library. Exactly three people, still indoors at the Hall. No Bristol, ship, crew, luggage, calendar or departure scene; this is his future plan.',
 'The squire', 'Tomorrow I will start for Bristol.', 'The squire excitedly announces his plan to go to Bristol.'),
('e', 42, 'voyage-roles',
 'He assigns Jim the cabin-boy role and Livesey the ship’s-doctor role. He calls himself admiral.',
 'Hawkins shall come as cabin boy. You, Livesey, are ship’s doctor. I am admiral.',
 '{SQUIRE_TRELAWNEY} addresses {JIM} and {DR_LIVESEY} in the Hall library, gesturing toward each as he names their future jobs. Exactly three people. All wear their current ordinary clothing, no cabin-boy uniform, naval outfit, ship, costume change or title symbols.',
 'The squire', 'Hawkins will come as cabin boy.', 'The squire assigns roles for the planned voyage.'),
('e', 42, 'three-more-companions',
 'The squire says they will take Redruth, Joyce, and Hunter. He expects the treasure search to be easy.',
 'We’ll take Redruth, Joyce, and Hunter. We’ll have no difficulty in finding the spot, and money to roll in, ever after.”',
 '{SQUIRE_TRELAWNEY} speaks confidently at the Hall library table while {DR_LIVESEY} listens thoughtfully and {JIM} watches. Exactly these three people. The named servants are ONLY being discussed and do not appear. No treasure, map surface, future expedition or wealth fantasy.',
 'The squire', 'We will take Redruth, Joyce, and Hunter.', 'The squire names three more people for the expedition.'),
('e', 42, 'one-worry',
 'The doctor agrees to go, but worries about the squire. He says the squire cannot hold his tongue.',
 '“I’ll go with you,” said the doctor. “So will Jim. There’s only one man I’m afraid of.” “Name the dog, sir!” cried the squire. “You,” replied the doctor, “for you cannot hold your tongue. Others know of this paper.',
 '{DR_LIVESEY} speaks seriously to {SQUIRE_TRELAWNEY} in the Hall library while {JIM} watches. Exactly three people. The doctor directs the warning at the squire, not Jim. No tongue gesture, dog, attacker or threatening weapon.',
 'Dr. Livesey', 'You must keep this secret.', 'The doctor warns the squire about speaking too freely.'),
('e', '42-43', 'others-want-treasure',
 'The doctor warns that the inn’s attackers and their companions want the money. He says nobody should go alone.',
 'These fellows who attacked the inn tonight, and the rest who stayed aboard the lugger, are bound that they’ll get that money. None of us should go alone. Jim and I shall stick together. You take Joyce and Hunter to Bristol, and not one of us must breathe a word of what we’ve found.”',
 '{DR_LIVESEY} stands close beside {JIM}, discussing precautions with {SQUIRE_TRELAWNEY} in the Hall library. Exactly three people. A folded opaque paper rests on the table. No attackers, lugger, inn, imagined pursuit, Joyce or Hunter shown; the warning is a conversation here.',
 'Dr. Livesey', 'Stay together, and keep quiet about this.', 'The doctor explains why they must stay together and keep the discovery secret.'),
('e', 43, 'silent-promise',
 'The squire promises to be as silent as the grave. Their plan now depends on keeping the discovery secret.',
 '“I’ll be as silent as the grave,” said the squire.',
 '{SQUIRE_TRELAWNEY} responds solemnly to {DR_LIVESEY} in the Hall library, with {JIM} beside them. Exactly three people. The doctor listens to the promise. No grave, coffin, supernatural image, finger pressed on another person or visible map surface.',
 'The squire', 'I promise to keep silent.', 'The squire promises the doctor that he will keep silent.'),
]
core = {1, 2, 5, 6, 9, 11, 14, 19, 21, 23, 25, 29, 31, 32}
panel_vocab = {8:['buccaneer'], 9:['clue'], 11:['sealed'], 16:['latitude-longitude'], 19:['account-book','plundered'], 22:['anchorage','soundings'], 24:['landlocked'], 26:['cache','arms'], 27:['incomprehensible'], 29:['cabin-boy']}
panels, scenes = [], []
for n, (sec, pg, slug, cap, quote, scene, who, bub, alt) in enumerate(rows, 1):
    bubble = dict(who=who, text=bub, kind='speech', x=4, y=4, w=66, sx=30)
    if who == 'Jim': bubble['notail'] = True
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', caption=cap, book=quote, alt=alt, bubbles=[bubble])
    if n in core: p['core'] = True
    if n in panel_vocab: p['vocab'] = panel_vocab[n]
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0], scene.replace('{SQUIRE_TRELAWNEY}', HALL_SQUIRE) + EDGE))

quiz = [
(1, 'Where has Dr. Livesey gone for the evening?', ['To the Hall with the squire', 'To the inn', 'To Bristol docks', 'To a ship at sea'], 0, 'He has gone to the Hall to pass the evening with the squire.'),
(2, 'Where are the doctor and squire sitting?', ['In a kitchen', 'On either side of a bright fire in the library', 'On a ship’s deck', 'Under a bridge'], 1, 'They sit in the library on either side of a bright fire.'),
(5, 'What does Dr. Livesey do when he hears about Jim’s mother?', ['Draws his sword', 'Rings a bell', 'Slaps his thigh', 'Runs outside'], 2, 'Dr. Livesey slaps his thigh in approval.'),
(7, 'What does Jim eat for supper?', ['Fish soup', 'Roast beef', 'Bread and cheese', 'A big pigeon pie'], 3, 'Jim makes a hearty supper of pigeon pie.'),
(9, 'Where does the squire offer to fit out a ship?', ['Bristol', 'The hamlet', 'Caracas', 'Black Hill Cove'], 0, 'He offers to fit out a ship in Bristol if they have a clue.'),
(10, 'What does the doctor use to cut the packet’s stitches?', ['A pocket knife', 'His medical scissors', 'A sword', 'A broken shell'], 1, 'The doctor cut the stitches with his medical scissors.'),
(11, 'Which two things are inside the packet?', ['A watch and compass', 'A key and a knife', 'A book and a sealed paper', 'A coin and a shell'], 2, 'It contains a book and a sealed paper.'),
(14, 'What appears between the dates and sums in the entries?', ['A row of letters', 'Pictures of birds', 'Names of doctors', 'A varying number of crosses'], 3, 'There is a varying number of crosses between the date and sum of money.'),
(17, 'About how long does the account record last?', ['Nearly twenty years', 'One week', 'Three months', 'Two days'], 0, 'The record lasts over nearly twenty years.'),
(18, 'What has been made out at the end of the record?', ['A recipe', 'A grand total', 'A song', 'A ship’s portrait'], 1, 'A grand total has been made out at the end.'),
(19, 'What does the squire say the account crosses stand for?', ['Birthday gifts', 'Doctor’s visits', 'Ships or towns they sank or plundered', 'Meals bought at the inn'], 2, 'The squire says the crosses stand for ships or towns they sank or plundered.'),
(21, 'What falls out when the doctor opens the paper?', ['A gold necklace', 'A pistol', 'A compass', 'The map of an island'], 3, 'The map of an island falls out.'),
(23, 'About how large is the island?', ['Nine miles long and five across', 'One mile from tip to tip', 'A hundred miles from coast to coast', 'The size of a small garden'], 0, 'It is about nine miles long and five across.'),
(24, 'What is the hill in the center marked?', ['The Hall', 'The Spyglass', 'The Admiral Benbow', 'Caracas'], 1, 'The central hill is marked the Spyglass.'),
(25, 'Where are the three red crosses?', ['All beside the southern shore', 'All around the central hill', 'Two in the north and one in the southwest', 'Two in the east and one in the southeast'], 2, 'Two crosses are in the north and one is in the southwest.'),
(27, 'How does the writing seem to Jim?', ['Plain and familiar', 'Funny', 'Boring', 'Incomprehensible'], 3, 'Jim finds it incomprehensible while the gentlemen are delighted.'),
(28, 'When does the squire say he will start for Bristol?', ['Tomorrow', 'After a month', 'At once before supper', 'Next winter'], 0, 'The squire says he will start tomorrow.'),
(29, 'What role does the squire assign to Jim?', ['Admiral', 'Cabin boy', 'Ship’s doctor', 'Gamekeeper'], 1, 'Hawkins shall come as cabin boy.'),
(30, 'Which three people does the squire say they will take?', ['Dance, Pew, and Black Dog', 'The maid, Taylor, and Jim’s mother', 'Redruth, Joyce, and Hunter', 'Flint, Blackbeard, and Bones'], 2, 'He names Redruth, Joyce, and Hunter.'),
(32, 'Who does the doctor say will stick together?', ['The squire and Flint', 'Dance and the maid', 'Hunter and Pew', 'Jim and Dr. Livesey'], 3, 'The doctor says that Jim and he shall stick together.'),
]
ev_override = {
1:'His maid told us that he had gone to the Hall to pass the evening with the squire.',
10:'It was sewn together, and the doctor had to cut the stitches with his medical scissors.',
14:'There was a date at one end of the line and at the other a sum of money, with a varying number of crosses between the two.',
19:'“This is his account book,” cried the squire. “These crosses stand for the ships or towns they sank or plundered.',
28:'“Tomorrow I start for Bristol,” said the squire.',
29:'Hawkins shall come as cabin boy.',
30:'We’ll take Redruth, Joyce, and Hunter.',
32:'Jim and I shall stick together.',
}
mc, counts = [], {}
for i, (pn,q,o,a,why) in enumerate(quiz,1):
    p=panels[pn-1]
    it=dict(id=f'mc-{i}',q=q,o=o,a=a,src='Practice',evidence=ev_override.get(pn,p['book']),why=why+f' (p. {p["pg"]}).',pg=p['pg'],panel=pn)
    count=counts.get(p['sec'],0)
    if count<2: it['sec']=p['sec']
    counts[p['sec']]=count+1
    mc.append(it)
# A citation can be narrower than its teaching panel when the quiz evidence is one short sentence.
mc[19]['pg']=43
mc[19]['why']='The doctor says that Jim and he shall stick together. (p. 43).'
fib_specs=[
(2,'The squire and doctor sit in the Hall’s library.',True,'They sit in the library on either side of a bright fire.'),
(5,'The squire cries “Bravo!” when he hears about Jim’s mother.',True,'The squire cries “Bravo!”'),
(10,'The doctor opens the sewn packet with a sword.',False,'He cut the stitches with his medical scissors.'),
(11,'The packet contains a book and a sealed paper.',True,'It contains these two things.'),
(17,'The account record covers nearly twenty years.',True,'The record lasts over nearly twenty years.'),
(23,'The island is about five miles long and nine across.',False,'It is about nine miles long and five across.'),
(25,'Two red crosses are in the north and one in the southwest.',True,'That is where the three red crosses appear.'),
(29,'The squire assigns Jim the role of ship’s doctor.',False,'He says Hawkins will come as cabin boy; Livesey is ship’s doctor.'),
(30,'The squire plans to take Redruth, Joyce, and Hunter.',True,'He names all three.'),
(33,'The squire promises to tell everyone about the discovery.',False,'He promises to be as silent as the grave.'),
]
tf=[]
for i,(pn,stmt,a,why) in enumerate(fib_specs,1):
    p=panels[pn-1]
    tf.append([stmt,a,('True. ' if a else 'Fib. ')+why+f' (p. {p["pg"]}).',dict(id=f'tf-{i}',src='Practice',evidence=('We’ll take Redruth, Joyce, and Hunter.' if pn==30 else p['book']),pg=p['pg'],panel=pn)])
vdefs=[
('buccaneer','buccaneer','A pirate.',39),
('clue','clue','A piece of information that helps solve a mystery.',39),
('sealed','sealed','Closed so the contents stay inside until it is opened.',39),
('latitude-longitude','latitude and longitude','Numbers that describe a position on Earth.',40),
('account-book','account book','A book that records money received or owed.',40),
('plundered','plundered','Took goods by force.',40),
('anchorage','anchorage','A place where a ship can anchor.',40),
('soundings','soundings','Measurements of water depth.',40),
('landlocked','landlocked','Almost surrounded by land; here, the harbors are sheltered by land.',40),
('cache','cache','A hidden store of supplies or valuables.',42),
('arms','arms','Weapons.',42),
('incomprehensible','incomprehensible','Impossible to understand.',42),
('cabin-boy','cabin boy','A young helper aboard a ship.',42),
]
vocab={k:dict(w=w,d=d,src=f'Meaning written for this comic from the Reader context (p. {pg}).') for k,w,d,pg in vdefs}
fill_specs=[
[(2,'library','When we arrived there, the servant showed us into the library where the squire and Dr. Livesey sat on either side of a bright fire.'),
 (10,'scissors','It was sewn together, and the doctor had to cut the stitches with his medical scissors.'),
 (11,'book','It contained two things – a book and a sealed paper.'),
 (17,'total','The record lasted over nearly twenty years, the amount of the separate entries growing larger as time went on, and at the end a grand total had been made out and these words appended: “Bones, his pile.”')],
[(28,'Bristol','“Tomorrow I start for Bristol,” said the squire.'),
 (29,'boy','Hawkins shall come as cabin boy.'),
 (32,'alone','None of us should go alone.'),
 (33,'silent','“I’ll be as silent as the grave,” said the squire.')],
]
fill=dict(title='Fill in the book’s words',intro='Practice written for this comic. Choose the exact word for each book sentence. One word in each bank is extra.',banks=[])
for bi,group in enumerate(fill_specs,1):
    bank=dict(id=f'fill-bank-{bi}',title=f'Book words {bi}',extra=['fire' if bi==1 else 'pigeon'],items=[])
    for pn,a,sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}',src='book',practice=True,pg=43 if pn==32 else panels[pn-1]['pg'],s=re.sub(r'\b'+re.escape(a)+r'\b','___',sentence,count=1),a=[a]))
    fill['banks'].append(bank)
keys=json.loads((W/'keys.json').read_text())
qa=dict(title='Answer in your own words',intro='All four questions are word for word from Alice R. Marshall’s Teacher’s Guide. The first three models are the guide’s printed answers. The fourth is a sample written for this comic because the guide prints no answer.',items=[])
qa_look={
1:[('The doctor slaps his thigh.',38),('The squire cries Bravo.',38)],
2:[('A safe anchorage and the Spyglass hill.',40),('The three red crosses and the treasure words.', '40-42')],
3:[('Jim will come as cabin boy.',42),('The squire names the role for Hawkins.',42)],
4:[('Other men know about the paper and want the money.','42-43'),('The doctor says to go together and keep silent.',43)],
}
for i in range(1,5):
    record=keys['studyResponses'].get(f'tg-ch06-q{i}') or keys['unansweredStudyQuestions'][0]
    model=record.get('response')
    if i==4:
        model='Other men know about the paper and are determined to get the money. The doctor says none of the party should go alone or tell what they have found. He is afraid the squire will talk too much.'
    qa['items'].append(dict(id=f'qa-{i}',core=True,tgq=i,tgSection='Questions on Chapter 6: "The Captain’s Papers"',q=record['question'],model=model,modelSrc='tg' if i<4 else 'sample',look=[dict(point=t,pg=p) for t,p in qa_look[i]]))
qa['items'][3]['note']='The guide supplies no printed answer to this question. This sample follows the doctor’s warning in the Reader.'
qae={
'qa-1':[[38,panels[4]['book']]],
# Q2 is an exact printed guide model. Its complete map sentence crosses blank p.41;
# qa-check's two-page evidence window cannot represent it. Do not truncate or alter the source.
'qa-3':[[42,'Hawkins shall come as cabin boy.']],
'qa-4':[[42,'“You,” replied the doctor, “for you cannot hold your tongue. Others know of this paper.'],
         ['42-43','Others know of this paper. These fellows who attacked the inn tonight, and the rest who stayed aboard the lugger, are bound that they’ll get that money.'],
         [43,'None of us should go alone. Jim and I shall stick together. You take Joyce and Hunter to Bristol, and not one of us must breathe a word of what we’ve found.”']],
}
deep=[
 dict(id='deep-why',level='why',q='Why does the doctor insist on secrecy and staying together?',starter='The doctor is worried because...',
      premises=[dict(text=panels[31]['book'],pg='42-43')],
      look=[dict(point='Others know of the paper and want the money.',pg='42-43'),dict(point='The doctor’s plans for going together and staying silent.',pg=43)],
      talk='Explain how each precaution responds to the danger he names.'),
 dict(id='deep-compare',level='compare',q='How do Jim and the two gentlemen respond differently to the map’s directions?',starter='To Jim the writing is... while the gentlemen...',
      premises=[dict(text='it filled the squire and Dr. Livesey with delight.',pg=42)],
      look=[dict(point='Jim cannot understand the writing.',pg=42),dict(point='The squire and doctor are delighted.',pg=42)],
      talk='What does this difference show about what Jim understands at this moment?'),
 dict(id='deep-whatif',level='whatif',q='What might happen if the squire talks openly about the map?',starter='If the squire tells people, the other men might...',
      premises=[dict(text='“You,” replied the doctor, “for you cannot hold your tongue. Others know of this paper.',pg=42),dict(text=panels[31]['book'],pg='42-43')],
      look=[dict(point='You considered what the men who want the money might learn.',pg='42-43'),dict(point='You used the doctor’s warning to support a possibility.',pg='42-43')],
      talk='This is a prediction. The chapter ends with a promise, not proof of what will happen.'),
 dict(id='deep-judge',level='judge',q='Is the squire wise to promise that finding the treasure will be easy? Use two details.',starter='I think his promise is... because...',
      premises=[dict(text=panels[29]['book'],pg=42),dict(text=panels[31]['book'],pg='42-43')],
      look=[dict(point='The squire’s confident promise about finding the spot.',pg=42),dict(point='The doctor’s warning about other men who want the money.',pg='42-43')],
      talk='You may be hopeful or doubtful. Keep the squire’s promise separate from a guaranteed result.'),
]
order=dict(title='Put the discoveries in order',prompt='Follow the evening at the Hall. The old dates in the account book are not dates for this evening.',steps=[])
for i,(pn,text) in enumerate([(1,'The maid tells them the doctor is at the Hall.'),(4,'Dance tells the two gentlemen his story.'),(7,'Jim eats pigeon pie.'),(10,'The doctor cuts the packet’s stitches.'),(12,'They look through the book.'),(21,'The doctor opens the sealed paper.'),(33,'The squire promises to keep silent.')],1):
    it=dict(id=f'event-{i}',text=text,evidence=panels[pn-1]['book'])
    if i>1: it['after']=f'event-{i-1}'
    order['steps'].append(it)
cause=[
 dict(id='cause-eyebrows',cause='The squire’s eyebrows move readily.',effect='This gives him a look of temper.',evidence='His eyebrows moved readily, and this gave him a look of temper.'),
 dict(id='cause-courage',cause='They hear how Jim’s mother went back to the inn.',effect='The doctor slaps his thigh and the squire cries Bravo.',evidence=panels[4]['book']),
 dict(id='cause-stitches',cause='The bundle is sewn together.',effect='The doctor has to cut the stitches with medical scissors.',evidence='It was sewn together, and the doctor had to cut the stitches with his medical scissors.'),
]
book_quotes=[
 dict(id='quote-squire-tomorrow',quote='Tomorrow I start for Bristol,',who='The squire',options=['The squire','The doctor','Jim'],pg=42,attribution='“Tomorrow I start for Bristol,” said the squire.'),
 dict(id='quote-doctor-agrees',quote='I’ll go with you,',who='The doctor',options=['Jim','The doctor','The squire'],pg=42,attribution='“I’ll go with you,” said the doctor.'),
 dict(id='quote-squire-silent',quote='I’ll be as silent as the grave,',who='The squire',options=['The doctor','Jim','The squire'],pg=43,attribution='“I’ll be as silent as the grave,” said the squire.'),
]
lesson=dict(meta=dict(standard=2,pages='37 to 43',requireRefs=True),sections=sections,panels=panels,vocab=vocab,cards=list(vocab),matchWords=True,
            mc=dict(mode='boss',intro='Practice written for this comic from the Reader. Follow the packet’s contents and the plans made at the Hall.',items=mc),
            tf=dict(mode='fib',intro='Practice written for this comic. Separate the discoveries from the characters’ hopes and warnings.',items=tf),
            fill=fill,qa=qa,deep=deep,order=order,cause=cause,bookQuotes=book_quotes,
            comicSays=dict(panels=[5,6,8,9,19,20,28,29,30,31,32,33],alias={'The squire':'Squire Trelawney'}),badge=dict(name='Careful Keeper of the Captain’s Papers'))
fix=W/'layout-fixes.json'
if fix.exists():
    for p in panels:
        for ix,v in json.loads(fix.read_text()).get(Path(p['img']).stem,{}).items():p['bubbles'][int(ix)].update(v)
CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=1)+';\n')
(W/'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug,scene in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qae,ensure_ascii=False,indent=1)+'\n')
exceptions=[f'vocab|{k}|Meaning written for this comic and checked in Reader context, printed p. {pg}.' for k,w,d,pg in vdefs]
exceptions+=['neg|mc-19|The evidence for this question is the positive sentence naming Redruth, Joyce, and Hunter; the negative in the teaching panel only qualifies the squire’s confidence about difficulty.']
(W/'align-exceptions.txt').write_text('\n'.join(exceptions)+'\n')
(W/'PANEL-PLAN.md').write_text('''# Chapter 6 panel plan

33 pictures in Reader order: A 7 Hall-arrival panels; B 6 packet-opening panels; C 7 account-book panels; D 6 map-discovery panels; E 7 plans-and-warning panels. Fourteen core panels cover all sections.

20 Boss Practice questions; 10 Fact-or-Fib Practice items; 2 checkpoints per section; 8 book-word fill-ins; 13 vocabulary cards; 4 verbatim guide Q&A questions, all core; 3 printed guide models plus Q4 as an evidenced sample; 4 deep questions; order/cause/word-match/comic-speaker/book-quotation games.

No rendered map is required: the lesson tests the Reader’s verbal description, not map-reading or an asserted island coordinate. AI scenes show the characters’ handling and reactions, with all map and account surfaces inward or outside the crop. No AI chart, diagram, lettering or invented coordinates. The map’s exact stated features remain in the book text. A future actual map would need the approved SVG workflow and coordinator involvement, not invented geography.

The Hall squire uses a local ordinary-gentleman costume override; the frozen shared profile’s sea-officer clothing belongs to Bristol later. The 1745 date is explicitly an old account entry, not the adventure’s date. The squire’s account interpretation, promises about ships and treasure, and the doctor’s precautions remain attributed to their speakers.
''')
readme=['# Chapter 6: panel-to-page rows','','| Panel | Picture | Printed Reader page | Main idea |','|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['','## Teacher Guide and Reader decisions','',
 '- All four guide questions remain word for word from guide PDF p.22. Q1–3 preserve the printed models. Q4 has no printed answer and uses an explicitly labeled sample with verbatim Reader evidence.',
 '- Guide Q2’s exact model is checked manually against pp.40–42. The red-cross sentence crosses blank p.41; qa-check supports only a cited page plus the next page. No qa-evidence entry is needed for this exact guide model, and no source sentence was altered to fit the checker. Its checklist cites pp.40–42.',
 '- The guide summary puts the meeting at Dr. Livesey’s. The Reader says his maid sends Jim and Dance to the Hall, where the meeting is in the library. The comic follows the Reader (p.37).',
 '- The squire’s explanation of crosses, shares and rising rank remains his interpretation. The comic does not present a confirmed count of ships or towns for any entry.',
 '- June 12, 1745 is a date inside the old account book, not the adventure’s current year. The opening year remains unspecified. The record lasts nearly, not exactly, twenty years.',
 '- The island is about nine miles long and five across. Its map has two landlocked harbors, the central Spyglass, exactly three red crosses (two north, one southwest), and the southwest treasure note. These are text facts; no invented map, scale or coordinates are drawn.',
 '- No actual diagram or map is pedagogically required for the Reader-based questions. All AI prompts hide map/chart/account surfaces. This avoids AI maps and lettering. A drawn map would require the approved SVG tool, not AI; no tool or shared-source change is made.',
 '- The squire has not departed for Bristol. A local prompt override removes the later blue sea-officer costume from his Hall appearance, retaining the frozen profile’s height and expressive face. Shared characters.json remains unchanged.',
 '- Statements about the best ship in ten days and easy treasure are the squire’s plans and boasts. The doctor’s concern is his loose tongue, followed by his warning that others want the money, and his directions to stay together and keep silent.',
 '- Cross-page quotations cite pp.39–40 for the dated entry, pp.40–42 for the red-cross sentence, and pp.42–43 for the enemies and precautions. Printed pp.41,44,45 have no chapter narrative; meta.pages ends at narrative p.43.',
 '- All scored items are original Practice, with Reader evidence. Fill-ins use src:book and practice:true. keys.json remains unchanged and has no official scored answers. Vocabulary meanings are explicitly authored and covered by the frozen brief’s required vocab exceptions.', '']
(W/'readme-rows.md').write_text('\n'.join(readme))
print(f'Chapter 6: {len(panels)} pictures; {len(core)} core; {len(mc)} Boss; {len(tf)} Fact/Fib; 8 fills; 4 guide Q&A; 4 deep.')
