#!/usr/bin/env python3
"""Build Chapter 5 from this lane's verified Reader and guide extracts."""
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch05-last-blind-man'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. '
        'No animals, vessels, buildings, village, town or distant houses unless this scene names them. '
        'One natural continuous full-bleed illustration, painted edge to edge. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, inset panel, margin or blank band. '
        'Keep every face and the main action below the upper 30 percent, with the same setting continuing above. '
        'No blood, exposed wound, corpse, cruel contact or supernatural figure.')
sections = {
    'a': 'Jim watches the raid',
    'b': 'The missing thing',
    'c': 'Warnings and a quarrel',
    'd': 'The riders arrive',
    'e': 'Jim chooses whom to trust',
}
# Section, printed page, slug, caption, verbatim book passage, scene, speaker, bubble, alt.
rows = [
('a', 30, 'curiosity',
 'Jim is afraid, but his curiosity is stronger. He wants to see what is happening.',
 'My curiosity was stronger than my fear.',
 '{JIM} crouches alone at a low roadside earth bank in the misty night, looking alert and worried. A close view shows only Jim, bank and road; no imagined danger or other people.',
 'Jim', 'I want to know what happens.', 'Jim peers anxiously from a low roadside bank.'),
('a', 30, 'road-before-door',
 'He creeps back to the bank. From there, he can watch the road in front of the inn.',
 'I crept back to the bank, where I could see the road before our door.',
 '{JIM} crouches below a roadside earth bank, looking across the empty road at the door of {ADMIRAL_BENBOW} at night. The view follows his hidden position; no people at the inn yet.',
 'Jim', 'I can see our door from here.', 'Jim watches the inn door from behind the bank.'),
('a', 30, 'three-men',
 'Seven or eight enemies arrive. Jim sees three holding hands, with the blind man in the middle.',
 'Soon seven or eight of my enemies arrived, running hard. Three men ran together, hand in hand. I made out through the mist that the middle man was the blind beggar.',
 'Cropped night road view of exactly THREE running adults, with {PEW} in the middle holding one companion’s hand on each side. The two unnamed seamen guide him through thin mist. Other arrivals remain entirely outside the crop; do not imply these three are the whole group. No Jim or inn in view.',
 'Jim', 'The blind man is between two men.', 'Two seamen guide Pew by the hands as they run.'),
('a', '30-31', 'open-door',
 'The men pause at the open door. The blind man shouts at them to go inside.',
 'They made a rush upon the inn, then paused, as if they were surprised to find the door open. “In, in, in!” the blind man shouted, and he cursed them for their delay.',
 'At the open door of {ADMIRAL_BENBOW} in the misty night, {PEW} stands in the road shouting while two unnamed seamen pause on the threshold. These two are a cropped portion of the group; all others are outside the view. No weapon use or victim visible.',
 'Pew', 'Go inside!', 'Pew urges two companions through the inn’s open door.'),
('a', 31, 'search-orders',
 'A shout announces Bill’s death. The blind man orders a search of Bill and the chest.',
 'There was a cry of surprise, and a shout from the house: “Bill’s dead.” “Search him, you shirking lubbers, and the rest of you get the chest,” the blind man cried.',
 '{PEW} stands alone in the road outside {ADMIRAL_BENBOW}, facing its open door and giving forceful orders with his free hand while holding his stick low. The room and every other person are outside the crop. Do not show Bill’s body or any search of a body.',
 'Pew', 'Search him! Get the chest!', 'Pew gives search orders from the road.'),
('a', 31, 'rattling-stairs',
 'Jim hears the men’s feet rattling up the stairs. Sound helps him follow the raid from hiding.',
 'I could hear their feet rattling up our stairs.',
 'Close view of the booted feet and trouser cuffs of exactly two unnamed seamen going UP the wooden staircase inside {ADMIRAL_BENBOW}. Bodies and faces are outside the crop. The upper area is the quiet continuous stairwell wall. No Jim, chest or other props.',
 'Jim', 'I hear them on our stairs.', 'Two pairs of feet climb the inn stairs.'),
('a', 31, 'broken-window',
 'The captain’s window opens with a crash. A man leans out to speak to the blind man below.',
 'The window of the captain’s room was thrown open with a slam and a jingle of broken glass. A man leaned out into the moonlight and addressed the blind beggar below.',
 'Night exterior close view of one unnamed seaman leaning cautiously from the open upstairs window of {ADMIRAL_BENBOW}. A few broken windowpane edges remain in the wooden frame, with no injury. The man looks downward to someone outside the crop; no other person visible.',
 'Jim', 'A man calls from the window.', 'A seaman leans from the broken upstairs window.'),
('b', 31, 'chest-searched',
 'The man calls the blind man Pew. Someone has already searched the captain’s chest.',
 '“Pew,” he cried, “Someone’s already been through the chest.”',
 'Inside the captain’s upstairs room at {ADMIRAL_BENBOW}, one unnamed seaman examines an open wooden sea chest while turning toward the open window. Do not show contents, a map or writing; the man’s hands stay above the chest rim. No other people.',
 'The seaman', 'Someone has searched the chest.', 'A seaman examines the open chest in the captain’s room.'),
('b', 31, 'flints-fist',
 'The money is still there. Pew wants something he calls “Flint’s fist.” Its meaning is still a mystery here.',
 '“The money’s there.” The blind man cursed the money. “Flint’s fist, I mean,” he cried.',
 'Close view of {PEW} alone in the road outside {ADMIRAL_BENBOW}, speaking angrily upward toward the window outside the crop. His empty free hand is open as he rejects the news about money. No coins, paper, map, literal fist symbol or imagined treasure.',
 'Pew', 'I mean Flint’s fist!', 'Pew angrily calls up toward the window.'),
('b', 31, 'nothing-left',
 'Pew asks whether the missing thing is on Bill. A voice says Bill has already been searched.',
 '“You below there, is it on Bill?” cried the blind man again. A voice answered, “Bill’s been searched already,” said he. “Nothing left.”',
 '{PEW} stands alone by the open entrance to {ADMIRAL_BENBOW}, turning his head toward an unseen voice inside. The doorway interior is dark and empty within the crop. No corpse, searching hands, chest or paper.',
 'Pew', 'Is it on Bill?', 'Pew listens toward the inn doorway.'),
('b', '31-32', 'find-the-boy',
 'Pew blames Jim. He orders the men to scatter, find Jim and his mother, and clear the house.',
 '“It’s that boy. I wish I had put his eyes out!” cried the blind man. “They were here no time ago. Scatter, lads, and find ‘em. Clear the house out!” ordered Pew, striking his stick on the road.',
 '{PEW} stands in the road before {ADMIRAL_BENBOW} and strikes the GROUND with his walking stick while two unnamed seamen turn toward the open door. The stick touches only the road; no Jim, mother, person being struck or injury.',
 'Pew', 'Scatter and find them!', 'Pew strikes his stick on the road while ordering a search.'),
('b', 32, 'ransacked-inn',
 'The search wrecks the inn. Furniture is thrown over, and doors are kicked in.',
 'There was a great to-do through all our old inn. Furniture was thrown over, doors kicked in.',
 'Empty parlor of {ADMIRAL_BENBOW} after the search: a wooden table and chairs lie overturned, and an interior wooden door hangs damaged at its frame. No people, flames, blood, chest, coins or writing. Show disorder and property damage without action.',
 'Jim', 'They are smashing our inn.', 'Overturned furniture and a damaged door fill the empty parlor.'),
('b', 32, 'search-fails',
 'The men return to the road. They say Jim and his mother are nowhere to be found.',
 'The men came out again and declared that we were nowhere to be found.',
 'Exactly two unnamed seamen emerge from the open door of {ADMIRAL_BENBOW} and report to {PEW} standing in the road. They are a cropped part of the group; no hidden Jim or mother appears in the picture.',
 'The seaman', 'We cannot find them.', 'Two seamen return to Pew with an unsuccessful search report.'),
('b', 32, 'whistle-warning',
 'A whistle sounds twice from the hillside. The men understand it as a warning of danger.',
 'Just then a whistle was clearly audible through the night, this time twice repeated. It was a signal from the hillside, and, from its effect on the buccaneers, a signal to warn them of approaching danger.',
 'Exactly two unnamed seamen stand in the road at night and turn their heads alertly toward a dark hillside beyond. The unseen whistler stays entirely outside the view. No written sound effects, musical marks, weapon, horses or buildings.',
 'Jim', 'The whistle warns them of danger.', 'Two seamen listen toward the hillside at night.'),
('c', 32, 'uncertain-men',
 'Pew still wants a search. Two men look around while watching for danger; the others hesitate.',
 'Two men began to look, but with half an eye to danger all the time, while the rest stood in the road, uncertain what to do.',
 'Exactly two unnamed seamen search the roadside beside {ADMIRAL_BENBOW} at night, one looking behind a low bank and the other glancing nervously toward the hill. All other men are outside this tight crop; no Jim or mother visible.',
 'Jim', 'They search, but watch for danger.', 'Two seamen search cautiously while looking toward the hill.'),
('c', 32, 'rich-as-kings',
 'Pew says the missing thing could make them as rich as kings. He calls the men cowardly for delaying.',
 '“You have your hands on thousands, you fools, and you hang a leg! You’d be as rich as kings if you could find it, and you stand there skulking.”',
 'Close view of {PEW} in the road at night speaking insistently to one unnamed seaman who stands listening with tense posture. Pew grips his stick near the ground. No treasure, coins, crowns, imagined kings, injuries or other people.',
 'Pew', 'You could be as rich as kings!', 'Pew argues fiercely with a hesitant companion.'),
('c', 33, 'take-the-coins',
 'The men want to leave with the doubloons. One urges Pew to take the coins and stop shouting.',
 '“Hang it, Pew, we’ve got the doubloons!” grumbled one. “They might have hid the blessed thing,” said another. “Take the coins, Pew, and don’t stand there squalling.”',
 'Exactly two unnamed seamen stand facing {PEW} in the moonlit road. One points away along the road while the other gestures impatiently with open hands. Keep all hands empty; no visible quantity of coins, bags or treasure is asserted.',
 'The seaman', 'Take the coins, Pew. Let’s go.', 'Two companions urge Pew to leave.'),
('c', 33, 'pews-anger',
 'Pew becomes so angry that he strikes at his companions with his stick.',
 'Pew’s anger rose so high that he struck at them right and left in his blindness.',
 'Safe moment before contact: {PEW} angrily raises his walking stick while two unnamed seamen step back beyond its reach in the road at night. No strike landing, pain, bruise, injury or body contact. His green shade covers both eyes and nose.',
 'Jim', 'His anger turns into blows.', 'Pew raises his stick as two companions recoil out of reach.'),
('c', 33, 'catch-the-stick',
 'The men threaten Pew. They try to catch his stick and take it away, but fail.',
 'They, in turn, cursed the blind man, threatened him in horrid terms, and tried in vain to catch his stick and take it from him.',
 'Safe non-contact night scene of {PEW} holding his stick away from two unnamed seamen. Their open hands reach toward the stick but remain well short of it. Exactly three people; no blow, wrestling contact, injury or weapons beyond the walking stick.',
 'Jim', 'They try to take his stick.', 'Two seamen reach toward Pew’s stick without catching it.'),
('c', 33, 'galloping-sound',
 'Jim says their quarrel saves him and his mother. While the men argue, galloping horses approach.',
 'This quarrel saved us. For while it was raging, another sound came from the top of the hill – galloping horses.',
 '{JIM} crouches alone behind the roadside bank at night, head turned toward the unseen sounds coming from the hill. His expression changes from fear to alert hope. Keep arguing men and all horses outside the crop; no visible rescue yet.',
 'Jim', 'Now I hear galloping horses.', 'Jim listens alertly from his hiding place.'),
('c', 33, 'last-signal',
 'A pistol shot is the last warning. The buccaneers run in every direction.',
 'A pistol shot came from the hedge, and that was plainly the last signal of danger. The buccaneers ran in every direction, one seaward along the cove, one slant across the hill, and so on, so that in half a minute only Pew remained.',
 'Night road beside the cove: exactly two unnamed seamen run away in different directions, one downhill toward the water and one diagonally up the hill. These are two of the fleeing group, cropped away from the others. The hedge is visible but the shooter and pistol are entirely offstage. No gunfire, impact or Pew in this crop.',
 'Jim', 'The men scatter and run.', 'Two buccaneers flee in different directions.'),
('d', 33, 'pew-deserted',
 'The men leave Pew behind. He taps up and down the road, desperately calling for them.',
 'They had deserted him. But he tapped up and down the road in a frenzy, calling for his comrades.',
 '{PEW} alone on the empty moonlit road, tapping with his walking stick and calling anxiously into the night. No other people, horses, buildings, imagined companions or injuries. Keep his human face and posture ordinary, not monstrous.',
 'Pew', 'Where are my mates?', 'Pew calls for companions on an empty road.'),
('d', 33, 'wrong-turn',
 'Pew takes a wrong turn and runs close past Jim. He calls for Johnny, Black Dog and Dirk.',
 'Finally he took a wrong turn, and ran a few steps past me, crying: “Johnny, Black Dog, Dirk, don’t leave old Pew, mates!”',
 '{PEW} runs along the night road past the low bank where {JIM} crouches hidden. Jim stays still beneath the bank’s edge and Pew does not notice him. Exactly these two people; none of the companions being called for is present.',
 'Pew', 'Don’t leave me, mates!', 'Pew passes close to hidden Jim while calling for his companions.'),
('d', 33, 'riders-downhill',
 'Four or five riders gallop down the slope. Help is arriving, but Pew is still in the road.',
 'Just then four or five riders swept at full gallop down the slope.',
 'Night view of exactly FOUR horse riders galloping DOWN a country slope: {DANCE}, two other adult revenue officers, and the young male messenger who had gone to the doctor. This chooses one of the book’s allowed four-or-five totals. Four people on four horses, everyone fully seated, with no Pew, Jim, weapon use or collision visible.',
 'Jim', 'Riders are coming down the hill.', 'Four riders gallop downhill in the night.'),
('d', 34, 'the-ditch',
 'Pew realizes his mistake. He turns, rolls into a ditch, then scrambles up again.',
 'Pew sensed his error, turned with a scream, and rolled into the ditch. He was on his feet again in a second, and made another dash, utterly bewildered, right under one of the horses.',
 'Safe pause before the later accident: {PEW} is alone, upright and scrambling out of a shallow roadside ditch at night. His cloak and walking stick are intact. No horses, riders, falling body, impact or injury in this crop.',
 'Jim', 'He scrambles out of the ditch.', 'Pew scrambles upright out of the roadside ditch.'),
('d', 34, 'rider-tries',
 'Confused, Pew runs under one horse. Its rider tries to save him, but cannot stop the accident.',
 'He was on his feet again in a second, and made another dash, utterly bewildered, right under one of the horses. The rider tried to save him, but in vain. Down went Pew with a cry that rang high into the night.',
 'Reaction-only close crop of one unnamed adult revenue officer’s shocked face and upper body as he pulls his reins back, with only his horse’s neck at the bottom edge. Pew and the accident are entirely outside the picture. No fallen person, horse hooves, impact, blood or injuries.',
 'Jim', 'The rider tries to save him.', 'A shocked rider pulls back his reins.'),
('d', '34-35', 'jim-hails',
 'Jim calls to the horrified riders. One is the messenger. The rest are revenue officers he met on the way; news of the lugger had started them in this direction.',
 'I leaped to my feet and hailed the riders. They were horrified at the accident. One was the lad that had gone to Dr. Livesey’s. The rest were revenue officers whom he had met by the way. News of the lugger in Kitt’s Hole had found its way to Supervisor Dance and started him in our direction.',
 '{JIM} stands by the roadside bank raising one hand to {DANCE} and the young male messenger, both halted on their horses. Two people on two horses plus standing Jim. Other riders and the accident are entirely outside this close crop; no body or injury visible.',
 'Jim', 'I am here!', 'Jim hails Supervisor Dance and the young messenger.'),
('d', 35, 'mother-revives',
 'Pew is dead. Jim’s mother is carried to the hamlet, where cold water and salts bring her round.',
 'Pew was dead. We carried my mother up to the hamlet, and a little cold water and salts brought her back again.',
 'Quiet aftermath in a simple room in the hamlet: {MRS_HAWKINS} is awake and seated, with {JIM} beside her and a plain bowl of water nearby. Show only these two people. No salts procedure, unconscious body, Pew, doctor, modern medicine or celebration.',
 'Jim', 'Mother is awake again.', 'Jim sits beside his revived mother in the hamlet.'),
('e', 35, 'dance-at-cove',
 'Dance rides to Kitt’s Hole. The lugger is already moving away, though it is still close to shore.',
 'In the meantime the supervisor rode on to Kitt’s Hole. By the time he got there the lugger was underway, though still close in.',
 '{DANCE} sits on his halted horse at the moonlit shore of Kitt’s Hole, looking toward one small wooden sailing lugger close offshore and already moving away. One adult, one horse, one sailing vessel; no visible crew, flags, ship names, other boats or buildings.',
 'Jim', 'When Mr. Dance got there, the lugger was already moving.', 'Dance watches a lugger moving away from the shore.'),
('e', 35, 'lugger-escapes',
 'A voice threatens Dance, and a bullet whistles past. Soon the lugger disappears.',
 'He hailed her. A voice replied, telling him to keep out of the moonlight, or he would get some lead in him. At the same time a bullet whistled by. Soon after, the lugger disappeared.',
 'Distant night seascape of the single wooden lugger receding into darkness beyond Kitt’s Hole. No visible people or animals, no projectile or gunshot, no collision, pirate flags, buildings or other vessels. Let darkness make the boat hard to see without supernatural effects.',
 'Jim', 'Mr. Dance could not stop the lugger.', 'The lugger recedes into the dark water.'),
('e', 35, 'ruined-inn',
 'Jim returns to the Admiral Benbow with Dance. The smashed house shows how badly the family has been harmed.',
 'I went back with him to the “Admiral Benbow,” and you cannot imagine a house in such a state of smash. I could see at once that we were ruined.',
 '{JIM} and {DANCE} stand in the damaged parlor of {ADMIRAL_BENBOW}, looking at overturned furniture and the broken interior door. Exactly these two people; no pirates, body, weapons, fire, coins or paper.',
 'Jim', 'Our inn is ruined.', 'Jim and Dance inspect the wrecked inn.'),
('e', 35, 'thing-in-pocket',
 'Dance asks what the men wanted. Jim believes the thing in his pocket is the answer and wants Livesey to have it.',
 '“They got the money, you say?” said Mr. Dance. “Well, Hawkins, what were they after?” “I believe I have the thing in my pocket,” I replied. “I should like to get it to Dr. Livesey.”',
 '{JIM} stands in the damaged parlor of {ADMIRAL_BENBOW}, indicating the outside of his clothing pocket while speaking to {DANCE}. Exactly these two people. His pocket stays closed: no paper, opened packet, map, writing or treasure visible.',
 'Jim', 'I want to take it to Dr. Livesey.', 'Jim points to his pocket while speaking with Dance.'),
('e', 35, 'dance-offers',
 'Dance plans to report to Dr. Livesey. He worries how Pew’s death will be described and offers to take Jim.',
 '“I will ride there myself and report to him,” said Mr. Dance. “Pew’s dead. Not that I regret it, but people will make it out against an officer of his Majesty. If you like, Hawkins, I’ll take you.”',
 '{DANCE} stands in the damaged parlor of {ADMIRAL_BENBOW} and speaks seriously to attentive {JIM}. His open hand gestures toward the doorway. Exactly these two people; no horses inside, king, body, weapons or paper.',
 'Mr. Dance', 'I will take you with me.', 'Dance offers to take Jim to Dr. Livesey.'),
('e', '35-36', 'tell-mother',
 'Jim and Dance walk back to the hamlet. Jim tells his mother what he plans to do.',
 'We walked back to the hamlet, where the horses were, and I told mother of my purpose.',
 'At the hamlet, {JIM} stands facing awake {MRS_HAWKINS} and explains his plan; {DANCE} waits quietly beside them. A close view against a simple cottage wall shows only these three people, with horses entirely outside the crop. No doctor, inn, crowd or writing.',
 'Jim', 'I will go with Mr. Dance.', 'Jim tells his mother his plan while Dance waits.'),
('e', 36, 'road-to-livesey',
 'They set off at a bouncing trot toward Dr. Livesey’s house. Jim is bringing the mystery to someone he trusts.',
 'Soon we struck out at a bouncing trot on the road to Dr. Livesey’s house.',
 'Wide moonlit country road at night seen from behind: far in the distance, a small group of riders on whole, complete horses trots away from the viewer, too small and dark to show faces or who sits where. No doctor’s house, arrival, paper or map.',
 'Jim', 'We are on our way.', 'Horses trot along the night road toward Dr. Livesey’s house.'),
]

