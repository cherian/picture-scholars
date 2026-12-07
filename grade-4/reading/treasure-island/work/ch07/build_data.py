#!/usr/bin/env python3
"""Treasure Island 7: the verified Reader controls every lesson fact."""
import os
import json
import re
from pathlib import Path

W = Path(__file__).resolve().parent
UNIT = W.parent.parent
CH = UNIT / 'ch07-go-to-bristol'
EDGE = (' ONLY the people this scene names appear; no extra onlookers. '
        'No animals, vessels, buildings or distant houses unless this scene names them. '
        'One continuous full-bleed illustration, painted naturally to all four edges. '
        'ABSOLUTELY NO TEXT, letters, numbers, labels, frame, border, margin or blank band. '
        'Keep all faces and main action below the upper 30 percent; the same setting continues quietly above. '
        'No pirate flags, skull decorations, eye patches, peg legs, treasure piles or supernatural figures.')
sections = {'a': 'Waiting and sea dreams', 'b': 'A ship and a cook',
            'c': 'More news in the letter', 'd': 'Leaving home', 'e': 'Bristol at last'}
# sec, page, slug, caption, exact book passage, scene, speaker, bubble
rows = [
('a', 46, 'waiting', 'Getting ready for sea takes longer than the squire expected.',
 'It was longer than the squire imagined before we were ready for the sea.',
 '{JIM} sits alone waiting in a plain room at the Hall. His hands rest in his lap and his gaze is thoughtful. No map, ship or adventure appears.',
 'Jim', 'We had to wait longer.'),
('a', 46, 'doctor-london', 'Dr. Livesey goes to London to find a physician to take over his work while he is away.',
 'The doctor had to go to London for a physician to take charge of his practice.',
 'Close portrait of {DR_LIVESEY}, an attentive doctor preparing to be away from his work. Plain indoor wall, no other person, medical equipment or invented London landmark. This is a portrait accompanying the account of his journey, not a new meeting.',
 'Jim', 'The doctor needed someone to take his place.'),
('a', 46, 'redruth-at-hall', 'Jim stays at the Hall with Redruth, the gamekeeper. His mind is full of the coming voyage.',
 'The squire was hard at work at Bristol, and I lived at the Hall under the charge of old Redruth, the gamekeeper, full of sea dreams.',
 '{JIM} stands beside {TOM_REDRUTH} in a modestly furnished room at the Hall. Redruth watches over the boy, who looks thoughtful. Exactly two people; no dream scene or ship.',
 'Jim', 'Redruth looked after me at the Hall.'),
('a', 46, 'remembering-map', 'Jim thinks about the map. He remembers all its details.',
 'I brooded over the map, all the details of which I well remembered.',
 'Close portrait of {JIM} alone, resting his chin in his hands and concentrating on a memory in a plain room at the Hall. NO visible paper, map, diagram, island outline or imagined landscape.',
 'Jim', 'I remembered the map’s details.'),
('a', '46-47', 'imagined-adventures', 'Jim explores the island in his imagination. The real adventures will be stranger and more tragic.',
 'I approached that island in my fancy from every direction, and explored every acre of its surface. I climbed the Spyglass a thousand times, and enjoyed the most wonderful views. Sometimes the isle was thick with savages, sometimes full of dangerous animals. But nothing occurred to me so strange and tragic as our actual adventures.',
 '{JIM} alone gazes dreamily out of a window at the Hall; only quiet sky is visible outside. This shows him imagining, not the island itself. No imagined inhabitants, animals, island, fantasy figures or thought-bubble art.',
 'Jim', 'I could only imagine what lay ahead.'),
('a', 47, 'letter-arrives', 'After weeks of waiting, a letter comes for Dr. Livesey. A note says it may be opened while he is away.',
 'So the weeks passed, till a letter came for Dr. Livesey, with a note to open it in his absence:',
 '{JIM} holds an unfolded letter low in his hands at the Hall, with {TOM_REDRUTH} beside him. View paper only from the back so no writing appears. Exactly two people, no doctor or messenger.',
 'Jim', 'At last, a letter from Bristol!'),
('b', 47, 'hispaniola', 'The squire’s letter says the Hispaniola is a schooner, lying at anchor and ready for sea.',
 'The ship lies at anchor, ready for sea. You never imagined a sweeter schooner. A child might sail her. Her name is Hispaniola.',
 '{HISPANIOLA} alone lies at anchor on quiet water at Bristol. Show a consistent wooden sailing schooner with two masts and furled sails; no other vessels, people, lettering or flags. This illustrates the ship described in the letter.',
 'Jim', 'Our ship was called Hispaniola.'),
('b', 47, 'blandlys-help', 'Trelawney writes that his old friend Blandly helped him get the ship.',
 'I got her through my old friend Blandly.',
 '{SQUIRE_TRELAWNEY} sits alone at a plain table in his Bristol inn writing a letter. Paper is angled away with no visible marks. No imagined portrait of Blandly or ship appears.',
 'Squire Trelawney', 'Blandly helped me find her.'),
('b', 47, 'treasure-news', 'The letter reveals that people in Bristol have heard about the treasure voyage.',
 'The fellow literally slaved in my interest, and so did every one in Bristol, as soon as they got wind of the port we sailed for – treasure, I mean.',
 'Close view of {JIM} alone reading the letter at the Hall, eyebrows lifted as he learns what the squire has written. The back of the sheet faces the viewer. No treasure, crowd or extra scene.',
 'Jim', 'Bristol had heard about the treasure.'),
('b', 47, 'finding-crew', 'At first, Trelawney struggles to find sailors. He wants twenty men.',
 'At first, finding a crew troubled me. I wanted twenty men, and I had difficulty finding half a dozen, till fortune brought me the man I required.',
 '{SQUIRE_TRELAWNEY} stands alone on a quiet part of {BRISTOL_DOCKS}, looking thoughtful about hiring a crew. Limit the view to him, the quay and water. No ships, other people or numerical symbols.',
 'Squire Trelawney', 'Finding a crew was difficult.'),
('b', 47, 'meeting-silver', 'On the dock, Trelawney meets a man who keeps a public house and knows Bristol’s sailors.',
 'I fell into talk with him on the dock. He keeps a public house and I found he knew all the seafaring men in Bristol.',
 '{SQUIRE_TRELAWNEY} stands talking with {LONG_JOHN_SILVER} on a quiet dock. Silver balances on his right leg with a crutch under his left shoulder, his left leg absent close to the hip. Exactly two adults; no ships, tavern, parrot or other people in the crop.',
 'Squire Trelawney', 'He knew the seafaring men in Bristol.'),
('b', '47-48', 'hired-as-cook', 'The squire feels for Silver and hires him as the ship’s cook.',
 'I was monstrously touched, and engaged him on the spot to be ship’s cook.',
 'Waist-up view of {SQUIRE_TRELAWNEY} speaking warmly to {LONG_JOHN_SILVER} on the dock. Silver has his left crutch under his shoulder. Exactly two people, no handshake or food, parrot, weapons, flag or ship in the crop.',
 'Squire Trelawney', 'You shall be our ship’s cook.'),
('c', 48, 'reported-leg-loss', 'The letter says Silver lost a leg serving his country. That is what Trelawney reports, not proof of how it happened.',
 'Long John Silver he is called, and has lost a leg in his country’s service.',
 '{JIM} reads the back-facing letter beside {TOM_REDRUTH} at the Hall. Exactly these two people; do not depict a battle, injury, soldier, Silver, missing limb or any imagined history.',
 'Jim', 'That was the squire’s account.'),
('c', 48, 'tough-old-salts', 'Trelawney and Silver gather a crew of experienced sailors. The squire boasts about their strength.',
 'Between Silver and myself we got together a company of the toughest old salts imaginable – I declare we could fight a frigate.',
 '{SQUIRE_TRELAWNEY} and {LONG_JOHN_SILVER} stand at a dock facing exactly three ordinary adult sailors, shown as a cropped portion of the recruited crew, not its total. Silver has no left leg and uses a left crutch. No weapons, fight, enemy ship or parrot.',
 'Squire Trelawney', 'What a crew of old salts!'),
('c', 48, 'two-men-dismissed', 'Silver gets rid of two men already hired. He tells Trelawney they are the wrong sort for the voyage.',
 'Long John even got rid of two men I had already engaged, showing me that they were just the sort of freshwater swabs we had to fear in an adventure of importance.',
 '{LONG_JOHN_SILVER} stands supported by his left crutch on a Bristol dock while exactly two unnamed adult sailors walk away. {SQUIRE_TRELAWNEY} stands beside Silver. Exactly four people; no fight, threat, weapons or extra crew.',
 'Jim', 'Silver rejected two of the squire’s men.'),
('c', 48, 'eager-to-sail', 'Trelawney says he is healthy and cheerful. Still, he is impatient to get under way.',
 'I am in magnificent health and spirits, eating like a bull, sleeping like a tree, yet I shall not enjoy a moment till we are under way.',
 '{SQUIRE_TRELAWNEY} alone at his Bristol inn table leans forward eagerly as he writes his letter. Paper faces away. No literal bull, tree, ship, food or sleeping figure.',
 'Squire Trelawney', 'I long to get under way.'),
('c', 48, 'backup-plan', 'If the party has not returned by the end of August, Blandly is to send another ship after them.',
 'P.S. Blandly is to send another ship after us if we don’t turn up by the end of August.',
 'Close view of {JIM} alone reading the back-facing letter with a thoughtful expression. Quiet Hall interior. This is a conditional plan, so do not show a rescue ship, calendar or event that has not occurred.',
 'Jim', 'Blandly had a plan if we were late.'),
('c', 48, 'captain-and-mate', 'Blandly finds the captain. Silver finds the mate, whom Trelawney calls very competent.',
 'He found an admirable fellow for captain – a stiff man, but, in all other respects, a treasure. Long John Silver unearthed a very competent mate.',
 '{SQUIRE_TRELAWNEY} alone at the Bristol inn table adds to his letter with a pen. View paper from the blank reverse. No new captain or mate is depicted before his description in the next chapters.',
 'Squire Trelawney', 'We have a captain and a mate.'),
('c', 48, 'silver-at-home', 'The letter mentions Silver’s bank account. His wife will manage their inn while he is away.',
 'Silver is a man of substance – he has a bank account, which has never been overdrawn. He leaves his wife – a woman of color – to manage the inn.',
 'Silver’s wife, an ordinary adult woman of color in plain eighteenth-century English innkeeper’s clothing, stands alone tending a simple tavern counter. Her nationality and culture are unspecified. No money, bank ledger, written sign, Silver, parrot or customers appear.',
 'Jim', 'His wife would manage the inn.'),
('d', 49, 'jims-glee', 'The letter fills Jim with glee: great joy.',
 'You can fancy the excitement the letter brought me. I was beside myself with glee.',
 '{JIM} smiles broadly at the Hall, holding the letter with its blank reverse to the viewer. Exactly Jim, no other person or imagined adventure.',
 'Jim', 'I was beside myself with glee!'),
('d', 49, 'home-again', 'The next morning, Jim and Redruth walk to the Admiral Benbow. Jim finds his mother well and cheerful.',
 'The next morning Redruth and I set out on foot for the “Admiral Benbow.” There I found my mother in good health and spirits.',
 '{JIM} and {TOM_REDRUTH} stand at the doorway of {ADMIRAL_BENBOW}, greeted by {MRS_HAWKINS}, healthy and cheerful. Exactly these three people, no captain, father, coach or sailors.',
 'Jim', 'Mother was in good health and spirits.'),
('d', 49, 'new-armchair', 'The squire has repaired the inn and added a beautiful armchair for Jim’s mother.',
 'The squire had had everything repaired, and added a beautiful armchair for mother.',
 '{MRS_HAWKINS} sits comfortably in a well-made wooden armchair inside the repaired {ADMIRAL_BENBOW}. Exactly one person; clean repaired room, no workmen, squire or tools.',
 'Jim', 'The squire had added an armchair for her.'),
('d', 49, 'apprentice', 'The squire also finds an apprentice to help Jim’s mother while Jim is away.',
 'He found her an apprentice to help while I was gone.',
 '{JIM} sees an unnamed young male apprentice standing beside {MRS_HAWKINS} inside {ADMIRAL_BENBOW}. The apprentice wears ordinary working clothes and looks inexperienced but is not mocked. Exactly three people; no squire or Redruth in the crop.',
 'Jim', 'Another boy would help Mother.'),
('d', 49, 'first-tears', 'Seeing the apprentice makes Jim think about the home he is leaving. For the first time, he cries about going.',
 'On seeing that boy I understood, for the first time, my situation. I had thought up to that moment of the adventures before me, not at all of the home that I was leaving. And now, at the sight of this clumsy stranger who was to stay here in my place, I had my first attack of tears.',
 'Close portrait of {JIM} alone in {ADMIRAL_BENBOW}, with quiet tears as he realizes he will leave home. The apprentice and mother are outside the crop. No death scene, threat or physical injury.',
 'Jim', 'I was leaving my home behind.'),
('d', 49, 'goodbye', 'The next day after dinner, Jim says goodbye to his mother, the cove, and the old inn.',
 'The next day, after dinner, I said goodbye to mother and the cove where I had lived since I was born, and the dear old “Admiral Benbow.”',
 '{JIM} faces {MRS_HAWKINS} at the doorway of {ADMIRAL_BENBOW}, saying a quiet goodbye with the cove visible beyond. Exactly these two people; no death, coach, ship or crowd.',
 'Jim', 'Goodbye, Mother. Goodbye, dear old inn.'),
('e', 49, 'mail-coach', 'The mail coach picks up Jim and Redruth at dusk. They reach Bristol after daybreak.',
 'The mail coach picked us up about dusk at the “Royal George” on the heath, and we arrived in Bristol after daybreak.',
 '{JIM} and {TOM_REDRUTH} sit side by side inside an eighteenth-century mail coach at dusk. View entirely inside the coach, with quiet dim sky through one window. Exactly two passengers in the crop; no driver, horses, lettering or extra passengers.',
 'Jim', 'We traveled through the night.'),
('e', 49, 'dockside-inn', 'Trelawney has stayed at an inn beside the docks so he can oversee work on the schooner.',
 'Mr. Trelawney had stayed at an inn along the docks to superintend the work on the schooner.',
 '{SQUIRE_TRELAWNEY} stands at an open window of a modest Bristol dockside inn looking toward {HISPANIOLA}, a two-masted schooner lying at anchor on the water beyond the dock. One person, one ship, no other vessels, figures, lettering or flags.',
 'Jim', 'The squire had watched over the work.'),
('e', 49, 'ships-at-quays', 'Ships of many sizes and kinds line Bristol’s quays.',
 'Along the quays lay ships of all sizes and rigs and nations.',
 'Wide view of {BRISTOL_DOCKS} focused on several eighteenth-century sailing vessels of varied sizes and sail arrangements moored along the quay. No visible people, national flags, text, steam, engines or modern cranes.',
 'Jim', 'So many ships, so many kinds!'),
('e', 49, 'sailors-working', 'Jim hears sailors singing. On another ship, men work high in the rigging, the ropes that support the masts and sails.',
 'In one, sailors were singing at their work. In another, men aloft were hanging to threads that seemed no thicker than a spider’s.',
 'A low-angle view of exactly two adult sailors high in the rigging of a wooden sailing ship at Bristol, a cropped portion of its working crew. Each is securely supported by rope rigging. Their bodies remain in the lower two-thirds with calm sky above. No Jim, spider, musical symbols or other people.',
 'Jim', 'Men worked high above the deck.'),
('e', 51, 'tar-and-salt', 'Jim has lived by the shore all his life, but Bristol makes the sea seem new. He notices the smell of tar and salt.',
 'Though I had lived by the shore all my life, I seemed never to have been near the sea till then. The smell of tar and salt was something new.',
 '{JIM} stands alone on a Bristol quay looking around with fresh delight. Show only nearby tarred ship ropes and salt water beside the quay, no extra people, whole ship, sea creatures or buildings.',
 'Jim', 'Even the smell felt new to me.'),
('e', 51, 'figureheads-and-sailors', 'Figureheads and old sailors delight Jim. He notices earrings, tarry pigtails, and the sailors’ clumsy walk.',
 'I saw the most wonderful figureheads, and old sailors with rings in their ears, and tarry pigtails, and their swaggering, clumsy sea walk. If I had seen as many kings, I could not have been more delighted.',
 '{JIM} watches exactly two old sailors with ear rings and tarry pigtails walking along a Bristol quay. A single carved human figurehead projects from the bow of one moored wooden ship. Exactly three people, no kings, pirate accessories, text or extra vessels.',
 'Jim', 'I could hardly have been more delighted.'),
('e', 51, 'sail-tomorrow', 'The squire appears in blue cloth, dressed like a sea officer. The doctor is back, and they will sail tomorrow.',
 'While I was still in this delightful dream, we met Squire Trelawney, dressed like a sea officer, in stout blue cloth, with an excellent imitation of a sailor’s walk. “Here you are,” he cried, “and the doctor came last night from London. Bravo! The ship’s company is complete! We sail tomorrow!”',
 '{SQUIRE_TRELAWNEY}, tall and wearing stout blue cloth like a sea officer, greets {JIM} and {TOM_REDRUTH} on a Bristol quay. Exactly these three people. The squire has an eager expression and a sailor-like walk; no doctor, ship, flag or other people in the crop.',
 'Squire Trelawney', 'We sail tomorrow!'),
]
core = {1,3,4,6,7,11,12,13,15,19,20,24,26,32}
panel_words = {3:['gamekeeper'],7:['schooner'],11:['public-house'],14:['old-salts'],18:['competent'],20:['glee'],23:['apprentice'],27:['superintend'],28:['quay'],31:['figurehead']}
panels = []
scenes = []
for n,(sec,pg,slug,caption,book,scene,who,bubble) in enumerate(rows,1):
    b = dict(who=who,kind='speech',text=bubble,x=4,y=4,w=70,sx=30)
    if who == 'Jim': b['notail'] = True
    p = dict(n=n,sec=sec,pg=pg,img=f'{n:02d}-{slug}.webp',alt=caption,caption=caption,book=book,bubbles=[b])
    if n in core: p['core'] = True
    if n in panel_words: p['vocab'] = panel_words[n]
    panels.append(p)
    scenes.append((os.path.splitext(p['img'])[0],scene+EDGE))

