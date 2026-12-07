#!/usr/bin/env python3
"""Author Treasure Island Chapter 1 from this worktree's verified sources."""
import os
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch01-old-sea-dog'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. '
        'No animals, vessels, buildings, village, town or distant houses unless this scene names them. '
        'One natural continuous full-bleed illustration, painted edge to edge. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, inset panel, margin or blank band. '
        'Keep faces and main action below the upper quarter, with the same setting continuing above. '
        'No blood, exposed wound, corpse, hanging person, cruel contact or supernatural figure.')
sections = {
    'a': 'A stranger at the inn',
    'b': 'Keeping a weather-eye open',
    'c': 'Fear at the Admiral Benbow',
    'd': 'A doctor who keeps speaking',
    'e': 'The battle of looks',
}
opening = ('Squire Trelawney, Dr. Livesey, and the other gentlemen having asked me to write down the whole '
           'story about Treasure Island, keeping nothing back but the bearings, because there is still treasure there, '
           'I take up my pen in the year 17______, and go back to the time when my father kept the “Admiral Benbow” '
           'inn, and the old seaman with the sabre cut across his cheek first lodged under our roof.')
arrival = ('I remember him plodding to the inn door, bringing his sea chest behind him, a tall, strong, heavy, '
           'nut-brown man, his hands scarred, with black, broken nails.')
watch = ('He had taken me aside and promised me a silver penny on the first of every month if I would keep my '
         '“weather-eye open for a seafaring man with one leg,” and let him know the moment he appeared.')