core = {1, 3, 5, 8, 9, 14, 17, 20, 21, 24, 26, 28, 32, 35}
panel_vocab = {1: ['curiosity'], 5: ['shirking', 'lubbers'], 14: ['audible'],
               16: ['pluck'], 17: ['doubloons'], 22: ['frenzy'], 27: ['revenue-officers', 'lugger'], 28: ['hamlet']}
panels, scenes = [], []
for n, (sec, pg, slug, cap, book, scene, who, bubble, alt) in enumerate(rows, 1):
    b = dict(who=who, kind='speech', text=bubble, x=4, y=4, w=62, sx=30)
    if who == 'Jim':
        b['notail'] = True  # Jim's retrospective narration, not speech heard by the raiders.
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=alt,
             caption=cap, book=book, bubbles=[b])
    if n in core:
        p['core'] = True
    if n in panel_vocab:
        p['vocab'] = panel_vocab[n]
    panels.append(p)
    scenes.append((Path(p['img']).stem, scene + EDGE))

quiz_specs = [
 (1, 'What feeling is stronger than Jim’s fear?', ['His curiosity', 'His anger', 'His hunger', 'His pride'], 0, 'His curiosity is stronger than his fear.'),
 (3, 'Where is the blind beggar among the three men holding hands?', ['At the front alone', 'In the middle', 'Behind them both', 'Across the road'], 1, 'The middle man is the blind beggar.'),
 (5, 'What does the blind man order after hearing that Bill is dead?', ['Hold a funeral', 'Fetch the doctor', 'Search Bill and get the chest', 'Light a fire'], 2, 'He orders them to search Bill and get the chest.'),
 (6, 'What can Jim hear rattling up the stairs?', ['Coins in a purse', 'Rain on the roof', 'A loose window', 'The men’s feet'], 3, 'Jim hears their feet rattling up the stairs.'),
 (8, 'What does the man tell Pew about the chest?', ['Someone has already been through it', 'It has been burned', 'It is still locked', 'It has been thrown into the sea'], 0, 'Someone has already been through the chest.'),
 (9, 'What does Pew name when told the money is there?', ['A silver watch', 'Flint’s fist', 'A brass telescope', 'The inn key'], 1, 'Pew wants Flint’s fist.'),
 (12, 'What happens to the inn’s furniture during the search?', ['It is polished', 'It is carried to the hamlet', 'It is thrown over', 'It is sold at the cove'], 2, 'Furniture is thrown over.'),
 (14, 'What does the whistle from the hillside warn the men about?', ['A coming storm', 'A new guest', 'A missing horse', 'Approaching danger'], 3, 'The whistle warns them of approaching danger.'),
 (15, 'What are the two searching men also watching for?', ['Danger', 'Breakfast', 'The doctor’s coach', 'A sunrise'], 0, 'They look with half an eye to danger.'),
 (16, 'How rich does Pew say they could become?', ['As rich as farmers', 'As rich as kings', 'As rich as cooks', 'As rich as gardeners'], 1, 'Pew says they would be as rich as kings.'),
 (17, 'What do the men say they already have?', ['The missing papers', 'A new ship', 'The doubloons', 'The doctor’s horse'], 2, 'They say they have the doubloons.'),
 (18, 'What makes Pew strike at his companions?', ['A friendly game', 'A falling branch', 'A cold wind', 'His rising anger'], 3, 'Pew’s anger rose so high that he struck at them.'),
 (20, 'What sound approaches while the men quarrel?', ['Galloping horses', 'A church bell', 'A dinner gong', 'A sailor’s song'], 0, 'Jim hears galloping horses from the top of the hill.'),
 (21, 'What is the last signal of danger?', ['A lantern light', 'A pistol shot from the hedge', 'A broken bell', 'A knock at the door'], 1, 'A pistol shot comes from the hedge.'),
 (24, 'How do the riders come down the slope?', ['On foot', 'In a cart', 'At full gallop', 'In a boat'], 2, 'The riders swept down at full gallop.'),
 (26, 'What does the rider try to do for Pew?', ['Catch his companions', 'Take his coins', 'Give him orders', 'Save him'], 3, 'The rider tries to save Pew, but in vain.'),
 (28, 'Where is Jim’s mother carried?', ['To the hamlet', 'To the lugger', 'To the hilltop', 'To the captain’s room'], 0, 'She is carried up to the hamlet.'),
 (29, 'What is the lugger doing when Dance reaches Kitt’s Hole?', ['Sinking at the shore', 'Already underway, or moving away', 'Being built', 'Waiting in the inn yard'], 1, 'The lugger is already underway, though still close in.'),
 (32, 'Whom does Jim want to receive the thing in his pocket?', ['Black Dog', 'Pew', 'Dr. Livesey', 'Dirk'], 2, 'Jim says he would like to get it to Dr. Livesey.'),
 (35, 'How do they travel on the road to Dr. Livesey’s house?', ['At a slow walk', 'By boat', 'On foot', 'At a bouncing trot'], 3, 'They strike out at a bouncing trot.'),
]
mc, checkpoint_counts = [], {}
for i, (pn, q, options, answer, why) in enumerate(quiz_specs, 1):
    p = panels[pn - 1]
    evidence = p['book']
    if pn == 9:
        evidence = 'The blind man cursed the money. “Flint’s fist, I mean,” he cried.'
    if pn == 26:
        evidence = 'The rider tried to save him, but in vain.'
    if pn == 17:
        evidence = '“Hang it, Pew, we’ve got the doubloons!” grumbled one.'
    item = dict(id=f'mc-{i}', q=q, o=options, a=answer, src='Practice', evidence=evidence,
                why=why + f' (p. {p["pg"]}).', pg=p['pg'], panel=pn)
    count = checkpoint_counts.get(p['sec'], 0)
    if count < 2:
        item['sec'] = p['sec']
    checkpoint_counts[p['sec']] = count + 1
    mc.append(item)