quiz = [
 (2,'Why does Dr. Livesey go to London?', ['To buy a larger schooner','For a physician to take charge of his practice','To search for an old sailor','To collect a treasure map'],1,'A physician will take charge of his practice.'),
 (3,'Who looks after Jim at the Hall?', ['Blandly','Long John Silver','Old Redruth, the gamekeeper','The squire’s mate'],2,'Jim lives under the charge of old Redruth, the gamekeeper.'),
 (4,'What does Jim remember in detail?', ['The crew’s wages','The doctor’s office','A song from Bristol','The map'],3,'Jim remembers all the details of the map.'),
 (7,'What is the schooner called?', ['Hispaniola','Royal George','Admiral Benbow','Spyglass'],0,'Her name is Hispaniola.'),
 (8,'Who helps Trelawney get the ship?', ['The apprentice','His old friend Blandly','Jim’s mother','Redruth'],1,'Trelawney got her through his old friend Blandly.'),
 (10,'How many men does the squire want for his crew?', ['Two men','Ten men','Twenty men','A hundred men'],2,'The squire writes that he wanted twenty men.'),
 (12,'What job does Trelawney give Silver?', ['Gamekeeper','Physician','Captain','Ship’s cook'],3,'The squire engages Silver as ship’s cook.'),
 (15,'How many already hired men does Silver get rid of?', ['Two men','Twenty men','Half a dozen men','Every man'],0,'Silver got rid of two men the squire had already engaged.'),
 (17,'When must they return to avoid Blandly sending another ship?', ['By the first spring storm','By the end of August','Before the next full moon','At Christmas'],1,'Blandly is to send another ship if they do not turn up by the end of August.'),
 (18,'Who finds a competent mate?', ['The doctor','Jim','Long John Silver','Redruth'],2,'Long John Silver unearthed a very competent mate.'),
 (19,'Who will manage Silver’s inn?', ['The squire','Blandly','The captain','His wife'],3,'Silver leaves his wife to manage the inn.'),
 (22,'What does the squire add for Jim’s mother?', ['A beautiful armchair','A brass telescope','A large sea chest','A new sailing boat'],0,'The squire added a beautiful armchair for her.'),
 (23,'Whom does the squire find to help while Jim is away?', ['A physician','An apprentice','A ship’s mate','An old pirate'],1,'He finds her an apprentice to help.'),
 (24,'What does seeing the apprentice make Jim think about?', ['The treasure’s weight','The price of the ship','The home he is leaving','The captain’s commands'],2,'Jim thinks of the home he is leaving.'),
 (26,'How do Jim and Redruth travel to Bristol?', ['On foot the whole way','In a sailing boat','On horseback','In the mail coach'],3,'The mail coach picks them up at dusk and they arrive after daybreak.'),
 (30,'What new smells does Jim notice?', ['Tar and salt','Roses and apples','Smoke and spices','Rain and grass'],0,'The smell of tar and salt is something new to him.'),
 (32,'When does Trelawney say they will sail?', ['At the end of August','Tomorrow','After another month','That same night'],1,'Trelawney says they sail tomorrow.'),
]
mc=[]
counts={}
for i,(pn,q,o,a,why) in enumerate(quiz,1):
    p=panels[pn-1]
    ev = p['book']
    if pn==7: ev='Her name is Hispaniola.'
    if pn==18: ev='Long John Silver unearthed a very competent mate.'
    if pn==19: ev='He leaves his wife – a woman of color – to manage the inn.'
    if pn==30: ev='The smell of tar and salt was something new.'
    item=dict(id=f'mc-{i}',q=q,o=o,a=a,why=why+f' (p. {p["pg"]}).',src='Practice',evidence=ev,pg=p['pg'],panel=pn)
    if counts.get(p['sec'],0)<2:item['sec']=p['sec']
    counts[p['sec']]=counts.get(p['sec'],0)+1
    mc.append(item)