# Section, printed page, slug, caption, verbatim Reader quote, scene, speaker, bubble, accessible alt.
rows = [
('a', 1, 'jim-begins',
 'Jim writes about Treasure Island. He keeps its bearings secret because treasure still remains there.', opening,
 '{JIM} sits alone with a pen above a sheet of entirely blank paper on a plain table. A close view keeps the room unspecified. He is preparing to tell the story; do not draw a map or anything on the paper.',
 'Jim', 'I will tell how it began.', 'Jim prepares to write his story with a pen and paper.'),
('a', '1-2', 'stranger-arrives',
 'Jim remembers a tall, strong seaman arriving at his father’s inn. The stranger brings a sea chest.', arrival,
 '{BILLY_BONES} alone plods toward the closed door of {ADMIRAL_BENBOW}, bringing one closed wooden sea chest behind him. View him from his right side so his healed RIGHT-cheek scar is visible. No person carries the chest for him.',
 'Jim', 'He brought a sea chest.', 'The old seaman approaches the inn with his sea chest.'),
('a', '1-2', 'scarred-hands',
 'The stranger’s scarred hands and broken nails suggest a hard life. These are old marks, not fresh wounds.', arrival,
 'Close view of the two weathered hands of {BILLY_BONES} resting beside his closed wooden sea chest at the doorway of {ADMIRAL_BENBOW}. Show healed pale hand scars and black broken nails without injury or gore. Only his hands and coat cuffs are in the crop; no face or other person.',
 'Jim', 'His hands were scarred.', 'The seaman’s weathered hands have old scars and broken nails.'),
('a', 2, 'sea-song',
 'The stranger looks around, whistles, and sings an old sea song. Jim will hear it many times.',
 'He looked round, whistled to himself, and then broke into that old sea song he sang so often afterwards:',
 '{BILLY_BONES} stands alone outside the closed door of {ADMIRAL_BENBOW}, mouth open in song, with his closed sea chest on the ground behind him. Right cheek toward viewer. His song is an ordinary human action; no musical symbols, words, imaginary sailors or literal scene from the song.',
 'Jim', 'I would hear that song often.', 'The seaman sings outside the inn.'),
('a', 2, 'rough-knock',
 'He knocks with a stick. When Jim’s father appears, the stranger roughly asks for rum.',
 'Then he rapped on the door with a stick, and when my father appeared, called roughly for a glass of rum.',
 '{BILLY_BONES} stands outside {ADMIRAL_BENBOW}, holding a plain walking stick lowered after knocking, while {MR_HAWKINS} opens the door and faces him from the threshold. Exactly these two people; no drink has been handed over yet.',
 'The captain', 'Bring me a glass of rum.', 'Jim’s father opens the door to the seaman with a stick.'),
('a', 2, 'quiet-cove',
 'The stranger asks whether the inn has much company. Jim’s father says very little.',
 '“This is a handy cove,” says he. “Much company, mate?” Father told him no, very little.',
 '{BILLY_BONES} and {MR_HAWKINS} stand at the doorway of {ADMIRAL_BENBOW} with the quiet cove and cliffs beyond. The captain holds one simple drinking glass low at his waist and asks the innkeeper a question. Exactly two people; empty sea with no ships.',
 'Jim’s father', 'Very little company comes here.', 'The seaman asks Jim’s father about the quiet inn.'),
('a', 2, 'call-me-captain',
 'He chooses the inn as his berth, or place to stay. He asks to be called Captain.',
 '“Well, then,” said he, “this is the berth for me. I’ll stay here a bit. I’m a plain man,” he continued, “rum and bacon and eggs is what I want, and a place to watch ships. You can call me Captain.”',
 '{BILLY_BONES} stands facing {MR_HAWKINS} just inside {ADMIRAL_BENBOW}, speaking firmly about staying. The closed sea chest sits beside the captain. No breakfast food, ships, weapons or other people appear.',
 'The captain', 'Call me Captain.', 'The captain tells Jim’s father he will stay at the inn.'),
('a', 2, 'four-gold-pieces',
 'The captain throws down four gold pieces. He tells the innkeeper to say when the money runs out.',
 'And he threw down four gold pieces. “Tell me when I’ve worked through that,” says he, looking fierce as a commander.',
 'Close view of exactly FOUR plain gold coins resting separately on a bare wooden table inside {ADMIRAL_BENBOW}. The hand of {BILLY_BONES} withdraws after dropping them. Only the captain’s hand and blue sleeve are visible; no coin markings, purse, food or other objects.',
 'The captain', 'Tell me when that is used up.', 'Four gold pieces lie on the table beneath the captain’s hand.'),
('b', 3, 'brass-telescope',
 'By day, the captain watches from the cove with a brass telescope.',
 'All day he hung round the cove with a brass telescope.',
 '{BILLY_BONES} stands alone on the rocky cove shore holding a brass telescope to one eye and looking out over empty water. No ships, inn, buildings or other people in view. His body and face remain low in the composition.',
 'Jim', 'By day, he watched the cove.', 'The captain looks across the cove through a brass telescope.'),
('b', 3, 'beside-the-fire',
 'By evening, he sits by the fire and drinks rum. His fierce looks teach people to leave him alone.',
 'All evening he sat by the fire and drank rum. Mostly he would not speak when spoken to. He would just look up sudden and fierce. We soon learned to let him be.',
 '{BILLY_BONES} sits alone beside the fireplace in the parlor of {ADMIRAL_BENBOW}, holding a plain drinking glass low at the table and glancing up fiercely. No bottle labels or other people.',
 'Jim', 'We learned to leave him alone.', 'The captain sits by the inn fire with a fierce expression.'),
('b', 3, 'questions-about-sailors',
 'Every day, he asks whether seafaring men have passed along the road.',
 'Every day he would ask if any seafaring men had gone by on the road.',
 '{BILLY_BONES} stands inside {ADMIRAL_BENBOW} speaking to {MR_HAWKINS}. Through a small window the road is empty. Exactly these two people, with no traveler or sailor outside.',
 'The captain', 'Have any seafaring men passed?', 'The captain asks Jim’s father about passing sailors.'),
('b', 3, 'avoiding-company',
 'At first, the family thinks he wants sailors’ company. Then they realize he wants to avoid them.',
 'At first we thought he wanted company of his own kind, but at last we began to see he wanted to avoid them.',
 '{JIM} stands inside {ADMIRAL_BENBOW}, watching {BILLY_BONES} glance warily toward an open doorway onto an empty road. Exactly Jim and the captain. Do not depict any arriving sailor or imagined pursuer.',
 'Jim', 'He wanted to avoid those men.', 'Jim observes the captain watching the empty road warily.'),
('b', 3, 'silver-penny-promise',
 'The captain promises Jim a silver penny each month. Jim must watch for a seafaring man with one leg.', watch,
 '{BILLY_BONES} has taken {JIM} aside in a quiet corner of {ADMIRAL_BENBOW}. The captain bends slightly to give instructions; Jim listens attentively. Exactly these two people, no third man, no crutch, no imagined sailor and no coin changing hands yet.',
 'The captain', 'Tell me when the man with one leg appears.', 'The captain gives Jim a private lookout task.'),
('b', 3, 'waiting-for-wages',
 'Often the captain stares Jim down when he asks for his wage. Later, he pays and repeats his orders.',
 'Often when I asked him for my wage, he would stare me down. But later he would bring me my coin and repeat his orders.',
 '{BILLY_BONES} hands a single small silver coin to {JIM} in the parlor of {ADMIRAL_BENBOW}. The captain holds out the coin and Jim receives it. Exactly these two people, no gold coins or purse.',
 'Jim', 'Later, he brought my coin.', 'The captain gives Jim a silver coin.'),
('b', 3, 'stormy-nightmares',
 'Jim has frightening dreams about the man with one leg. The nightmares are a painful price for his penny.',
 'How the man with one leg haunted my dreams. On stormy nights, when the wind shook the house, and the surf roared in the cove, I would see him in a thousand forms. Now the leg would be cut off at the knee, now at the hip. To see him leap and pursue me was the worst nightmare. I paid pretty dear for my monthly penny, in the shape of these terrible dreams.',
 '{JIM} lies alone asleep with a troubled expression in an upstairs bed at {ADMIRAL_BENBOW}. A closed window shows storm-dark sky over the cove. Depict only sleeping Jim and the actual room: no dream person, no silhouette, no phantom, no one-legged visitor, no crutch and no pursuing figure.',
 'Jim', 'Those dreams cost me dearly.', 'Jim sleeps uneasily while a storm blows outside.'),
('c', '3-4', 'less-afraid',
 'Jim is less afraid of the captain than anyone else is. Less afraid does not mean fearless.',
 'But I was far less afraid of the captain himself than anybody else who knew him.',
 '{JIM} stands at a comfortable distance from seated {BILLY_BONES} in the parlor of {ADMIRAL_BENBOW}. Jim looks watchful, neither terrified nor fearless; the captain looks stern. Exactly these two people, no touch or threats.',
 'Jim', 'I feared him less than others did.', 'Jim watches the stern captain from a little distance.'),
('c', 4, 'forced-chorus',
 'After too much rum, the captain makes the frightened guests sing with him.',
 'There were nights when he took more rum than his head would carry. Then he would sing his wild sea songs and force the trembling company to sing a chorus.',
 'In the parlor of {ADMIRAL_BENBOW}, {BILLY_BONES} sings loudly at a table while exactly three unnamed adult country neighbors sit nearby singing nervously. The three neighbors represent a cropped portion of the company, not an asserted total. No Jim or other people, no revelry, weapons or grabbing.',
 'Jim', 'They sang because they were afraid.', 'The captain sings as three frightened guests join the chorus.'),
('c', 4, 'terrible-stories',
 'His stories frighten people even more. They tell of hanging, storms, and wild deeds on the Spanish Main.',
 'His stories frightened people worst of all. They were about hanging, and storms at sea, and wild deeds on the Spanish Main.',
 'In {ADMIRAL_BENBOW}, {BILLY_BONES} sits telling a forceful story while exactly two unnamed adult country neighbors listen uneasily, a cropped portion of the larger company. Show only this storytelling scene; no illustrated flashback, storm ship, hanging, noose, gallows, pirate flag or supernatural figure.',
 'Jim', 'His stories frightened them most.', 'Two guests listen uneasily to the captain’s story.'),
('c', 4, 'shocking-language',
 'The country people are shocked by his words as well as by the crimes he describes.',
 'The language in which he told these stories shocked our plain country people almost as much as the crimes he described.',
 'Close reaction view of exactly two unnamed adult country neighbors in {ADMIRAL_BENBOW}, exchanging shocked glances as they listen to the captain entirely outside the crop. No gestures spelling words, no letters, imagined crime or other people.',
 'Jim', 'Even his language shocked them.', 'Two country neighbors react with shock to what they hear.'),
('c', 4, 'money-runs-out',
 'The captain stays for months after his money is gone. When Jim’s father mentions payment, the captain roars.',
 'He stayed month after month, so that the money had been long exhausted. If my father ever mentioned money, the captain roared and stared him out of the room.',
 '{BILLY_BONES} sits at a table in {ADMIRAL_BENBOW}, roaring angrily toward {MR_HAWKINS}, who backs toward the parlor doorway. Exactly two adults, no physical contact or weapons. The captain’s old blue coat is now more patched than on arrival.',
 'Jim’s father', 'Your payment has run out.', 'Jim’s father backs away from the angry captain.'),
('c', 4, 'jims-belief',
 'Looking back, Jim believes this terror made his father’s death come sooner. This is Jim’s belief about the harm.',
 'I am sure the terror my father lived in greatly hastened his death.',
 'Close, quiet portrait of {JIM} alone, looking troubled while remembering his father. Keep a plain interior background with no particular room asserted. No corpse, deathbed, coffin, medical event, ghost or other person.',
 'Jim', 'I believe that fear harmed my father.', 'Jim looks troubled as he remembers his father’s fear.'),
('c', 4, 'patched-coat',
 'The captain changes only his stockings. He patches his old coat until it is covered in patches.',
 'All the time he lived with us the captain changed nothing in his dress but his stockings. His coat, which he patched himself, by the end was nothing but patches.',
 'Close view of {BILLY_BONES} seated alone inside {ADMIRAL_BENBOW}, repairing his heavily patched old blue coat with plain cloth and a small sewing needle. He wears his ordinary dull-brown waistcoat beneath it. Show no written pattern, modern sewing tool, uniform or extra person.',
 'Jim', 'He kept patching his old coat.', 'The captain repairs his old coat with another patch.'),
('d', '4-5', 'father-very-ill',
 'Jim’s father becomes very ill. During this time, one person finally stands up to the captain.',
 'He was only once crossed, when my poor father was very ill.',
 '{MR_HAWKINS} alone rests awake and visibly weary in a simple bed at {ADMIRAL_BENBOW}, fully clothed above the blankets. An ordinary bedroom, no medical equipment, injury or death. He is ill but alive.',
 'Jim', 'My father was very ill.', 'Jim’s father rests in bed during his illness.'),
('d', 5, 'doctor-visits',
 'Dr. Livesey visits the patient. After dinner, he goes into the parlor to smoke his pipe.',
 'Dr. Livesey came to see the patient, took a bit of dinner, and went into the parlor to smoke a pipe.',
 '{DR_LIVESEY} enters the parlor of {ADMIRAL_BENBOW} alone, holding a small period pipe low in one hand after his meal. The patient and other guests are outside the crop. No medical treatment, tobacco labels or modern objects.',
 'Jim', 'Dr. Livesey came to see Father.', 'Dr. Livesey sits in the inn parlor holding a pipe.'),
('d', 5, 'a-striking-contrast',
 'Jim notices the contrast. The doctor is neat and pleasant; the captain is filthy and drunk.',
 'I remember observing the contrast the neat doctor, with bright eyes and pleasant manners, made with that filthy scarecrow of a pirate, sitting far gone in rum.',
 'A continuous parlor view inside {ADMIRAL_BENBOW}: neat {DR_LIVESEY} sits upright at left with a composed pleasant face; unkempt {BILLY_BONES} sits slumped at a separate table on the right, plainly drunk. Exactly two adults; no split panel or literal scarecrow.',
 'Jim', 'They seemed so different.', 'The neat doctor and the untidy captain sit in the same parlor.'),
('d', 5, 'the-song-again',
 'The captain starts his familiar song again. Dr. Livesey looks up angrily, then continues his conversation.',
 'Suddenly the captain began his eternal song:',
 'Inside {ADMIRAL_BENBOW}, {BILLY_BONES} sings loudly from his table. At another table {DR_LIVESEY} looks up with an annoyed expression while old Taylor, an elderly male gardener in plain eighteenth-century country clothes, listens beside him. Exactly these three adults. No musical marks or words.',
 'Jim', 'There was that song again.', 'The captain sings while the doctor looks up from his conversation.'),
('d', 5, 'a-demand-for-silence',
 'The captain slaps the table to demand silence. Everyone stops talking except Dr. Livesey.',
 'The captain flapped his hand upon the table in a way we all knew to mean – silence. All voices stopped at once but Dr. Livesey’s.',
 'Inside {ADMIRAL_BENBOW}, {BILLY_BONES} presses his open hand against his own table after slapping it. {DR_LIVESEY} remains seated at another table, still speaking to old Taylor, the elderly male gardener in plain country clothes. Taylor is silent. Exactly these three adults; no violence or flying objects.',
 'Jim', 'We all knew that meant silence.', 'The captain demands silence, but Dr. Livesey keeps speaking.'),
('d', 5, 'clear-and-kind',
 'The doctor keeps speaking clearly and kindly to old Taylor. Another angry command does not stop him.',
 'Dr. Livesey looked up angrily before he went on talking to old Taylor, the gardener. The captain flapped his hand upon the table in a way we all knew to mean – silence. All voices stopped at once but Dr. Livesey’s. He went on speaking clear and kind, drawing at his pipe between every word or two.',
 'Close view of seated {DR_LIVESEY} calmly speaking to old Taylor, an elderly male gardener in plain eighteenth-century country clothes, in {ADMIRAL_BENBOW}. The doctor holds his pipe low; Taylor listens. Only these two people, captain entirely outside crop.',
 'Jim', 'The doctor kept his voice kind.', 'Dr. Livesey calmly continues talking with Taylor.'),
('e', 5, 'warning-about-rum',
 'The doctor answers the captain directly. He warns that continued drinking will end the captain’s life.',
 '“Were you addressing me, sir?” says the doctor. “I have only one thing to say to you. If you keep on drinking rum, the world will soon be quit of a very dirty scoundrel!”',
 '{DR_LIVESEY} remains seated inside {ADMIRAL_BENBOW} and calmly addresses seated {BILLY_BONES} across the room. Both faces are visible well below the upper quarter. Exactly two adults, no confrontation by touch or visible weapons.',
 'Dr. Livesey', 'Keep drinking, and it will cost your life.', 'The seated doctor warns the captain about drinking.'),
('e', 7, 'a-knife-threat',
 'The furious captain jumps up and draws a knife. He threatens the doctor, but does not strike him.',
 'The old fellow’s fury was awful. He sprang to his feet, drew a knife, and threatened to pin the doctor to the wall.',
 'In {ADMIRAL_BENBOW}, {BILLY_BONES} stands angrily beside his own table holding a small plain knife low at his side, pointed down and far away from all bodies. {DR_LIVESEY} stays seated several feet away with composed posture. Exactly these two adults. A threat only: no lunge, pinning, blade contact, blood or injury.',
 'Jim', 'The captain drew a knife.', 'The captain stands with a knife while the doctor remains seated at a distance.'),
('e', 7, 'the-doctors-warning',
 'The doctor stays still. He warns that the captain will hang if he does not put the knife away.',
 'The doctor never moved. He spoke so that everyone might hear: “If you don’t put that knife this instant in your pocket, I promise, on my honor, you shall hang.”',
 '{DR_LIVESEY} sits completely still and upright inside {ADMIRAL_BENBOW}, calmly speaking to standing {BILLY_BONES} several feet away. The captain keeps his small knife low and pointed down beside his own thigh, away from the doctor. Exactly two adults; no contact, restraint, gallows, rope or imaginary punishment.',
 'Dr. Livesey', 'Put that knife in your pocket.', 'The unmoving doctor firmly tells the captain to put the knife away.'),
('e', 7, 'battle-of-looks',
 'They stare at each other. This battle is a contest of nerve, not a physical fight.',
 'Then followed a battle of looks between them.',
 'Strict close view of heads and shoulders in {ADMIRAL_BENBOW}: {BILLY_BONES} stands on the LEFT facing RIGHT, glaring at {DR_LIVESEY}, who remains seated and steady on the RIGHT looking up toward him. Show the captain’s right cheek with one healed scar. Crop above both chests: NO hands, arms, table, waist, knife or legs visible. Both heads stay below the top quarter. No touch or blows.',
 'Jim', 'Who would give way?', 'The seated doctor and standing captain exchange determined looks.'),
('e', 7, 'knife-put-away',
 'The captain gives way. He puts his knife away and sits down, grumbling.',
 'Soon the captain put up his weapon and sat down, grumbling like a beaten dog.',
 '{BILLY_BONES} sits back down at his table inside {ADMIRAL_BENBOW}, hands empty, shoulders lowered and expression sullen. {DR_LIVESEY} remains seated at a separate table. The knife is completely put away and invisible. Exactly two adults; no literal dog or other animal.',
 'Jim', 'He put the weapon away.', 'The captain sits down with empty hands and a defeated expression.'),
('e', 7, 'a-magistrates-eye',
 'Dr. Livesey is also a magistrate. He can enforce the law, and says he will watch for complaints.',
 '“I’ll have an eye on you day and night,” said the doctor. “I’m a magistrate – if I catch a breath of complaint against you, I’ll have you hunted down.”',
 '{DR_LIVESEY} remains seated in {ADMIRAL_BENBOW} and speaks firmly to seated {BILLY_BONES}. Exactly these two adults; both hands of the captain are empty. No courtroom, badge, wig, police, jail, written order or invented symbol of office.',
 'Dr. Livesey', 'I will keep an eye on you.', 'Dr. Livesey tells the captain he will watch his behavior.'),
('e', 7, 'quiet-evenings',
 'After Dr. Livesey leaves, the captain stays quiet. The peace lasts for many evenings.',
 'Soon after, Dr. Livesey rode away, but the captain held his peace that evening, and for many evenings to come.',
 '{BILLY_BONES} sits alone and silent at his table beside the fire inside {ADMIRAL_BENBOW}. His hands rest empty and relaxed. The mood is calm after the confrontation; doctor, Taylor and other guests are entirely outside crop. No knife visible.',
 'Jim', 'For many evenings, he kept quiet.', 'The captain sits quietly beside the inn fire.'),
]
core = {1, 2, 6, 8, 9, 13, 15, 17, 20, 23, 28, 30, 31, 35}
panel_vocab = {1: ['bearings'], 2: ['sea-chest'], 6: ['cove'], 7: ['berth'], 13: ['weather-eye'], 14: ['wage'], 18: ['spanish-main'], 34: ['magistrate']}
panels, scenes = [], []
for n, (sec, pg, slug, caption, book, scene, who, bubble, alt) in enumerate(rows, 1):
    b = dict(who=who, text=bubble, kind='speech', x=4, y=4, w=66, sx=30)
    if who == 'Jim':
        b['notail'] = True
    p = dict(n=n, sec=sec, pg=pg, img=f'{n:02d}-{slug}.webp', alt=alt,
             caption=caption, book=book, bubbles=[b])
    if n in core:
        p['core'] = True
    if n in panel_vocab:
        p['vocab'] = panel_vocab[n]
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0], scene + EDGE))