fib_specs = [
 (1, 'Jim’s curiosity is stronger than his fear.', True, 'His curiosity is stronger.'),
 (3, 'The blind beggar runs between two men holding his hands.', True, 'The middle man is the blind beggar.'),
 (8, 'The chest is still untouched when the men find it.', False, 'Someone has already been through the chest.'),
 (14, 'The warning whistle comes from the hillside.', True, 'The signal comes from the hillside.'),
 (17, 'The men say they have the doubloons.', True, 'They say they have the doubloons.'),
 (18, 'Pew calmly thanks the men for wanting to leave.', False, 'Pew’s anger rose, and he struck at them.'),
 (20, 'Jim says the quarrel puts him in greater danger.', False, 'Jim says the quarrel saved them.'),
 (21, 'A church bell is the last signal of danger.', False, 'The last signal is a pistol shot from the hedge.'),
 (28, 'Jim’s mother is carried to the hamlet.', True, 'They carry her up to the hamlet.'),
 (32, 'Jim wants to get the thing in his pocket to Dr. Livesey.', True, 'He says he would like to get it to Dr. Livesey.'),
]
tf = []
for i, (pn, statement, answer, why) in enumerate(fib_specs, 1):
    p = panels[pn - 1]
    evidence = '“Hang it, Pew, we’ve got the doubloons!” grumbled one.' if pn == 17 else p['book']
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {p["pg"]}).',
               dict(id=f'tf-{i}', src='Practice', evidence=evidence, pg=p['pg'], panel=pn)])

