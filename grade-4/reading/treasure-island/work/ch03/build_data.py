#!/usr/bin/env python3
"""Build Chapter 3 from this lane's verified Reader and unmodified guide keys."""
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch03-black-spot'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. '
        'No animals, vessels, buildings, village, town or distant houses unless this scene names them. '
        'One continuous full-bleed illustration, painted to all four edges. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, inset, margin or blank band. '
        'Every face and main action stay below the upper 30 percent, with the same quiet setting continuing above. '
        'No blood, exposed injury, medical procedure or supernatural figure.')
sections = {
    'a': 'The captain asks for rum',
    'b': 'A warning about the black spot',
    'c': 'A house of mourning',
    'd': 'A stranger at the door',
    'e': 'The message and its cost',
}
warning = ('“Jim,” he said, at length, “you saw Black Dog? He’s a bad ‘un, but there’s worse that put him on. '
           'Now, if I can’t get away and they tip me the black spot, it’s my old sea chest they’re after.')
help_order = ('You get on a horse and go to that doctor and tell him to pipe all hands – magistrates and such – '
              'to the ‘Admiral Benbow’ – all Flint’s crew that’s left.')
conditions = ('But you won’t tell unless they get the black spot on me, or you see Black Dog again, '
              'or a seafaring man with one leg, Jim – him above all.')
promise = '“That’s a summons, mate. Keep your weather-eye open, Jim, and I’ll share with you equals, upon my honor.”'
grief = ('I ran to him at once, but haste was in vain. The captain was dead. As soon as I saw that he was dead, '
         'I burst into tears. It was the second death I had known, and the sorrow of the first was still fresh in my heart.')