# A single bank supplies the Boss quiz and the section checkpoints.
# Every scored item is original practice; keys.json deliberately stays unchanged and empty for scoring.
quiz = [
(1, 'What does Jim keep secret when he tells the story?', ['The old seaman’s song', 'The island’s bearings', 'His father’s work', 'The inn’s name'], 1, 'Jim keeps back the bearings because there is still treasure there.'),
(2, 'What does the old seaman bring to the inn?', ['A sea chest', 'A violin', 'A cooking pot', 'A fishing net'], 0, 'The old seaman brings his sea chest behind him.'),
(5, 'What does the stranger use to knock at the door?', ['A gold coin', 'A brass bell', 'A stick', 'A pipe'], 2, 'He rapped on the door with a stick.'),
(8, 'How much money does the captain throw down when he arrives?', ['One silver penny', 'A bag of jewels', 'Two copper pennies', 'Four gold pieces'], 3, 'He throws down four gold pieces.'),
(9, 'What does the captain use while watching the cove?', ['A brass telescope', 'A compass', 'A spy’s letter', 'A magnifying glass'], 0, 'All day he hung round the cove with a brass telescope.'),
(13, 'What does the captain promise Jim each month?', ['A golden necklace', 'A silver penny', 'A new coat', 'A sea chest'], 1, 'He promises Jim a silver penny on the first of every month.'),
(13, 'Whom must Jim watch for?', ['An old gardener', 'A coach driver', 'A seafaring man with one leg', 'A doctor with a pipe'], 2, 'Jim must watch for a seafaring man with one leg.'),
(15, 'What painful price does Jim pay for his monthly penny?', ['Extra cooking', 'A lost telescope', 'A torn coat', 'Terrible dreams'], 3, 'Jim says the terrible dreams are a high price for his penny.'),
(16, 'How does Jim’s fear of the captain compare with other people’s fear?', ['Jim is far less afraid', 'Jim is the most terrified', 'Jim has never met him', 'Jim thinks everyone feels the same'], 0, 'Jim says he is far less afraid of the captain than anybody else who knew him.'),
(17, 'What does the captain force the trembling company to do?', ['Leave for Bristol', 'Sing a chorus', 'Count his coins', 'Mend his stockings'], 1, 'He forces the trembling company to sing a chorus.'),
(20, 'What does the captain do when Jim’s father mentions money?', ['Offers a larger payment', 'Packs his sea chest', 'Roars and stares him out of the room', 'Asks the doctor for help'], 2, 'The captain roars and stares Jim’s father out of the room.'),
(22, 'How does the captain keep his worn coat in use?', ['He trades it', 'He washes it daily', 'He lends it away', 'He patches it himself'], 3, 'He patches his own coat. By the end it is nothing but patches.'),
(24, 'Why does Dr. Livesey come to the inn when Jim’s father is very ill?', ['To see the patient', 'To buy a boat', 'To repair a telescope', 'To search for treasure'], 0, 'Dr. Livesey comes to see the patient, Jim’s father.'),
(28, 'Who is Dr. Livesey talking to?', ['The squire', 'Old Taylor, the gardener', 'A ship’s cook', 'An innkeeper from Bristol'], 1, 'Dr. Livesey went on talking to old Taylor, the gardener.'),
(27, 'Who keeps speaking when the captain demands silence?', ['The frightened guests', 'Jim’s father', 'Dr. Livesey', 'The cook'], 2, 'All voices stop except Dr. Livesey’s.'),
(30, 'What weapon does the captain draw?', ['A sword', 'A musket', 'A pike', 'A knife'], 3, 'The captain draws a knife and threatens the doctor.'),
(33, 'What does the captain do after the battle of looks?', ['Puts up his weapon and sits down', 'Runs to the road', 'Breaks the doctor’s pipe', 'Throws away his sea chest'], 0, 'The captain puts up his weapon and sits down.'),
(34, 'What other role does Dr. Livesey have?', ['Ship’s cook', 'Magistrate', 'Gardener', 'Innkeeper'], 1, 'Dr. Livesey says that he is a magistrate.'),
(35, 'How does the captain behave for many evenings afterward?', ['He calls for more guests', 'He forces louder songs', 'He holds his peace', 'He tells longer stories'], 2, 'The captain holds his peace for many evenings.'),
]
mc = []
checkpoint_counts = {}
for i, (pn, q, options, answer, why) in enumerate(quiz, 1):
    p = panels[pn - 1]
    evidence = p['book']
    if pn == 1:
        # Preserve the complete sentence, including the stated reason for withholding bearings.
        evidence = opening
    if pn == 22:
        evidence = 'His coat, which he patched himself, by the end was nothing but patches.'
    if pn == 28:
        evidence = 'Dr. Livesey looked up angrily before he went on talking to old Taylor, the gardener.'
    item = dict(id=f'mc-{i}', q=q, o=options, a=answer, src='Practice', evidence=evidence,
                why=why + f' (p. {p["pg"]}).', pg=p['pg'], panel=pn)
    count = checkpoint_counts.get(p['sec'], 0)
    if count < 2:
        item['sec'] = p['sec']
    checkpoint_counts[p['sec']] = count + 1
    mc.append(item)

