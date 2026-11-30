#!/usr/bin/env python3
"""Authoring script for Chapter 10 (The Savages, book pp. 107-124). Run: python3 -I build_data.py
Writes ../../ch10-the-savages/data.js and work/ch10/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch10/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (TG pp. 53-55); every edit to a TG model answer is recorded in tg-edits.md.
Fill-ins: items with "tg" are Teacher's Guide vocabulary exercise items (key in keys.json); the others are the book's own sentences.
Hard material (the feast site, Crusoe's plans to attack): captions say plainly what the book says, once, with no detail; pictures show
no violence, no bones and no bodies (distant figures, smoke, canoes); quiz, fill and model answers avoid the book's gory sentences."""
import json, os
# picture-review fixes (Claude, after looking at the generated images): appended to that scene's prompt
PICFIX = {
 '32-charcoal': ' The whole picture is the scene, edge to edge: NO words, NO letters, NO caption, NO blank paper area.',}
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch10-the-savages', 'data.js')

C = 'Crusoe'
def t(text, x=3, y=4, w=44, who=C): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
_n = [0]; SCENES = []
CRUSOE_SKINS = ('Robinson Crusoe, a sunburned Englishman in his early forties with long brown hair and a long brown beard, wearing a shaggy '
                'goat-skin cap with the fur outside, a loose goat-skin coat and knee-length goat-skin britches with the fur outside, rough leather shoes')
CASTLE = ('his "castle": a home at the foot of a rocky hill, hidden behind a thick grove of young trees grown from stakes, with a high wall and '
          'no door, only a wooden ladder over the wall')
VISITORS = ('Indigenous Caribbean people shown respectfully as ordinary real people, in simple loincloths, no war paint, no feathers, not menacing, '
            'small in the distance with no faces visible')