# sec, printed page, filename stem, caption, verbatim Reader, scene, bubble speaker, bubble, alt
rows = [
('a', 16, 'cooling-drinks',
 'At noon, Jim brings the sick captain cooling drinks and medicines.',
 'About noon I brought the captain some cooling drinks and medicines. He was lying very much as we had left him.',
 '{JIM} stands beside a bed inside an upstairs room of {ADMIRAL_BENBOW}, bringing a simple cup and an unlabelled small medicine bottle to reclining {BILLY_BONES}. Only these two people; no modern equipment.',
 'Jim', 'I brought his drinks and medicines.', 'Jim brings drinks and medicine to the captain’s bedside.'),
('a', 16, 'plea-for-rum',
 'The captain says he feels low and deserted. He asks Jim for a noggin, or small drink, of rum.',
 '“Jim,” he said, “you know I’ve been good to you. I’m pretty low, and deserted by all. You’ll bring me one noggin of rum, won’t you?”',
 '{BILLY_BONES} lies propped in bed at {ADMIRAL_BENBOW}, pleading with {JIM}, who stands beside him listening. The captain has no drink yet. Exactly these two people.',
 'The captain', 'Bring me one small drink of rum.', 'The captain asks Jim for rum while lying in bed.'),
('a', 17, 'trembling-fingers',
 'The captain asks Jim to look at his trembling fingers. He claims he will become very disturbed without rum.',
 'Look how my fingers tremble,” he pleaded. “I can’t keep ‘em still. If I don’t have rum, I’ll have the horrors. If I get the horrors, I’ll raise Cain.',
 'Close view of the trembling hands and worn blue cuffs of {BILLY_BONES} held above his bed blanket at {ADMIRAL_BENBOW}. Only hands and cuffs in view; no face, drink, imagined figures or written marks.',
 'The captain', 'Look how my fingers tremble.', 'The captain holds out his trembling hands.'),
('a', 17, 'quiet-for-father',
 'Jim worries that the captain’s excitement will disturb his father, who needs quiet.',
 'He was growing more excited, and this alarmed me for my father, who needed quiet. Besides, I was assured by the doctor’s words, now quoted to me.',
 'Close portrait of {JIM} looking worried beside the captain’s bed in {ADMIRAL_BENBOW}. Only Jim appears; the captain and Jim’s ill father remain outside the crop. Plain quiet plaster wall above his face.',
 'Jim', 'Father needs quiet.', 'Jim looks worried as he thinks of his father.'),
('a', 17, 'one-glass-only',
 'Jim agrees to bring one glass only. The captain seizes it and drinks it greedily.',
 '“I’ll get you one glass, and no more.” When I brought it, he seized it greedily, and drank it out.',
 '{BILLY_BONES} reclines in bed at {ADMIRAL_BENBOW}, holding one plain glass after taking it from {JIM}. Jim stands beside the bed. Exactly two people, no bottles or extra glasses.',
 'Jim', 'One glass, and no more.', 'The captain takes the single glass Jim has brought.'),
('a', 17, 'a-week-in-bed',
 'Jim says the doctor ordered at least a week in bed. The captain fears the black spot will reach him first.',
 '“A week at least,” said I. “Thunder!” he cried. “A week! I can’t do that – they’d have the black spot on me by then. The lubbers couldn’t keep what they got, and want mine.”',
 '{BILLY_BONES} looks alarmed from his bed at {ADMIRAL_BENBOW} while {JIM} stands beside it explaining the doctor’s order. Exactly two people. No visitors, paper, treasure or imaginary black spot.',
 'Jim', 'The doctor said at least a week.', 'Jim gives the doctor’s instruction, and the captain looks alarmed.'),
('a', '17-18', 'too-weak-to-rise',
 'The captain struggles up, gripping Jim’s shoulder. Then he falls back on the bed.',
 'As he was speaking, he rose with great difficulty, holding my shoulder with a grip that almost made me cry out. “That doctor’s done me,” he murmured. “My ears is singing.” And he fell back on the bed.',
 '{BILLY_BONES} has just sunk back against his bed pillows at {ADMIRAL_BENBOW}. {JIM} stands close, rubbing his own shoulder after the captain’s tight grip. Exactly two people; show the aftermath, no painful contact.',
 'Jim', 'He could not stay on his feet.', 'The captain sinks back into bed while Jim stands beside him.'),
('b', 18, 'worse-than-black-dog',
 'The captain warns Jim that Black Dog has worse men behind him. This is the captain’s warning.',
 '“Jim,” he said, at length, “you saw Black Dog? He’s a bad ‘un, but there’s worse that put him on.',
 '{BILLY_BONES} lies in bed at {ADMIRAL_BENBOW} speaking urgently to {JIM}. Jim leans forward to listen. Exactly these two people; no Black Dog, other pirates or imagined scene.',
 'The captain', 'There are worse men behind Black Dog.', 'The captain gives Jim an urgent warning.'),
('b', 18, 'sea-chest-target',
 'He says the men want his old sea chest if they deliver the black spot.', warning,
 '{BILLY_BONES} reclines in his room at {ADMIRAL_BENBOW}, looking toward one firmly closed wooden sea chest at the foot of the bed. Only the captain appears. The chest remains shut; no contents, maps or money visible.',
 'The captain', 'They are after my old sea chest.', 'The captain looks toward his closed sea chest.'),
('b', 18, 'when-to-seek-help',
 'If the warning signs appear, Jim must tell the doctor. The captain names the black spot and two feared visitors.',
 help_order + ' I was Flint’s first mate, and I’m the only one knows the place. He gave it to me at Savannah, when he lay dying, like as if I was to now. ' + conditions,
 '{BILLY_BONES} reclines in bed at {ADMIRAL_BENBOW}, giving {JIM} careful instructions. Jim listens closely. Only these two people. No horse, doctor, magistrate, visitor, map or chest contents: the instructions have not been carried out.',
 'The captain', 'If those signs come, go to the doctor.', 'The captain tells Jim when to seek the doctor’s help.'),
('b', 18, 'flints-first-mate',
 'The captain says he was Flint’s first mate, or second in command. He claims that only he knows the place.',
 'I was Flint’s first mate, and I’m the only one knows the place.',
 'Close view of {BILLY_BONES} speaking gravely from his bed at {ADMIRAL_BENBOW}. Only the captain appears. No flashback, ship, Flint, island, map or treasure.',
 'The captain', 'I was Flint’s first mate.', 'The captain speaks about his past with Flint.'),
('b', 18, 'savannah-secret',
 'He says Flint gave something to him while dying at Savannah. The captain leaves it unnamed.',
 'He gave it to me at Savannah, when he lay dying, like as if I was to now.',
 '{BILLY_BONES} rests wearily in bed at {ADMIRAL_BENBOW} and speaks to attentive {JIM}. Exactly these two people. Keep his account as conversation; do not depict Savannah, Flint, a death scene or the unnamed object.',
 'Jim', 'He spoke of Flint at Savannah.', 'Jim listens while the captain describes an unnamed gift.'),
('b', 18, 'summons-and-promise',
 'A summons calls someone to appear. The captain calls the black spot a summons and promises Jim an equal share.',
 '“But what is the black spot, captain?” I asked. ' + promise,
 '{JIM} asks a question beside the bed of {BILLY_BONES} in {ADMIRAL_BENBOW}. The captain answers quietly. Exactly two people; no object changes hands, no paper or coins.',
 'The captain', 'It is a summons. I will share equally.', 'Jim asks about the black spot, and the captain answers.'),
('b', 18, 'heavy-sleep',
 'The captain’s voice grows weak. Soon he falls into a heavy sleep.',
 'His voice grew weaker, and soon he fell into a heavy sleep.',
 '{BILLY_BONES} lies asleep in bed in an upstairs room of {ADMIRAL_BENBOW}, fully covered below the chest. Only the captain appears. Ordinary sleep, no spirits, dream figures or medical equipment.',
 'Jim', 'Soon he was deeply asleep.', 'The captain sleeps heavily after speaking to Jim.'),
('c', 18, 'father-dies',
 'That evening, Jim’s father dies suddenly. Jim’s grief pushes the captain’s story aside.',
 'Probably I should have told the whole story to the doctor, but my poor father died quite suddenly that evening, which put aside all other matters.',
 'A quiet close portrait of grieving {JIM} alone inside {ADMIRAL_BENBOW} in evening light. His lowered eyes show grief. No body, coffin, deathbed, invented funeral object or other people.',
 'Jim', 'That evening, my father died.', 'Jim grieves in the inn after his father’s death.'),
('c', '18-19', 'busy-with-grief',
 'Neighbors visit, a funeral needs arranging, and the inn still needs work. Jim has little time to think of the captain.',
 'Our distress, the visits of the neighbors, the arranging of the funeral, and all the work of the inn kept me so busy that I had scarcely time to think of the captain.',
 '{JIM} stands wearily beside a simple table in {ADMIRAL_BENBOW}, occupied with the inn’s ordinary work while grieving. Only Jim appears; no staged funeral, coffin, paperwork or extra visitors.',
 'Jim', 'There was so much to do.', 'Jim looks weary as the inn’s work continues.'),
('c', 19, 'downstairs-again',
 'Next morning, the captain gets downstairs. He eats little and drinks more rum than usual.',
 'He got downstairs next morning and had his meals, though he ate little, and had more than his usual supply of rum. He helped himself, and no one dared to cross him.',
 '{BILLY_BONES} sits alone at a table in {ADMIRAL_BENBOW}, with a small barely touched plain meal and one drinking glass. He looks weak and stubborn. No festive gathering or other people.',
 'Jim', 'He ate little and took more rum.', 'The captain sits downstairs with a barely touched meal.'),
('c', 19, 'song-before-funeral',
 'The night before the funeral, the drunken captain sings. His song shocks the grieving household.',
 'On the night before the funeral he was drunk, and it was shocking in that house of mourning to hear him singing away at his ugly old sea song. But, weak as he was, we were all in the fear of death for him.',
 '{BILLY_BONES} sits at a table singing inside {ADMIRAL_BENBOW} at night. {JIM} watches sadly from the parlor doorway. Exactly these two people. No funeral, coffin, dancing, musical symbols or cheerful celebration.',
 'Jim', 'His singing hurt in our house of mourning.', 'Jim hears the captain singing during the family’s grief.'),
('c', 19, 'climbing-the-stairs',
 'The weak captain holds the walls as he climbs the stairs. He breathes hard, and his temper grows worse.',
 'He clambered up and down stairs, holding on to the walls, and breathing hard like a man on a steep mountain. His temper was worse than ever.',
 '{BILLY_BONES} alone struggles partway up a simple timber stair inside {ADMIRAL_BENBOW}, supporting himself against the plaster wall. His breathless effort is clear; both legs present, no cane, crutch or mountain scene.',
 'Jim', 'He had to hold on to the walls.', 'The captain leans against the wall while climbing the stairs.'),
('c', 19, 'cutlass-on-table',
 'When drunk, the captain draws his cutlass and puts it on the table. A cutlass is a short, broad sword.',
 'When he was drunk he drew his cutlass and lay it on the table.',
 'A close object view of one plain eighteenth-century cutlass lying flat on a wooden table inside {ADMIRAL_BENBOW}. Only the blue cuff and withdrawn hand of {BILLY_BONES} enter the crop. No body, other weapon or blade contact.',
 'Jim', 'He laid his cutlass on the table.', 'The captain’s cutlass lies flat on the inn table.'),
('c', 19, 'day-after-funeral',
 'The day after the funeral, Jim stands at the door thinking sadly about his father. A blind man approaches.',
 'The day after the funeral, I was standing at the door full of sad thoughts about my father, when I saw a blind man coming slowly along the road.',
 '{JIM} stands at the doorway of {ADMIRAL_BENBOW}, looking toward {PEW} approaching slowly along the otherwise empty road. Exactly these two people. No funeral procession, extra traveler or other building.',
 'Jim', 'I was thinking about my father.', 'Jim sees a blind man approaching the inn the day after the funeral.'),
('d', 19, 'tapping-stick',
 'The stranger taps the road with a stick. A green shade covers his eyes and nose.',
 'He tapped before him with a stick, and wore a green shade over his eyes and nose.',
 '{PEW} alone feels the empty road with his stick as he approaches. His green shade covers BOTH eyes AND his nose. Three-quarter view, no eyepatch, empty road background, no inn or other people in the crop.',
 'Jim', 'His stick tapped along the road.', 'The blind man feels his way along the road with a stick.'),
('d', 19, 'tattered-sea-cloak',
 'His hooded sea cloak is tattered. Jim says he is hunched, perhaps from age or weakness.',
 'He was hunched, as if from age or weakness, and wore a tattered sea cloak with a hood that made him appear deformed.',
 'A close side view of {PEW} alone on the empty road, showing the worn hood and tattered folds of his sea cloak. His stooped posture remains an ordinary human posture, not an invented anatomical deformity. Green shade over eyes and nose, stick held low.',
 'Jim', 'His sea cloak was tattered.', 'The stranger wears a ragged hooded sea cloak.'),
('d', '19-20', 'asking-the-way',
 'The stranger asks where he is. He says he lost his sight defending England; this is his claim.',
 '“Will anyone inform a poor blind man who has lost his sight in the defense of England – God bless King George! – where he may now be?”',
 '{PEW} stands on the empty road near the doorway of {ADMIRAL_BENBOW}, head raised as he calls for directions. Only the stranger appears; no battle, soldier, king or scene from his claimed past.',
 'The blind man', 'Can someone tell me where I am?', 'The stranger calls out for directions near the inn.'),
('d', 20, 'jim-answers',
 'Jim answers politely. He names the Admiral Benbow at Black Hill Cove.',
 '“You are at the ‘Admiral Benbow,’ Black Hill Cove,” said I.',
 '{JIM} stands in the doorway of {ADMIRAL_BENBOW} speaking to {PEW}, who stands outside facing his voice. Exactly these two people. No contact yet; the signboard remains entirely unlettered.',
 'Jim', 'This is the Admiral Benbow, Black Hill Cove.', 'Jim tells the stranger where he is.'),
('d', 20, 'request-for-a-hand',
 'Hearing Jim’s young voice, the stranger asks him for a hand to lead him inside.',
 '“I hear a young voice,” said he. “Will you give me your hand and lead me in?”',
 '{PEW} extends one open hand toward {JIM} at the doorway of {ADMIRAL_BENBOW}. Jim has not yet taken it. Exactly two people; no violent contact, no other visitor.',
 'The blind man', 'Give me your hand and lead me in.', 'The stranger holds out his hand to Jim.'),
('d', 20, 'grip-like-a-vise',
 'When Jim offers his hand, the stranger grips it tightly and pulls him close. Jim struggles to get free.',
 'I held out my hand, and the horrible creature gripped it like a vise. I struggled to withdraw, but the blind man pulled me close to him.',
 'Close reaction view of frightened {JIM} at the doorway of {ADMIRAL_BENBOW}. The cloaked shoulder of {PEW} is beside him; hands and arms are outside the crop so no painful contact is depicted. Exactly these two people, no monstrous features.',
 'Jim', 'I tried to pull my hand away.', 'Jim reacts fearfully when the stranger holds him fast.'),
('d', '20-21', 'a-cruel-threat',
 'The stranger demands to see the captain. He threatens Jim’s arm, and Jim obeys in fear.',
 '“Now, boy,” he said, “take me to the captain.” “Sir, upon my word I dare not.” “Take me in straight, or I’ll break your arm.” And he gave it a wrench that made me cry out.',
 'Close view of {JIM} reacting in fear at the doorway of {ADMIRAL_BENBOW}; the hooded head and shoulder of {PEW} appear beside him. Hands and lower arms remain entirely outside the crop. No wrenching, striking, injury or bone damage is visible.',
 'Jim', 'His threat frightened me.', 'Jim fears the stranger’s threat and cannot safely refuse.'),
('e', 21, 'a-friend-for-bill',
 'The stranger orders Jim to announce a friend for Bill. Jim opens the parlor door and repeats the words, trembling.',
 '“Lead me straight to him, and when I’m in view, cry out, ‘Here’s a friend for you, Bill.’” As I opened the parlor door, I cried out the words in a trembling voice.',
 '{JIM} opens the parlor door of {ADMIRAL_BENBOW}; {PEW} stands close beside him. {BILLY_BONES} sits across the room, with his cutlass lying flat on his table. Exactly three people; nobody holds or aims the cutlass.',
 'Jim', 'Here is a friend for you, Bill.', 'Jim announces the stranger to the captain in a trembling voice.'),
('e', 21, 'captain-cannot-rise',
 'The captain tries to rise. Jim doubts that he has enough strength left.',
 'The captain made a movement to rise, but I do not believe he had enough force left in his body.',
 '{BILLY_BONES} remains seated at a table inside {ADMIRAL_BENBOW}, leaning forward as if trying unsuccessfully to get up. Only the captain appears. His cutlass lies flat far from his hands; no threat or contact.',
 'Jim', 'I doubted he had the strength to rise.', 'The captain struggles to rise from his seat.'),
('e', 21, 'something-in-his-palm',
 'The blind man passes something into the captain’s palm. The captain closes his hand around it.',
 'Then I saw the blind man pass something into the captain’s palm, which closed upon it instantly.',
 'Close view only of the hands of standing {PEW} and seated {BILLY_BONES} at the parlor table of {ADMIRAL_BENBOW}. Pew’s fingers withdraw from the captain’s palm as the captain closes his fist. The small object is fully concealed by their hands; no visible mark, writing, seal or identifiable contents. No heads or other people.',
 'Jim', 'Something passed into the captain’s hand.', 'The captain closes his hand around the stranger’s message.'),
('e', 21, 'quick-departure',
 'The stranger says his task is done. He quickly leaves, and Jim hears his stick tapping away.',
 '“Now that’s done,” said the blind man. And with incredible accuracy and nimbleness, he skipped out of the parlor and into the road, where I could hear his stick tapping in the distance.',
 '{PEW} moves quickly away along the road outside {ADMIRAL_BENBOW}, using his stick. Only Pew appears. Show his ordinary human skill and sure movement, no supernatural power or extra people.',
 'The blind man', 'That is done.', 'The stranger moves quickly away from the inn.'),
('e', '21-22', 'six-hours',
 'The captain looks into his palm and cries, “Ten o’clock!” He says there are six hours left.',
 'When we gathered our senses, the captain drew in his hand and looked into the palm. “Ten o’clock!” he cried. “Six hours. We’ll do them yet.”',
 '{BILLY_BONES} sits inside {ADMIRAL_BENBOW}, staring down into his cupped palm in alarm. Camera faces him, so the palm and any object are concealed from the viewer. Only the captain appears; no clock face, writing, numbers or symbols.',
 'The captain', 'Ten o’clock! Six hours!', 'The captain reads the message in his hand and cries out.'),
('e', 22, 'captain-falls',
 'He springs up, sways, and falls. Jim rushes to him, but the captain has died.',
 'And he sprang to his feet. Even as he did so, he reeled, put his hand to his throat, stood swaying for a moment, and then fell. I ran to him at once, but haste was in vain. The captain was dead.',
 '{JIM} hurries across the parlor of {ADMIRAL_BENBOW} toward {BILLY_BONES}, who has fallen below the table edge and is mostly outside the crop. Only the captain’s clothed arm and blue sleeve are visible low beside the chair. Exactly these two people; no fall impact, body distortion, injury, blood or medical diagnosis.',
 'Jim', 'I ran to him, but I was too late.', 'Jim rushes to the captain after he falls.'),
('e', 22, 'jim-in-tears',
 'Jim bursts into tears. This is his second loss, and his sorrow for his father is still fresh.', grief,
 'Close quiet portrait of {JIM} alone in the parlor of {ADMIRAL_BENBOW}, crying after the captain’s death. No body, spirit, coffin or other people in view. Keep the grief plain and gentle.',
 'Jim', 'My sorrow for Father was still so fresh.', 'Jim weeps after a second death so soon after his father’s.'),
]
core = {1, 5, 6, 9, 10, 13, 15, 18, 21, 25, 28, 31, 33, 35}
panel_vocab = {2: ['noggin'], 10: ['magistrates'], 11: ['first-mate'], 13: ['summons'], 18: ['mourning'],
               20: ['cutlass'], 27: ['vise'], 29: ['buccaneer'], 32: ['nimbleness']}