fib=[
 (3,'Jim stays at the Hall under Redruth’s charge.',True,'Redruth is the gamekeeper who looks after Jim.'),
 (7,'The schooner is called the Royal George.',False,'The schooner’s name is Hispaniola.'),
 (12,'Silver is hired as ship’s cook.',True,'Trelawney engages him on the spot as cook.'),
 (15,'Silver gets rid of twenty men already hired by the squire.',False,'He gets rid of two men.'),
 (19,'Silver’s wife will manage the inn.',True,'The letter says his wife will manage it.'),
 (22,'The squire adds a beautiful sea chest for Jim’s mother.',False,'He adds a beautiful armchair.'),
 (24,'Seeing the apprentice makes Jim cry about leaving home.',True,'Jim thinks of the home he is leaving and has his first attack of tears.'),
 (26,'Jim and Redruth arrive in Bristol after daybreak.',True,'The mail coach picked them up about dusk; they arrive after daybreak.'),
 (32,'Trelawney is dressed in stout red cloth at Bristol.',False,'He is dressed in stout blue cloth.'),
 (32,'The squire announces that they will sail tomorrow.',True,'He says the company is complete and they sail tomorrow.'),
]
tf=[]
for i,(pn,s,a,why) in enumerate(fib,1):
    p=panels[pn-1]
    ev=p['book'] if pn!=19 else 'He leaves his wife – a woman of color – to manage the inn.'
    tf.append([s,a,('True. ' if a else 'Fib. ')+why+f' (p. {p["pg"]}).',dict(id=f'tf-{i}',src='Practice',evidence=ev,pg=p['pg'],panel=pn)])

