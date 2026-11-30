#!/usr/bin/env python3
"""Authoring script for Chapter 7 (Making a Country House, book pp. 70-79). Run: python3 -I build_data.py
Writes ../../ch07-making-a-country-house/data.js and work/ch07/scenes.tsv.
Every `book` and `evidence` string is copied from the book (work/ch07/read.txt; align.py checks them against sr.txt).
Q&A questions are the Teacher's Guide study questions (TG pp. 46-47); every edit to a TG model answer is recorded in tg-edits.md.
Fill-ins: items with "tg" are Teacher's Guide vocabulary exercise items (key in keys.json); the others are the book's own sentences."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch07-making-a-country-house', 'data.js')

C = 'Crusoe'
def t(text, x=3, y=4, w=44, who=C): return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)
_n = [0]; SCENES = []
CRUSOE = ('Robinson Crusoe, a sunburned English castaway in his late twenties with shoulder-length brown hair and a short brown beard, '
          'wearing a worn loose off-white linen shirt with rolled sleeves, faded dark-brown knee breeches and simple leather shoes')
def P(sec, pg, img, alt, caption, bubbles, book, scene, vocab=None, core=False):
    _n[0] += 1
    d = dict(n=_n[0], sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if core: d['core'] = True
    SCENES.append((os.path.splitext(img)[0], scene.replace('CRUSOE', CRUSOE) + ('' if _n[0] >= 43 else ' No baskets or woven containers anywhere (he cannot make a basket yet).')))
    return d

panels = [
# ---------- a: Up the creek (pp. 70-71)
P('a', 70, '01-sets-out.webp', 'Crusoe walks away from his fenced home at the foot of a rocky hill, carrying a gun, ready to explore.',
  'Crusoe has made his home safe. Now he wants to <b>search the whole island</b> to see what else he can find.',
  [t('What else is on my island?')],
  'Having made my dwelling perfectly safe, I had a desire to make a complete search of the island to see what else I might find.',
  'CRUSOE walks away from his home with a musket over his shoulder, setting out to explore. Behind him: a tent pitched against a rocky hillside, '
  'circled by a fence of tall wooden stakes. Tropical trees, morning light, a sandy path leading inland.', core=True),
P('a', 70, '02-up-the-creek.webp', 'Crusoe walks along a creek that narrows into a small brook of clear fresh water.',
  'On the 15th of July he walks up the <b>creek</b> where he first brought his rafts ashore. About two miles up, it turns into a little <b>brook</b> of fresh, good water.',
  [t('Fresh water, not salty sea water!')],
  'On the 15th of July, I went up the creek where I had first brought my rafts ashore. After I came about two miles up, I found the tide no longer flowed and the creek became a little running brook of fresh, good water.',
  'CRUSOE kneels at the edge of a narrow, clear running brook in a green tropical landscape and scoops fresh water in his hand to taste it. '
  'His musket leans against a rock beside him.', vocab=['brook']),
P('a', 71, '03-meadows.webp', 'Wide, smooth grassy meadows beside a shallow brook in the dry season.',
  'It is the <b>dry season</b>, so parts of the brook have hardly any water. Along its banks are pleasant meadows, smooth and covered with grass.',
  [t('Such pleasant meadows.')],
  'On the bank of the brook I found many pleasant meadows, plain, smooth and covered with grass.',
  'Wide view: pleasant, smooth, gently rolling grassy meadows beside a very shallow brook with dry stony patches in the dry season. '
  'CRUSOE, small in the middle distance, walks through the grass. Big open sky.'),
P('a', 71, '04-tobacco.webp', 'Crusoe stands among tall green tobacco plants with very large leaves.',
  'On the higher ground he finds a great deal of <b>tobacco</b>, green and growing on very tall stalks.',
  [t('Tobacco, growing wild!')],
  'On the rising parts of them I found a great deal of tobacco, green and growing to a very great stalk.',
  'CRUSOE stands waist-deep among tall wild tobacco plants with very large broad green leaves on thick tall stalks, on a gently rising grassy slope, '
  'touching one huge leaf with surprise.'),
P('a', 71, '05-cassava-search.webp', 'Crusoe searches among plants: spiky aloe plants and tall wild sugar canes.',
  'He searches for <b>cassava</b> root, which people in this part of the world make bread from, but finds none. He sees big <b>aloe</b> plants and wild sugar canes, but he does not know what they are good for.',
  [t('Where is the cassava root?')],
  'I searched for the cassava root, which the Indians in this climate make their bread out of, but could find none. I saw large plants of aloes but did not then understand them. I saw wild sugar canes.',
  'CRUSOE crouches and searches the ground among large spiky blue-green aloe plants, with a stand of tall wild sugar canes behind him. '
  'He looks puzzled.', vocab=['cassava']),
P('a', 71, '06-brazil-memory.webp', 'A memory: a younger Crusoe walks past a farm field in Brazil without looking at the plants.',
  'He wishes he knew which plants are good. When he lived in <b>Brazil</b>, he paid so little notice to the plants in the fields that now he does not know how to use them.',
  [t('I should have paid more attention in Brazil!')],
  'I came back wondering how I might know the virtues and goodness of the fruits and plants I had found. I had paid so little notice to the plants in the field while I was in Brazil that I did not know how to make them serve me now.',
  'A memory scene in warm faded sepia-and-gold tones: a younger, clean-shaven CRUSOE in a broad hat and neat colonial-era clothes strolls past a '
  'green farm field of crops in Brazil, looking away, paying no attention to the plants.'),
P('a', 71, '07-melons-grapes.webp', 'Melons lie on the ground and big ripe bunches of purple grapes hang over the trees.',
  'The next day he goes farther, into woodier country. He finds <b>melons</b> on the ground and <b>grapes</b> spread over the trees, very ripe.',
  [t('Melons! And so many grapes!')],
  'The next day I went the same way, only somewhat farther. The country became more woody. I found melons on the ground and grapes spread over the trees, their clusters very ripe and rich.',
  'In a woody tropical place, CRUSOE looks up delighted at wild grapevines spread over the trees with heavy clusters of ripe purple grapes; '
  'round green melons lie on the ground at his feet.', core=True),
P('a', 71, '08-eats-sparingly.webp', 'Crusoe eats only a few grapes, holding back, remembering men who became sick.',
  'He is very glad, but he eats <b>sparingly</b>. He remembers that eating grapes once gave some men fevers that killed them, when they were slaves in Barbary.',
  [t('Only a few. Grapes once made men very sick.')],
  'I was exceedingly glad, but ate sparingly, remembering that eating grapes killed several of our men when they were slaves in Barbary by throwing them into fevers.',
  'Close view of CRUSOE holding a bunch of grapes and eating just one grape carefully, with a thoughtful, cautious face, '
  'the rest of the bunch held away from him. Grapevines behind him.', vocab=['sparingly']),
P('a', '71-72', '09-raisin-idea.webp', 'Crusoe holds up a bunch of grapes to the sun, smiling with an idea.',
  'He has a great idea: dry the grapes in the sun as <b>raisins</b>, to keep for the times of year when there are no grapes.',
  [t('Raisins for later!', x=53)],
  'I found that an excellent use for these grapes was to dry them in the sun as raisins and keep them for when no grapes were to be had.',
  'CRUSOE holds up a big bunch of ripe purple grapes toward the bright sun, smiling with a new idea, among the grapevines in the woods. '
  'He is not drying anything yet: no grapes laid out, none hanging.', core=True),
# ---------- b: The beautiful valley (pp. 72-75)
P('b', 72, '10-sleeps-in-tree.webp', 'At night Crusoe sleeps up in the branches of a big tree.',
  'For the first time, he does not go home at night. He climbs a <b>tree</b> and sleeps well.',
  [t('My first night away from home.')],
  'I spent all that evening there and did not go home, which was the first night I had ever done so. I got up in a tree, where I slept well, and the next morning went on with my discovery, traveling another four miles up the valley.',
  'Night under a starry sky: CRUSOE sleeps peacefully in the fork of a large tree, wedged safely between thick branches, his musket tied beside him. '
  'Moonlight on the leaves. The lower part of the tree and the dark ground below.'),
P('b', 72, '11-the-opening.webp', 'Crusoe stands at an opening where the land slopes down to the west and a spring runs east.',
  'Four miles further on he reaches an opening. The land slopes down to the <b>west</b>, and a spring of fresh water runs the other way, to the <b>east</b>.',
  [t('The land goes down to the west.')],
  'At the end of this march, I came to an opening where the country descended to the west and a spring of fresh water ran the other way to the east.',
  'CRUSOE stands at the top of a gentle opening between wooded hills, looking down a long slope into a valley; beside his feet a small spring of '
  'fresh water trickles away in the opposite direction. Morning light.'),
P('b', 72, '12-planted-garden.webp', 'A fresh, green, flourishing valley that looks like a planted garden.',
  'The land is so fresh, so green, so <b>flourishing</b> that it looks like a planted garden.',
  [t('It looks like a garden someone planted!')],
  'The country appeared so fresh, so green, so flourishing, that it looked like a planted garden.',
  'A wide, breathtaking view of a lush, fresh green valley full of flowering bushes, fruit trees and soft grass, so neat and flourishing it looks like a '
  'planted garden. No river or stream in the valley. CRUSOE, small, stands at the edge looking down at it in wonder.', vocab=['flourishing'], core=True),
P('b', 72, '13-king.webp', 'Crusoe looks over the valley with quiet pride, as if he were its king.',
  'He walks down into this <b>delicious vale</b> (a delightful valley) with a secret kind of pleasure. He thinks of it as all his own, and feels like the <b>king</b> of all this country.',
  [t('All this is mine. I am king of it all!', x=53)],
  'I went down into this delicious vale, looking on it with a secret kind of pleasure. To think that this was all my own, that I was king of all this country.',
  'CRUSOE stands on a low rise in the middle of the green valley, hands on his hips, chin up, smiling with quiet pride as he looks across the land, '
  'like a king surveying his kingdom (no crown). Fruit trees all around.', vocab=['vale'], core=True),
P('b', 72, '14-fruit-trees.webp', 'Cocoa, orange, lemon and lime trees in the valley, with only a little fruit.',
  'He sees many <b>cocoa</b>, orange, lemon and lime trees, but few of them have any fruit.',
  [t('Lemons and limes, here and there.')],
  'I saw many cocoa trees, orange, lemon, and lime trees, but few bearing any fruit.',
  'A grove in the valley with cocoa trees (cacao trees with pods on the trunk), orange, lemon and lime trees; most branches are bare of fruit, with only '
  'a few yellow lemons and green limes. CRUSOE reaches up toward a lime.'),
P('b', 72, '15-lime-drink.webp', 'Crusoe squeezes lime juice into a glass bottle of water and looks refreshed.',
  'The <b>limes</b> are pleasant to eat and <b>wholesome</b>. Their juice mixed with water makes a cool, refreshing drink.',
  [t('Cool and refreshing!')],
  'The limes I gathered were not only pleasant to eat, but wholesome, and their juice mixed with water was very cool and refreshing.',
  'CRUSOE sits in the shade of a tree, squeezing a cut green lime into an old dark-green glass bottle of water, looking refreshed. '
  'A few limes in his lap. No cups, mugs or pots anywhere.', vocab=['wholesome']),
P('b', 72, '16-two-heaps.webp', 'A heap of grapes in one place and a heap of lemons and limes in another.',
  'The wet season is coming, so he decides to store up fruit. He makes a heap of grapes in one place and a heap of lemons and limes in another.',
  [t('A store of fruit for the wet season.')],
  'I now had enough to carry home. I resolved to lay up a store of grapes, limes, and lemons for the wet season, which I knew was near. I gathered a heap of grapes in one place and lemons and limes in another place.',
  'In a clearing in the valley: one large heap of purple grape bunches on the ground, and a separate heap of yellow lemons and green limes a few steps '
  'away. CRUSOE adds an armful of limes to the second heap.'),
P('b', '72-74', '17-carries-home.webp', 'Crusoe walks home carrying some of each kind of fruit.',
  'He takes a few of each fruit and heads home. He plans to come back with a <b>sack</b>.',
  [t('Next time I will bring a sack.')],
  'Taking a few of each with me, I traveled home. I intended to come again and bring a sack.',
  'CRUSOE walks along a forest path carrying grape bunches, lemons and limes bundled in the front of his shirt and in his arms. '
  'Long walk ahead, afternoon light.'),
P('b', 74, '18-spoiled.webp', 'Close-up of squashed, bruised, spoiled grapes.',
  'His whole journey has taken three days, and the grapes he carries spoil before he gets home. They are so <b>ripe</b> that they bruise easily and are good for nothing.',
  [t('Ruined! They were too ripe.')],
  'Before I got there, having spent three days on this journey, the grapes spoiled. The ripeness of the fruits made them easily bruised, and they were good for nothing.',
  'Close-up: a bunch of grapes held in a man\'s open hands, squashed, bruised and spoiled, dark and leaking juice, a few fruit flies. '
  'Only the hands and forearms of CRUSOE are visible.', core=True),
P('b', 74, '19-trampled-heap.webp', 'The heap of grapes lies scattered, walked on and partly eaten.',
  'He goes back with two small bags. His heap of grapes is spread about, walked on and many are eaten. He thinks wild creatures did it, but he does not know which ones.',
  [t('Some wild creatures must have done this.')],
  'The next day I went back with two small bags. I was surprised when I came to my heap of grapes to find them all spread about, walked on to pieces and many eaten. I concluded that wild creatures had done this, but I knew not what they were.',
  'CRUSOE, holding two small empty cloth bags, stares in surprise at grapes scattered all over the ground, squashed and trampled, many half eaten. '
  'NO animals and NO tracks visible anywhere.'),
P('b', 74, '20-hung-to-dry.webp', 'Bunches of grapes hang from tree branches to dry in the sun.',
  'A sack would crush the grapes under their own weight. So he <b>hangs them in the branches</b> of the trees to dry in the sun.',
  [t('They can dry up here, safe from crushing.')],
  'Since there was no way to carry the grapes in a sack without them being crushed by their own weight, I hung them in the branches of the trees to dry in the sun.',
  'CRUSOE hangs bunches of purple grapes over the low branches of a tree; many bunches already dangle from the branches like ornaments, '
  'drying in bright sun.', core=True),
P('b', 74, '21-thinks-of-moving.webp', 'Back home, Crusoe sits thinking about moving to the valley.',
  'At home he thinks happily about the fruitful valley and how it is safe from storms. He begins to think about <b>moving</b> there.',
  [t('Should I move my home to the valley?')],
  'When I came home again I thought with pleasure about the fruitfulness of that valley and the safety from storms on that side of the island. I began to consider moving my dwelling.',
  'CRUSOE sits on a log outside his tent home by the rocky hillside, chin in hand, dreaming, with two small cloth bags of lemons and limes on the ground beside him. '
  'Evening.'),
P('b', 74, '22-looks-to-sea.webp', 'Crusoe stands on the beach looking out at the empty sea.',
  'But he thinks harder. By the <b>seaside</b>, something might happen to help him. The <b>ill fate</b> (bad luck) that brought him here might bring other unhappy people too.',
  [t('Maybe someday others will come here, like I did.')],
  'But when I came to study it closer, I saw that at the seaside something might happen to my advantage. The ill fate that brought me there might bring some other unhappy wretches, too.',
  'CRUSOE stands alone on the sandy beach near his home, seen from behind and the side, gazing out at the wide empty sea toward the horizon. '
  'Gentle waves, no ships.', vocab=['wretches']),
P('b', 75, '23-decides-to-stay.webp', 'Crusoe walks back toward his seaside home, his mind made up.',
  'Hidden among the hills and woods in the middle of the island, nothing would be likely to happen for him. So he <b>decides not to move</b>.',
  [t('I will stay by the sea.')],
  'Therefore, I decided not to move.',
  'CRUSOE walks with a determined face along the beach back toward his tent home with its fence of stakes against the rocky hill. '
  'The sea on one side.', core=True),
P('b', 75, '24-bower.webp', 'In the valley, a small shelter inside a strong double hedge fence, with a ladder over it.',
  'He loves the vale, though. He builds a <b>bower</b> there, with a strong double-hedge fence filled with brushwood. He climbs in and out over a <b>ladder</b>.',
  [t('My bower: safe for a few nights at a time.')],
  'I built a bower there, surrounded by a strong fence, like a double hedge filled with brushwood, and stayed two or three nights at a time, always going in it over a ladder.',
  'In the green valley: a small simple shelter of branches and leaves inside a strong circular fence that looks like a double hedge stuffed with '
  'brushwood. CRUSOE climbs over the fence on a wooden ladder.', vocab=['bower'], core=True),
P('b', 75, '25-two-houses.webp', 'Split picture: the seaside home on one side and the country bower on the other.',
  'Now he likes to think he has two homes: a <b>country house</b> and a <b>seacoast house</b>.',
  [t('My country house and my seacoast house!')],
  'So now I fancied that I had my country house and my seacoast house.',
  'Split scene with a thin ink divider: left side, the seacoast home (a tent against a rocky hill with a fence of stakes, the sea behind); '
  'right side, the country bower inside its hedge fence in the green valley. CRUSOE smiles in the right half.'),
# ---------- c: Raisins, rain and cats (pp. 75-76)
P('c', 75, '26-raisins.webp', 'Crusoe takes down dried raisins from the tree branches.',
  'In early August the grapes he hung up have dried into excellent <b>raisins</b>. He has more than 200 bunches, the best part of his winter food.',
  [t('More than 200 bunches of raisins!')],
  'About the beginning of August, I found the grapes I had hung up were indeed dried into excellent raisins. I began to take them down from the trees. I had more than 200 bunches of them, and they were the best part of my winter food.',
  'CRUSOE reaches up and takes down bunches of dark dried raisins from tree branches and lays them in a growing pile; very many bunches still hang '
  'in the trees. Pleased face.', core=True),
P('c', 75, '27-rain.webp', 'Heavy rain pours outside the mouth of Crusoe\'s cave while he stays inside.',
  'Just after he takes them down, the <b>rain</b> begins. It rains more or less every day until the middle of October, sometimes so hard he cannot leave his cave for days.',
  [t('Just in time! The rain would have spoiled them.')],
  'No sooner had I taken them down than it began to rain, which would have spoiled them. It rained more or less every day until the middle of October, sometimes so violently that I could not stir out of my cave for several days.',
  'View from inside a dim rock cave looking out: torrents of heavy tropical rain pour down outside the cave mouth. ONE man only: CRUSOE sits alone inside near the opening '
  'beside piles of raisins, staying dry. Exactly one person in the picture.'),
P('c', 75, '28-kittens.webp', 'A mother cat walks up with three kittens, and Crusoe kneels in surprise.',
  'One of his two cats had run away, and he thought she was dead. At the end of August she comes home with <b>three kittens</b>!',
  [t('She is alive, and she has kittens!')],
  'I had been concerned about the loss of one of my cats, who had run away from me and I thought was dead. To my astonishment, she came home at the end of August with three kittens.',
  'In front of his cave home, CRUSOE kneels down in astonishment as a mother cat walks toward him followed by exactly three small kittens. '
  'Exactly one adult cat and three kittens.', vocab=['astonishment'], core=True),
P('c', '75-76', '29-too-many-cats.webp', 'Many cats crowd around Crusoe\'s home and he waves them away.',
  'This surprises him, because both of his cats were females. Later there are so many cats that he drives them away from his home. The book says he even had to kill some of them.',
  [t('Too many cats! Shoo!')],
  'This was strange to me because both my cats were females. Later on, I became so pestered with cats that I was forced to kill them and drive them from my house as much as possible.',
  'Outside his home (a canvas tent against a rock face with a fence of tall wooden stakes; no hut, no shed, no thatched roof) many cats (about ten) crowd around, '
  'climbing on boxes and sniffing at food. CRUSOE waves his arms to shoo them away. No cat is hurt. Mild, slightly comic, not violent.', vocab=['pestered']),
P('c', 76, '30-anniversary.webp', 'Crusoe counts the notches cut in his wooden post.',
  'On September 30 he counts the <b>notches</b> on his post. He has been on the island for 365 days: one whole year. He prays to God to have mercy on him.',
  [t('One whole year on this island.', x=53)],
  'September 30 I now come to the unhappy anniversary of my landing. I counted up the notches on my post and found I have been here 365 days. I prayed to God to have mercy on me.',
  'CRUSOE stands beside a tall square wooden post on the beach, running his finger along many short notches cut into its side, counting them. '
  'Serious, sad face. NO writing or letters on the post, only plain notches.', vocab=['anniversary'], core=True),
P('c', 76, '31-ink-fails.webp', 'Crusoe looks at a nearly empty ink bottle beside his journal.',
  'Soon his <b>ink</b> begins to run out. He saves it to write only the most <b>remarkable</b> events.',
  [t('I must save my ink for important things.')],
  'A little after this my ink began to fail me, and so I used it only to write down the most remarkable events.',
  'Inside the cave by candlelight, CRUSOE holds up a small glass ink bottle that is almost empty and looks into it with worry; a quill pen and a '
  'closed leather-bound journal lie on a rough wooden table. No visible writing.', vocab=['remarkable']),
# ---------- d: Learning when to plant (pp. 76-77)
P('d', 76, '32-seasons.webp', 'Split picture: the dry season and the rainy season on the island.',
  'He learns that the year has a <b>rainy season</b> and a <b>dry season</b>, and to get ready for each. But he learns some things the hard way first.',
  [t('Rainy season, dry season. I must plan for both.')],
  'I learned to divide the rainy season and the dry season and prepare for them each. But I paid for my experience before I got it.',
  'Split scene with a thin ink divider: left half, the island in the dry season (bright sun, a shallow brook with dry stones showing, green plants); right half, the same place in '
  'the rainy season (dark clouds, pouring rain, a full brook, green plants). CRUSOE appears small in each half.'),
P('d', 76, '33-sowing.webp', 'Crusoe scatters a few grains of barley and rice on a dug patch of ground.',
  'He has only a few grains of <b>barley</b> and <b>rice</b>. He decides to <b>sow</b> them after the rains, and digs up a piece of ground.',
  [t('Time to plant my barley and rice.')],
  'One of the most discouraging experiments I made was with my few grains of barley and rice. I thought it proper to sow after the rains.',
  'CRUSOE scatters seeds by hand over a small patch of freshly dug earth near his home, a sharpened wooden stick lying beside him (NO spade, NO shovel), '
  'a small cloth pouch of grain in his other hand.', vocab=['sow'], core=True),
P('d', 76, '34-saves-handful.webp', 'Crusoe holds back a small handful of grain in a pouch.',
  'While he is sowing, he has a thought: do not sow it all at once. He <b>saves a handful</b> of each grain.',
  [t('I will keep a handful, just in case.')],
  'Accordingly, I dug up a piece of ground, but as I was sowing, it casually occurred to me not to sow it all at first, so I saved a handful of each.',
  'Close view: CRUSOE pauses in the middle of sowing and pours a small handful of grain back into a cloth pouch, tying it closed, with a careful, '
  'thoughtful look. The dug patch of earth in front of him.'),
P('d', 76, '35-nothing-grows.webp', 'The planted patch stays bare and dry while Crusoe looks at it sadly.',
  'Not one grain comes up, until the wet season comes again. He is very glad he saved some seed!',
  [t('Nothing! Good thing I saved a handful.')],
  'It was great comfort to me that I did so, for not one grain of what I sowed this time ever came up at all until the wet season came again, and then it grew as if it had just been sown.',
  'A bare, dry patch of dug earth with no sprouts at all under a hot sun. CRUSOE squats at its edge, disappointed, holding the small saved pouch of '
  'grain close to his chest.'),
P('d', '76-77', '36-master-of-business.webp', 'In the rain of the wet season, green shoots finally come up in the dug patch.',
  'When the wet season comes again, the grain finally grows. From this experiment he learns exactly when the right time to sow is.',
  [t('Now I know when to plant!')],
  'By this experiment I became the master of my business and knew exactly when the proper time to sow was.',
  'Gentle rain of the wet season falls on the same small dug patch of earth near the home; young green shoots of grain are coming up all over it. '
  'CRUSOE, wet, smiles as he looks at it.'),
# ---------- e: Hedges and baskets (pp. 77-79)
P('e', 77, '37-back-to-bower.webp', 'In November Crusoe walks back up into the valley toward his bower.',
  'When the rains are over, about <b>November</b>, he visits his bower again. He has not been there for months, and everything is as he left it.',
  [t('My country house, just as I left it.')],
  'As soon as the rains were over, which was about November, I made a visit up the country to my bower, where I had not been for some months. I found all things as I left them.',
  'CRUSOE walks up a valley path toward his bower: the shelter inside its circular hedge fence, in fresh green countryside after the rains.'),
P('e', 77, '38-stakes-grow.webp', 'The wooden stakes of the bower fence have sprouted long leafy branches.',
  'Surprise! The <b>stakes</b> he cut for the fence have "shot out with long branches": they have sprouted and become <b>young trees</b>!',
  [t('My fence posts are growing!', x=53)],
  'The hedge I had made was not only firm, but the stakes, which I had cut from trees nearby, were all shot out with long branches. I was surprised and very pleased to see young trees growing.',
  'Close view: CRUSOE touches the wooden stakes of the bower fence, which have sprouted long leafy green branches like young trees. '
  'Surprised and delighted face.', vocab=['stakes'], core=True),
P('e', 77, '39-shade-circle.webp', 'Years later, the young trees make a wide circle of shade.',
  'He <b>prunes</b> them and helps them grow the way he wants. In three years they shade a circle 25 yards across.',
  [t('A whole circle of shade.')],
  'I pruned them and led them to grow as I liked. In three years, they covered a circle 25 yards in diameter in complete shade.',
  'A wide circle of young leafy trees grown close together around the bower, casting complete cool shade inside the circle; CRUSOE trims a branch '
  'with a small knife.', vocab=['pruned']),
P('e', 77, '40-second-hedge.webp', 'Crusoe plants a ring of stakes outside the wall of his first home by the sea.',
  'So he cuts more stakes and plants a <b>hedge</b> around the wall of his first home too, about eight yards out. They grow into a fine cover and later help <b>defend</b> it.',
  [t('A living hedge for my seaside home.')],
  'This made me resolve to cut more stakes and make a hedge around the wall of my first dwelling. This I did, placing the stakes about eight yards from my first fence, where they grew and were a fine cover, and later served for a defense also.',
  'By his home (a canvas tent against a rocky hillside inside a fence of tall stakes; no hut, no shed, no roofed building), CRUSOE pushes a new wooden stake into the ground, making a second ring of stakes some '
  'distance outside the first fence. A pile of cut stakes beside him.'),
P('e', 77, '41-wet-months.webp', 'Crusoe works indoors in his cave during the wet months.',
  'He has learned that being out in the rain is bad for him. In the wet months he stays inside and works hard to make the many things he needs.',
  [t('Plenty of work to do indoors.')],
  'After I had learned the ill consequences of being out in the rain, I prepared myself to be indoors as much as possible during the wet months. During this time I had much employment, for I needed a great many things that I could make only by hard labor and constant effort.',
  'Inside his rock cave lit by a small lamp, CRUSOE sits at a rough wooden table shaping a piece of wood with simple iron tools, while rain falls outside the cave mouth. '
  'No pots, jugs, cups, bowls or fireplace anywhere: only tools, wood and a few boxes.'),
P('e', 77, '42-brittle-twigs.webp', 'Twigs snap in Crusoe\'s hands as he tries to weave a basket.',
  'He tries to make a <b>basket</b>, but every twig he finds is too <b>brittle</b>. It snaps.',
  [t('Snap! These twigs break too easily.')],
  'I tried many ways to make myself a basket, but all the twigs I could get proved too brittle.',
  'Close view: CRUSOE\'s hands try to bend a twig into a basket weave and it snaps in two; broken twigs and a messy half-started basket '
  'lie on the table.', vocab=['brittle']),
P('e', '77-78', '43-basket-maker.webp', 'A memory: a boy watches a basket maker weave in an English town.',
  'When he was a boy, he loved to stand by the <b>basket maker</b> in his town and watch him work. Sometimes he even helped.',
  [t('I used to watch the basket maker.')],
  'When I was a boy, I used to delight in standing by the basket maker in my town and watching the manner in which he worked, sometimes lending a hand.',
  'A memory scene in warm faded sepia-and-gold tones: in an old English town street, a boy of about ten watches closely, smiling, as an older '
  'craftsman sits weaving a wicker basket from thin rods; finished baskets stacked beside him.'),
P('e', '78-79', '44-wicker-know-how.webp', 'Crusoe looks at the trees his stakes grew from, getting an idea.',
  'So he knows how to make <b>wicker</b> things. He only needs the right materials. Then he thinks: twigs from the trees his stakes grew from might be as tough as <b>willow</b>.',
  [t('Those twigs might be as tough as willow!')],
  'From this, I had full knowledge of the methods of making wicker ware. I wanted nothing but materials. Then it came into my mind that twigs from the tree from which my stakes grew might be as tough as willow.',
  'CRUSOE stands at the edge of his bower looking up at the leafy branches grown from his fence stakes, one hand on his chin, with a bright idea '
  'on his face. He is not cutting or bending anything yet.', vocab=['wicker']),
P('e', 79, '45-cuts-twigs.webp', 'Crusoe cuts bundles of twigs with a hatchet and sets them up to dry.',
  'He goes to his country house with a <b>hatchet</b>, cuts plenty of twigs and sets them up to dry.',
  [t('Plenty of twigs. Now let them dry.')],
  'I went to my country house with a hatchet and cut down plenty of them and set them up to dry.',
  'At the bower, CRUSOE cuts long thin twigs from the young trees with a small hatchet; bundles of twigs lean upright against the hedge to dry.'),
P('e', 79, '46-baskets.webp', 'Crusoe weaves plain, sturdy baskets inside his cave.',
  'When they are ready, he makes <b>baskets</b> in his cave. They are not handsome, but they do the job. After that, he always keeps some.',
  [t('Not pretty, but they work!')],
  'When they were fit, I took them in my cave, and during the next season I made baskets. I did not finish them handsomely, but I made them serve my purpose. Afterwards I took care never to be without them.',
  'Inside the cave, CRUSOE sits weaving a plain, slightly lopsided but sturdy basket from thin twigs; two more rough finished baskets sit beside him. '
  'Proud smile.', core=True),
P('e', 79, '47-needs-a-pot.webp', 'Crusoe looks at a few glass bottles but has no pot for cooking.',
  'Now he wants two more things. First, a <b>vessel</b> to hold liquids. He has some glass bottles, but no pot to boil things in or make broth.',
  [t('If only I had a pot for broth.')],
  'Having mastered this difficulty, I stirred myself to see how to supply two things. I had no vessels to hold anything that was liquid, except some glass bottles, but nothing such as a pot to boil things in or make broth.',
  'CRUSOE kneels by a small cooking fire outside his cave, looking at a few old glass bottles lined up beside him, with nothing to put over the fire. '
  'Thinking hard.', vocab=['vessels']),
P('e', 79, '48-pipe.webp', 'Crusoe holds a tobacco leaf and thinks about a pipe.',
  'Second, he wants a tobacco <b>pipe</b>. Making one seems impossible, but in the end he finds a solution for that too.',
  [t('A pipe seems impossible... or is it?')],
  'The second thing I wished to have was a tobacco pipe. It was impossible for me to make one, however, at last I found a solution for that, too.',
  'CRUSOE sits on a rock at sunset holding a large dried tobacco leaf, looking thoughtful, as if working out a puzzle. No pipe yet.'),
]

sections = {'a': 'Up the creek', 'b': 'The beautiful valley', 'c': 'Raisins, rain and kittens', 'd': 'Learning when to plant', 'e': 'Living hedges and baskets'}

V = {
 'brook': {'w': 'brook', 'd': 'A small stream of fresh water.'},
 'cassava': {'w': 'cassava', 'd': 'A plant with a root that people in hot places like this one make bread from.'},
 'sparingly': {'w': 'sparingly', 'd': 'In small amounts.'},
 'flourishing': {'w': 'flourishing', 'd': 'Growing very well, healthy and full of life.'},
 'vale': {'w': 'vale', 'd': 'A valley.'},
 'wholesome': {'w': 'wholesome', 'd': 'Good for your health.'},
 'wretches': {'w': 'wretches', 'd': 'Very unhappy or unlucky people.'},
 'bower': {'w': 'bower', 'd': 'A shady place to stay outdoors, often hidden by plants. The Teacher\'s Guide says: an outdoor retreat, often hidden by vegetation.', 'src': "Teacher's Guide, Vocabulary List 2"},
 'astonishment': {'w': 'astonishment', 'd': 'Very great surprise.'},
 'pestered': {'w': 'pestered', 'd': 'Bothered again and again.'},
 'anniversary': {'w': 'anniversary', 'd': 'The same date, one year (or more) after something happened.'},
 'remarkable': {'w': 'remarkable', 'd': 'Important or unusual enough to be noticed.'},
 'sow': {'w': 'sow', 'd': 'to plant seeds', 'src': "Teacher's Guide, Vocabulary List 2"},
 'stakes': {'w': 'stakes', 'd': 'Strong pointed sticks pushed into the ground, for example to make a fence.'},
 'pruned': {'w': 'pruned', 'd': 'Cut off some branches so a plant grows the way you want.'},
 'brittle': {'w': 'brittle', 'd': 'Hard but easy to break or snap.'},
 'wicker': {'w': 'wicker', 'd': 'Thin, bendy twigs woven together to make things like baskets.'},
 'vessels': {'w': 'vessels', 'd': 'Containers for holding liquids, like pots, jugs or bottles.'},
}
cards = ['bower', 'sow', 'vale', 'flourishing', 'wholesome', 'sparingly', 'astonishment', 'remarkable', 'stakes', 'pruned', 'brittle', 'wicker']

def Q(id, sec, q, o, a, why, ev):
    d = dict(id=id, q=q, o=o, a=a, why=why, src='Practice', evidence=ev)
    if sec: d['sec'] = sec
    return d
mc = [
 Q('mc-1', 'a', 'Once his home was safe, what did Crusoe want to do?',
   ['Make a complete search of the island', 'Build a boat and sail away', 'Plant a big field of corn', 'Find a better cave to live in'], 0,
   'He had a desire to make a complete search of the island to see what else he might find (p. 70).',
   'Having made my dwelling perfectly safe, I had a desire to make a complete search of the island to see what else I might find.'),
 Q('mc-2', None, 'What did Crusoe find growing on the rising parts of the meadows?',
   ['Tobacco, green and growing on very great stalks', 'Corn with yellow ears', 'Cotton bushes', 'Pumpkins'], 0,
   'On the rising parts of the meadows he found a great deal of tobacco (p. 71).',
   'On the rising parts of them I found a great deal of tobacco, green and growing to a very great stalk.'),
 Q('mc-3', 'a', 'Why did Crusoe eat only a few grapes at first?',
   ['He remembered that eating grapes killed men by throwing them into fevers', 'He did not like the taste', 'The grapes were still green', 'He wanted to save them all to sell'], 0,
   'He ate sparingly because he remembered that grapes had thrown some men into fevers that killed them (p. 71).',
   'I was exceedingly glad, but ate sparingly, remembering that eating grapes killed several of our men when they were slaves in Barbary by throwing them into fevers.'),
 Q('mc-4', None, 'What was the excellent use Crusoe found for the grapes?',
   ['Dry them in the sun as raisins', 'Make them into grape juice', 'Feed them to his goats', 'Plant their seeds'], 0,
   'He dried them in the sun as raisins to keep for when there were no grapes (pp. 71-72).',
   'I found that an excellent use for these grapes was to dry them in the sun as raisins and keep them for when no grapes were to be had.'),
 Q('mc-5', 'b', 'Where did Crusoe sleep on his first night away from home?',
   ['Up in a tree', 'In a cave by the sea', 'Inside his bower', 'On the sand of the beach'], 0,
   'He got up in a tree, where he slept well (p. 72).',
   'I got up in a tree, where I slept well, and the next morning went on with my discovery, traveling another four miles up the valley.'),
 Q('mc-6', None, 'What did Crusoe say the valley looked like?',
   ['a planted garden', 'a thick forest', 'a grassy meadow', 'a wild jungle'], 0,
   'The country was so fresh, so green, so flourishing, that it looked like a planted garden (p. 72).',
   'The country appeared so fresh, so green, so flourishing, that it looked like a planted garden.'),
 Q('mc-7', None, 'Which fruit\'s juice did Crusoe mix with water to make a cool, refreshing drink?',
   ['Limes', 'Lemons', 'Grapes', 'Oranges'], 0,
   'The limes were pleasant and wholesome, and their juice mixed with water was very cool and refreshing (p. 72).',
   'The limes I gathered were not only pleasant to eat, but wholesome, and their juice mixed with water was very cool and refreshing.'),
 Q('mc-8', 'b', 'What happened to the grapes Crusoe carried home?',
   ['The grapes spoiled before he got there', 'He ate them all on the way', 'Birds stole them from his bag', 'They turned into raisins'], 0,
   'His whole journey took three days, and the grapes he carried spoiled before he got home (p. 74).',
   'Before I got there, having spent three days on this journey, the grapes spoiled.'),
 Q('mc-9', None, 'When Crusoe went back with two bags, what had happened to his heap of grapes?',
   ['They were spread about, walked on to pieces and many eaten', 'They had dried into raisins', 'They were still in a neat heap', 'They had been washed away by the rain'], 0,
   'His grapes were all spread about, walked on to pieces and many eaten (p. 74).',
   'I was surprised when I came to my heap of grapes to find them all spread about, walked on to pieces and many eaten.'),
 Q('mc-10', 'b', 'Why did Crusoe decide to keep his home by the sea?',
   ['At the seaside something might happen to his advantage', 'The valley was too cold', 'He was afraid of the wild creatures', 'His cats would not move'], 0,
   'He saw that at the seaside something might happen to help him: other people might come (p. 74).',
   'But when I came to study it closer, I saw that at the seaside something might happen to my advantage.'),
 Q('mc-11', None, 'What did Crusoe build in the valley?',
   ['A bower with a strong fence like a double hedge', 'A second cave dug into a hill', 'A tent made from a sail', 'A hut on wooden poles'], 0,
   'He built a bower there, surrounded by a strong fence like a double hedge (p. 75).',
   'I built a bower there, surrounded by a strong fence, like a double hedge filled with brushwood, and stayed two or three nights at a time, always going in it over a ladder.'),
 Q('mc-12', None, 'How many bunches of raisins did Crusoe have?',
   ['More than 200 bunches', 'About a dozen bunches', 'Just one bunch', 'Exactly fifty bunches'], 0,
   'He had more than 200 bunches, the best part of his winter food (p. 75).',
   'I had more than 200 bunches of them, and they were the best part of my winter food.'),
 Q('mc-13', 'c', 'What astonished Crusoe at the end of August?',
   ['His lost cat came home with three kittens', 'A ship sailed past the island', 'His raisins were stolen', 'A parrot spoke to him'], 0,
   'The cat he thought was dead came home with three kittens (p. 75).',
   'To my astonishment, she came home at the end of August with three kittens.'),
 Q('mc-14', None, 'How did Crusoe find out he had been on the island for 365 days?',
   ['He counted up the notches on his post', 'He read it in his journal', 'He counted the raisins', 'He looked at the moon'], 0,
   'He counted up the notches on his post (p. 76).',
   'I counted up the notches on my post and found I have been here 365 days.'),
 Q('mc-15', 'c', 'Why did Crusoe write down only the most remarkable events?',
   ['His ink began to fail him', 'He was too busy to write', 'He lost his pen', 'He did not like writing'], 0,
   'His ink began to fail, so he used it only for the most remarkable events (p. 76).',
   'A little after this my ink began to fail me, and so I used it only to write down the most remarkable events.'),
 Q('mc-16', 'd', 'What happened to the grain Crusoe sowed after the rains?',
   ['Not one grain came up until the wet season came again', 'It grew tall in one week', 'Birds ate all of it', 'It turned into rice and barley right away'], 0,
   'Not one grain came up until the wet season came again (p. 76).',
   'It was great comfort to me that I did so, for not one grain of what I sowed this time ever came up at all until the wet season came again, and then it grew as if it had just been sown.'),
 Q('mc-17', 'd', 'What smart thing did Crusoe do while he was sowing?',
   ['He saved a handful of each kind of grain', 'He sowed it all in one day', 'He planted it in the valley instead', 'He planted it by the brook'], 0,
   'It occurred to him not to sow it all at first, so he saved a handful of each (p. 76).',
   'Accordingly, I dug up a piece of ground, but as I was sowing, it casually occurred to me not to sow it all at first, so I saved a handful of each.'),
 Q('mc-18', 'e', 'What had happened to the stakes of the hedge at his bower?',
   ['They were all shot out with long branches', 'They had rotted away', 'Wild creatures had knocked them down', 'Someone had pulled them out'], 0,
   'The stakes had shot out long branches: young trees were growing (p. 77).',
   'The hedge I had made was not only firm, but the stakes, which I had cut from trees nearby, were all shot out with long branches.'),
 Q('mc-19', 'e', 'Why could Crusoe not make a basket at first?',
   ['All the twigs he could get proved too brittle', 'He did not know how to weave', 'He had no knife', 'It rained too much'], 0,
   'All the twigs he could get proved too brittle (p. 77).',
   'I tried many ways to make myself a basket, but all the twigs I could get proved too brittle.'),
 Q('mc-20', None, 'How did Crusoe know how to make wicker baskets?',
   ['As a boy he watched the basket maker in his town', 'He read about it in a book from the ship', 'A sailor taught him on the ship', 'He made it up himself'], 0,
   'As a boy he used to delight in standing by the basket maker in his town and watching him work (pp. 77-78).',
   'When I was a boy, I used to delight in standing by the basket maker in my town and watching the manner in which he worked, sometimes lending a hand.'),
 Q('mc-21', None, 'What was the second thing Crusoe wished to have at the end of the chapter?',
   ['A tobacco pipe', 'A second cat', 'A boat', 'A new hat'], 0,
   'The second thing he wished to have was a tobacco pipe (p. 79).',
   'The second thing I wished to have was a tobacco pipe.'),
]
def F(id, sec, stmt, val, why, ev):
    m = {'id': id, 'evidence': ev}
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf = [
 F('tf-1', None, 'Crusoe found tobacco growing near the brook.', True, 'Fact. He found a great deal of tobacco on the rising parts of the meadows (p. 71).',
   'On the rising parts of them I found a great deal of tobacco, green and growing to a very great stalk.'),
 F('tf-2', 'a', 'Crusoe found the cassava root he was looking for.', False, 'Fib. He searched for the cassava root but could find none (p. 71).',
   'I searched for the cassava root, which the Indians in this climate make their bread out of, but could find none.'),
 F('tf-3', None, 'In the valley, Crusoe felt he was king of all this country.', True, 'Fact. He thought that this was all his own, that he was king of all this country (p. 72).',
   'To think that this was all my own, that I was king of all this country.'),
 F('tf-4', 'b', 'Crusoe moved his home to the valley.', False, 'Fib. He decided not to move, and built a bower in the valley instead (p. 75).',
   'Therefore, I decided not to move.'),
 F('tf-5', 'c', 'Crusoe\'s lost cat came home with five kittens.', False, 'Fib. She came home with three kittens (p. 75).',
   'To my astonishment, she came home at the end of August with three kittens.'),
 F('tf-6', None, 'By September 30, Crusoe had been on the island for 365 days.', True, 'Fact. He counted the notches on his post and found he had been there 365 days (p. 76).',
   'September 30 I now come to the unhappy anniversary of my landing. I counted up the notches on my post and found I have been here 365 days.'),
 F('tf-7', 'e', 'Crusoe\'s first baskets were very handsome.', False, 'Fib. He did not finish them handsomely, but they served his purpose (p. 79).',
   'I did not finish them handsomely, but I made them serve my purpose.'),
 F('tf-8', None, 'The stakes Crusoe cut for his fence grew into young trees.', True, 'Fact. He was surprised and very pleased to see young trees growing (p. 77).',
   'I was surprised and very pleased to see young trees growing.'),
 F('tf-9', 'd', 'Crusoe learned exactly when the proper time to sow was.', True, 'Fact. By this experiment he knew exactly when the proper time to sow was (pp. 76-77).',
   'By this experiment I became the master of my business and knew exactly when the proper time to sow was.'),
]

order = {'title': 'Put it in order', 'prompt': 'Tap Crusoe\'s adventures in the order they happened.', 'steps': [
 {'id': 'o1', 'text': 'He walks up the creek and finds fresh water.', 'evidence': 'On the 15th of July, I went up the creek where I had first brought my rafts ashore.'},
 {'id': 'o2', 'text': 'He goes farther and finds melons and grapes.', 'after': 'o1', 'evidence': 'The next day I went the same way, only somewhat farther.'},
 {'id': 'o3', 'text': 'He spends his first night away from home, sleeping in a tree.', 'after': 'o2', 'evidence': 'I spent all that evening there and did not go home, which was the first night I had ever done so.'},
 {'id': 'o4', 'text': 'He finds the green valley and feels like its king.', 'after': 'o3', 'evidence': 'I got up in a tree, where I slept well, and the next morning went on with my discovery, traveling another four miles up the valley.'},
 {'id': 'o5', 'text': 'The grapes he carries home spoil.', 'after': 'o4', 'evidence': 'Before I got there, having spent three days on this journey, the grapes spoiled.'},
 {'id': 'o6', 'text': 'He goes back with two small bags and finds his heap of grapes trampled.', 'after': 'o5', 'evidence': 'The next day I went back with two small bags.'},
]}
cause = [
 {'id': 'c1', 'cause': 'The fruits were very ripe.', 'effect': 'They were easily bruised and good for nothing.', 'evidence': 'The ripeness of the fruits made them easily bruised, and they were good for nothing.'},
 {'id': 'c2', 'cause': 'A sack would crush the grapes by their own weight.', 'effect': 'He hung the grapes in the branches to dry in the sun.', 'evidence': 'Since there was no way to carry the grapes in a sack without them being crushed by their own weight, I hung them in the branches of the trees to dry in the sun.'},
 {'id': 'c3', 'cause': 'His ink began to fail him.', 'effect': 'He wrote down only the most remarkable events.', 'evidence': 'A little after this my ink began to fail me, and so I used it only to write down the most remarkable events.'},
 {'id': 'c4', 'cause': 'The stakes at his bower grew into trees and shade.', 'effect': 'He made a hedge around the wall of his first dwelling too.', 'evidence': 'In three years, they covered a circle 25 yards in diameter in complete shade. This made me resolve to cut more stakes and make a hedge around the wall of my first dwelling.'},
]

deep = [
 {'id': 'deep-why', 'level': 'why', 'q': 'Why did Crusoe hang his grapes in the trees instead of carrying them home in a sack?',
  'premises': [{'text': 'The ripe grapes he carried home spoiled on the way (p. 74).', 'pg': 74},
               {'text': 'A sack would crush the grapes by their own weight (p. 74).', 'pg': 74}],
  'starter': 'Crusoe hung his grapes in the trees because...',
  'look': [{'point': 'A sack would crush the ripe grapes under their own weight.', 'pg': 74}, {'point': 'In the trees they could dry in the sun.', 'pg': 74},
           {'point': 'The dried raisins became the best part of his winter food.', 'pg': 75}],
  'talk': 'Can you think of a time you had to change your plan after it went wrong the first time?'},
 {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare Crusoe\'s country house in the valley with his seacoast house.',
  'premises': [{'text': 'The valley was fresh, green and flourishing, with fruit trees, and safe from storms (pp. 72-74).', 'pg': '72-74'},
               {'text': 'At the seaside, something might happen to his advantage (p. 74).', 'pg': 74}],
  'starter': 'The country house is... but the seacoast house is...',
  'look': [{'point': 'The valley has fruit and is safe from storms.', 'pg': 74}, {'point': 'By the sea, other people might come, the way he did.', 'pg': 74},
           {'point': 'The bower is a place for two or three nights; the seacoast house is his main home.', 'pg': 75}],
  'talk': 'If you had a country house and a seacoast house, which would you like better? Why?'},
 {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if Crusoe had sown ALL of his barley and rice the first time?',
  'premises': [{'text': 'He had only a few grains of barley and rice (p. 76).', 'pg': 76},
               {'text': 'Not one grain he sowed came up until the wet season came again (p. 76).', 'pg': 76}],
  'starter': 'If Crusoe had sown all of his grain, then...',
  'look': [{'point': 'He would have had no seed left over in reserve.', 'pg': 76}, {'point': 'The seed in the ground could still come up when the wet season came again, but he would have had to wait and hope.', 'pg': 76},
           {'point': 'Saving a handful was a small choice that made him feel safer ("great comfort").', 'pg': 76}],
  'talk': 'Why is it smart to "save a handful" when you try something new?'},
 {'id': 'deep-judge', 'level': 'judge', 'q': 'Crusoe calls himself "king of all this country." Is that a good way to describe a man living alone on an island? Use two facts from the book.',
  'premises': [{'text': 'He thought the valley was all his own, and that he was king of all this country (p. 72).', 'pg': 72},
               {'text': 'On the anniversary of his landing he prayed to God to have mercy on him (p. 76).', 'pg': 76}],
  'starter': 'I think "king" is / is not a good word, because...',
  'look': [{'point': 'You said whether "king" is a good word, yes or no.', 'pg': 72}, {'point': 'You used one fact, such as his feeling that he was "king of all this country."', 'pg': 72},
           {'point': 'You used a second fact, such as the "unhappy anniversary" of his landing.', 'pg': 76}, {'point': 'You explained how your two facts support what you think. Either side can be a good answer.', 'pg': '70-79'}],
  'talk': 'Would you rather be "king" of an island alone, or live with other people? Why?'},
]

# ---- reading extras ----
fill = {'title': 'Fill in the blanks', 'intro': 'Tap a word in the word bank, then tap the blank where it belongs. You can also tap the blank first. Choose one word for each blank; some words will not be used.',
 'banks': [
  {'id': 'book', 'title': 'Sentences from the book', 'note': 'Find the missing word: these are Crusoe\'s own words from Chapter 7, and each blank needs the word the book uses.', 'extra': ['ladder'], 'items': [
    {'id': 'fill-l2e3-8', 'tg': 'List 2, Exercise 3, item 8', 'src': 'book', 'pg': 75, 'a': ['bower'],
     's': 'I built a ___ there, surrounded by a strong fence, like a double hedge filled with brushwood, and stayed two or three nights at a time, always going in it over a ladder.'},
    {'id': 'fill-l2e3-9', 'tg': 'List 2, Exercise 3, item 9', 'src': 'book', 'pg': 76, 'a': ['sow'], 's': 'I thought it proper to ___ after the rains.'},
    {'id': 'fill-b-vale', 'src': 'book', 'pg': 72, 'a': ['vale'], 's': 'I went down into this delicious ___, looking on it with a secret kind of pleasure.'},
    {'id': 'fill-b-wholesome', 'src': 'book', 'pg': 72, 'a': ['wholesome'], 's': 'The limes I gathered were not only pleasant to eat, but ___, and their juice mixed with water was very cool and refreshing.'},
    {'id': 'fill-b-sparingly', 'src': 'book', 'pg': 71, 'a': ['sparingly'], 's': 'I was exceedingly glad, but ate ___, remembering that eating grapes killed several of our men when they were slaves in Barbary by throwing them into fevers.'},
    {'id': 'fill-b-brittle', 'src': 'book', 'pg': 77, 'a': ['brittle'], 's': 'I tried many ways to make myself a basket, but all the twigs I could get proved too ___.'},
    {'id': 'fill-b-pruned', 'src': 'book', 'pg': 77, 'a': ['pruned'], 's': 'I ___ them and led them to grow as I liked.'},
    {'id': 'fill-b-remarkable', 'src': 'book', 'pg': 76, 'a': ['remarkable'], 's': 'A little after this my ink began to fail me, and so I used it only to write down the most ___ events.'},
  ]},
  {'id': 'today', 'title': 'Use the words today', 'note': 'Two sentences from the Teacher\'s Guide about life today. Which word fits?', 'extra': ['brittle', 'wholesome'], 'items': [
    {'id': 'fill-l2e2-10', 'tg': 'List 2, Exercise 2, item 10', 'src': 'tg', 'tgpg': 74, 'pg': 75, 'a': ['bower'], 's': 'On hot summer afternoons, Maggie liked to take a soda and a book to the ___ she created in the woods.'},
    {'id': 'fill-l2e2-14', 'tg': 'List 2, Exercise 2, item 14', 'src': 'tg', 'tgpg': 75, 'pg': 76, 'a': ['sow'], 's': 'It\'s important to water seeds regularly after you ___ them so that they will sprout.'},
  ]},
 ]}

WEST = 'The Teacher\'s Guide calls the valley the "western side." In the book, it is the valley Crusoe found where the land slopes down to the west (p. 72).'
def QQ(id, tgq, q, model, look, core=False, src='tg'):
    d = dict(id=id, tgq=tgq, q=q, model=model, modelSrc=src, look=[dict(point=p, pg=g) for p, g in look])
    if 'western' in q: d['note'] = WEST
    if core: d['core'] = True
    return d
qa = {'title': 'Answer in your own words', 'items': [
 QQ('qa-2', 2, 'How is the western side of the island different from the side where Crusoe lives?',
    'He describes it as a kind of paradise: "so fresh, so green, so flourishing" that it "looked like a planted garden." He calls it a "delicious vale" and feels pleasure to think that he is "king" of all this. On the way there he finds melons and grapes in the woods, and in the valley there are cocoa, orange, lemon and lime trees. His home is by the seaside, where something might happen to his advantage.',
    [('You said how the two places are different: the valley and his home by the sea', '72-74'), ('The valley is fresh, green and flourishing, like a planted garden', 72), ('The valley has fruit trees and is safe from storms', '72-74')], core=True),
 QQ('qa-4', 4, 'Why does Crusoe decide not to move his home to the western side of the island?',
    'By the sea, something might happen to his advantage: the ill fate that brought him there might bring other people too, perhaps in another shipwreck. The valley is in the middle of the island, shut in by hills and woods, so it would be unlikely that anything might happen for him there.',
    [('At the seaside something might happen to his advantage', 74), ('Other people might come, the way he did', 74), ('In the hills and woods nothing would be likely to happen for him', 75)], core=True),
 QQ('qa-6', 6, 'How does Crusoe use trees to improve the defense of both his houses?',
    'He noticed that the stakes of the fence at his bower had taken root and grown long branches. So he cut more stakes and made a hedge around his first home too. The young trees grew into a fine cover and later served for a defense.',
    [('The stakes at the bower grew into young trees', 77), ('He planted a hedge of stakes around his first home', 77), ('The trees became a fine cover and a defense', 77)], core=True),
 QQ('qa-7', 7, 'How is Crusoe finally able to make a basket?',
    'He already knew how, from watching the basket maker in his town when he was a boy, but the twigs he found were too brittle. Then he thought that twigs from the trees his stakes grew from might be as tough as willow. He cut plenty of them at his country house, dried them, and made baskets. They were not handsome, but they served his purpose.',
    [('He watched a basket maker as a boy', '77-78'), ('The first twigs were too brittle', 77), ('Twigs from the trees his stakes grew from worked', 79)], core=True),
 QQ('qa-1', 1, 'What does Crusoe decide to do with the grapes he finds?',
    'He decides to dry them so he will have raisins in the seasons when there are no grapes to be had.',
    [('He dries them in the sun', '71-72'), ('Raisins keep for when there are no grapes', 72)]),
 QQ('qa-3', 3, 'What happens to the fruit that he tries to bring back from the western side?',
    'The grapes spoil because they are so ripe and therefore easily bruised.',
    [('The grapes he carried spoiled before he got home', 74), ('They were so ripe that they bruised easily', 74)]),
 QQ('qa-5', 5, 'What compromise does he come up with that enables him to enjoy the western valley as well?',
    'He keeps his main home by the sea, but he builds a bower with a strong fence in the valley, where he can spend the night safely whenever he visits what he now calls his "country house."',
    [('He keeps his main home by the sea', 75), ('He builds a bower with a strong fence in the valley', 75), ('He stays there two or three nights at a time', 75)]),
 QQ('qa-8', 8, 'Choose one sentence from this chapter that tells how Crusoe is feeling at this point in his "captivity." Explain your choice.',
    'Answers will vary. For example: "I went down into this delicious vale, looking on it with a secret kind of pleasure." This shows Crusoe is feeling glad and pleased, because he thinks of the valley as all his own. Another choice: "I now come to the unhappy anniversary of my landing." This shows he is sad to have been alone on the island for a whole year.',
    [('You found one sentence in the chapter', '70-79'), ('You said what feeling it shows (glad, pleased, unhappy, surprised...)', '70-79'), ('You explained how the sentence shows that feeling', '70-79')], src='sample'),
]}

data = {
 'meta': {'standard': 2, 'pages': '70 to 79'},
 'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
 'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 7?', 'items': mc},
 'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Is it a fact or a fib? Decide, and the book will tell you.', 'items': tf},
 'order': order, 'cause': cause, 'deep': deep, 'fill': fill, 'qa': qa,
 'badge': {'name': 'Island Explorer'},
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
with open(os.path.join(HERE, 'scenes.tsv'), 'w', encoding='utf-8') as f:
    for k, s in SCENES: f.write(f'{k}\t{s}\n')
print(f'wrote {OUT}: {len(panels)} panels, {len(mc)} quiz, {len(tf)} fact-or-fib, {sum(len(b["items"]) for b in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; scenes.tsv {len(SCENES)}')