panels, scenes = [], []
for n, (sec, pg, slug, caption, book, scene, who, bubble, alt) in enumerate(rows, 1):
    who = {'The captain': 'Captain', 'The blind man': 'Blind man'}.get(who, who)
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=alt,
             caption=caption, book=book,
             bubbles=[dict(who=who, kind='speech', text=bubble, x=4, y=4, w=68, sx=30)])
    if who == 'Jim':
        p['bubbles'][0]['notail'] = True
    if n in core:
        p['core'] = True
    if n in panel_vocab:
        p['vocab'] = panel_vocab[n]
    panels.append(p)
    scenes.append((Path(p['img']).stem, scene + EDGE))

# All scored questions are Reader practice. The guide supplies no scoring keys.
quiz = [
(1, 'What does Jim bring the captain at noon?', ['Cooling drinks and medicines', 'A map and a compass', 'Gold coins and a bag', 'A rope and a sail'], 0, 'Jim brings cooling drinks and medicines.'),
(4, 'Why does the captain’s excitement alarm Jim?', ['The road is flooded', 'His father needs quiet', 'The inn is on fire', 'His boat is missing'], 1, 'Jim is alarmed for his father, who needs quiet.'),
(5, 'How much rum does Jim agree to bring?', ['A whole bottle', 'Three mugs', 'One glass', 'A large barrel'], 2, 'Jim agrees to bring one glass, and no more.'),
(6, 'How long does Jim say the captain must stay in bed?', ['Until sunset', 'Two hours', 'One morning', 'A week at least'], 3, 'Jim says a week at least.'),
(9, 'What does the captain say the men are after?', ['His old sea chest', 'The inn’s roof tiles', 'Jim’s shoes', 'A gardener’s tools'], 0, 'The captain says they are after his old sea chest.'),
(11, 'What position does the captain say he held under Flint?', ['Cook', 'First mate', 'Gardener', 'Cabin boy'], 1, 'He says he was Flint’s first mate.'),
(12, 'Where does the captain say Flint gave it to him?', ['Bristol', 'London', 'Savannah', 'Black Hill Cove'], 2, 'He says Flint gave it to him at Savannah.'),
(13, 'What does the captain call the black spot?', ['A joke', 'A prize', 'A storm', 'A summons'], 3, 'He calls the black spot a summons.'),
(15, 'What happens to Jim’s father that evening?', ['He dies quite suddenly', 'He goes to sea', 'He visits Bristol', 'He opens another inn'], 0, 'Jim’s father dies quite suddenly that evening.'),
(18, 'When does the drunken captain sing in the house of mourning?', ['During breakfast after the funeral', 'On the night before the funeral', 'A month after the funeral', 'At noon before Jim brings medicines'], 1, 'He sings on the night before the funeral.'),
(19, 'What does the captain hold while climbing the stairs?', ['A silver rail', 'Jim’s coat', 'The walls', 'A rope ladder'], 2, 'He holds on to the walls and breathes hard.'),
(20, 'What does the drunken captain lay on the table?', ['A telescope', 'A crown', 'A fishing net', 'His cutlass'], 3, 'He puts his cutlass on the table.'),
(22, 'What covers the blind man’s eyes and nose?', ['A green shade', 'A red scarf', 'A blue hat', 'A silver mask'], 0, 'He wears a green shade over his eyes and nose.'),
(25, 'Where does Jim tell the stranger he is?', ['At Bristol docks', 'At the Admiral Benbow, Black Hill Cove', 'At Flint’s house in Savannah', 'At a doctor’s house in London'], 1, 'Jim names the Admiral Benbow at Black Hill Cove.'),
(27, 'What does the stranger do when Jim offers his hand?', ['Gives him a penny', 'Lets it fall', 'Grips it like a vise and pulls Jim close', 'Hands him a telescope'], 2, 'The stranger grips Jim’s hand like a vise and pulls him close.'),
(31, 'Where does the blind man put something?', ['Under the inn’s sign', 'In Jim’s pocket', 'Beside the fireplace', 'Into the captain’s palm'], 3, 'He passes something into the captain’s palm.'),
(33, 'How many hours does the captain say are left?', ['Six hours', 'Two days', 'One week', 'Three minutes'], 0, 'He cries out that there are six hours left.'),
(35, 'Why is the captain’s death especially painful for Jim?', ['Jim has lost the inn’s key', 'The sorrow of his first loss is still fresh', 'Jim has missed a ship', 'The captain has taken his wage'], 1, 'The sorrow of the first death is still fresh in Jim’s heart.'),
]
mc, checkpoints = [], {}
for i, (pn, q, options, answer, why) in enumerate(quiz, 1):
    p = panels[pn - 1]
    evidence = p['book']
    if pn == 6:
        evidence = '“A week at least,” said I.'
    if pn == 13:
        evidence = promise
    item = dict(id=f'mc-{i}', q=q, o=options, a=answer, src='Practice', evidence=evidence,
                pg=p['pg'], panel=pn, why=why + f' (p. {p["pg"]}).')
    count = checkpoints.get(p['sec'], 0)
    if count < 2:
        item['sec'] = p['sec']
    checkpoints[p['sec']] = count + 1
    mc.append(item)