vdefs = [
 ('curiosity', 'curiosity', 'A strong wish to find out about something.', 30),
 ('shirking', 'shirking', 'Avoiding work or a duty.', 31),
 ('lubbers', 'lubbers', 'Clumsy people, especially people without sailing skill.', 31),
 ('audible', 'audible', 'Loud enough to be heard.', 32),
 ('pluck', 'pluck', 'Courage when facing danger.', 32),
 ('doubloons', 'doubloons', 'Coins; here, the money the men say they have.', 33),
 ('frenzy', 'frenzy', 'A state of wild excitement or fear.', 33),
 ('revenue-officers', 'revenue officers', 'Officers who enforce laws about taxes and goods brought into the country.', '34-35'),
 ('lugger', 'lugger', 'A small sailing vessel with a particular kind of sail.', 35),
 ('hamlet', 'hamlet', 'A small village.', 35),
]
vocab = {key: dict(w=word, d=definition, src=f'Meaning written for this comic from the Reader context (p. {pg}).')
         for key, word, definition, pg in vdefs}

fill_specs = [
 [(1, 'curiosity', 'My curiosity was stronger than my fear.'),
  (6, 'stairs', 'I could hear their feet rattling up our stairs.'),
  (8, 'chest', 'Someone’s already been through the chest.'),
  (14, 'whistle', 'Just then a whistle was clearly audible through the night, this time twice repeated.')],
 [(17, 'doubloons', '“Hang it, Pew, we’ve got the doubloons!” grumbled one.'),
  (20, 'quarrel', 'This quarrel saved us.'),
  (27, 'accident', 'They were horrified at the accident.'),
  (32, 'pocket', '“I believe I have the thing in my pocket,” I replied.')],
]
fill = dict(title='Fill in the book’s words', intro='Practice written for this comic. Complete each book sentence with its exact word. One word in each bank is extra.', banks=[])
for bi, group in enumerate(fill_specs, 1):
    bank = dict(id=f'fill-bank-{bi}', title=f'Book words {bi}', extra=['biscuit' if bi == 1 else 'moonlight'], items=[])
    for pn, answer, sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}', src='book', practice=True, pg=34 if pn == 27 else panels[pn - 1]['pg'],
                                  s=re.sub(r'\b' + re.escape(answer) + r'\b', '___', sentence, count=1), a=[answer]))
    fill['banks'].append(bank)