SAFE = ' No one is hurt; no blood, no bones, no bodies anywhere.'
def P(sec, pg, img, alt, caption, bubbles, book, scene, vocab=None, core=False):
    _n[0] += 1
    d = dict(n=_n[0], sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if core: d['core'] = True
    s = scene.replace('CRUSOE', CRUSOE_SKINS).replace('CASTLE', CASTLE).replace('VISITORS', VISITORS)
    SCENES.append((os.path.splitext(img)[0], (s) + PICFIX.get(os.path.splitext(img)[0], '')))
    return d

panels = [
# ---------- a: One footprint (pp. 107-110)
P('a', 107, '01-footprint.webp', 'Crusoe stops on a sandy shore and stares down at one bare human footprint.',
  'One day, on his way to his boat, Crusoe gets the surprise of his life. In the sand he sees the <b>print of a man\'s naked foot</b>, very plain.',
  [t('A footprint! A man\'s foot!')],
  'It happened one day as I was going to my boat that I was extremely surprised to see the print of a man’s naked foot very plain in the sand.',
  'On an empty sandy shore, CRUSOE stops in mid-step and stares down in shock at a single clear print of a bare human foot in the smooth sand. '
  'He carries a musket over his shoulder. Empty sea behind him, no other people, no boats, no other footprints anywhere.', core=True),
P('a', 107, '02-thunderstruck.webp', 'Crusoe stands frozen on the shore, listening and looking around.',
  'He stands <b>thunderstruck</b>, as if he had seen a ghost. He listens. He looks around. He hears nothing and sees nothing.',
  [t('Who is here? I hear nothing.')],
  'I stood thunderstruck, as if I had seen a ghost. I listened. I looked around. I could hear nothing. Nor could I see anything.',
  'CRUSOE stands frozen on the sandy shore, eyes wide, one hand cupped to his ear, turning his head to look around. '
  'Empty beach, empty sea, quiet bushes at the edge of the sand. Nobody else in sight.', vocab=['thunderstruck']),
P('a', 107, '03-up-and-down.webp', 'Crusoe searches up and down the long empty shore for more footprints.',
  'He walks up the shore and down the shore. There is <b>no other footprint</b>, only that one.',
  [t('Only one print? Where are the others?')],
  'I went up the shore and down the shore but saw no other footprint but that one.',
  'A long empty sandy shore seen from a little above: CRUSOE, small, walks along the waterline bent over, searching the smooth sand. '
  'The sand is smooth everywhere: no footprints at all, the one print he found is out of sight behind him.'),
P('a', '107-109', '04-every-part.webp', 'A close view of the footprint showing the toes and the heel.',
  'He goes back to make sure he did not imagine it. It is a real print: <b>toes, heel</b> and every part of a foot.',
  [t('Toes, heel... it is real.')],
  'I went to it again to see if I had imagined it. But there was exactly the print of toes, heel, and every part of a foot. I knew not how it came to be there.',
  'Close view from above: one single clear print of a large bare human foot in smooth damp sand, every toe and the heel sharp. '
  'At the edge of the picture, the knees and hands of CRUSOE as he kneels to look at it.'),
P('a', 109, '05-runs-home.webp', 'Crusoe hurries home through bushes, looking back over his shoulder in fear.',
  'Full of confused thoughts, he hurries home. He keeps looking behind him, and every bush and tree far away looks to him like a man.',
  [t('Is that a man behind that tree?')],
  'With many confused thoughts I came home to my fort, not feeling the ground I was walking on, looking behind me every two or three steps, and imagining every bush and tree in the distance to be a man.',
  'CRUSOE hurries along a path through bushes and trees, looking back over his shoulder with a frightened face. '
  'Only bushes and trees behind him in the evening light. No other people anywhere; he is alone, only his fear.'),
P('a', 109, '06-rabbit.webp', 'Crusoe scrambles up his ladder into his hidden castle like a frightened rabbit.',
  'From now on he calls his home his <b>castle</b>. He runs into it like a <b>rabbit</b> runs for cover, and he does not sleep that night.',
  [t('Inside, quick!')],
  'When I came to my castle, for that is what I called it from then on, I fled into it like a rabbit runs for cover. I did not sleep that night.',
  'CRUSOE scrambles up a wooden ladder over the wall of CASTLE, in a hurry, glancing back. Dusk. No animals.', core=True),
P('a', 109, '07-who-came.webp', 'At night Crusoe sits awake inside his dark cave, worried.',
  'How could a man have come here? He thinks it must be people from the <b>mainland</b> who crossed the sea in their <b>canoes</b>, came on shore and left again.',
  [t('They came in canoes... and left again.')],
  'How was it possible that a man came there? It must be some savages from the mainland who wandered over the sea in their canoes had been on shore and gone to sea again.',
  'Night, inside his rock cave: CRUSOE sits awake on the edge of his hammock, hugging his knees, staring into the dark with worry. '
  'A little moonlight comes in through the cave opening. His musket leans beside him.', vocab=['mainland']),
P('a', 109, '08-racked.webp', 'Crusoe holds his head in his hands, full of worried thoughts.',
  'Terrible thoughts <b>rack</b> his mind. Did they find his boat? Then they might come back in greater numbers to find him. Or they might take his grain and his goats, and he would starve.',
  [t('What if they found my boat?')],
  'Terrible thoughts racked my mind over whether they found my boat and knew people were here.',
  'Inside the dim cave, CRUSOE sits with his head in his hands, eyes wide with worry. Through the cave opening, darkness. '
  'Nothing frightening is shown: only his worried face.', vocab=['rack']),
P('a', '109-110', '09-strange-life.webp', 'Crusoe sits alone, thinking how strange it is that he now fears what he once wished for.',
  'For years he wished to see another person. Now one footprint makes him tremble. "How strange is the life of man!" he says. "Today we love what tomorrow we hate."',
  [t('I wished for people. Now I fear them.')],
  'How strange is the life of man! Today we love what tomorrow we hate. Today we seek what tomorrow we shun. Today we want what tomorrow we fear.',
  'Morning light: CRUSOE sits alone on a rock inside his walled yard, looking out sadly through a gap in the thick trees toward the sea, '
  'with a thoughtful, puzzled face.', core=True),
P('a', 110, '10-delusion.webp', 'Crusoe looks at his own foot and begins to smile a little, hoping the print was his.',
  'After a while he wonders if it was all a <b>delusion</b>. Maybe the print came from his own foot, when he came on shore from his boat. This cheers him up a little.',
  [t('Maybe it was my own foot!')],
  'One day it came to me that perhaps all this was a delusion. The footprint might have come from my own foot once when I came on shore from my boat. This cheered me up a little.',
  'Inside his walled yard, CRUSOE sits barefoot, his rough leather shoes on the ground beside him, and lifts one bare foot to look at it with a small hopeful smile.', vocab=['delusion']),
P('a', 110, '11-goats-need-milking.webp', 'Crusoe peeks carefully out over the top of his wall.',
  'He has not left his castle for three days. He has no food indoors, only water, and his goats need to be milked. So he begins to <b>peep out</b> again.',
  [t('My goats need me. I must go out.')],
  'Now I began to take courage and peep out again. I had not left my castle for three days. I had no more food indoors, only water, and I knew my goats wanted to be milked.',
  'CRUSOE peeks carefully over the top of his wall from the ladder, looking out with a nervous face. Outside the wall only thick trees. No animals, no other people.'),
P('a', 110, '12-measures.webp', 'Crusoe puts his bare foot beside the footprint and sees the print is much bigger.',
  'At last he goes back and measures the print against his own foot. His foot is <b>a great deal smaller</b>. He shakes with cold and goes home sure that some man had been on shore.',
  [t('My foot is much smaller. Someone was here!')],
  'When I came to the place, I saw I could not possibly have come on shore anywhere near there and that my foot was a great deal smaller than the print. I shook again with cold and went home, filled with the belief that some man or men had been on shore.',
  'On the sandy shore, CRUSOE, his shoes off, places his own bare foot right beside the single bare footprint: the print is clearly much bigger than his foot. '
  'He looks shocked and afraid. No other footprints.', core=True),
# ---------- b: A hidden castle (pp. 110-113)
P('b', '110-112', '13-safe-retreat.webp', 'Crusoe stands thinking beside his castle wall, making a plan.',
  'He decides the landing was most likely an accident: people driven to the island against their will, who left again fast. So he only needs a <b>safe retreat</b> in case he sees any of them land.',
  [t('I need a safe place, just in case.')],
  'Therefore I need only have a safe retreat in case I should see any savages land.',
  'CRUSOE stands beside the wall of CASTLE, one hand on his chin, looking at the wall and planning. A pile of cut timber lies nearby.'),
P('b', 112, '14-outer-wall.webp', 'Crusoe builds a second, outer wall thickened with pieces of timber.',
  'He builds an <b>outer wall</b> around his home, made thicker with pieces of timber.',
  [t('A second wall, thick and strong.')],
  'So now I made an outer wall around my dwelling, thickened with pieces of timber.',
  'CRUSOE works hard building a second, outer wall in front of his old wall: he sets heavy pieces of timber in place, packing them thick. '
  'Rocky hill behind. Sunny day.', core=True),
P('b', 112, '15-seven-muskets.webp', 'Seven musket barrels stick out of seven holes in the wall.',
  'He makes <b>seven holes</b> in the wall and fits a musket in each one, like a cannon. He can fire all seven guns in two minutes.',
  [t('Seven guns, ready in a row.')],
  'I put seven holes in it, about big enough to stick my arm through. I fitted muskets at the holes, like a cannon, so that I could fire all seven guns in two minutes.',
  'Close view of the thick timber wall: exactly seven small round holes in a row, each with the barrel of a musket sticking out, like small cannons. '
  'CRUSOE, inside, slides the seventh musket into place. Nobody else, nothing being shot at.'),
P('b', 112, '16-woods.webp', 'A thick wood grows in front of the wall, hiding the castle completely.',
  'Outside the wall he plants sticks that take root. Over the next five years they grow into a wood so thick it is <b>impassable</b>. No one could guess anyone lived behind it.',
  [t('No one will ever guess I live here.')],
  'Outside the wall I stuck sticks that would take root. So in five years’ time I had woods in front of my home so thick and strong that it was impassable. No man could have imagined anything was behind it.',
  'A thick, tangled wood of young trees at the foot of a rocky hill, so dense that no wall or home can be seen behind it at all. '
  'No ladder, wall or roof can be seen. No people.', vocab=['impassable']),
P('b', 112, '17-ladder.webp', 'Crusoe pulls his ladder up behind him over the wall.',
  'There is no door. The only way in or out is his <b>ladder</b>. When he takes it down, no one can reach him.',
  [t('Ladder up. Now no one can get in.')],
  'I left no way in or out except for my ladder, which if I took down, no man could reach me.',
  'From the top of his wall, CRUSOE pulls a wooden ladder up after him, hand over hand. There is no gate or door in the wall.'),
P('b', 112, '18-goat-plans.webp', 'Crusoe sits with his goats, thinking of two ways to keep them safe.',
  'He worries about his <b>goats</b>. He thinks of two plans: drive them into a cave each night, or fence in two or three hidden bits of land far apart, with a dozen goats in each. He likes the second plan best.',
  [t('Hide them in a few secret places.')],
  'I could think of two ways to save them. One was to find a cave and drive them in it every night. The other was to enclose two or three bits of land, far from each other and hidden as much as possible, and put a dozen goats in each. This second plan I thought was the best.',
  'In a grassy goat pasture, CRUSOE sits on a rock among his tame goats, scratching one behind the ears while he thinks, looking toward the distant woods.'),
P('b', '112-113', '19-twelve-goats.webp', 'Crusoe lets twelve young goats into a fenced clearing deep in the woods.',
  'In thick woods he finds a clear piece of land, nearly three acres. In less than a month he fences it, and he puts <b>twelve young goats</b> in it.',
  [t('Twelve young goats, safe and hidden.')],
  'I immediately went to work on it and in less than a month had it fenced around. Without delay, I put twelve young goats in it.',
  'A hidden clearing surrounded by thick forest, closed in by a new fence of stakes. CRUSOE holds open a simple gate as exactly twelve young goats '
  'trot into the clearing.', core=True),
P('b', 113, '20-two-years.webp', 'Crusoe sits uneasily at his wall at dusk, watching.',
  'All this work was because of <b>one footprint</b>, and he has never seen anyone come near the island. He lives two years feeling uneasy.',
  [t('All this, for one footprint.')],
  'All this labor was on account of one man’s footprint, for I had never seen any human come near the island. I had lived two years under this uneasiness, which made my life uncomfortable.',
  'At dusk, CRUSOE sits on top of his wall by the ladder, holding his musket across his knees, looking out over the thick trees with a tired, uneasy face.'),
# ---------- c: The terrible shore (pp. 113-117)
P('c', 113, '21-western-point.webp', 'From a hill at the western point, Crusoe squints at something far out at sea.',
  'Looking for another hidden place for goats, he walks to the <b>western point</b> of the island, where he has never been. Far out at sea he thinks he sees a boat, but he has not brought his <b>spyglass</b>.',
  [t('Is that a boat? I wish I had my spyglass!')],
  'Wandering to the western point of the island, where I had never been before, and looking out to sea, I thought I saw a boat in the distance. I did not have my spyglass with me.',
  'CRUSOE stands on a grassy hilltop at the western point of the island, shading his eyes with his hand and squinting at a tiny dark speck '
  'far out on the sea. Wide view of the sea. He has no spyglass in his hands.', vocab=['spyglass']),
P('c', 113, '22-feast-place.webp', 'On the shore, Crusoe turns away in horror from what he has found.',
  'Down on the shore he finds something horrible. There are the ashes of a fire and a circle dug in the earth. Visitors had sat there for a <b>feast</b>. The book says they had eaten people there.',
  [t('No! What happened here?')],
  'I observed a place where a fire had been made and a circle dug out of the earth where savages had sat down to feast on the bodies of their fellow creatures.',
  'CRUSOE stands on the sand at the foot of a hill, turning away in horror with one hand raised to his face, seen from the sea side. '
  'Behind him only clean sand, bushes and the hill he came down; what he has found is outside the picture.' + SAFE, core=True),
P('c', 115, '23-sick.webp', 'Crusoe turns his face away and climbs the hill, feeling sick.',
  'He has never been so near to such <b>inhuman brutality</b> (terrible cruelty). He turns his face away, feels sick, and hurries back up the hill.',
  [t('I cannot stay here a moment longer.')],
  'My fears were buried by thoughts of inhuman brutality, which I had never had so near a view of before. I turned my face from the spectacle and my stomach grew sick.',
  'CRUSOE climbs a steep grassy hill away from the sea as fast as he can, one hand over his mouth, face pale and sick, not looking back. '
  'The beach is out of sight behind the hill.' + SAFE, vocab=['inhuman', 'brutality']),
P('c', 115, '24-thanks-god.webp', 'Crusoe walks home with tears in his eyes, looking up to the sky.',
  'Crying, he thanks God, because he believes the people where he was born are <b>different</b> from these visitors.',
  [t('Thank God I was born far from here.')],
  'With a flood of tears in my eyes, I thanked God that I had been born in a part of the world where I was different from such dreadful creatures.',
  'CRUSOE walks along a path toward home with tears on his cheeks, hands pressed together, looking up at the sky in thankfulness.'),
P('c', 115, '25-feels-easier.webp', 'Crusoe sits quietly behind his walls, a little calmer.',
  'Then he feels a little <b>easier</b>. He thinks the visitors never come to the island in search of anything. He was here eighteen years before he ever saw a footstep, so if he stays hidden, he hopes he can stay safe for eighteen more.',
  [t('They come and go. If I hide, I am safe.')],
  'I began to feel much easier now about my safety, for I saw that the savages never came to the island in search of anything. I had been here eighteen years and never saw a footstep and might stay another eighteen, hidden as I was now, if I did not reveal myself to them.',
  'Inside his walled yard, hidden by thick trees, CRUSOE sits alone on a rock, looking calmer, a little relieved. No animals.'),
P('c', 115, '26-keeps-to-himself.webp', 'Crusoe stays close to home, peering through the trees.',
  'But he feels such horror at what the visitors do that he <b>keeps to himself</b> for two years. He does not even go to look at his boat.',
  [t('I will stay hidden, close to home.')],
  'Yet I felt such horror at the savages and their custom of eating their own, that I kept to myself for two years.',
  'CRUSOE peers cautiously out between the thick leafy trees in front of his castle, half hidden, watchful. Sunlight through the leaves.'),
P('c', 116, '27-cutlass.webp', 'Crusoe walks out armed with three pistols in his belt and a cutlass at his side.',
  'He never goes out without his gun, but he does not fire it for two years, in case they hear it. He also carries <b>three pistols</b> in his belt and a broad <b>cutlass</b> at his side.',
  [t('Always ready. But no shooting, or they might hear.', x=53)],
  'I did not fire it for two years, though I never went out without it. I always carried three pistols in my belt and a broad cutlass hanging at my side.',
  'CRUSOE walks carefully through the woods with a musket over his shoulder, three pistols tucked in a wide belt, and a broad curved cutlass '
  'in a scabbard hanging at his side. Watchful face. He is not aiming at anything.', vocab=['cutlass'], core=True),
P('c', 116, '28-hiding-place.webp', 'Crusoe sits in a hiding place on a hillside, watching the sea.',
  'Night and day he thinks about how he might <b>kill</b> some of the visitors and, if possible, <b>save their prisoner</b>. He finds a hiding place on a hill to watch for their boats.',
  [t('From here I could see them coming.')],
  'Night and day, I could think of nothing else but how I might destroy some of these monsters at their bloody entertainment and, if possible, save their victim.',
  'CRUSOE sits hidden among bushes on the side of a hill, looking out over an empty sea. Below him, a thicket of trees, one with a big hollow trunk. '
  'His musket rests beside him. No boats, no other people.' + SAFE),
P('c', 117, '29-tires.webp', 'Crusoe trudges up a hill again with his spyglass, looking tired.',
  'Every morning he walks three miles to the top of the hill to look for boats. After two or three months he grows <b>tired</b> of it. He never sees anything on the whole ocean.',
  [t('Again nothing. I am so tired of this.')],
  'Every morning I made a tour to the top of the hill, which was about three miles from my castle, to look for ships on the sea. But I began to tire of this duty after two or three months.',
  'Early morning: CRUSOE, weary, stands on a hilltop looking through a brass spyglass at a wide, completely empty ocean. Tired slumped shoulders.'),
P('c', 117, '30-what-right.webp', 'Crusoe sits on the hilltop, thinking hard and changing his mind.',
  'His mind begins to change. What right does he have to be the <b>judge</b> of these men? They have done him no harm and do not even know about him. He decides it would be <b>unjust</b> to attack them.',
  [t('What right do I have to judge them?')],
  'What right had I to be the judge and executioner of these men? Next it occurred to me that the brutal way they treated each other was really nothing to me. These people had done me no harm. They had no knowledge of me, therefore it would be unjust for me to attack them.',
  'CRUSOE sits on a rock on the hilltop, his musket lying on the grass, his chin on his fist, thinking deeply with a serious, honest face. Empty sea below.', core=True),
P('c', 117, '31-hide-instead.webp', 'Crusoe rows his boat toward the east side of the island.',
  'He decides his job is to <b>hide</b> from them, not to make plans against them. For a year he stops climbing the hill to watch for them. He moves his boat to the east, where he believes the currents will keep them away.',
  [t('I will hide, not fight.')],
  'I concluded that my business was to conceal myself from them, and that I was wrong to lay schemes for their destruction. For a year after this, I never once went up the hill to see if any of them were in sight or had been there. All I did was move my boat down to the east where I knew they would never come because of the currents.',
  'CRUSOE paddles his small handmade canoe along the coast toward the east side of the island, close to the shore, calm sea, morning light.'),
# ---------- d: A cave and a fire on the shore (pp. 118-121)
P('d', 118, '32-charcoal.webp', 'Crusoe cuts thick branches to make charcoal.',
  'He is uneasy about fires, because smoke can be seen from far away and might give away his hiding place. So he makes <b>charcoal</b> to burn instead, because it has no danger from smoke.',
  [t('Charcoal: fire without smoke.')],
  'I was uneasy about making fires. The smoke, which could be seen at a great distance, might betray me. So I began to make charcoal to burn because it had no danger from smoke.',
  'In a woodland clearing, CRUSOE cuts thick branches with a hatchet and stacks them in a pile; a small heap of black charcoal lumps lies on the ground nearby. No fire, no smoke.', vocab=['charcoal']),
P('d', 118, '33-finds-cave.webp', 'Crusoe squeezes into a small hidden cave opening behind some branches.',
  'While cutting branches, he finds a hidden <b>cave</b> by accident. He squeezes in. It is big enough to stand up in.',
  [t('A hidden cave! No one would find this.')],
  'One day while I was cutting thick branches to make charcoal, by sheer accident I found a natural cave where no man, no savage would go in, unless he needed a safe hiding place. I was curious to look and got in with difficulty. It was pretty large, open enough for me to stand up in.',
  'In thick woods, CRUSOE pushes aside heavy branches to reveal a low, narrow opening in a rock face and squeezes into it, curious. His hatchet lies on the ground.'),
P('d', 118, '34-shining-eyes.webp', 'Two shining eyes glow in the dark at the back of the cave.',
  'Then he sees <b>two shining eyes</b> in the dark, twinkling like two stars. He hurries out!',
  [t('Eyes! Something is in here!')],
  'But I made haste to get out because when I looked farther into the place, I saw two shining eyes of some creature, twinkling like two stars in the dim light.',
  'Inside a dark cave: CRUSOE, seen from behind at the cave entrance, startled, backs away. Deep in the darkness at the back, two small round eyes '
  'shine like stars. Nothing else of the creature can be seen.'),
P('d', 118, '35-loud-sigh.webp', 'Crusoe holds a burning stick in the cave, sweating with fear.',
  'He takes a burning stick from the fire and goes back in. He hears a loud <b>sigh</b>, like a man in pain, then sounds like words half-spoken. He sweats. It feels as if his hair is lifting his hat!',
  [t('A sigh? Like a man in pain!')],
  'Plucking up my courage, I took up a flaming stick from the fire and went in again. I had not gone three steps when I heard a loud sigh, like a man in pain. Then came a noise that sounded like words half-spoken. I stepped back and began to sweat. It seemed as if my hair was lifting the hat off my head.',
  'Inside the cave, CRUSOE holds up a flaming stick as a torch, leaning back in fright, eyes wide, sweat on his face, his goat-skin cap sitting normally on his head. '
  'The torchlight shows only rock walls; the dark back of the cave is empty of anything visible.'),
P('d', '118-119', '36-old-goat.webp', 'By torchlight, Crusoe finds a very old goat lying on the cave floor.',
  'He steps forward bravely. By the light of the <b>firebrand</b> he sees only a frightful old <b>he-goat</b>, dying of old age. It dies the next day, and he buries it in the cave.',
  [t('Only an old goat! Poor old fellow.')],
  'But, plucking up my courage again, I stepped forward and by the light of the firebrand I saw on the ground a frightful old he-goat gasping and dying of old age.',
  'By the light of a flaming stick, CRUSOE kneels beside a very old, thin, shaggy he-goat with long horns lying on the cave floor, too weak to stand. '
  'Crusoe\'s face is relieved and kind.', core=True),
P('d', 119, '37-last-retreat.webp', 'Crusoe carries guns and a powder keg into the hidden cave.',
  'He decides to store some guns and gunpowder in the cave, as his place of last <b>retreat</b>. Five hundred people could never find him there, he says.',
  [t('My secret hiding place, if I ever need it.')],
  'I decided to store some of my guns and gunpowder there as my place of last retreat. Five hundred savages could never find me there.',
  'CRUSOE carries two muskets and a small wooden keg of gunpowder through the narrow, branch-hidden opening of the cave in the woods.', vocab=['retreat']),
P('d', 119, '38-fire-on-shore.webp', 'Before dawn, Crusoe sees the light of a fire far off on the shore.',
  'It is his <b>twenty-third year</b> on the island, at harvest time. Early one morning, before daylight, he sees the light of a <b>fire</b> on the shore.',
  [t('A fire, on the shore!')],
  'I was now in my twenty-third year of living on the island. It was the time of my harvest, and I was often out in my fields. Going out pretty early one morning, before daylight, I was surprised to see the light of a fire on the shore.',
  'Before dawn, dark blue sky: CRUSOE stands at the edge of his grain field, frozen, staring at a tiny orange glow of a fire far away on the shore. '
  'The fire is only a small distant point of light; no people can be seen.'),
P('d', 119, '39-ready.webp', 'Crusoe sits inside his walls with all his muskets loaded, waiting.',
  'He hurries back, pulls in his ladder, and loads all his muskets and pistols. He waits, ready, for two hours.',
  [t('Ladder in. Guns loaded. Now I wait.')],
  'In this state of worry I went back to my castle and pulled in the ladder. I prepared to defend myself to my last gasp. I loaded all the muskets on my fort and my pistols. I sat in readiness for two hours, impatient to know what was happening on the shore.',
  'Inside his walls, CRUSOE sits tense on a box beside the row of seven musket barrels set in the wall, a pistol in his hand, the ladder pulled in and lying on the ground. '
  'Grey early light.'),
P('d', '119-120', '40-spyglass.webp', 'Crusoe lies flat on a hilltop looking through his spyglass at far-off figures by a fire.',
  'At last he climbs the hill, lies flat, and looks through his <b>spyglass</b>. He sees <b>nine</b> people sitting around a fire, with two canoes pulled up on the shore. The weather is hot, so he supposes the fire is not for warmth but for another feast.',
  [t('Nine of them... and two canoes.')],
  'I laid down flat on the ground and took out my spyglass. I saw nine naked savages sitting around a fire, which I supposed they made, not to stay warm, because the weather was hot, but to cook human flesh.',
  'CRUSOE lies flat on his stomach in the grass at the top of a hill, looking through a brass spyglass, seen from behind. Far below and far away on a beach: '
  'tiny figures of VISITORS sitting around a small fire, and two long dugout canoes drawn up on the sand. Exactly nine tiny figures.' + SAFE, core=True),
P('d', 120, '41-tide.webp', 'Far off, the visitors paddle their canoes away across the sea.',
  'They seem to be waiting for the <b>high tide</b>. For an hour or so before they leave they dance. When the tide comes, they all get into their canoes and paddle away.',
  [t('The tide has turned. They are leaving.')],
  'They seemed to be waiting for the high tide in order to leave. As I expected, so it happened. As soon as the tide came from the west, they all took to their boats and paddled away. For the hour or so before they went off, they had been dancing.',
  'Wide view from a hilltop: far out on a sunlit sea, two long dugout canoes full of tiny paddling figures (VISITORS) move away from the island. '
  'The beach below is empty except for a thin line of smoke from a dying fire.' + SAFE),
P('d', '120-121', '42-three-canoes.webp', 'Loaded with weapons, Crusoe watches three more canoes go out to sea.',
  'He loads himself with guns, pistols and his sword and walks two hours to the hill. From there he sees <b>three more canoes</b> going out to sea together.',
  [t('Three more canoes! There were more of them.')],
  'As soon as they were gone I took two guns on my shoulders, two pistols in my belt, and my sword and went to the hill where I had first discovered them. I was so loaded down it took me two hours to get there. Looking out from there, I found three more canoes of savages taking to sea together.',
  'CRUSOE, weighed down with two muskets on his shoulders, two pistols in his belt and a sword at his side, stands on a hilltop looking out to sea, '
  'where three small dugout canoes paddle away together, far in the distance.' + SAFE),
P('d', 121, '43-marks-of-horror.webp', 'On the shore, Crusoe stands with clenched fists, his face full of disgust.',
  'Going down to the shore, he sees "marks of horror" left by the feast. He is filled with disgust and plans again to kill whoever he finds there. For <b>fifteen months</b> he sees no sign of them, but he stays in "a killing mood," thinking about how to kill them.',
  [t('I am so angry I cannot think of anything else.')],
  'I was filled with disgust and began to plan again the destruction of whomever I might find there. It seemed clear to me that these visits were not very frequent. It was fifteen months before I saw any sign of the savages again.',
  'CRUSOE stands on the sand at the foot of a hill, seen from the sea side, with clenched fists and an angry, disgusted face, looking down at something outside the picture. '
  'Behind him only clean sand, bushes and the hill.' + SAFE),
# ---------- e: A ship in the storm (pp. 121-124)
P('e', 121, '44-storm-gun.webp', 'In a stormy night, Crusoe looks up as he hears a gun fired out at sea.',
  'In the middle of May there is a great <b>storm</b> with lightning and thunder. As he sits thinking, he hears the noise of a <b>gun fired at sea</b>!',
  [t('A gun? Out at sea?')],
  'In the middle of May of that year, according to my wooden calendar, there was a great storm with lightning, thunder, and a very foul night. As I sat thinking of my troubles, I was surprised to hear the noise of a gun fired at sea.',
  'A wild stormy night: lightning over a dark rough sea seen through the cave opening. CRUSOE, inside, jumps up with a startled face, turning toward the sea, listening.', core=True),
P('e', '121-122', '45-signal-fire.webp', 'Crusoe lights a big bonfire on top of the hill in the storm.',
  'From the hilltop he sees a flash and hears a second gun. It is the signal of a ship in <b>distress</b>. He lights a big fire of dry wood on the hill, and he hears more guns. He has no doubt the ship saw his fire.',
  [t('Here! There is someone here!')],
  'I knew this was the signal of a ship in distress. I brought together all the dry wood I could find and set it on fire on the top of the hill. The wood blazed freely and I have no doubt the ship saw it, for as soon as my fire blazed up I heard several more guns from the same direction.',
  'Night, wind and rain: on the top of a hill, CRUSOE feeds a large blazing bonfire of dry wood, waving one arm toward the dark sea, '
  'where a tiny flash of light shows far away.', vocab=['distress']),
P('e', 122, '46-wreck.webp', 'At dawn, Crusoe sees a wrecked ship stuck on rocks far out from the shore.',
  'At daybreak he runs to the south side of the island. To his great <b>sorrow</b>, he sees the wreck of a ship on the rocks.',
  [t('A shipwreck... on the rocks.')],
  'Getting there, I could plainly see, to my great sorrow, the wreck of a ship on those rocks.',
  'Morning after the storm: CRUSOE stands on a rocky southern shore looking out at a broken sailing ship stuck on rocks some distance offshore, '
  'all beaten to pieces. The sea is calmer. No people visible on the wreck.'),
P('e', 122, '47-but-one.webp', 'Crusoe stands on the shore with clenched fists, longing for a survivor.',
  'He longs for even one or two people from the ship to be saved, to be his <b>companion</b>. "O, had there been but one," he says to himself a thousand times. But it is not to be.',
  [t('If only one had been saved!')],
  'I cannot explain by words the longing of my soul that one or two souls out of that ship might be saved to become a companion to me. “O, had there been but one,” I repeated to myself a thousand times, with my fingers pressing into the palms of my hands and my teeth set strong against each other. But it was not to be.',
  'Close view: CRUSOE on the shore, fists clenched tight, jaw set, eyes full of longing, staring out at the distant shipwreck on the rocks.', core=True),
P('e', '122-123', '48-sets-out.webp', 'Crusoe paddles his loaded boat out toward the wreck.',
  'The weather is calm, so he goes out to the wreck in his <b>boat</b>, with water, bread, a compass, raisins, goat\'s milk, cheese and his umbrella. Most of all he hopes to find someone <b>alive</b> to save.',
  [t('Maybe someone is still alive on board!')],
  'More important, there might yet be a living creature on board whose life I could save and thus bring comfort to myself. This thought was so strong on my mind that I believed I should be wrong if I did not go. I loaded my boat with fresh water, bread, a compass, rum, raisins, goat’s milk and cheese, and my umbrella and launched into the ocean.',
  'CRUSOE paddles his small handmade canoe across a calm sea toward a distant shipwreck on rocks. In the canoe: a clay pot of water, a bundle of bread, '
  'a small compass, a closed umbrella covered with goat skins. Morning sun.'),
P('e', 123, '49-spanish-ship.webp', 'The broken ship is wedged between two rocks.',
  'The ship looks <b>Spanish</b>. It is stuck between two rocks, all beaten to pieces.',
  [t('A Spanish ship, all beaten to pieces.')],
  'It was a dismal sight. The ship, which looked Spanish, was stuck between two rocks, all beaten to pieces.',
  'Close view: a large wooden sailing ship of the 1600s, broken and battered, wedged between two big rocks, all beaten to pieces. '
  'CRUSOE, small, in his canoe beside it, looks up at it. No people visible on board.'),
P('e', 123, '50-dog.webp', 'A dog swims from the wreck to Crusoe\'s boat and he lifts it in.',
  'A <b>dog</b> appears, crying and yelping, and jumps into the sea. Crusoe takes him into his boat. He gives him water and bread, and the dog eats like a starving wolf.',
  [t('Come here, poor fellow!', w=34)],
  'As I came close a dog appeared, crying and yelping, and jumped into the sea. I took him in my boat and gave him water and a cake of bread, which he ate like a wolf that had been starving in the snow.',
  'CRUSOE, kneeling in his canoe beside the wreck, lifts a thin, wet, grateful dog out of the water into the boat; a cake of bread lies ready in the canoe. '
  'The broken ship behind them.', core=True),
P('e', 123, '51-nothing-alive.webp', 'Crusoe stands alone on the broken deck of the wreck.',
  'He goes on board. Apart from the dog, <b>nothing is left alive</b>, and the goods are spoiled by water. He takes two seamen\'s chests.',
  [t('No one else. Only the dog.')],
  'Besides the dog, there was nothing left alive. Nor were there any goods not spoiled by water. I saw several chests belonging to seamen and I got two of them in my boat.',
  'On the tilted, broken deck of the wrecked ship, CRUSOE stands alone looking around sadly, beside two wooden sea chests. '
  'Empty deck, no people, no bodies.', core=True),
P('e', 124, '52-cargo.webp', 'Crusoe\'s boat is loaded with kettles, a grate, fire tongs and small barrels.',
  'He also loads up <b>twenty gallons</b> of liquor, four pounds of <b>gunpowder</b>, fire tongs, a grate, and brass and copper <b>kettles</b>.',
  [t('Kettles! And gunpowder!')],
  'Besides the chests, I found twenty gallons of liquor, four pounds of gunpowder, fire tongs and a grate, and brass and copper kettles, all of which I loaded in my boat.',
  'CRUSOE\'s small canoe, heavily loaded: two wooden sea chests, small barrels, a small keg of gunpowder, an iron fire grate, fire tongs, and shiny '
  'brass and copper kettles. The dog sits in the bow. Crusoe paddles home at dusk.'),
P('e', 124, '53-treasure.webp', 'Crusoe looks at coins and gold bars with little interest.',
  'In the chests are shirts, bottles, handkerchiefs, eleven hundred <b>pieces of eight</b> and six gold bars. But the money means as much to him as dirt.',
  [t('Money is no use to me here.')],
  'In the chests I found some very good shirts, a case of bottles filled with fine liqueurs, handkerchiefs, and eleven-hundred pieces of eight as well as six gold bars. On the whole, I got little from my voyage.',
  'Inside his cave, CRUSOE kneels by an open sea chest full of shirts and handkerchiefs; beside it a heap of large gold coins and six small gold bars. '
  'He looks at them with a bored, unimpressed face.', vocab=['pieces of eight']),
P('e', 124, '54-shoes.webp', 'Crusoe looks down at his rough shoes, wishing for a real pair of shoes and stockings.',
  'He would have given it all for a pair of <b>shoes</b> and some <b>stockings</b>. Still, he carries it all to his cave.',
  [t('I would trade all this gold for good shoes!')],
  'I would have given it all for a pair of shoes and some stockings. However, I did lug it all to my cave.',
  'CRUSOE sits on a sea chest by his cave, holding up one foot in a rough, worn leather shoe and looking at it ruefully; a sack of coins lies '
  'forgotten at his side.', core=True),
]

sections = {'a': 'One footprint in the sand', 'b': 'A hidden castle', 'c': 'The terrible shore', 'd': 'A cave, and a fire on the shore', 'e': 'A ship in the storm'}

asides = [
 {'id': 'savages-word', 'after': 1, 'title': 'What Crusoe thinks, and what we know',
  'text': '<p>This story is told by Crusoe himself, in a book written long ago. He calls the people who come to the island &ldquo;savages.&rdquo; People used that '
          'word then to look down on others, and we do not use it today. The visitors were Indigenous people of the Caribbean, and the book tells only Crusoe&rsquo;s '
          'side of the story. As you read, ask: what does Crusoe think, and how might the other people see it?</p>'},
]

L3 = "Teacher's Guide, Vocabulary List 3"
V = {
 'thunderstruck': {'w': 'thunderstruck', 'd': 'So shocked and surprised that you cannot move.'},
 'mainland': {'w': 'mainland', 'd': 'A big piece of land, like a continent, not an island.'},
 'rack': {'w': 'rack', 'd': 'To fill the mind with worry. Crusoe says terrible thoughts racked his mind. The Teacher\'s Guide says: to struggle or worry mentally.', 'src': L3},
 'delusion': {'w': 'delusion', 'd': 'something that appears to be real but isn’t', 'src': L3},
 'impassable': {'w': 'impassable', 'd': 'Impossible to get through or across.'},
 'spyglass': {'w': 'spyglass', 'd': 'A small telescope for seeing things far away.'},
 'inhuman': {'w': 'inhuman', 'd': 'Very cruel, with no kindness at all. The Teacher\'s Guide says: cruel, uncivilized. Here, this word describes cruelty. It does not mean that a group of people is less human.', 'src': L3},
 'brutality': {'w': 'brutality', 'd': 'extreme cruelty', 'src': L3},
 'cutlass': {'w': 'cutlass', 'd': 'a large sword with a curved edge', 'src': L3},
 'charcoal': {'w': 'charcoal', 'd': 'Wood burned slowly into black lumps, which burn again later as fuel with little smoke.'},
 'retreat': {'w': 'retreat', 'd': 'A safe hiding place. The Teacher\'s Guide says: a secure place, often used for hiding.', 'src': L3},
 'distress': {'w': 'distress', 'd': 'Great danger or trouble, needing help.'},
 'pieces of eight': {'w': 'pieces of eight', 'd': 'Spanish gold coins.'},
}
cards = ['rack', 'delusion', 'inhuman', 'brutality', 'cutlass', 'retreat', 'thunderstruck', 'mainland', 'impassable', 'spyglass', 'charcoal', 'distress', 'pieces of eight']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'What did Crusoe see in the sand one day on his way to his boat?',
   ['The print of a man\'s naked foot', 'The tracks of a wild goat', 'A broken canoe paddle', 'A message written with a stick'], 0,
   'He was extremely surprised to see the print of a man\'s naked foot very plain in the sand (p. 107).',
   'It happened one day as I was going to my boat that I was extremely surprised to see the print of a man’s naked foot very plain in the sand.'),
 Q('mc-2', None, 'When Crusoe went up and down the shore, what did he find?',
   ['No other footprint but that one', 'A long line of footprints going into the woods', 'The tracks of goats and birds', 'A canoe hidden in the bushes'], 0,
   'He went up the shore and down the shore but saw no other footprint but that one (p. 107).',
   'I went up the shore and down the shore but saw no other footprint but that one.'),
 Q('mc-3', 'a', 'How did Crusoe go into his castle when he got home?',
   ['Like a rabbit runs for cover', 'Like a lion going into its den', 'Like a goat climbing a rock', 'Like a soldier marching home'], 0,
   'He fled into it like a rabbit runs for cover (p. 109).',
   'When I came to my castle, for that is what I called it from then on, I fled into it like a rabbit runs for cover.'),
 Q('mc-4', None, 'What did Crusoe find when he measured the print against his own foot?',
   ['His foot was a great deal smaller than the print', 'His foot was exactly the same size', 'His foot was much bigger than the print', 'The print had washed away'], 0,
   'His foot was a great deal smaller than the print, so it was not his (p. 110).',
   'When I came to the place, I saw I could not possibly have come on shore anywhere near there and that my foot was a great deal smaller than the print.'),
 Q('mc-5', 'b', 'What did Crusoe build around his dwelling?',
   ['An outer wall, thickened with pieces of timber', 'A deep ditch filled with water', 'A tall tower of stones', 'A hedge of thorny roses'], 0,
   'He made an outer wall around his dwelling, thickened with pieces of timber (p. 112).',
   'So now I made an outer wall around my dwelling, thickened with pieces of timber.'),
 Q('mc-6', None, 'How many holes did Crusoe put in the new wall?',
   ['Seven', 'Three', 'Twelve', 'Two'], 0,
   'He put seven holes in it and fitted a musket in each one (p. 112).',
   'I put seven holes in it, about big enough to stick my arm through.'),
 Q('mc-7', 'b', 'What did the sticks Crusoe planted outside the wall become in five years?',
   ['Woods so thick and strong that it was impassable', 'A low hedge he could step over', 'A row of fruit trees', 'A fence that fell down in the rain'], 0,
   'In five years he had woods in front of his home so thick and strong that it was impassable (p. 112).',
   'So in five years’ time I had woods in front of my home so thick and strong that it was impassable.'),
 Q('mc-8', None, 'How did Crusoe keep some of his goats safe?',
   ['He put twelve young goats in a hidden piece of land he fenced', 'He drove them all into his cave every night', 'He tied them to the ladder of his castle', 'He let them run wild in the hills'], 0,
   'He fenced a clear piece of land in thick woods and put twelve young goats in it (p. 113).',
   'Without delay, I put twelve young goats in it.'),
 Q('mc-9', 'c', 'How did Crusoe\'s body react when he saw the terrible sight on the shore?',
   ['His stomach grew sick', 'His hands began shaking', 'His head began aching', 'His legs felt weak'], 0,
   'He turned his face from the spectacle and his stomach grew sick (p. 115).',
   'I turned my face from the spectacle and my stomach grew sick.'),
 Q('mc-10', None, 'After this, what did Crusoe always carry when he went out?',
   ['Three pistols in his belt and a broad cutlass at his side', 'A bow and arrows', 'A spear and a shield', 'A rope and a fishing net'], 0,
   'He always carried three pistols in his belt and a broad cutlass hanging at his side (p. 116).',
   'I always carried three pistols in my belt and a broad cutlass hanging at my side.'),
 Q('mc-11', 'c', 'Why did Crusoe decide it would be unjust to attack the visitors?',
   ['These people had done him no harm', 'He was afraid of their bows and arrows', 'His guns were all broken', 'They had become his friends'], 0,
   'These people had done him no harm and had no knowledge of him (p. 117).',
   'These people had done me no harm.'),
 Q('mc-12', None, 'How far from his castle was the hill where Crusoe watched every morning?',
   ['About three miles', 'About ten miles', 'Half a mile', 'Twenty miles'], 0,
   'Every morning he made a tour to the top of the hill, about three miles from his castle (p. 117).',
   'Every morning I made a tour to the top of the hill, which was about three miles from my castle, to look for ships on the sea.'),
 Q('mc-13', 'd', 'Why did Crusoe begin to make charcoal?',
   ['Charcoal had no danger from smoke', 'Charcoal burned longer than wood', 'Charcoal was easier to carry', 'Charcoal gave more light'], 0,
   'The smoke of a fire might betray him, and charcoal had no danger from smoke (p. 118).',
   'So I began to make charcoal to burn because it had no danger from smoke.'),
 Q('mc-14', None, 'What were the two shining eyes in the dark cave?',
   ['A frightful old he-goat dying of old age', 'A wild cat with kittens', 'A man hiding in the dark', 'An owl in a nest'], 0,
   'By the light of the firebrand he saw a frightful old he-goat, dying of old age (p. 118).',
   'But, plucking up my courage again, I stepped forward and by the light of the firebrand I saw on the ground a frightful old he-goat gasping and dying of old age.'),
 Q('mc-15', 'd', 'What did Crusoe decide to use the new cave for?',
   ['To store guns and gunpowder as his place of last retreat', 'As a pen for his goats', 'As a place to dry raisins', 'As a new home for his parrot'], 0,
   'He decided to store some guns and gunpowder there as his place of last retreat (p. 119).',
   'I decided to store some of my guns and gunpowder there as my place of last retreat.'),
 Q('mc-16', None, 'How many people did Crusoe see sitting around the fire through his spyglass?',
   ['Nine', 'Three', 'Twenty', 'Two'], 0,
   'He saw nine of them sitting around a fire (pp. 119-120).',
   'I saw nine naked savages sitting around a fire.'),
 Q('mc-17', None, 'What did the visitors seem to be waiting for before they left?',
   ['The high tide', 'The sun to rise', 'More canoes to come', 'The rain to stop'], 0,
   'They seemed to be waiting for the high tide in order to leave (p. 120).',
   'They seemed to be waiting for the high tide in order to leave.'),
 Q('mc-18', 'e', 'What sound did Crusoe hear at sea during the storm?',
   ['The noise of a gun fired at sea', 'A bright light in the clouds', 'People shouting on the beach', 'A bell ringing in the wind'], 0,
   'He was surprised to hear the noise of a gun fired at sea (p. 121).',
   'As I sat thinking of my troubles, I was surprised to hear the noise of a gun fired at sea.'),
 Q('mc-19', None, 'What did Crusoe do when he heard the signal guns?',
   ['He set all the dry wood he could find on fire on the top of the hill', 'He fired all seven muskets', 'He rowed out into the storm', 'He hid in his cave'], 0,
   'He brought together all the dry wood he could find and set it on fire on the top of the hill (p. 122).',
   'I brought together all the dry wood I could find and set it on fire on the top of the hill.'),
 Q('mc-20', 'e', 'What did Crusoe hope most to find on the wreck?',
   ['A living creature on board whose life he could save', 'Gold and silver coins', 'Gunpowder and bullets', 'A new pair of shoes'], 0,
   'More important than anything useful, there might be a living creature on board whose life he could save (p. 123).',
   'More important, there might yet be a living creature on board whose life I could save and thus bring comfort to myself.'),
 Q('mc-21', None, 'What came out of the wreck to meet Crusoe?',
   ['A dog, crying and yelping', 'A cat, mewing loudly', 'A sailor, waving his arms', 'A parrot, calling his name'], 0,
   'A dog appeared, crying and yelping, and jumped into the sea (p. 123).',
   'As I came close a dog appeared, crying and yelping, and jumped into the sea.'),
 Q('mc-22', None, 'What would Crusoe have given all the money for?',
   ['A pair of shoes and some stockings', 'A ship to take him home', 'A good new gun', 'A barrel of fresh water'], 0,
   'He would have given it all for a pair of shoes and some stockings (p. 124).',
   'I would have given it all for a pair of shoes and some stockings.'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', None, 'Crusoe found a long line of footprints on the shore.', False, 'Fib. He went up and down the shore but saw no other footprint but that one (p. 107).',
   'I went up the shore and down the shore but saw no other footprint but that one.'),
 F('tf-2', 'a', 'Crusoe did not sleep the night he saw the footprint.', True, 'Fact. He fled into his castle and did not sleep that night (p. 109).',
   'I did not sleep that night.'),
 F('tf-3', None, 'Crusoe\'s foot was bigger than the print.', False, 'Fib. His foot was a great deal smaller than the print (p. 110).',
   'When I came to the place, I saw I could not possibly have come on shore anywhere near there and that my foot was a great deal smaller than the print.'),
 F('tf-4', 'b', 'Crusoe put twelve young goats in his hidden piece of land.', True, 'Fact. Without delay, he put twelve young goats in it (p. 113).',
   'Without delay, I put twelve young goats in it.'),
 F('tf-5', 'c', 'After he saw the feast place, Crusoe fired his gun every day.', False, 'Fib. He did not fire it for two years, though he never went out without it (p. 116).',
   'I did not fire it for two years, though I never went out without it.'),
 F('tf-6', None, 'Crusoe found an old he-goat dying in the cave.', True, 'Fact. By the light of the firebrand he saw a frightful old he-goat dying of old age (p. 118).',
   'But, plucking up my courage again, I stepped forward and by the light of the firebrand I saw on the ground a frightful old he-goat gasping and dying of old age.'),
 F('tf-7', 'd', 'The visitors left in their canoes when the tide came.', True, 'Fact. As soon as the tide came from the west, they all took to their boats and paddled away (p. 120).',
   'As soon as the tide came from the west, they all took to their boats and paddled away.'),
 F('tf-8', 'e', 'The ship on the rocks looked English.', False, 'Fib. The ship looked Spanish (p. 123).',
   'The ship, which looked Spanish, was stuck between two rocks, all beaten to pieces.'),
 F('tf-9', None, 'Crusoe thought the money from the wreck was worth more than a pair of shoes and some stockings.', False, 'Fib. He would have given it all for a pair of shoes and some stockings (p. 124).',
   'I would have given it all for a pair of shoes and some stockings.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap what happened in the order it happened.', 'steps': [
 {'id': 'o1', 'text': 'Crusoe sees one footprint in the sand.', 'evidence': 'It happened one day as I was going to my boat that I was extremely surprised to see the print of a man’s naked foot very plain in the sand.'},
 {'id': 'o2', 'text': 'He builds an outer wall and hides some of his goats.', 'after': 'o1', 'evidence': 'All this labor was on account of one man’s footprint, for I had never seen any human come near the island.'},
 {'id': 'o3', 'text': 'He finds the place on the shore where visitors had made a fire.', 'after': 'o2', 'evidence': 'After I had made one part of my goats safe, I went about the island looking for another private place to make another such enclosure.'},
 {'id': 'o4', 'text': 'He sees nine visitors around a fire.', 'after': 'o3', 'evidence': 'I saw nine naked savages sitting around a fire.'},
 {'id': 'o5', 'text': 'He hears a ship\'s guns in a great storm.', 'after': 'o4', 'evidence': 'As I sat thinking of my troubles, I was surprised to hear the noise of a gun fired at sea.'},
 {'id': 'o6', 'text': 'He goes out to the wreck and finds a dog.', 'after': 'o5', 'evidence': 'As I came close a dog appeared, crying and yelping, and jumped into the sea.'},
]}
cause = [
 {'id': 'c1', 'cause': 'Smoke could be seen at a great distance and might betray him.', 'effect': 'He began to make charcoal to burn.',
  'evidence': 'The smoke, which could be seen at a great distance, might betray me. So I began to make charcoal to burn because it had no danger from smoke.'},
 {'id': 'c2', 'cause': 'He saw a flash of fire and heard a second gun.', 'effect': 'He knew it was the signal of a ship in distress.',
  'evidence': 'As I got there, I saw a flash of fire and in a moment heard the sound of a second gun. I knew this was the signal of a ship in distress.'},
 {'id': 'c3', 'cause': 'These people had done him no harm and had no knowledge of him.', 'effect': 'He decided it would be unjust to attack them.',
  'evidence': 'These people had done me no harm. They had no knowledge of me, therefore it would be unjust for me to attack them.'},
 {'id': 'c4', 'cause': 'His foot was a great deal smaller than the print.', 'effect': 'He shook again with cold and went home.',
  'evidence': 'When I came to the place, I saw I could not possibly have come on shore anywhere near there and that my foot was a great deal smaller than the print. I shook again with cold and went home, filled with the belief that some man or men had been on shore.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Crusoe do so much work (a new wall, a thick wood, hidden places for his goats) after seeing just one footprint?',
  'premises': [{'text': 'He saw the print of a man\'s naked foot in the sand, and no other footprint (p. 107).', 'pg': 107},
               {'text': 'He feared that if they found his boat, they would come again in greater numbers (p. 109).', 'pg': 109}],
  'starter': 'Crusoe did all that work because...',
  'look': [{'point': 'He feared the people who left the print might come back in greater numbers.', 'pg': 109},
           {'point': 'He wanted a safe retreat in case he saw any of them land.', 'pg': 112},
           {'point': 'He did not want to lose his goats.', 'pg': 112}],
  'talk': 'Have you ever been so worried about something that you got ready for it again and again?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare how Crusoe felt about the footprint with how he felt about the shipwreck.',
  'premises': [{'text': 'When he saw the footprint, he trembled with fear at the silent shadow of a man (p. 110).', 'pg': 110},
               {'text': 'When he saw the wreck, he longed for one or two souls to be saved to become a companion to him (p. 122).', 'pg': 122}],
  'starter': 'The footprint made Crusoe feel... but the shipwreck made him feel...',
  'look': [{'point': 'You said how the footprint made him feel (for example, fear), with a detail from the book.', 'pg': '109-110'},
           {'point': 'You said how the shipwreck made him feel (for example, longing for a companion), with a detail from the book.', 'pg': 122},
           {'point': 'You said how the two feelings are different.', 'pg': '109-122'}],
  'talk': 'Why do you think the same man could fear people one day and long for them another day?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if the visitors had found Crusoe\'s grain fields?',
  'premises': [{'text': 'He feared that if they found his grain fields, they would never give up looking for him (p. 119).', 'pg': 119},
               {'text': 'His castle was hidden behind woods so thick that no man could have imagined anything was behind it (p. 112).', 'pg': 112}],
  'starter': 'If the visitors had found his fields, then maybe...',
  'look': [{'point': 'You made a prediction about what might have happened (for example, they might have searched the island for him).', 'pg': 119},
           {'point': 'You used a fact from the book, such as his thick woods or his secret cave of last retreat.', 'pg': '112-119'},
           {'point': 'You explained why your prediction might make sense.', 'pg': '107-124'}],
  'talk': 'If you had to hide something important, where would you hide it, and why?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Crusoe did a great deal of work because of one footprint. Was all that work wise? Use two facts from the book.',
  'premises': [{'text': 'All this labor was on account of one man\'s footprint, and he had never seen any human come near the island (p. 113).', 'pg': 113},
               {'text': 'Later he found the place where visitors had made a fire, and he saw nine of them through his spyglass (pp. 113, 119).', 'pg': '113-119'}],
  'starter': 'I think all that work was / was not wise, because...',
  'look': [{'point': 'You said what you think: wise, or not wise.', 'pg': '107-124'},
           {'point': 'You used one fact from the book, such as "All this labor was on account of one man\'s footprint."', 'pg': 113},
           {'point': 'You used a second fact, such as the visitors he later saw from the hill.', 'pg': 119},
           {'point': 'You explained how your two facts support what you think. Either side can be a good answer.', 'pg': '107-124'}],
  'talk': 'Is it better to be too careful or not careful enough? Can you think of an example?'},
]