fib_specs = [
(1, 'Jim brings cooling drinks and medicines at noon.', True, 'He brings them about noon.'),
(6, 'The doctor says the captain needs only one day in bed.', False, 'Jim says a week at least.'),
(11, 'The captain says he was Flint’s first mate.', True, 'He says he was Flint’s first mate.'),
(13, 'The captain calls the black spot a reward.', False, 'He calls it a summons.'),
(18, 'The captain sings on the night before the funeral.', True, 'The night before the funeral he is drunk and singing.'),
(21, 'The blind man arrives on the day before the funeral.', False, 'He arrives the day after the funeral.'),
(22, 'The blind man wears a green shade over his eyes and nose.', True, 'His shade covers his eyes and nose.'),
(25, 'Jim says the stranger is at Bristol docks.', False, 'Jim says the Admiral Benbow, Black Hill Cove.'),
(31, 'The captain closes his palm around what the stranger gives him.', True, 'His palm closes upon it instantly.'),
(33, 'The captain cries that there are two hours left.', False, 'He cries Six hours.'),
]
tf = []
for i, (pn, statement, answer, why) in enumerate(fib_specs, 1):
    p = panels[pn - 1]
    evidence = promise if pn == 13 else p['book']
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {p["pg"]}).',
               dict(id=f'tf-{i}', src='Practice', evidence=evidence, pg=p['pg'], panel=pn)])