keyfile = json.loads((W / 'keys.json').read_text())
qa = dict(title='Answer in your own words',
          intro='The four questions are word for word from Alice R. Marshall’s Teacher’s Guide. Models 1–3 are its printed answers. Model 4 is written for this comic to follow the Reader’s exact account of Pew’s accident.', items=[])
qa_checks = {
 1: [('The men cry out in surprise and say Bill is dead.', 31), ('Pew orders a search of Bill and the chest.', 31)],
 2: [('Pew curses the money.', 31), ('He calls the thing Flint’s fist.', 31)],
 3: [('The men want to take the coins and leave.', 33), ('Pew’s anger makes him strike at them.', 33)],
 4: [('The men desert Pew.', 33), ('Pew runs under one horse, and the rider tries to save him.', 34), ('The Reader then states that Pew is dead.', 35)],
}
for i in range(1, 5):
    record = keyfile['studyResponses'][f'tg-ch05-q{i}']
    item = dict(id=f'qa-{i}', core=True, tgq=i, tgSection='Questions on Chapter 5: "The Last of the Blind Man"',
                q=record['question'], model=record['response'], modelSrc='tg',
                look=[dict(point=point, pg=pg) for point, pg in qa_checks[i]])
    if i == 1:
        item['note'] = 'Reading note written for this comic: “They don’t care” is the guide’s interpretation. The book describes a cry of surprise, followed by Pew’s search orders.'
    if i == 2:
        item['note'] = 'Reading note written for this comic: “apparently” marks the guide’s guess. Chapter 5 has not yet shown what Flint’s fist is.'
    if i == 4:
        item['model'] = ('His men desert him. Confused, Pew runs under one of the horses. '
                         'The rider tries to save him but cannot. After the accident, Pew is dead.')
        item['modelSrc'] = 'sample'
        item['note'] = 'The guide says “their horses.” This sample follows the Reader’s one-horse account and includes the rider’s attempt to save Pew.'
    qa['items'].append(item)