fib_specs = [
(2, 'The old seaman brings a sea chest.', True, 'The old seaman brings a sea chest.'),
(8, 'The captain first pays with four silver pieces.', False, 'The four pieces are gold.'),
(9, 'The captain watches the cove with a brass telescope.', True, 'The telescope is brass.'),
(13, 'Jim must watch for a seafaring man with two legs.', False, 'The captain names a man with one leg.'),
(17, 'The captain makes the trembling company sing a chorus.', True, 'He forces them to sing a chorus.'),
(20, 'The captain pays more as soon as Jim’s father mentions money.', False, 'He roars and stares Jim’s father out of the room.'),
(24, 'Dr. Livesey comes to see Jim’s father as a patient.', True, 'The doctor comes to see the patient.'),
(27, 'Dr. Livesey falls silent with everyone else.', False, 'All voices stop but Dr. Livesey’s.'),
(33, 'The captain puts away his weapon and sits down.', True, 'He puts up the weapon and sits down.'),
(35, 'The captain stays quiet for many evenings afterward.', True, 'He holds his peace for many evenings.'),
]
tf = []
for i, (pn, statement, answer, why) in enumerate(fib_specs, 1):
    p = panels[pn - 1]
    tf.append([statement, answer, ('True. ' if answer else 'Fib. ') + why + f' (p. {p["pg"]}).',
               dict(id=f'tf-{i}', src='Practice', evidence=p['book'], pg=p['pg'], panel=pn)])