vdefs = [
('noggin', 'noggin', 'A small cup or drink.', 16),
('summons', 'summons', 'A call or order to appear.', 18),
('magistrates', 'magistrates', 'Officers who have power to enforce the law.', 18),
('first-mate', 'first mate', 'Second in command.', 18),
('mourning', 'mourning', 'Grief after someone has died.', 19),
('cutlass', 'cutlass', 'A short, broad sword used by sailors.', 19),
('vise', 'vise', 'A tool that holds something very tightly.', 20),
('buccaneer', 'buccaneer', 'A pirate.', 21),
('nimbleness', 'nimbleness', 'Quick, light movement.', 21),
('swabs', 'swabs', 'Useless persons.', 16),
('yellow-jack', 'Yellow Jack', 'Yellow fever.', 17),
]
vocab = {key: dict(w=word, d=definition,
                    src=(f'Reader sidebar (p. {pg}).' if key in {'swabs', 'yellow-jack'} else
                         (f'Meaning adapted from the Teacher’s Guide vocabulary exercise; word in the Reader (p. {pg}).' if key == 'magistrates' else f'Meaning from the Teacher’s Guide chapter summary; word in the Reader (p. {pg}).' if key == 'first-mate' else f'Meaning written for this comic from the Reader context (p. {pg}).')))
         for key, word, definition, pg in vdefs}