qae = {
 'qa-1': [[31, panels[4]['book']]],
 'qa-2': [[31, panels[8]['book']]],
 'qa-3': [[32, '“There’s Dirk again,” said one. “Twice! We’ll have to budge, mates.”'],
          [33, panels[16]['book']], [33, panels[17]['book']]],
 'qa-4': [[33, 'They had deserted him.'], [34, panels[25]['book']], [35, 'Pew was dead.']],
}

deep = [
 dict(id='deep-why', level='why', q='Why does Jim say the quarrel saved him and his mother?',
      starter='The men spend time arguing, and during that time...',
      premises=[dict(text=panels[19]['book'], pg=33), dict(text=panels[20]['book'], pg=33)],
      look=[dict(point='The quarrel continues while horses approach.', pg=33), dict(point='The final warning makes the men run away.', pg=33)],
      talk='How does their argument change the time Jim has before they can find him?'),
 dict(id='deep-compare', level='compare', q='How are Pew’s goal and the other men’s goal different after the warning?',
      starter='Pew wants... but the other men want...',
      premises=[dict(text='“They can’t be far,” cried Pew. “Scatter and look for them, dogs! Oh, if I had eyes!”', pg=32),
                dict(text=panels[16]['book'], pg=33)],
      look=[dict(point='Pew still wants them to search.', pg=32), dict(point='The other men want to take the coins and leave.', pg=33)],
      talk='What does each choice show about the danger they are willing to face?'),
 dict(id='deep-whatif', level='whatif', q='What might have happened if the men had kept searching instead of quarrelling?',
      starter='If they had kept searching, they might...',
      premises=[dict(text=panels[14]['book'], pg=32), dict(text=panels[19]['book'], pg=33)],
      look=[dict(point='You used the ongoing search to suggest what might happen.', pg=32),
            dict(point='You considered how the approaching horses might still change events.', pg=33)],
      talk='Keep your possible outcome separate from what the book actually says.'),
 dict(id='deep-judge', level='judge', q='Was Jim wise to creep back and watch the inn? Use two details to explain your view.',
      starter='I think Jim’s choice was... because...',
      premises=[dict(text=panels[0]['book'], pg=30), dict(text=panels[1]['book'], pg=30),
                dict(text=panels[22]['book'], pg=33)],
      look=[dict(point='Jim’s curiosity and what his hiding place lets him see.', pg=30),
            dict(point='The danger when Pew passes close to Jim.', pg=33)],
      talk='You can defend either view if you weigh both the useful information and the danger.'),
]
order = dict(title='Put the night’s events in order', prompt='Follow the actions in this continuous scene. These events have no exact dates.', steps=[])
for i, (pn, text) in enumerate([
 (5, 'Pew orders the men to search Bill and get the chest.'),
 (8, 'A man reports that someone has searched the chest.'),
 (14, 'A whistle warns of approaching danger.'),
 (18, 'Pew grows angry and strikes at his companions.'),
 (21, 'A pistol shot sounds, and the men run away.'),
 (32, 'Jim says he wants to take the thing in his pocket to Dr. Livesey.'),
 (35, 'Jim and the riders set off toward Dr. Livesey’s house.'),
], 1):
    step = dict(id=f'event-{i}', text=text, evidence=panels[pn - 1]['book'])
    if i > 1:
        step['after'] = f'event-{i - 1}'
    order['steps'].append(step)