vdefs=[
 ('gamekeeper','gamekeeper','A person who looks after wild animals kept for hunting.',46),
 ('schooner','schooner','A sailing ship with two or more masts.',47),
 ('public-house','public house','An inn or tavern where people can buy drinks.',47),
 ('old-salts','old salts','Sailors with much experience at sea.',48),
 ('competent','competent','Able to do a job well.',48),
 ('glee','glee','Great joy.',49),
 ('apprentice','apprentice','A young person who learns a job by helping someone do it.',49),
 ('superintend','superintend','To watch over work and be in charge of it.',49),
 ('quay','quay','A place beside the water where ships load and unload.',49),
 ('figurehead','figurehead','A carved figure at the front of a ship.',51),
]
vocab={k:dict(w=w,d=d,src=f'Meaning written for this comic from the Reader context (p. {pg}).') for k,w,d,pg in vdefs}
fill=dict(title='Fill in the book’s words',intro='Practice written for this comic. Complete each book sentence. One word in each bank is extra.',banks=[])
fill_groups=[[
 (7,'Hispaniola','Her name is Hispaniola.'),
 (10,'twenty','I wanted twenty men, and I had difficulty finding half a dozen, till fortune brought me the man I required.'),
 (18,'competent','Long John Silver unearthed a very competent mate.'),
 (20,'glee','I was beside myself with glee.')],[
 (22,'armchair','The squire had had everything repaired, and added a beautiful armchair for mother.'),
 (23,'apprentice','He found her an apprentice to help while I was gone.'),
 (27,'superintend','Mr. Trelawney had stayed at an inn along the docks to superintend the work on the schooner.'),
 (30,'salt','The smell of tar and salt was something new.')]]