fill = dict(title='Fill in the book’s words',
            intro='Practice written for this comic. Choose the exact word for each book sentence. One word in each bank is extra.', banks=[])
fill_specs = [
    [(1, 'medicines', 'About noon I brought the captain some cooling drinks and medicines.'),
     (4, 'quiet', 'He was growing more excited, and this alarmed me for my father, who needed quiet.'),
     (11, 'mate', 'I was Flint’s first mate, and I’m the only one knows the place.'),
     (19, 'walls', 'He clambered up and down stairs, holding on to the walls, and breathing hard like a man on a steep mountain.')],
    [(14, 'sleep', 'His voice grew weaker, and soon he fell into a heavy sleep.'),
     (22, 'green', 'He tapped before him with a stick, and wore a green shade over his eyes and nose.'),
     (31, 'palm', 'Then I saw the blind man pass something into the captain’s palm, which closed upon it instantly.'),
     (35, 'tears', 'As soon as I saw that he was dead, I burst into tears.')],
]
for bi, group in enumerate(fill_specs, 1):
    bank = dict(id=f'fill-bank-{bi}', title=f'Book words {bi}', extra=['cutlass' if bi == 1 else 'rum'], items=[])
    for pn, answer, sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}', src='book', practice=True, pg=panels[pn - 1]['pg'],
                                  s=re.sub(r'\b' + re.escape(answer) + r'\b', '___', sentence, count=1), a=[answer]))
    fill['banks'].append(bank)

keyfile = json.loads((W / 'keys.json').read_text())
qa = dict(title='Answer in your own words',
          intro='All five questions are word for word from Alice R. Marshall’s Teacher’s Guide. The first model is its printed answer. The other four are samples written for this comic from the book. The pirate comparison accepts different opinions supported by the story.', items=[])
qae = {}
qa_checks = {
    1: [('The captain calls it a summons.', 18), ('He says this when Jim asks what the black spot is.', 18)],
    2: [('His promise to share with Jim equally.', 18), ('Jim should keep watch.', 18)],
    3: [('Your pirate and a reason from the story.', 21), ('An action or threat from the book.', 21)],
    4: [('The captain seems to have only six hours before ten o’clock. He cries Ten o’clock and Six hours.', 21), ('Four o’clock is worked out from the captain’s words.', 21)],
    5: [('The second death Jim has known.', 22), ('His first sorrow is still fresh.', 22)],
}
for i in range(1, 6):
    record = keyfile['studyResponses'][f'tg-ch03-q{i}']
    model = record['response']
    if i == 2:
        model = 'The captain promises to share equally with Jim if Jim keeps watch.'
    if i == 3:
        model = ('I think the blind man is most frightening because he threatens to break Jim’s arm and forces him to obey. '
                 'His threats and actions frighten me. Another answer can work with reasons from the story.')
    if i == 4:
        model = ('Ten o’clock is important because the captain seems to have only six hours before then. He looks into his palm, cries “Ten o’clock!” and says “Six hours.” Six hours before ten o’clock is four o’clock, '
                 'so I think it is about four when he dies.')
    if i == 5:
        model = 'It was the second death Jim had known, and his sorrow for his father was still fresh.'
    item = dict(id=f'qa-{i}', tgq=i, tgSection='Questions on Chapter 3: The Black Spot', q=record['question'],
                model=model, modelSrc='tg' if i == 1 else 'sample',
                look=[dict(point=point, pg=pg) for point, pg in qa_checks[i]])
    if i != 3:
        item['core'] = True
    if i == 3:
        item['note'] = 'This is an opinion question. Judge the men by their actions, not by a disability.'
    if i == 4:
        item['note'] = ('This sample makes an inference from the captain’s words. The chapter does not directly say it is four o’clock.')
    qa['items'].append(item)
qae['qa-1'] = [[18, promise]]
qae['qa-2'] = [[18, promise]]
qae['qa-3'] = [['20-21', panels[27]['book']], [21, '“March,” he interrupted, and I never heard a voice so cruel and cold as that blind man’s. I obeyed him at once, walking towards where our sick buccaneer was sitting, dazed with rum.']]
qae['qa-4'] = [['21-22', panels[32]['book']], [22, panels[33]['book']]]
qae['qa-5'] = [[22, grief]]