vdefs = [
('bearings', 'bearings', 'The directions that show where a place is.', 1),
('sea-chest', 'sea chest', 'A strong box a sailor uses to keep belongings.', '1-2'),
('cove', 'cove', 'A small sheltered bay along a coast.', 2),
('berth', 'berth', 'Here, a place to stay.', 2),
('weather-eye', 'weather-eye', 'A careful watch for something that might happen.', 3),
('wage', 'wage', 'Money paid for work.', 3),
('spanish-main', 'Spanish Main', 'A name for the Spanish-claimed lands along the coast of South America and the Caribbean.', 4),
('magistrate', 'magistrate', 'An officer who has power to enforce the law.', 7),
]
vocab = {key: dict(w=word, d=definition,
                    src=(f'Reader sidebar (p. {pg}).' if key == 'spanish-main' else
                         f'Adapted from the Teacher’s Guide vocabulary definition; the word is used in the Reader (p. {pg}).' if key == 'magistrate' else
                         f'Meaning written for this comic from the Reader context (p. {pg}).'))
         for key, word, definition, pg in vdefs}

fill = dict(title='Fill in the book’s words', intro='Practice written for this comic. Complete each book sentence with its exact word. One word in each bank is extra.', banks=[])
fill_specs = [
    [(9, 'telescope', 'All day he hung round the cove with a brass telescope.'),
     (8, 'gold', 'And he threw down four gold pieces.'),
     (14, 'wage', 'Often when I asked him for my wage, he would stare me down.'),
     (22, 'patches', 'His coat, which he patched himself, by the end was nothing but patches.')],
    [(18, 'stories', 'His stories frightened people worst of all.'),
     (28, 'gardener', 'Dr. Livesey looked up angrily before he went on talking to old Taylor, the gardener.'),
     (32, 'looks', 'Then followed a battle of looks between them.'),
     (35, 'peace', 'Soon after, Dr. Livesey rode away, but the captain held his peace that evening, and for many evenings to come.')],
]
for bi, group in enumerate(fill_specs, 1):
    bank = dict(id=f'fill-bank-{bi}', title=f'Book words {bi}', extra=['bacon' if bi == 1 else 'stockings'], items=[])
    for pn, answer, sentence in group:
        bank['items'].append(dict(id=f'fill-{pn}', src='book', practice=True, pg=panels[pn - 1]['pg'],
                                  s=re.sub(r'\b' + re.escape(answer) + r'\b', '___', sentence, count=1), a=[answer]))
    fill['banks'].append(bank)