# ---- reading extras ----
fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; some words will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are Crusoe\'s own words from Chapter 10, and each blank needs the word the book uses.', 'extra': ['charcoal'], 'items': [
    {'id': 'fill-b-thunderstruck', 'src': 'book', 'pg': 107, 'a': ['thunderstruck'], 's': 'I stood ___, as if I had seen a ghost.'},
    {'id': 'fill-l3e3-5', 'tg': 'List 3, Exercise 3, item 5', 'src': 'book', 'pg': 109, 'a': ['racked'],
     's': 'Terrible thoughts ___ my mind over whether they found my boat and knew people were here.'},
    {'id': 'fill-l3e3-6', 'tg': 'List 3, Exercise 3, item 6', 'src': 'book', 'pg': 110, 'a': ['delusion'], 's': 'One day it came to me that perhaps all this was a ___.'},
    {'id': 'fill-b-impassable', 'src': 'book', 'pg': 112, 'a': ['impassable'], 's': 'So in five years’ time I had woods in front of my home so thick and strong that it was ___.'},
    {'id': 'fill-b-spyglass', 'src': 'book', 'pg': 113, 'a': ['spyglass'], 's': 'I decided not to go out again without my ___.'},
    {'id': 'fill-l3e3-7', 'tg': 'List 3, Exercise 3, items 7 and 8', 'src': 'book', 'pg': 115, 'a': ['inhuman', 'brutality'],
     's': 'My fears were buried by thoughts of ___ ___, which I had never had so near a view of before.'},
    {'id': 'fill-l3e3-9', 'tg': 'List 3, Exercise 3, item 9', 'src': 'book', 'pg': 116, 'a': ['cutlass'], 's': 'I always carried three pistols in my belt and a broad ___ hanging at my side.'},
    {'id': 'fill-l3e3-10', 'tg': 'List 3, Exercise 3, item 10', 'src': 'book', 'pg': 119, 'a': ['retreat'], 's': 'I decided to store some of my guns and gunpowder there as my place of last ___.'},
    {'id': 'fill-b-distress', 'src': 'book', 'pg': '121-122', 'a': ['distress'], 's': 'I knew this was the signal of a ship in ___.'},
  ]},
  {'id': 'today', 'title': 'Practice sentences from the Teacher\'s Guide', 'note': 'These sentences are not from the book. Which word fits? (Parole means letting a prisoner out of prison early. A cutlass is a curved sword.)', 'extra': ['thunderstruck', 'impassable'], 'items': [
    {'id': 'fill-l3e2-10', 'tg': 'List 3, Exercise 2, item 10', 'src': 'tg', 'tgpg': 81, 'pg': 109, 'a': ['racked'],
     's': 'Harold ____________ his brains trying to remember his father\'s new telephone number, but it just wouldn\'t come back to him.'},
    {'id': 'fill-l3e2-2', 'tg': 'List 3, Exercise 2, item 2', 'src': 'tg', 'tgpg': 81, 'pg': 110, 'a': ['delusion'],
     's': 'The strange little woman was under the ______________ that her duck was a dog, but everyone else knew this wasn\'t true.'},
    {'id': 'fill-l3e2-13', 'tg': 'List 3, Exercise 2, item 13', 'src': 'tg', 'tgpg': 82, 'pg': 115, 'a': ['inhuman'],
     's': 'All societies consider murder an ____________ act that deserves severe punishment.'},
    {'id': 'fill-l3e2-8', 'tg': 'List 3, Exercise 2, item 8', 'src': 'tg', 'tgpg': 81, 'pg': 115, 'a': ['brutality'],
     's': 'Because of the _____________ of his crime, the murderer was sentenced to life in prison without chance of parole.'},
    {'id': 'fill-l3e2-5', 'tg': 'List 3, Exercise 2, item 5', 'src': 'tg', 'tgpg': 81, 'pg': 116, 'a': ['cutlasses'],
     's': 'The pirates all carried _______________ so they would be able to defend themselves in case of an attack.'},
    {'id': 'fill-l3e2-9', 'tg': 'List 3, Exercise 2, item 9', 'src': 'tg', 'tgpg': 81, 'pg': 119, 'a': ['retreat'],
     's': 'The soldiers slipped into their rocky _____________, where they felt sure the enemy wouldn\'t be able to find them.'},
  ]},
 ]}