deep = [
    dict(id='deep-why', level='why', q='Why does Jim have so little time to think about the captain after his father dies?',
         starter='Jim is busy and grieving because...',
         premises=[dict(text=panels[14]['book'], pg=18), dict(text=panels[15]['book'], pg='18-19')],
         look=[dict(point='His father’s death and the family’s distress.', pg=18), dict(point='The visits, funeral arrangements and work of the inn.', pg='18-19')],
         talk='How do sorrow and ordinary jobs compete for Jim’s attention?'),
    dict(id='deep-compare', level='compare', q='How does the stranger’s request for help differ from his treatment of Jim?',
         starter='At first he asks... but when Jim gives him a hand...',
         premises=[dict(text=panels[25]['book'], pg=20), dict(text=panels[26]['book'], pg=20), dict(text=panels[27]['book'], pg='20-21')],
         look=[dict(point='The request to take Jim’s hand and be led inside.', pg=20), dict(point='The harsh grip and threat to Jim’s arm.', pg='20-21')],
         talk='What does that change in behavior reveal about the visitor’s purpose?'),
    dict(id='deep-whatif', level='whatif', q='What might change if Jim could tell the doctor the captain’s warning sooner?',
         starter='If Jim could reach the doctor sooner, the doctor might...',
         premises=[dict(text=help_order, pg=18), dict(text=conditions, pg=18), dict(text=panels[14]['book'], pg=18)],
         look=[dict(point='You used the request for the doctor’s help to suggest what might change.', pg=18), dict(point='You explained how the captain’s condition, or Jim’s grief and duties, might make this difficult.', pg='18-19')],
         talk='A prediction is a possibility. The book does not tell us that earlier help would save the captain.'),
    dict(id='deep-judge', level='judge', q='Is the captain’s promise enough for Jim to trust him? Give two reasons from this chapter.',
         starter='I think Jim should be... because...',
         premises=[dict(text=promise, pg=18), dict(text=panels[6]['book'], pg='17-18'), dict(text=panels[17]['book'], pg=19)],
         look=[dict(point='His promise to share with Jim equally.', pg=18), dict(point='His painful grip or his behavior in the house of mourning.', pg='17-19')],
         talk='You may decide differently. Explain how both his words and his actions affect your judgment.'),
]
order = dict(title='Put the visit in order', prompt='Follow the stranger’s visit. These events follow one another in the Reader.', steps=[])
for i, (pn, text) in enumerate([
    (25, 'Jim tells the stranger where he is.'),
    (26, 'The stranger asks Jim to lead him inside.'),
    (27, 'The stranger grips Jim’s hand and pulls him close.'),
    (29, 'Jim announces a friend for Bill at the parlor door.'),
    (31, 'The stranger passes something into the captain’s palm.'),
    (32, 'The stranger leaves, his stick tapping away.'),
    (33, 'The captain looks into his palm and cries Ten o’clock.'),
], 1):
    step = dict(id=f'event-{i}', text=text, evidence=panels[pn - 1]['book'])
    if i > 1:
        step['after'] = f'event-{i - 1}'
    order['steps'].append(step)
cause = [
    dict(id='cause-quiet', cause='The captain grows more excited.', effect='Jim is alarmed for his father, who needs quiet.', evidence=panels[3]['book']),
    dict(id='cause-funeral-work', cause='Distress, neighbors’ visits, funeral arrangements and the inn’s work keep Jim busy.',
         effect='Jim has scarcely time to think of the captain.', evidence=panels[15]['book']),
    dict(id='cause-tears', cause='Jim sees that the captain is dead.', effect='Jim bursts into tears.',
         evidence='As soon as I saw that he was dead, I burst into tears.'),
]
book_quotes = [
    dict(id='quote-captain-plea', quote='you know I’ve been good to you.', who='Captain',
         options=['Captain', 'Jim', 'Blind man'], pg=16,
         attribution=panels[0]['book'] + ' ' + panels[1]['book']),
    dict(id='quote-captain-time', quote='Ten o’clock!', who='Captain',
         options=['Captain', 'Jim', 'Blind man'], pg=21,
         attribution=panels[32]['book']),
    dict(id='quote-blind-done', quote='Now that’s done,', who='Blind man',
         options=['Captain', 'Jim', 'Blind man'], pg=21,
         attribution='“Now that’s done,” said the blind man.'),
]
lesson = dict(meta=dict(standard=2, pages='16 to 22', requireRefs=True), sections=sections, panels=panels,
              vocab=vocab, cards=list(vocab), matchWords=True,
              mc=dict(mode='boss', intro='Practice questions written for this comic from the book. Follow the warning, the visitor and Jim’s grief.', items=mc),
              tf=dict(mode='fib', intro='Practice written for this comic. Check each claim against the book.', items=tf),
              fill=fill, qa=qa, deep=deep, order=order, cause=cause, bookQuotes=book_quotes,
              comicSays=dict(panels=[2, 6, 8, 11, 13, 25, 26, 32, 33], alias={}),
              badge=dict(name='Careful Reader of the Black Spot'))
fixfile = W / 'layout-fixes.json'
if fixfile.exists():
    for p in panels:
        for index, values in json.loads(fixfile.read_text()).get(Path(p['img']).stem, {}).items():
            p['bubbles'][int(index)].update(values)
CH.mkdir(exist_ok=True)
(CH / 'data.js').write_text('window.LESSON = ' + json.dumps(lesson, ensure_ascii=False, indent=1) + ';\n')
(W / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in scenes))
(W / 'qa-evidence.json').write_text(json.dumps(qae, ensure_ascii=False, indent=1) + '\n')
exceptions = [f'vocab|{key}|Meaning written for this comic and checked in the Reader context, printed p. {pg}.'
              for key, word, definition, pg in vdefs if key not in {'swabs', 'yellow-jack'}]