keyfile = json.loads((W / 'keys.json').read_text())
qa = dict(title='Answer in your own words',
          intro='All four questions are word for word from Alice R. Marshall’s Teacher’s Guide. The first three models are its printed answers, including the original wording. The fourth is a sample written for this comic. Your opinion may differ when you explain it with the book.', items=[])
qae = {}
qa_checks = {
1: [('His nut-brown face, scarred hands and broken nails.', '1-2'), ('What his looks suggest about a hard life.', '1-2')],
2: [('He wants to avoid seafaring men.', 3), ('He asks Jim to watch for a man with one leg.', 3)],
3: [('The doctor continues speaking calmly.', 5), ('He warns the captain to put his knife away.', 7), ('Why he may back down: the doctor’s promise that he will hang, and the battle of looks.', 7)],
4: [('Your view of the opening and a reason.', 1), ('The narrator, treasure, inn and old seaman’s arrival.', 1)],
}
for i in range(1, 5):
    record = (keyfile['studyResponses'].get(f'tg-ch01-q{i}') or keyfile['unansweredStudyQuestions'][0])
    model = record.get('response')
    if i == 4:
        model = ('I think the opening works well. I count four main elements: the narrator, the treasure story, '
                 'the inn setting, and the old seaman’s arrival. The treasure still on the island makes me want to read on. '
                 'A different count or answer can work if it uses details from the paragraph.')
    item = dict(id=f'qa-{i}', core=True, tgq=i, tgSection='Questions: The Old Sea Dog at The Admiral Benbow',
                q=record['question'], model=model, modelSrc='tg' if i < 4 else 'sample',
                look=[dict(point=text, pg=pg) for text, pg in qa_checks[i]])
    if i == 2:
        item['note'] = 'Reading note written for this comic: the guide’s answer tells whom he avoids. This chapter does not yet explain why he is hiding.'
    if i == 3:
        item['note'] = 'Reading note written for this comic: the book does not state the captain’s reason. The doctor’s promise that he will hang and the battle of looks are clues.'
    if i == 4:
        item['note'] = 'This guide question has no printed answer. The sample gives one opinion and one way to count the story elements.'
    qa['items'].append(item)