for bi,grp in enumerate(fill_groups,1):
    bank=dict(id=f'fill-bank-{bi}',title=f'Book words {bi}',extra=['physician' if bi==1 else 'captain'],items=[])
    for pn,ans,s in grp:
        bank['items'].append(dict(id=f'fill-{pn}',src='book',practice=True,pg=panels[pn-1]['pg'],s=re.sub(r'\b'+re.escape(ans)+r'\b','___',s,count=1),a=[ans]))
    fill['banks'].append(bank)

keys=json.loads((W/'keys.json').read_text())
qa=dict(title='Answer in your own words',intro='The first three questions are word for word from Alice R. Marshall’s Teacher’s Guide. Models 2 and 3 are its printed answers. Models 1 and 4, and question 4, were written for this comic from the book.',items=[])
checks={1:[('Jim remembers the map in detail.',46),('He imagines exploring the island.','46-47')],2:[('The letter says he lost a leg in his country’s service.',48),('This is what the squire tells the doctor.',48)],3:[('Silver keeps a public house.',47),('He runs an inn.',48)]}
qae={}
for i in range(1,4):
    r=keys['studyResponses'][f'tg-ch07-q{i}']
    model=r['response']
    if i==1:model='Jim remembers the map’s details and imagines exploring every acre of the island. He has sea dreams while Redruth looks after him.'
    q=dict(id=f'qa-{i}',core=True,tgq=i,tgSection='Questions on Chapter 7: I Go to Bristol',q=r['question'],model=model,modelSrc='sample' if i==1 else 'tg',look=[dict(point=t,pg=pg) for t,pg in checks[i]])
    if i==1:q['note']='This sample stays within Chapter 7. The frightening inhabitants and animals Jim imagines are assumptions, not facts about the island.'
    if i==2:q['note']='This is what the squire’s letter reports. Chapter 7 does not independently establish how Silver lost his leg.'
    qa['items'].append(q)