exceptions += [
    'neg|mc-3|No more limits the promised amount to one glass; it does not deny that Jim brings one glass.',
    'neg|mc-5|The captain says if he cannot get away the men are after his old sea chest. The negative condition does not deny the named target.',
]
(W / 'align-exceptions.txt').write_text('\n'.join(exceptions) + '\n')
(W / 'PANEL-PLAN.md').write_text('''# Chapter 3 panel plan

35 pictures in Reader order: A 7 panels about the plea for rum; B 7 about the warning; C 7 about the house of mourning; D 7 about the approaching stranger; E 7 about the message and the captain’s death. Fourteen core panels cover all five sections.

18 Boss Practice questions, 10 Fact-or-Fib Practice items, two checkpoints per section, 8 book-word fill-ins, 11 vocabulary cards, 5 verbatim guide Q&A questions (4 core), and 4 deep questions. Games: event order, cause/effect, word match, comic speakers, and three real book quotations. No map is needed; Savannah is only a place in the captain’s account and no route or bearings are supplied.

The Reader controls chronology and uncertainty. The captain’s past is presented as his account. The inn’s grief is conveyed through Jim’s response. Violence is described plainly but shown through reactions and aftermath. The object remains concealed until the Reader identifies it. Scored banks are Practice; the guide has no scoring keys. Q&A 1 retains its printed model; Q&A 2–5 use labeled samples, for open opinion or to preserve the Reader’s limits.
''')
readme = ['# Chapter 3: panel-to-page rows', '', '| Panel | Picture | Printed Reader page | Main idea |', '|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['', '## Teacher Guide and Reader decisions', '',
    '- All five study questions preserve guide PDF p.15 word for word. Q1 preserves its printed guide model. Q2–5 are labeled samples with verbatim Reader evidence. The original models in keys.json remain unchanged; tg-edits.md records the replacements.',
    '- Q2’s guide model places Flint’s unnamed object inside the sea chest, but this chapter does not explicitly locate it. The sample answers the actual promise question: the captain offers an equal share if Jim keeps watch.',
    '- Q3 reasons from the visitor’s threats and harsh actions. It does not adopt the guide summary’s claim that disability symbolizes evil.',
    '- Q4’s printed guide answer calls the visitor Pew and describes paper. The sample follows this chapter’s narrower Reader wording and explains the time limit as an inference. The pictures conceal the object and contain no writing.',
    '- Q4’s four o’clock is an inference from the captain’s ten o’clock and six hours. The marked Practice quiz asks only the six hours he says; it does not make an inferred clock reading a direct quotation.',
    '- Q5’s guide model says seen; the Reader says known. The sample preserves known and does not claim Jim witnessed his father’s death.',
    '- The guide summary says the captain sings during the funeral and the visitor arrives on its day. Reader p.19 instead says the song is the night before the funeral and the arrival is the day after. All comic chronology follows the Reader.',
    '- The guide summary labels the captain’s death a fatal stroke. The Reader here describes his actions and death without naming a cause; the comic likewise makes no medical diagnosis.',
    '- The captain’s account of Flint, the sea chest and Savannah stays attributed to him. The unnamed gift is not identified early, and no treasure map or imagined past event is drawn.',
    '- Jim’s first-person labels and the blind man’s claims remain distinct from established facts. Hunched posture is qualified as if from age or weakness, following the Reader.',
    '- Art shows fear, movement, reactions and aftermath without visible wrenching, injuries or graphic death. Pew’s green shade covers both eyes and nose; the captain’s healed scar stays on his anatomical right cheek.',
    '- All MC and Fact-or-Fib items are Reader-based Practice. Fill-ins use src:book for the renderer’s book-sentence bank and are labeled Practice. There are no Unit test items or invented official keys.',
    '- Nine vocabulary meanings are written or selected for this comic and recorded with vocabulary exceptions; first mate uses the guide’s second-in-command explanation. Swabs and Yellow Jack retain Reader sidebar definitions.',
    '- No map is needed. No shared-file changes are proposed.', '']
(W / 'readme-rows.md').write_text('\n'.join(readme))
edits = ['# Chapter 3 guide-model decisions', '',
         'All five questions are unchanged from guide PDF p.15. Original printed responses remain unchanged in keys.json. Q1 uses the printed model. These replacements are labeled modelSrc:sample and supported in qa-evidence.json.', '']
for i, reason in [
    (2, 'The printed model places the unnamed thing inside the sea chest, which this chapter does not explicitly state. The sample answers only the promise asked about, using Reader p.18.'),
    (3, 'The guide says answers will vary. The sample is one supported opinion about actions and threats, not disability, using Reader pp.20–21.'),
    (4, 'The printed answer names Pew and paper before this Reader chapter does. The sample explains the inferred time limit and four o’clock calculation from Reader pp.21–22, keeping the inference explicit.'),
    (5, 'The printed answer changes known to seen. The sample preserves the Reader’s known and does not assert that Jim witnessed both deaths (Reader p.22).'),
]:
    edits += [f'## Q{i}', '', '**Printed guide model:** ' + keyfile['studyResponses'][f'tg-ch03-q{i}']['response'], '',
              '**Sample used:** ' + qa['items'][i - 1]['model'], '', '**Reason:** ' + reason, '']
(W / 'tg-edits.md').write_text('\n'.join(edits))
print(f'Chapter 3: {len(panels)} panels; {len(core)} core; {len(mc)} Boss; {len(tf)} Fib; 8 fills; 5 guide Q&A; 4 deep.')