qae['qa-1'] = [['1-2', arrival], [1, opening]]
qae['qa-2'] = [[3, 'At first we thought he wanted company of his own kind, but at last we began to see he wanted to avoid them.'], [3, watch]]
qae['qa-3'] = [[5, 'All voices stopped at once but Dr. Livesey’s. He went on speaking clear and kind, drawing at his pipe between every word or two.'], [7, panels[30]['book']], [7, panels[32]['book']]]
qae['qa-4'] = [[1, opening]]

deep = [
    dict(id='deep-why', level='why', q='Why does Jim say he paid dearly for his monthly penny?',
         starter='Jim earns a penny, but his lookout task also costs him...',
         premises=[dict(text=watch, pg=3), dict(text='I paid pretty dear for my monthly penny, in the shape of these terrible dreams.', pg=3)],
         look=[dict(point='The captain’s lookout task and the promised penny.', pg=3), dict(point='Jim’s terrible dreams and what they cost him.', pg=3)],
         talk='Can something cost you sleep or peace as well as money?'),
    dict(id='deep-compare', level='compare', q='How do the captain and Dr. Livesey act differently when they want to be heard?',
         starter='The captain... but Dr. Livesey...',
         premises=[dict(text=panels[26]['book'], pg=5), dict(text=panels[30]['book'], pg=7)],
         look=[dict(point='The captain’s demand for silence and his knife threat.', pg='5-7'), dict(point='The doctor’s clear voice and steady response.', pg='5-7')],
         talk='Which actions show self-control? Use the scene to explain.'),
    dict(id='deep-whatif', level='whatif', q='What might have happened if Dr. Livesey had stopped speaking with everyone else?',
         starter='If the doctor had fallen silent, the captain might...',
         premises=[dict(text='All voices stopped at once but Dr. Livesey’s.', pg=5), dict(text=panels[34]['book'], pg=7)],
         look=[dict(point='You used the captain’s demand for silence to suggest what might happen.', pg=5), dict(point='You explained how the later quiet evenings might change.', pg=7)],
         talk='Your prediction is a possibility, not another event in the book.'),
    dict(id='deep-judge', level='judge', q='Was the doctor right to stand up to the captain? Support your view with two details.',
         starter='I think the doctor was... because...',
         premises=[dict(text=panels[29]['book'], pg=7), dict(text=panels[34]['book'], pg=7)],
         look=[dict(point='The danger shown by the captain’s knife threat.', pg=7), dict(point='The quiet evenings after the doctor’s warning.', pg=7)],
         talk='You may weigh the danger and the result differently. Explain the reasons for your view.'),
]
# This game follows the one continuous confrontation, whose actions are explicitly successive.
order = dict(title='Put the confrontation in order', prompt='Follow what happens in the parlor. These events have no exact dates.', steps=[])
order_panels = [(27, 'The captain slaps the table to demand silence.'),
                (29, 'The doctor warns him about drinking.'),
                (30, 'The captain draws his knife.'),
                (31, 'The doctor tells him to put the knife away.'),
                (33, 'The captain puts up the weapon and sits down.'),
                (35, 'After the doctor leaves, the captain stays quiet.')]
for i, (pn, text) in enumerate(order_panels, 1):
    item = dict(id=f'event-{i}', text=text, evidence=panels[pn - 1]['book'])
    if i > 1:
        item['after'] = f'event-{i - 1}'
    order['steps'].append(item)