qae['qa-1']=[[46,panels[2]['book']],[46,panels[3]['book']],['46-47',panels[4]['book']]]
qae['qa-2']=[[48,panels[12]['book']]]
qae['qa-3']=[[47,panels[10]['book']]]
qa['items'].append(dict(id='qa-4',core=True,src='Practice',q='Why does Jim cry when he sees the apprentice?',model='The apprentice will stay in Jim’s place. Seeing him makes Jim think about the home he is leaving, instead of only the adventures before him.',modelSrc='sample',look=[dict(point='The boy will stay in Jim’s place.',pg=49),dict(point='Jim now thinks about leaving home.',pg=49)]))
qae['qa-4']=[[49,panels[23]['book']]]

deep=[
 dict(id='deep-why',level='why',q='Why does the same voyage bring Jim both glee and tears?',starter='Jim feels glee because... but he cries when...',premises=[dict(text=panels[19]['book'],pg=49),dict(text=panels[23]['book'],pg=49)],look=[dict(point='The excitement the letter brings.',pg=49),dict(point='The sight of the boy who will stay in Jim’s place.',pg=49)],talk='Can you look forward to something and still feel sad about leaving?'),
 dict(id='deep-compare',level='compare',q='Compare Jim’s sea dreams at the Hall with his delight in Bristol.',starter='At the Hall Jim imagines... In Bristol he sees...',premises=[dict(text=panels[3]['book'],pg=46),dict(text=panels[30]['book'],pg=51)],look=[dict(point='His remembered map and imagined adventures.',pg='46-47'),dict(point='The figureheads and old sailors he actually sees.',pg=51)],talk='Which details come from Jim’s imagination, and which does he see?'),
 dict(id='deep-whatif',level='whatif',q='What might Jim have felt if he had left home before meeting the apprentice?',starter='Without seeing the boy, Jim might...',premises=[dict(text=panels[23]['book'],pg=49)],look=[dict(point='He might keep thinking mainly of the coming adventures.',pg=49),dict(point='He might still miss home later; explain your possibility.',pg=49)],talk='A prediction is your idea, not an extra event in the book.'),
 dict(id='deep-judge',level='judge',q='Does the squire seem ready for the voyage? Use two details and explain your view.',starter='I think he seems... because...',premises=[dict(text=panels[6]['book'],pg=47),dict(text=panels[8]['book'],pg=47),dict(text=panels[16]['book'],pg=48)],look=[dict(point='The ready ship and the backup plan.',pg='47-48'),dict(point='News of the treasure spreading through Bristol.',pg=47)],talk='You may weigh the preparations and the shared news differently. Support either view with the chapter.'),
]
order=dict(title='From letter to Bristol',prompt='Follow Jim’s journey after the letter arrives.',steps=[])
for i,(pn,t) in enumerate([(6,'After weeks, a letter comes for Dr. Livesey.'),(21,'The next morning, Jim and Redruth go to the Admiral Benbow.'),(25,'The next day after dinner, Jim says goodbye.'),(26,'The coach picks them up at dusk and reaches Bristol after daybreak.'),(32,'In Bristol the squire announces that they sail tomorrow.')],1):
    s=dict(id=f'event-{i}',text=t,evidence=panels[pn-1]['book'])
    if i>1:s['after']=f'event-{i-1}'
    order['steps'].append(s)