cause = [
 dict(id='cause-curiosity', cause='Jim’s curiosity is stronger than his fear.',
      effect='He creeps back to the bank to see the road.',
      evidence='My curiosity was stronger than my fear. I crept back to the bank, where I could see the road before our door.'),
 dict(id='cause-anger', cause='Pew’s anger rises so high.',
      effect='He strikes at his companions right and left.', evidence=panels[17]['book']),
 dict(id='cause-news', cause='News of the lugger in Kitt’s Hole reaches Supervisor Dance.',
      effect='Dance starts in Jim’s direction.',
      evidence='News of the lugger in Kitt’s Hole had found its way to Supervisor Dance and started him in our direction.'),
]
book_quotes = [
 dict(id='quote-pew-search', quote='Is it there?', who='Pew', options=['Pew', 'Mr. Dance', 'The seaman'], pg=31,
      attribution='“Is it there?” roared Pew.'),
 dict(id='quote-pew-near', quote='They can’t be far,', who='Pew', options=['Pew', 'Mr. Dance', 'The seaman'], pg=32,
      attribution='“They can’t be far,” cried Pew.'),
 dict(id='quote-dance', quote='Well, Hawkins, what were they after?', who='Mr. Dance', options=['Pew', 'Mr. Dance', 'The seaman'], pg=35,
      attribution='“They got the money, you say?” said Mr. Dance. “Well, Hawkins, what were they after?”'),
]
lesson = dict(meta=dict(standard=2, pages='30 to 36', requireRefs=True), sections=sections, panels=panels,
              vocab=vocab, cards=list(vocab), matchWords=True,
              mc=dict(mode='boss', intro='Practice questions written for this comic from the book. Follow the raid, the warning signals, and Jim’s choice.', items=mc),
              tf=dict(mode='fib', intro='Practice written for this comic. Check each claim against the book.', items=tf),
              fill=fill, qa=qa, deep=deep, order=order, cause=cause, bookQuotes=book_quotes,
              comicSays=dict(panels=[1, 4, 5, 9, 11, 20, 22, 33], alias={}),
              badge=dict(name='Watchful Witness of the Night'))