cause = [
    dict(id='cause-rum', cause='The captain takes more rum than his head can carry.',
         effect='He sings wild sea songs and forces the company to sing a chorus.', evidence=panels[16]['book']),
    dict(id='cause-money', cause='Jim’s father mentions money.',
         effect='The captain roars and stares him out of the room.',
         evidence='If my father ever mentioned money, the captain roared and stared him out of the room.'),
    dict(id='cause-silence', cause='The captain flaps his hand on the table to mean silence.',
         effect='All voices stop but Dr. Livesey’s.', evidence=panels[26]['book']),
]
book_quotes = [
    dict(id='quote-captain-silence', quote='Silence there, between decks!', who='The captain', options=['The captain', 'The doctor', 'Father'], pg=5,
         attribution='The captain glared at him, flapped his hand again, and yelled: “Silence there, between decks!”'),
    dict(id='quote-doctor-answer', quote='Were you addressing me, sir?', who='The doctor', options=['The captain', 'The doctor', 'Father'], pg=5,
         attribution='“Were you addressing me, sir?” says the doctor.'),
    dict(id='quote-doctor-watch', quote='I’ll have an eye on you day and night,', who='The doctor', options=['The captain', 'The doctor', 'Father'], pg=7,
         attribution='“I’ll have an eye on you day and night,” said the doctor.'),
]

lesson = dict(meta=dict(standard=2, pages='1 to 7', requireRefs=True), sections=sections, panels=panels,
              vocab=vocab, cards=list(vocab), matchWords=True,
              mc=dict(mode='boss', intro='Practice questions written for this comic from the book. Follow the stranger’s arrival, Jim’s task, and the doctor’s courage.', items=mc),
              tf=dict(mode='fib', intro='Practice written for this comic. Check each claim against the book.', items=tf),
              fill=fill, qa=qa, deep=deep, order=order, cause=cause, bookQuotes=book_quotes,
              comicSays=dict(panels=[5, 6, 7, 13, 20, 29, 31, 34], alias={}),
              badge=dict(name='Watchful Reader of the Admiral Benbow'))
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
exceptions = [f'vocab|{key}|Meaning written for this comic and checked in the Reader context, printed p. {pg}.'
              for key, word, definition, pg in vdefs if key != 'spanish-main']
exceptions += [
    'neg|mc-1|The opening sentence says keeping nothing back but the bearings. The positive answer correctly names the one withheld detail.',
    'neg|mc-12|Nothing but patches means the coat is covered in patches. The marked answer correctly says he patches it himself.',
]
(W / 'align-exceptions.txt').write_text('\n'.join(exceptions) + '\n')
(W / 'PANEL-PLAN.md').write_text('''# Chapter 1 panel plan\n\n35 pictures in Reader order: A 8 arrival panels; B 7 lookout panels; C 7 fear-at-the-inn panels; D 6 doctor-visit panels; E 7 confrontation panels. Fourteen core panels cover every section. The first six pictures establish the pilot through Jim’s writing, the arrival, a hand detail, the song, the knock and the quiet-cove question.\n\n19 Boss practice questions, 10 Fact-or-Fib practice items, two checkpoint items per section, 8 book-word fill-ins, 8 vocabulary cards, 4 core guide Q&A questions, and 4 deep questions (why, compare, whatif, judge). Games: event order, cause/effect, word match, comic speakers and three actual book quotations. No map is needed: no geographical location or bearing is supplied by this chapter.\n\nScored items are original Reader practice, not official tests. Q&A questions and Q1–3 models preserve the guide wording exactly; Q4 is an evidenced sample. First-person narration is marked as Jim’s voice, especially his belief about his father’s death. Nightmares and stories are represented through reactions, never literal apparitions or graphic events.\n''')
readme = ['# Chapter 1: panel-to-page rows', '', '| Panel | Picture | Printed Reader page | Main idea |', '|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['', '## Teacher Guide and Reader decisions', '',
           '- All four study questions are copied word for word from guide PDF p.10. Q1–3 retain their printed answers, including the guide’s typos; Q4 has no answer, so its model is a labeled sample with Reader evidence.',
           '- Q2’s printed answer identifies the sailors and the man with one leg but does not supply a motive. A separate child-facing reading note says Chapter 1 has not yet revealed why he hides. The guide answer itself is unchanged.',
           '- The guide summary says Jim is not afraid of the captain. The Reader says he is far less afraid than anyone else (pp.3–4). The comic preserves the relative claim and does not call Jim fearless.',
           '- Jim’s statement that terror hastened his father’s death (p.4) is presented as his belief. This chapter’s pictures do not show his father dying.',
           '- The captain is called the captain throughout the child-facing chapter. His later name and the identity of the one-legged man are not revealed early. Nightmare imagery shows sleeping Jim, not a real visitor or supernatural figure.',
           '- Cross-page quotations cite both pages: arrival and hand detail pp.1–2, Jim’s lesser fear pp.3–4, and the very-ill father pp.4–5. Printed p.6 contains no narrative text.',
           '- No official MC/TF or vocabulary scoring keys exist. All scored quiz and Fact-or-Fib items are Practice; fill-ins use src:book because the renderer distinguishes book sentences from official guide exercises. keys.json is unchanged with answers:{}.',
           '- The Spanish Main definition is the Reader sidebar verbatim. Other definitions are labeled meanings written for this comic and documented in align-exceptions.txt.',
           '- The threat of hanging remains in quoted source and text; art contains no hanging, blood, blade contact or injury. The knife is kept away from bodies. The captain’s sea song and stories are never drawn as literal dead-men scenes.',
           '- Cropped groups of inn guests illustrate the unspecified company, without asserting its full count. Taylor appears only during the doctor’s conversation. Clothes, faces and inn details are art continuity, never quiz facts.',
           '- No map: the opening deliberately withholds bearings, and Chapter 1 provides no coordinate-based lesson.', '']
(W / 'readme-rows.md').write_text('\n'.join(readme))
print(f'Chapter 1: {len(panels)} panels; {len(core)} core; {len(mc)} Boss; {len(tf)} Fact/Fib; 8 fill-ins; 4 guide Q&A; 4 deep questions.')