cause=[
 dict(id='cause-letter',cause='The letter brings exciting news.',effect='Jim is beside himself with glee.',evidence=panels[19]['book']),
 dict(id='cause-apprentice',cause='Jim sees the stranger who will stay in his place.',effect='He has his first attack of tears.',evidence='And now, at the sight of this clumsy stranger who was to stay here in my place, I had my first attack of tears.'),
 dict(id='cause-backup',cause='If they do not turn up by the end of August...',effect='Blandly is to send another ship after them.',evidence=panels[16]['book'],effectFirst=True),
]
book_quotes=[dict(id='quote-squire-departure',quote='We sail tomorrow!',who='Squire Trelawney',options=['Squire Trelawney','Redruth','Jim'],pg=51,attribution=panels[31]['book'])]
lesson=dict(meta=dict(standard=2,pages='46 to 51',requireRefs=True),sections=sections,panels=panels,
            vocab=vocab,cards=list(vocab),matchWords=True,
            mc=dict(mode='boss',intro='Practice written for this comic from the book. Follow the preparations and Jim’s journey to Bristol.',items=mc),
            tf=dict(mode='fib',intro='Practice written for this comic. Check each claim against the book.',items=tf),
            fill=fill,qa=qa,deep=deep,order=order,cause=cause,bookQuotes=book_quotes,
            comicSays=dict(panels=[3,8,10,11,12,14,16,32],alias={}),badge=dict(name='Bristol Bound Reader'))