def QQ(id, tgq, q, model, look, core=False, src='tg', note=None):
    d = dict(id=id, tgq=tgq, q=q, model=model, modelSrc=src, look=[dict(point=p, pg=g) for p, g in look])
    if note: d['note'] = note
    if core: d['core'] = True
    return d
qa = {'title': 'Answer in your own words', 'items': [
 QQ('qa-1', 1, 'What is very strange about the first sign that someone else has been on the island?',
    'There was only one footprint. Crusoe went up the shore and down the shore but saw no other footprint but that one. It made no sense that a man would leave just one print, so later he wondered if it was all a delusion, or the print of his own foot.',
    [('There was only one footprint', 107), ('He saw no other footprint up or down the shore', 107)], core=True),
 QQ('qa-4', 4, 'List three things Crusoe does to make himself feel better protected from outsiders.',
    'He built an outer wall around his dwelling, thickened with pieces of timber. He fitted muskets into seven holes in the wall, like a cannon. Outside the wall he stuck sticks that would take root, so that in five years he had woods so thick that no man could have imagined anything was behind them.',
    [('You listed a first thing he did (for example, the outer wall)', 112), ('A second thing (for example, the muskets in seven holes)', 112), ('A third thing (for example, the thick woods, the ladder, the hidden goats, or the cave of last retreat)', '112-119')], core=True),
 QQ('qa-6', 6, 'Why does Crusoe decide he should not try to destroy the cannibals when they come back?',
    'He grew tired of climbing the hill every morning to watch for them. But mainly he thought: what right did he have to be the judge and executioner of these men? They had done him no harm and had no knowledge of him, so he decided it would be unjust to attack them. His business was to hide from them.',
    [('What right did he have to be their judge?', 117), ('They had done him no harm and did not know about him', 117)], core=True),
 QQ('qa-11', 11, 'What does Crusoe hope to find more than anything else on the Spanish wreck?',
    'He hoped to find someone alive, a companion. When he first saw the wreck, he longed for one or two souls to be saved to become a companion to him, and said "O, had there been but one" to himself a thousand times. He went out to the wreck because there might be a living creature on board whose life he could save. But besides a dog, nothing was left alive.',
    [('He hoped to find someone alive, a companion', 122), ('He hoped to save a living creature on board', 123)], core=True),
 QQ('qa-2', 2, 'When Crusoe compares himself to a rabbit, what can you tell about how he feels?',
    'He said, "I fled into it like a rabbit runs for cover." A rabbit is a small animal that runs and hides, so he felt small and full of fear, with no way to defend himself. He was not thinking as clearly as usual, even though he was clever and had guns. He did not even sleep that night.',
    [('He fled into his castle like a rabbit runs for cover', 109), ('He felt small and full of fear', 109)]),
 QQ('qa-3', 3, 'What does Crusoe consider ironic or surprising about his reaction to evidence that someone else has been on the island?',
    'For years, alone and cut off from people, he would have thought that seeing another man was like being raised from death to life. Now he trembled with fear at just one footprint. He summed it up on page 109: "How strange is the life of man! Today we love what tomorrow we hate. Today we seek what tomorrow we shun."',
    [('Alone, he would have been happy to see another man', '109-110'), ('Now he trembled with fear at one footprint', 110)],
    note='The Teacher\'s Guide says this sentence is on page 116. In this book it is on page 109.'),
 QQ('qa-5', 5, 'What two physical reactions show how disgusted and sad Crusoe is about the cannibals?',
    'His stomach grew sick and he vomited. Then he cried, with a flood of tears in his eyes. (He thanked God, because he believed the people where he was born were different from these visitors.)',
    [('He felt sick and vomited', 115), ('He cried with a flood of tears', 115)]),
 QQ('qa-7', 7, 'For what purpose does Crusoe decide to use the cave he finds?',
    'He decided to store some of his guns and gunpowder there, to use as his place of last retreat if he was ever attacked. He said five hundred of them could never find him there.',
    [('He stored guns and gunpowder there', 119), ('It was his place of last retreat', 119)]),
 QQ('qa-8', 8, 'What are the savages doing while Crusoe watches them from the hilltop?',
    'Nine of them were sitting around a fire. They seemed to be waiting for the high tide so they could leave in their two canoes. For an hour or so before they went off, they danced.',
    [('Nine of them sat around a fire', 119), ('They seemed to be waiting for the high tide to leave in their canoes', 120), ('They danced before they went off', 120)]),
 QQ('qa-9', 9, 'What does Crusoe think about constantly for the 15 months after he saw the savages on the beach?',
    'He kept thinking about how to kill them, going back to his earlier plan. He was in "a killing mood." He said these thoughts took up time that should have been better spent.',
    [('He kept thinking about how to kill them', 121), ('He was in "a killing mood"', 121)]),
 QQ('qa-10', 10, 'How can Crusoe tell there\'s a ship in trouble near his island?',
    'During a great storm one night, he heard a gun fired at sea. From the top of his hill he saw a flash and heard a second gun, and he knew this was the signal of a ship in distress.',
    [('He heard a gun fired at sea in a storm', 121), ('A second gun: the signal of a ship in distress', '121-122')]),
 QQ('qa-12', 12, 'List the items Crusoe brings from the wreck to the cave. Given what you know about his values, what do you think would be most important to him? What would be least important?',
    'He brought two seamen\'s chests (with shirts, bottles, handkerchiefs, pieces of eight and gold bars), twenty gallons of liquor, four pounds of gunpowder, fire tongs, a grate, and brass and copper kettles. I would choose the kettles as most important, because they were useful for cooking. The gunpowder would be useful too. He would care least about the money: he said it meant as much to him as dirt, and he would have given it all for a pair of shoes and some stockings.',
    [('You listed the things he brought back', 124), ('You said what was most important to him and gave a reason', 124), ('You said what was least important and gave a reason', 124)]),
]}

data = {
 'meta': {'standard': 2, 'pages': '107 to 124'},
 'sections': sections, 'panels': panels, 'asides': asides, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 10?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Footprint Detective'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, s in SCENES: f.write(f'{k}\t{s}\n')
print(f'wrote {OUT}: {len(panels)} panels, {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