layout_fixes = W / 'layout-fixes.json'
if layout_fixes.exists():
    fixes = json.loads(layout_fixes.read_text())
    for panel in panels:
        for index, values in fixes.get(Path(panel['img']).stem, {}).items():
            panel['bubbles'][int(index)].update(values)
CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(lesson, ensure_ascii=False, indent=1) + ';\n')
(W / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qae, ensure_ascii=False, indent=1) + '\n')
(W / 'align-exceptions.txt').write_text('\n'.join(
    f'vocab|{key}|Meaning written for this comic and checked in the Reader context, printed p. {pg}.'
    for key, word, definition, pg in vdefs) + '\n')
(W / 'PANEL-PLAN.md').write_text('''# Chapter 5 panel plan

35 pictures in Reader order: A 7 watching-the-raid panels; B 7 missing-thing panels; C 7 warning-and-quarrel panels; D 7 arrival-and-rescue panels; E 7 reporting-to-Livesey panels. Fourteen core panels cover every section.

20 Boss Practice questions, 10 Fact-or-Fib Practice items, two checkpoint questions per section, 8 book-word fill-ins, 10 vocabulary cards, 4 core guide questions, and 4 deep questions (why, compare, whatif, judge). Games: event order, cause/effect, word match, comic speakers, three actual book quotations. No map: the chapter supplies no geographic relationship that needs a map.

Pew remains a human character whose actions show his anger and leadership; blindness is not taught as moral character. The accident is depicted through the rider’s reaction, without contact or a body. Caption text states the death. Jim’s narrative bubbles have no speech tail so hidden Jim does not appear to announce his position. Cropped groups never invent a full group count; the riders panel chooses four from the Reader’s four-or-five range.
''')
readme = ['# Chapter 5: panel-to-page rows', '', '| Panel | Picture | Printed Reader page | Main idea |', '|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['', '## Teacher Guide and Reader decisions', '',
 '- All four study questions remain word for word from guide PDF p.20. Models 1–3 retain the printed responses; Q4 uses a labeled Reader-based sample.',
 '- Q1’s printed “They don’t care” is identified separately as the guide’s interpretation. The checklist and reading note preserve the Reader’s explicit cry of surprise before Pew’s search orders.',
 '- Q2 retains the guide’s “apparently a treasure map” wording as its inference. The note explicitly says Chapter 5 has not yet shown what Flint’s fist is. No open map appears in the art.',
 '- Q4’s guide response says “their horses.” The Reader says Pew runs under one horse and its rider tries to save him. The sample preserves these details; the unchanged source response remains in keys.json. See tg-edits.md.',
 '- Guide summary language puts Pew inside the inn. The Reader has him directing the raid from the road. Every scene places him outside.',
 '- The chapter’s printed pp.30–36 control. Cross-page quotes cite pp.30–31, 31–32, 34–35 and 35–36 as needed. Illustration caption and production headers are excluded.',
 '- All scored MC and Fact-or-Fib items are Reader Practice. No official scoring keys exist; keys.json remains unchanged with answers:{}. Fill-ins use src:book because the renderer distinguishes book sentences from guide exercises.',
 '- All vocabulary meanings are written for this comic, explicitly labeled and documented in align-exceptions.txt. No guide matching exercise is presented as officially keyed.',
 '- Pew’s fatal accident is retained in the text and source evidence. Pictures show his preceding movement and the rider’s reaction, without hoof contact, blood, exposed injuries or a dead body. The revival scene depicts an awake mother, not a medical demonstration.',
 '- The book says seven or eight enemies and four or five riders. Early groups are cropped portions; the riders picture chooses four, within the stated range. The final riding crop shows only horse legs, without inventing how Jim is seated.',
 '- No map is required; Kitt’s Hole and the hamlet remain named story settings without invented coordinates or layout.', '']
(W / 'readme-rows.md').write_text('\n'.join(readme))
(W / 'tg-edits.md').write_text('''# Chapter 5 guide-model decision

Q4 (guide PDF p.20) remains word for word as a question. The guide’s printed response remains unchanged in keys.json. The displayed model is labeled modelSrc:sample, because the Reader says Pew runs under one horse and the rider tries to save him (printed p.34); the guide says “their horses” and omits that attempt. The sample states these Reader details and the explicit death on p.35. No other guide model is edited.

Q1’s printed “They don’t care” remains unchanged, but a separate reading note identifies it as the guide’s interpretation. The Reader explicitly describes a cry of surprise before Pew’s search orders (p.31), and that reaction is now in the checklist.

Q2’s printed “apparently a treasure map” is retained as the guide’s inference, with a separate reading note that this chapter has not yet revealed the object. The comic does not assert the inference as an observed Chapter 5 fact.
''')
print(f'Chapter 5: {len(panels)} panels; {len(core)} core; {len(mc)} Boss; {len(tf)} Fact/Fib; 8 fill-ins; 4 guide Q&A; 4 deep questions.')