if (W/'layout-fixes.json').exists():
    fixes=json.loads((W/'layout-fixes.json').read_text())
    for p in panels:
        for idx,vals in fixes.get(Path(p['img']).stem,{}).items():p['bubbles'][int(idx)].update(vals)
CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=1)+';\n')
(W/'scenes.tsv').write_text(''.join(f'{slug}\t{s}\n' for slug,s in scenes))
(W/'qa-evidence.json').write_text(json.dumps(qae,ensure_ascii=False,indent=1)+'\n')
exceptions=[f'vocab|{k}|Definition written for this comic and checked against the Reader context on p. {pg}.' for k,w,d,pg in vdefs]
exceptions += ['neg|mc-9|The condition says if we do not turn up by the end of August. The answer names the deadline accurately.',
               'neg|mc-14|Not at all of the home describes Jim’s earlier outlook; seeing the apprentice makes him think about leaving it.',
               'neg|tf-7|The earlier not at all contrasts with Jim’s later tears. The true statement describes the later realization.']
(W/'align-exceptions.txt').write_text('\n'.join(exceptions)+'\n')
(W/'PANEL-PLAN.md').write_text('# Chapter 7 panel plan\n\n32 pictures in Reader order: A waiting and sea dreams 6; B ship and cook 6; C more letter news 7; D leaving home 6; E Bristol 7. Fourteen core panels cover all sections.\n\n17 Boss Practice questions, 10 Fact-or-Fib Practice items, 2 checkpoint questions per section, 8 fill-ins, 10 vocabulary cards, 4 core Q&A, four deep questions, order/cause/word-match/comic-speech/book-quotation games. No map: Jim remembers the map, and the pictures show him thinking rather than inventing its geography. One book-quotation question uses the chapter’s explicitly attributed spoken dialogue.\n')
notes=[
 'Guide questions 1–3 are word for word from PDF p.24. Q2–3 retain the printed models. Q1 uses an evidenced sample: the printed response reveals later stockade/coracle events and treats Jim’s imagined inhabitants as future encounters. The sample stays in this chapter and distinguishes imagination from fact.',
 'Q2 keeps “According to the squire’s letter” and an explicit note. No picture invents a patriotic battle or proves Silver’s story.',
 'Q4 is Reader-based Practice about Jim’s tears. All scored items are original Practice; keys.json has no official scoring keys and remains unchanged.',
 'Blandly’s extra ship is a conditional plan, not an event that has already happened. Trelawney’s claim that the crew could fight a frigate remains a boast; no battle is drawn.',
 'The squire’s letter mentions Silver’s bank account without treating wealth as proof of honesty. His wife is shown as an ordinary innkeeper; no nationality or culture is invented.',
 'The Reader’s unnumbered flow is divided into five lesson sections without changing event order. A memory of a map is illustrated through Jim’s expression, so no geographical map is needed.',
 'The requested Robin Hood work/ch16–21/build_data.py models are not present in this sparse worktree. The finished Robin Hood ch16 data.js and this unit’s completed ch01 build_data.py supply the structure.',
]
readme=['# Chapter 7 panel-to-page rows','','| Panel | Picture | Printed Reader page | Main idea |','|---|---|---|---|']
readme += [f'| {p["n"]} | {p["img"]} | {p["pg"]} | {p["caption"]} |' for p in panels]
readme += ['','## Teacher Guide and Reader decisions','']+['- '+s for s in notes]
(W/'readme-rows.md').write_text('\n'.join(readme)+'\n')
(W/'tg-edits.md').write_text('# Chapter 7 guide model decisions\n\nQ1 remains the exact guide question, but its answer is a labeled sample. The printed guide response anticipates later stockade and coracle events and assumes imagined island inhabitants will be encountered. The Chapter 7 sample confines itself to remembered map details and Jim’s imagination, supported on Reader pp.46–47. Q2 and Q3 model wording is unchanged. The sources and keys.json are unchanged.\n')
print(f'Authored {len(panels)} pictures, {len(mc)} Boss items, {len(tf)} Fact-or-Fib items.')
