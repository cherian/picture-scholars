#!/usr/bin/env python3
"""Rebuild Robin Hood Chapter 8 (Reader pp. 92–104).

The Reader is the sole story source. TG study questions are verbatim; their
answers are authored samples. Only List 2 words occurring in this chapter are
used (covet/coveted and vicinity), with Reader sentences for all fill-ins.
No pictures or shared unit files are changed by this script.
"""
import os
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIT = HERE.parent.parent
OUT = UNIT / 'ch08-allan-a-dale'
SCENES = []
SUFFIX = (' ONLY the people this scene names appear: no extra onlookers. '
          'No town, castle, houses or bridge anywhere unless this scene names them. '
          'Full-bleed painting to every edge: no border, frame line, white margin or text. '
          'Faces and main action below the upper quarter, with the same continuous scene above. '
          'No blood, wounds, injury detail or cruel contact.')


def say(text, who, x=3, y=4, w=44, sx=None):
    b = dict(who=who, kind='speech', text=text, x=x, y=y, w=w)
    if sx is not None:
        b['sx'] = sx
    return b


def think(text, who='Robin Hood', x=3, y=4, w=44):
    return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)


def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    n = len(SCENES) + 1
    img = f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(img)[0], scene + SUFFIX))
    p = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, caption=caption,
             bubbles=bubbles, book=book)
    if vocab:
        p['vocab'] = vocab
    if core:
        p['core'] = True
    return p


panels = [
    # a: A singing stranger — six pictures, pp. 92–94.
    P('a', '92-93', 'stew-friends', 'Friar Tuck and Much cook a steaming stew together.',
      'Friar Tuck and Much became friends over the stew pot. Much knew how to cook; Tuck knew herbs and woodland things that made a stew taste good. Together they made a meal the men could hardly stop eating!',
      [say('You know your herbs, good friar!', 'Much', x=3, sx=39), say('And you cook well!', 'Friar Tuck', x=54, sx=73)],
      'Friar Tuck and Much, the miller’s son, became good friends over the steaming stew they cooked together for the merry men that evening.',
      'At the woodland camp in {SHERWOOD}, {MUCH} stands at the left of a steaming stew pot over a small cooking fire; {TUCK} in {CLOAK} stands at the right, both chatting happily as they cook. Herbs lie beside the pot. Only these two men.'),
    P('a', 93, 'grace-and-mass', 'Friar Tuck says grace while Robin and the men sit by their meal.',
      'Tuck helped in another way too. He said <b>grace</b> over the food, and Robin answered, “Amen!” From then on the band always had <b>Mass on Sundays</b>.',
      [say('Amen!', 'Robin Hood', x=54, w=28)],
      'And the friar said grace, too, over the food, and Robin said “Amen!” And from then on they always had Mass on Sundays.',
      'At the forest camp meal in {SHERWOOD}, {TUCK} in {CLOAK} stands saying grace beside the pot of stew while {ROBIN}, {MUCH} and {JOHN} sit respectfully with their food. Depict the evening meal, not a church service.',
      vocab=['grace', 'mass'], core=True),
    P('a', 93, 'behind-a-tree', 'Robin steps behind an oak tree to listen to a singer.',
      'After supper, Robin walked through the wood with a full stomach and a kind heart. This time he did not stop the first passerby. He slipped behind a tree and listened.',
      [think('Someone is singing.')],
      'Instead he stepped behind a tree when he heard a man’s voice singing and waited.',
      'Evening in {SHERWOOD}: {ROBIN} quietly steps behind the trunk of a great oak and listens along an empty woodland path. Only Robin is visible; the singer is still out of view.'),
    P('a', 93, 'scarlet-minstrel', 'A cheerful young minstrel in scarlet sings and strums his harp.',
      'The stranger wore <b>scarlet</b>, like Will Scarlet, but his clothes were less fine. He had an honest face and a sweet voice. This <b>minstrel</b> played a harp and sang about the young woman he hoped to marry.',
      [say('She will wed me, back in town!', 'Allan-a-Dale', x=3, w=47)],
      'He was a sturdy yeoman of honest face, with a voice far sweeter than Will’s. He seemed to be a strolling minstrel.',
      'On a woodland path in {SHERWOOD}, {ALLAN} walks alone, singing with a happy honest face and strumming a small harp held in his hand. His scarlet clothing is simple and intact. No other people.',
      vocab=['yeoman', 'minstrel'], core=True),
    P('a', '93-94', 'let-him-pass', 'Robin watches the happy minstrel pass along the forest path.',
      'The song reminded Robin of Marian. He let the singer pass and wished the lovers a happy wedding. Even an outlaw could leave a happy lover in peace.',
      [think('May their wedding be a happy one.')],
      '“‘Tis not in me to disturb a lover this night,” he muttered, as a memory of Marian came back to him. “May their wedding be a happy one.”',
      'Evening in {SHERWOOD}: {ROBIN} stands beside his oak, smiling quietly as {ALLAN}, carrying his harp and dressed in intact scarlet clothes, walks away along the path. No Marian, no memory portrait, no extra person.',
      core=True),
    P('a', 94, 'bring-him-to-me', 'Robin tells his men about the minstrel at the forest camp.',
      'Back at camp, Robin told the men about the singer. If they saw him again, they were to bring him to Robin. Robin wanted to talk to him.',
      [say('If you see him, bring him to me.', 'Robin Hood', x=3, w=49)],
      '“If any of you set eyes on him after this,” he said finally, “bring him to me, for I wish to talk with him.”',
      'At the oak-tree camp in {SHERWOOD}, {ROBIN} tells {JOHN} and {MUCH} about the stranger he heard. Robin stands on the left, the two listeners on the right.'),

    # b: Allan's trouble — eight pictures, pp. 94–96.
    P('b', 94, 'changed-singer', 'Little John and Much see the minstrel drooping along in torn clothes.',
      'The very next day, Little John and Much spotted a man in scarlet carrying a harp. But what a change! His clothes were in <b>tatters</b>, his head drooped, and every step brought a sigh.',
      [think('Could that be the same singer?', 'Little John', x=3, w=49)],
      'But now he came drooping along, his clothes all in tatters, and at every step he sighed.',
      'Daylight in {SHERWOOD}: {ALLAN_TATTERED} trudges sadly along the path with his harp in hand; {JOHN} and {MUCH} stand together to one side noticing him. Little John is clearly a head taller than Much.',
      vocab=['tatters']),
    P('b', 94, 'stand-off', 'The worried minstrel draws his bow when he sees the two men.',
      'When the stranger saw them, he bent his bow and pulled an arrow back to his ear. He wanted them to stand back.',
      [say('Stand off! What do you want with me?', 'Allan-a-Dale', x=3, w=48)],
      'No sooner did the young man catch sight of them than he bent his bow and held an arrow back to his ear.',
      'Close view on the forest path: {ALLAN_TATTERED} has drawn a longbow with an arrow pulled back to his ear, his face anxious and defensive. His harp rests safely against the tree beside him. Only Allan visible; no arrow released.'),
    P('b', 94, 'put-down-your-bow', 'The minstrel lowers his bow as Much reassures him.',
      'Much promised that they would not harm him. The minstrel put down his bow and went with the two men to Robin’s oak tree.',
      [say('We will not harm you. Come to our master.', 'Much', x=54, w=43)],
      'So the minstrel put down his bow and allowed himself to be led to Robin Hood.',
      'On the path in {SHERWOOD}, {ALLAN_TATTERED} on the left lowers his bow with the arrow no longer drawn. {MUCH} on the right gestures calmly toward camp, while {JOHN} stands beside Much. Allan has his harp with him.'),
    P('b', 95, 'sad-tale', 'Allan tells Robin that his promised bride is to marry an old knight.',
      'Yesterday the minstrel expected to marry the woman he loved. Today she was being made to marry an old knight instead. Robin listened and offered to help.',
      [say('Perhaps I can help you.', 'Robin Hood', x=3), say('She is to marry another today.', 'Allan-a-Dale', x=54)],
      'Yesterday I stood pledged to a maid and thought I would marry her soon. But she has been taken from me and is to become an old knight’s bride this very day.',
      'Under Robin’s great oak in {SHERWOOD}, {ROBIN} listens with concern to {ALLAN_TATTERED}, who sits with drooping shoulders and his harp beside him. Only these two men.',
      vocab=['pledged'], core=True),
    P('b', 95, 'land-and-title', 'Allan explains why the knight and the bride’s brother arranged the marriage.',
      'Allan said the old Crusader <b>coveted</b> the lady’s land. Her small <b>estate</b> belonged to her. Her brother wanted her to marry a nobleman with a title, so he and the knight had arranged the wedding.',
      [say('Her brother says she must marry a nobleman with a title.', 'Allan-a-Dale', x=50, w=47)],
      'This old Crusader coveted the land where my lady dwells. The estate is not large, but it is all her own. Knowing this, her brother says she must marry a nobleman who has a title, and he and the old knight have fixed it up for today.',
      'Close view under the oak in {SHERWOOD}: {ALLAN_TATTERED} explains the marriage arrangement to {ROBIN}, with an open-handed, distressed gesture. Only the two men; no imagined estate, map, castle or wedding scene.',
      vocab=['covet', 'estate'], core=True),
    P('b', 96, 'could-not-reach-him', 'Allan tells Robin how he tried to reach the old knight.',
      'Allan had tried to reach the knight. He had thrown one <b>varlet</b> into a thorn hedge, another into a water barrel, and a third into a ditch. Yet he said he had not managed to do any fighting at all! The knight himself remained out of reach.',
      [say('But the old knight cannot be reached.', 'Allan-a-Dale', x=3, w=49)],
      'But the old knight cannot be reached. I threw one of his varlets into a thorn hedge, and another into a water barrel, and a third headfirst into a ditch.',
      'At the forest oak, {ALLAN_TATTERED} speaks with frustrated energy to {ROBIN}. Both men are seated, Allan gesturing as he recounts his failed attempt. Depict the conversation only: no servants, blows, ditch, barrel or thorn hedge.',
      vocab=['varlet']),
    P('b', 96, 'seven-year-ring', 'Allan holds the little ring he has kept for seven years.',
      'Robin asked whether the lady loved him. She did, Allan said. He had kept a little ring of hers for <b>seven long years</b>.',
      [say('I have kept her ring for seven long years.', 'Allan-a-Dale', x=3, w=49)],
      '“I have a little ring of hers which I have kept for seven long years.”',
      'A close view under the forest oak: {ALLAN_TATTERED} holds one small plain ring in an open hand and looks at it tenderly. The ring and his honest face are clearly visible below the upper quarter. Only Allan.'),
    P('b', 96, 'allan-pledges-service', 'Allan asks Robin for help and offers his loyal service.',
      'His name was <b>Allan-a-Dale</b>. Robin asked what he could pay for help. Allan had only five shillings, but when he recognized Robin he promised something else: if Robin helped him, he would serve him faithfully forever.',
      [say('Then you, if anyone, can aid me!', 'Allan-a-Dale', x=52, w=44)],
      '“I have only five shillings,” said Allan. “But are you not Robin Hood?” Robin nodded. “Then you, if anyone, can aid me!” said Allan-a-Dale eagerly. “And if you give me back my love, I swear I will serve you truly forever.”',
      'Under the oak in {SHERWOOD}, {ALLAN_TATTERED} rises eagerly with renewed hope and speaks to {ROBIN}, who nods. No coins shown; emphasize their faces and the promise.',
      core=True),

    # c: Robin's orders — four pictures, p. 97.
    P('c', 97, 'plympton-orders', 'Robin gives Will Stutely orders for the afternoon at Plympton Church.',
      'The wedding was at <b>Plympton Church</b>, scarcely five miles away, at three that afternoon. Robin sprang into action. Will Stutely was to bring <b>twenty-four men</b> to the church at three.',
      [say('Will Stutely, have the men at Plympton at three!', 'Robin Hood', x=3, w=49)],
      '“At Plympton Church, scarcely five miles from here, at three o’clock in the afternoon.” “Then to Plympton we will go!” cried Robin, suddenly springing into action.',
      'At the camp oak in {SHERWOOD}, {ROBIN} stands energetically on the left giving orders to {STUTELY} on the right. {ALLAN_TATTERED} watches nearby with his harp. No church visible yet and no assembled troop.',
      core=True),
    P('c', 97, 'porridge-order', 'Robin tells Much to cook porridge for Allan.',
      'Much had a job too: cook some <b>porridge</b> for the unhappy young man. Robin’s plan began with feeding him.',
      [say('Much, cook up some porridge for this youth!', 'Robin Hood', x=3, w=48)],
      'Much, cook up some porridge for this youth!',
      'At the forest cooking place, {ROBIN} on the left gives an order to {MUCH} on the right, who listens beside the cooking pot. {ALLAN_TATTERED} sits nearby. Show the order being given, not a completed meal.'),
    P('c', 97, 'wedding-clothes', 'Robin asks Will Scarlet to help Allan dress for his wedding.',
      'Will Scarlet would help Allan dress for his wedding. Robin was planning for Allan to stand at the altar that day.',
      [say('Will Scarlet, see to dressing him for his wedding.', 'Robin Hood', x=3, w=49)],
      'Will Scarlet, you will see to dressing him for his wedding.',
      'At the oak-tree camp, {ROBIN} gestures toward the torn scarlet clothes of {ALLAN_TATTERED} while {WILL} listens to the instruction. Show these three men only, all fully clothed, with no invented new outfit laid out.'),
    P('c', 97, 'friars-order', 'Robin tells Friar Tuck to be ready at the church with his book.',
      'And Friar Tuck? He was to be at the church, ready with his good book. Robin suggested that the friar go ahead of them all.',
      [say('Be ready at the church, good book in hand.', 'Robin Hood', x=3, w=49)],
      'And Friar Tuck, be ready, good book in hand, at the church—perhaps you had better go ahead of us all.',
      'At the forest camp, {ROBIN} gives {TUCK} in {CLOAK} his instructions, gesturing along the woodland path. Tuck listens. No church shown yet; only Robin and Tuck.'),

    # d: At the wedding — seven pictures, pp. 97–99.
    P('d', 97, 'flowers-and-pomp', 'The Bishop of Hereford waits in the flower-decorated church.',
      'At Plympton, the Bishop of Hereford was full of <b>pomp</b>. He was to marry old Sir Stephen, a returned Crusader, to a young woman. The local <b>gentry</b> would attend, and the church was decorated with flowers.',
      [think('A fine ceremony today.', 'Bishop of Hereford', x=3)],
      'The fat Bishop of Hereford was full of pomp that day at Plympton Church. He was to celebrate the marriage of old Sir Stephen—a returned Crusader—and a young woman. All the gentry in the vicinity were to attend.',
      'Inside {PLYMPTON}, {BISHOP} stands proudly near the flower-decorated altar, waiting for the ceremony. Only the bishop visible, no wedding couple yet; the church rafters and flowers fill the continuous scene.',
      vocab=['pomp', 'gentry', 'vicinity']),
    P('d', 97, 'borrowed-harp', 'Robin arrives at the church with Allan’s harp.',
      'A minstrel in green walked boldly up to the church door. It was Robin! He had borrowed Allan’s harp and would try his luck as a musician.',
      [think('A strolling musician, at your service.')],
      'The guests were beginning to assemble, when the Bishop saw a minstrel clad in green walk up boldly to the door and peer in. It was Robin Hood, who had borrowed Allan’s harp.',
      'At the open doorway of {PLYMPTON}, {ROBIN} in his green cloak holds Allan’s harp and peers boldly inside. {BISHOP} stands just within the doorway looking at him. No other people within this close composition.',
      core=True),
    P('d', 98, 'three-tunes', 'Robin bows to the bishop while holding the borrowed harp.',
      'Robin bowed humbly. His tunes, he said, could cheer a jilted lover, make a bride leave her lord at the altar, or bring true lovers together from five miles apart! The bishop welcomed him. But Robin would wait for the bride and groom before playing.',
      [say('My tunes can bring loving souls together.', 'Robin Hood', x=3, w=47)],
      '“I can play a tune so merry that a sad lover will forget he is jilted,” said Robin. “I can play another tune that will make a bride leave her lord at the altar. I can play another tune that will bring loving souls together even though they were five miles away from each other.”',
      'Just inside {PLYMPTON}, {ROBIN} on the left bows politely to {BISHOP} on the right while holding the borrowed harp. Robin looks confident and playful; the bishop listens with interest. Only the two men.'),
    P('d', 98, 'old-knight-arrives', 'Old Sir Stephen approaches the church leaning on his cane.',
      'Sir Stephen arrived slowly, leaning on a cane. Behind him came <b>ten archers</b> dressed in scarlet and gold.',
      [think('Here comes the old knight.')],
      'Then up the lane to the church came the old knight slowly, leaning on a cane, followed by ten archers outfitted in scarlet and gold.',
      'On the lane just outside {PLYMPTON}, a close view of {STEPHEN} walking slowly toward the church, clearly leaning his weight on his cane. Crop tightly to the knight and church door; the archers following him are outside the view. Only the knight visible.'),
    P('d', 99, 'proud-bride', 'The young bride arrives on her brother’s arm, sad but proud.',
      'The bride came on her brother’s arm. Her hair shone like gold, and her eyes were blue like violets. Her flushed face looked as if she had been crying. Yet she walked proudly, as though the world could not crush her spirit.',
      [think('She has a proud spirit.')],
      'After them came a sweet lass, leaning on her brother’s arm. Her hair was like glistering gold, and her eyes were like blue violets that peep out shyly at the sun. Her complexion had the tinting of a seashell, and her face was flushed as though she had been crying. But she walked with a proud air, as though she defied the world to crush her spirit.',
      'Outside the church, a close view of {BRIDE} walking on the arm of {BROTHER}. Her face is flushed and sorrowful but her head is held proudly. Crop closely to the two people; no other wedding attendants visible.'),
    P('d', 99, 'two-maids', 'One maid carries the bride’s gown and another carries flowers.',
      'Two maids attended the bride. One held her long gown off the ground; the other carried flowers.',
      [think('A gown held high, and flowers ready.', 'A maid', x=3, w=48)],
      'She had two maids with her. One held the bride’s gown off the ground, the other carried flowers.',
      'On the lane outside {PLYMPTON}, a rear three-quarter view of {BRIDE} walking beside {BROTHER}. Exactly TWO maids follow: the left maid lifts the trailing hem of the bride’s gown off the ground with both hands, and the right maid carries a bunch of flowers. Four people in total; no one else.'),
    P('d', 99, 'courage-lady', 'Robin quietly reassures the bride, who looks at him gratefully.',
      'Robin let the knight and his archers pass, then approached the bride. He whispered that another minstrel was near. She saw kindness in his face and brightened.',
      [say('Courage, lady! Another minstrel is near.', 'Robin Hood', x=3, w=46)],
      '“Courage, lady!” he whispered, “there is another minstrel near who may play more to your liking.” The lady glanced at him with a frightened look but read such honesty and kindness in his glance that she brightened and gave him a grateful look.',
      'At the doorway of {PLYMPTON}, a close view of {ROBIN} on the left quietly reassuring {BRIDE} on the right, her worried expression changing to gratitude. Robin carries the borrowed harp. Only these two people visible.'),

    # e: The bride shall choose — seven pictures, pp. 101–102.
    P('e', 101, 'walk-to-altar', 'Robin walks beside the bride toward the altar.',
      'Her brother angrily told Robin to stand aside. Robin laughed and said he brought the bride good fortune. He was allowed to walk beside her all the way to the altar.',
      [say('I bring good fortune to the bride.', 'Robin Hood', x=3, w=46)],
      'And he was allowed to walk by her side up to the altar.',
      'Inside {PLYMPTON}, {ROBIN} holding the borrowed harp walks beside {BRIDE} along the aisle toward the flower-decorated altar. Close composition on the pair with pews and altar rail; no other people in this crop.'),
    P('e', 101, 'three-bugle-notes', 'Robin draws out his bugle and blows it inside the church.',
      'The bishop ordered him to play. Robin asked to choose his instrument. Out came his <b>bugle</b> from beneath his green cloak—and three notes rang through the rafters!',
      [say('Sometimes the horn makes the merriest music!', 'Robin Hood', x=3, w=48)],
      'And he drew his bugle from underneath his green cloak and blew three notes that made the church rafters ring.',
      'Inside {PLYMPTON} near the altar rail, {ROBIN} lifts a plain hunting bugle to his lips and blows it, his green cloak open where the horn had been hidden. Only Robin in the close composition. No floating musical notes, text or symbols.',
      vocab=['bugle'], core=True),
    P('e', 101, 'crowded-aisles', 'Alarmed wedding guests rise from their pews and crowd the aisles.',
      '“Seize him!” shouted the bishop. The ten archers rushed from the back of the church, but alarmed onlookers stood up and crowded the aisles. The archers were blocked.',
      [think('What is happening?', 'A wedding guest', x=3, w=44)],
      'The ten archers rushed forward from the rear of the church, where they had been stationed. But they were blocked by the onlookers, who rose from their pews in alarm and crowded the aisles.',
      'Inside {PLYMPTON}, focus closely on alarmed adult wedding guests rising from their wooden pews and crowding across one aisle. The guests block the passage. The archers are behind the crowded aisle, outside this close crop; no armored fighters shown.'),
    P('e', '101-102', 'altar-rail', 'Robin stands in a nook by the altar with his bow drawn.',
      'Robin leaped over the altar rail and drew his bow. He threatened the first man who crossed the rail and told the guests to stay seated. There would still be a wedding—but <b>the bride would choose her own groom</b>.',
      [say('The bride shall choose her own groom!', 'Robin Hood', x=3, w=49)],
      'Meanwhile Robin leaped lightly over the altar rail and stationed himself in a nook by the altar. “Stand where you are!” he shouted, drawing his bow.',
      'Inside {PLYMPTON}, {ROBIN} stands firmly in a nook on the altar side of the altar rail with a drawn bow, calling out toward the aisle. Only Robin visible; no arrow fired and no target or injured person. The rail clearly separates him from the aisle.'),
    P('e', 102, 'stutely-enters', 'Will Stutely leads Robin’s men into the church.',
      'Then Robin’s men marched in with Will Stutely at their head. They seized the ten archers and the bride’s angry brother and bound them as prisoners.',
      [say('This way, men!', 'Will Stutely', x=3)],
      'Then there was another great commotion at the door, and Robin’s men came marching in, with Will Stutely at their head. They seized the ten archers and the bride’s scowling brother and bound them as prisoners.',
      'At the doorway inside {PLYMPTON}, {STUTELY} leads a column of {OUTLAWS} through the door. The column continues outside the crop, so its total is not shown. Focus on the arrival, before any capture: no archers, brother, ropes, violence or other bystanders visible.',
      core=True),
    P('e', 102, 'best-man', 'Allan and Will Scarlet walk solemnly down the aisle.',
      'Now came Allan-a-Dale, with Will Scarlet as his <b>best man</b>. Together they walked solemnly down the aisle and stood at the altar.',
      [think('At last, I am here.', 'Allan-a-Dale', x=3)],
      'Then in came Allan-a-Dale with Will Scarlet for his best man. And they walked solemnly down the aisle and stood at the altar.',
      'Inside {PLYMPTON}, {ALLAN} in neat simple scarlet wedding clothes, without tatters and without harp, walks solemnly beside {WILL} in his finer scarlet silk toward the altar. Allan’s honest face is distinct from Will’s long yellow hair. Only these two men in the close aisle view.'),
    P('e', 102, 'her-choice', 'The bride smiles, walks to Allan and embraces him.',
      'Robin asked the bride whom she would choose. She answered without words: she smiled, walked to Allan, and clasped her arms around his neck. <b>Her choice was Allan.</b>',
      [say('Whom will you have as your husband?', 'Robin Hood', x=3, w=48)],
      '“Before a maiden weds, she chooses,” said Robin. “Now, maiden, whom will you have as your husband?” She answered not in words but smiled with a glad light in her eyes, walked over to Allan, and clasped her arms about his neck.',
      'At the altar of {PLYMPTON}, {BRIDE} has freely walked to {ALLAN} in neat scarlet clothes and is smiling as she clasps her arms about his neck; Allan looks joyful. {ROBIN} stands to the left watching. The bride is the one initiating the embrace; no one pulls or pushes her.',
      core=True),

    # f: The ceremony — six pictures, pp. 103–104.
    P('f', 103, 'banns-objection', 'The bishop objects when Robin asks him to continue the ceremony.',
      'Robin told the bishop to marry the true lovers. The bishop objected: the <b>banns</b>, the announcement of a proposed marriage, had to be called three times in church.',
      [say('The banns must be cried three times!', 'Bishop of Hereford', x=53, w=44)],
      '“That shall not be,” protested the Bishop. “The banns must be cried three times in the church—such is the law of our land.”',
      'Beside the altar in {PLYMPTON}, {BISHOP} on the right raises a hand in protest while {ROBIN} on the left listens impatiently. Close composition on the two men; no one else visible.',
      vocab=['banns']),
    P('f', 103, 'borrowed-frock', 'Robin puts the bishop’s outer frock on the much taller Little John.',
      'Robin called Little John. He took the bishop’s frock and put it on the giant. “Now, cry the banns,” he told him.',
      [say('Now, cry the banns.', 'Robin Hood', x=3)],
      '“Come here, Little John,” called Robin impatiently, and he pulled off the bishop’s frock from his back and put it on Little John.',
      'Inside {PLYMPTON}, {ROBIN} is settling a rich OUTER frock over the shoulders of {JOHN}, whose green tunic remains underneath. {BISHOP} stands aside fully clothed in his inner long robe, looking annoyed. Little John is clearly much taller than both men; no nudity or rough contact.'),
    P('f', 103, 'john-cries-banns', 'Little John calls out the banns from the choir.',
      'Little John climbed awkwardly into the <b>choir</b> and called the banns for Allan and the bride: once, twice, and three times.',
      [say('The marriage of this maid and Allan-a-Dale!', 'Little John', x=3, w=49)],
      'So Little John climbed awkwardly into the choir and he called the banns for the marriage of the maid and Allan-a-Dale once, twice, and thrice.',
      'Inside {PLYMPTON}, {JOHN} wears the bishop’s borrowed rich outer frock over his green clothes and stands awkwardly in the raised choir area, calling out in a loud voice. Only Little John visible; he has short fair hair and a short fair beard, no bishop’s hat.',
      vocab=['choir']),
    P('f', '103-104', 'tuck-steps-forward', 'Friar Tuck comes forward from his place at the back of the church.',
      'Robin spotted the friar, who had been waiting in a back corner all along. Tuck would conduct the service. The bishop would witness it and seal the papers.',
      [say('Good friar, bless this pair.', 'Robin Hood', x=3, w=43)],
      'So Friar Tuck, who had been back in one corner of the church all along, came forward.',
      'Inside {PLYMPTON}, {TUCK} in {CLOAK} walks forward from the back corner toward the altar, holding his book closed so no writing is visible. {ROBIN} at the edge of the altar gestures for him to come. Only these two men visible.'),
    P('f', 104, 'before-the-friar', 'Allan and the bride kneel before Friar Tuck as Robin speaks.',
      'Allan and his bride <b>knelt before Tuck</b>. Sir Stephen had to witness the ceremony and was furious. When Tuck asked who gave the woman, Robin stepped forward and answered, “I do!”',
      [say('Who gives this woman?', 'Friar Tuck', x=3), say('I do! I, Robin Hood of Sherwood!', 'Robin Hood', x=54, w=43)],
      'Allan and his maid kneeled before him, while the old knight, held unwilling as a witness, gnashed his teeth in helpless rage. The friar began the ceremony.',
      'At the altar of {PLYMPTON}, {ALLAN} in neat scarlet clothes and {BRIDE} KNEEL side by side facing {TUCK} in {CLOAK}, who STANDS conducting the ceremony with a closed book in hand and a candle beside him. {ROBIN} STANDS to one side answering the friar; {STEPHEN} stands farther aside leaning on his cane and looking angry. Exactly these five people in view; the kneeling couple are not Tuck or Robin.',
      core=True),
    P('f', 104, 'man-and-wife', 'Allan and the bride kneel together as Friar Tuck completes their marriage.',
      'Tuck completed the ceremony. The two lovers were declared <b>man and wife</b>. The bride had chosen Allan, and Robin’s plan had brought them together.',
      [think('Together at last.', 'Allan-a-Dale', x=3)],
      'And so the two were declared man and wife.',
      'A close view at the flower-decorated altar of {PLYMPTON}: {ALLAN} in neat simple scarlet clothes and {BRIDE} remain kneeling side by side before the standing {TUCK} in {CLOAK} as he completes the ceremony. The couple turn their happy faces slightly toward each other. Only these three people in view, no rings being exchanged and no kiss invented.',
      core=True),
]

sections = {
    'a': 'A singing stranger',
    'b': 'Allan’s trouble',
    'c': 'Robin gives his orders',
    'd': 'At Plympton Church',
    'e': 'The bride shall choose',
    'f': 'A wedding after all',
}

BK = lambda p: f'The book (p. {p})'
TGV = 'Teacher’s Guide, Vocabulary List 2; definition written for this comic'
V = {
    'mass': {'w': 'Mass', 'd': 'The religious service of the Roman Catholic Church.', 'src': BK(93)},
    'minstrel': {'w': 'minstrel', 'd': 'Minstrels were traveling singers and poets who usually also played the harp.', 'src': BK(93)},
    'varlet': {'w': 'varlet', 'd': 'A servant of bad character.', 'src': BK(96)},
    'banns': {'w': 'banns', 'd': 'An announcement in church of a proposed marriage, usually made weekly for three weeks.', 'src': BK(103)},
    'grace': {'w': 'grace', 'd': 'A prayer of thanks before a meal.'},
    'yeoman': {'w': 'yeoman', 'd': 'A man below the rank of a nobleman, often a farmer.'},
    'tatters': {'w': 'tatters', 'd': 'Torn, ragged pieces of cloth.'},
    'pledged': {'w': 'pledged', 'd': 'Bound by a promise. Here, promised to marry someone.'},
    'covet': {'w': 'covet (coveted)', 'd': 'To want something that belongs to someone else very much.', 'src': TGV},
    'estate': {'w': 'estate', 'd': 'Land and property belonging to someone.'},
    'pomp': {'w': 'pomp', 'd': 'A grand show of ceremony or importance.'},
    'gentry': {'w': 'gentry', 'd': 'People of high social rank, below the nobility.'},
    'vicinity': {'w': 'vicinity', 'd': 'The area near a place; the neighborhood.', 'src': TGV},
    'bugle': {'w': 'bugle', 'd': 'A horn used to sound a call.'},
    'choir': {'w': 'choir', 'd': 'Here, the part of a church where the singers sit.'},
}
cards = ['covet', 'vicinity', 'minstrel', 'mass', 'tatters', 'pledged', 'estate',
         'varlet', 'pomp', 'gentry', 'bugle', 'banns']


def Q(id, sec, q, options, answer, why, evidence, pg, panel):
    d = dict(id=id, q=q, o=options, a=answer, why=why, src='Practice',
             evidence=evidence, pg=pg, panel=panel)
    if sec:
        d['sec'] = sec
    return d


mc = [
    Q('mc-1', 'a', 'What did Tuck know that helped Much make a tasty stew?',
      ['How to build a stone oven', 'Herbs and woodland things that flavored a stew', 'Where the bishop kept his gold', 'Songs for a tournament'], 1,
      'Much marveled at the friar’s knowledge of herbs and woodland things that flavored a stew (p. 92).',
      'Tuck was mightily pleased when he found a man in the forest who cooked so well, while Much marveled at the friar’s knowledge of herbs and woodland things that flavored a stew greatly.', 92, 1),
    Q('mc-2', None, 'What did the band always have on Sundays after Tuck joined?',
      ['An archery contest', 'A visit from the Sheriff', 'Mass', 'A journey to town'], 2,
      'From then on they always had Mass on Sundays (p. 93).',
      'And from then on they always had Mass on Sundays.', 93, 2),
    Q('mc-3', 'a', 'What kind of person did the singing stranger seem to be?',
      ['A strolling minstrel', 'A wandering bishop', 'A royal tax collector', 'A returning Crusader'], 0,
      'He seemed to be a strolling minstrel (p. 93).',
      'He seemed to be a strolling minstrel.', 93, 4),
    Q('mc-4', None, 'What did Robin wish for the singer and his love?',
      ['A place in the Sheriff’s army', 'A fine new sword', 'A great estate from the King', 'Their wedding to be a happy one'], 3,
      'Robin wished that their wedding would be a happy one (p. 94).',
      '“May their wedding be a happy one.”', 94, 5),
    Q('mc-5', 'b', 'How had the minstrel changed by the next day?',
      ['He wore a golden crown and laughed', 'He came drooping along in tatters and sighed', 'He rode proudly on a white horse', 'He carried a basket of fresh flowers'], 1,
      'He came drooping along, his clothes in tatters, and sighed at every step (p. 94).',
      'But now he came drooping along, his clothes all in tatters, and at every step he sighed.', 94, 7),
    Q('mc-6', 'b', 'What did the old Crusader covet?',
      ['Allan’s harp', 'Robin’s longbow', 'The land where the lady dwelt', 'Little John’s frock'], 2,
      'The old Crusader coveted the land where the lady dwelt (p. 95).',
      'This old Crusader coveted the land where my lady dwells.', 95, 11),
    Q('mc-7', None, 'What did Allan promise Robin if Robin helped him?',
      ['He would serve Robin truly forever', 'He would become the new bishop', 'He would give Robin the church', 'He would give up singing forever'], 0,
      'Allan promised, “I swear I will serve you truly forever” (p. 96).',
      '“And if you give me back my love, I swear I will serve you truly forever.”', 96, 14),
    Q('mc-8', 'c', 'Where was the wedding to take place?',
      ['At Gamewell Lodge', 'At Nottingham Castle', 'In Sherwood Forest', 'At Plympton Church'], 3,
      'The wedding was at Plympton Church, scarcely five miles away (p. 97).',
      '“At Plympton Church, scarcely five miles from here, at three o’clock in the afternoon.”', 97, 15),
    Q('mc-9', 'c', 'What job did Robin give Much?',
      ['Call the banns', 'Cook up some porridge for the youth', 'Borrow the bishop’s frock', 'Guard the church door alone'], 1,
      'Robin told Much to cook up some porridge for the youth (p. 97).',
      'Much, cook up some porridge for this youth!', 97, 16),
    Q('mc-10', None, 'What was Will Scarlet to help Allan do?',
      ['Write a song for the bishop', 'Hide in a water barrel', 'Dress for his wedding', 'Carry the knight’s cane'], 2,
      'Robin told Will Scarlet to see to dressing Allan for his wedding (p. 97).',
      'Will Scarlet, you will see to dressing him for his wedding.', 97, 17),
    Q('mc-11', 'd', 'Whose harp had Robin borrowed?',
      ['Allan’s', 'Sir Stephen’s', 'The bishop’s', 'Much’s'], 0,
      'Robin Hood had borrowed Allan’s harp (p. 97).',
      'It was Robin Hood, who had borrowed Allan’s harp.', 97, 20),
    Q('mc-12', 'd', 'How did the old knight approach the church?',
      ['Running with a drawn sword', 'Dancing behind the minstrel', 'Riding in a covered wagon', 'Slowly, leaning on a cane'], 3,
      'The old knight came slowly, leaning on a cane (p. 98).',
      'Then up the lane to the church came the old knight slowly, leaning on a cane, followed by ten archers outfitted in scarlet and gold.', 98, 22),
    Q('mc-13', None, 'What did one maid hold off the ground?',
      ['The knight’s longbow', 'The bride’s gown', 'Robin’s bugle', 'The bishop’s book'], 1,
      'One held the bride’s gown off the ground; the other carried flowers (p. 99).',
      'One held the bride’s gown off the ground, the other carried flowers.', 99, 24),
    Q('mc-14', 'e', 'What did Robin play when the bishop told him to begin?',
      ['A silver flute', 'A wooden drum', 'His bugle', 'The church bells'], 2,
      'Robin drew his bugle from under his green cloak and blew three notes (p. 101).',
      'And he drew his bugle from underneath his green cloak and blew three notes that made the church rafters ring.', 101, 27),
    Q('mc-15', 'e', 'What blocked the archers as they rushed forward?',
      ['Onlookers who rose from their pews and crowded the aisles', 'A fallen oak tree across the doorway', 'A pile of empty water barrels', 'A pack of hunting dogs'], 0,
      'The onlookers rose from their pews in alarm and crowded the aisles (p. 101).',
      'But they were blocked by the onlookers, who rose from their pews in alarm and crowded the aisles.', 101, 28),
    Q('mc-16', None, 'Who led Robin’s men into the church?',
      ['Friar Tuck', 'Sir Stephen', 'The bride’s brother', 'Will Stutely'], 3,
      'Robin’s men marched in with Will Stutely at their head (p. 102).',
      'Then there was another great commotion at the door, and Robin’s men came marching in, with Will Stutely at their head.', 102, 30),
    Q('mc-17', None, 'Who came with Allan as his best man?',
      ['Much', 'Will Scarlet', 'Little John', 'The Bishop of Hereford'], 1,
      'Allan-a-Dale came in with Will Scarlet for his best man (p. 102).',
      'Then in came Allan-a-Dale with Will Scarlet for his best man.', 102, 31),
    Q('mc-18', 'f', 'What did Little John call out in the church?',
      ['The names of the captured archers', 'The rules of an archery contest', 'The banns for the marriage of the maid and Allan-a-Dale', 'A demand for the knight’s gold'], 2,
      'Little John called the banns for the marriage of the maid and Allan-a-Dale (p. 103).',
      'So Little John climbed awkwardly into the choir and he called the banns for the marriage of the maid and Allan-a-Dale once, twice, and thrice.', 103, 35),
    Q('mc-19', 'f', 'What position did Allan and the bride take before the friar?',
      ['They kneeled before him', 'They sat on the altar rail', 'They hid behind the pews', 'They stood at the back door'], 0,
      'Allan and his maid kneeled before the friar (p. 104).',
      'Allan and his maid kneeled before him, while the old knight, held unwilling as a witness, gnashed his teeth in helpless rage.', 104, 37),
    Q('mc-20', None, 'What happened to Allan and the bride at the end?',
      ['They were sent to separate towns', 'They left before the ceremony began', 'They were taken as prisoners', 'They were declared man and wife'], 3,
      'The two were declared man and wife (p. 104).',
      'And so the two were declared man and wife.', 104, 38),
]


def F(id, sec, statement, answer, why, evidence):
    meta = dict(id=id, evidence=evidence)
    if sec:
        meta['sec'] = sec
    return [statement, answer, why, meta]


tf = [
    F('tf-1', 'a', 'Tuck and Much cooked a steaming stew together.', True,
      'True. They became good friends over the steaming stew they cooked together (p. 92).',
      'Friar Tuck and Much, the miller’s son, became good friends over the steaming stew they cooked together for the merry men that evening.'),
    F('tf-2', None, 'The singing minstrel was dressed in Lincoln green when Robin first saw him.', False,
      'Fib. He was clad in scarlet, like Will Scarlet (p. 93).',
      'Like Will Scarlet, this fellow was clad in scarlet, though he did not look quite as fine a gentleman.'),
    F('tf-3', 'b', 'The estate was not large, but it was all the lady’s own.', True,
      'True. The estate was all her own (p. 95).',
      'The estate is not large, but it is all her own.'),
    F('tf-4', None, 'Allan had kept a little ring of the lady’s for seven long years.', True,
      'True. He had kept her little ring for seven long years (p. 96).',
      '“I have a little ring of hers which I have kept for seven long years.”'),
    F('tf-5', 'c', 'Robin told Friar Tuck to be ready at the church with his book.', True,
      'True. Robin told the friar to be ready, good book in hand, at the church (p. 97).',
      'And Friar Tuck, be ready, good book in hand, at the church—perhaps you had better go ahead of us all.'),
    F('tf-6', None, 'Robin put Much in charge of dressing Allan for the wedding.', False,
      'Fib. Robin told Will Scarlet to see to dressing him for his wedding (p. 97).',
      'Will Scarlet, you will see to dressing him for his wedding.'),
    F('tf-7', 'd', 'The bride had two maids with her.', True,
      'True. She had two maids with her (p. 99).',
      'She had two maids with her.'),
    F('tf-8', None, 'The bride came to the church on Little John’s arm.', False,
      'Fib. She came leaning on her brother’s arm (p. 99).',
      'After them came a sweet lass, leaning on her brother’s arm.'),
    F('tf-9', 'e', 'Robin let the bride choose whom she would marry.', True,
      'True. Robin said the bride shall choose her own groom (p. 102).',
      'We shall have one, but the bride shall choose her own groom!'),
    F('tf-10', None, 'The bride chose Sir Stephen when Robin asked her.', False,
      'Fib. She walked over to Allan and clasped her arms about his neck (p. 102).',
      'She answered not in words but smiled with a glad light in her eyes, walked over to Allan, and clasped her arms about his neck.'),
    F('tf-11', 'f', 'Little John wore the bishop’s frock to call the banns.', True,
      'True. Robin put the bishop’s frock on Little John, then told him to cry the banns (p. 103).',
      '“Come here, Little John,” called Robin impatiently, and he pulled off the bishop’s frock from his back and put it on Little John. “You’re the finest bishop that ever I saw in my life,” said Robin. “Now, cry the banns.”'),
    F('tf-12', None, 'The old knight was delighted to be a witness at Allan’s wedding.', False,
      'Fib. The old knight gnashed his teeth in helpless rage (p. 104).',
      'Allan and his maid kneeled before him, while the old knight, held unwilling as a witness, gnashed his teeth in helpless rage.'),
]

order = {
    'title': 'Put the wedding rescue in order',
    'prompt': 'Tap these events in the order they happened.',
    'steps': [
        {'id': 'order-song', 'text': 'Robin hears the happy singer and lets him pass.',
         'evidence': 'Robin let the singer pass.'},
        {'id': 'order-sad', 'text': 'The next day, Little John and Much find the sad minstrel.', 'after': 'order-song',
         'evidence': 'The very next day his wish was answered. Little John and Much, the miller’s son, were out together on a hunting expedition when they spied the same young man—at least they thought it must be he, for he was clad in scarlet and carried a harp in his hand.'},
        {'id': 'order-horn', 'text': 'At the church, Robin blows three bugle notes.', 'after': 'order-sad',
         'evidence': 'And he drew his bugle from underneath his green cloak and blew three notes that made the church rafters ring.'},
        {'id': 'order-men', 'text': 'Robin’s men march into the church.', 'after': 'order-horn',
         'evidence': 'Then there was another great commotion at the door, and Robin’s men came marching in, with Will Stutely at their head.'},
        {'id': 'order-allan', 'text': 'Allan enters with Will Scarlet as his best man.', 'after': 'order-men',
         'evidence': 'Then in came Allan-a-Dale with Will Scarlet for his best man.'},
        {'id': 'order-wed', 'text': 'Allan and his chosen bride are declared man and wife.', 'after': 'order-allan',
         'evidence': 'And so the two were declared man and wife.'},
    ],
}

bookQuotes = [
    {'id': 'quote-help', 'quote': 'Tell me your tale', 'who': 'Robin',
     'options': ['Robin', 'Much', 'Little John', 'The Bishop'], 'pg': 95,
     'attribution': '“Tell me your tale,” said Robin; “perhaps I can help you.”'},
    {'id': 'quote-shillings', 'quote': 'I have only five shillings', 'who': 'Allan',
     'options': ['Allan', 'Robin', 'Little John', 'The Bishop'], 'pg': 96,
     'attribution': '“I have only five shillings,” said Allan.'},
    {'id': 'quote-welcome', 'quote': 'Then welcome, minstrel', 'who': 'The Bishop',
     'options': ['The Bishop', 'Robin', 'Allan', 'Much'], 'pg': 98,
     'attribution': '“Then welcome, minstrel,” said the Bishop.'},
    {'id': 'quote-choose', 'quote': 'Before a maiden weds, she chooses', 'who': 'Robin',
     'options': ['Robin', 'Allan', 'Little John', 'Much'], 'pg': 102,
     'attribution': '“Before a maiden weds, she chooses,” said Robin.'},
]

deep = [
    {'id': 'deep-why', 'level': 'why',
     'q': 'Why did Robin let the singing stranger pass the first evening?',
     'premises': [
         {'text': 'Robin walked with his stomach full and his heart full of love for other men.', 'pg': 93},
         {'text': 'A memory of Marian came back to him, and he wished the lovers a happy wedding.', 'pg': 94}],
     'starter': 'Robin let the singer pass because...',
     'look': [
         {'point': 'You used Robin’s kind mood after his meal.', 'pg': 93},
         {'point': 'You connected the love song with Robin’s memory of Marian.', 'pg': 94},
         {'point': 'You explained why he wished the lovers a happy wedding.', 'pg': 94}],
     'talk': 'How can remembering your own feelings help you understand someone else?'},
    {'id': 'deep-compare', 'level': 'compare',
     'q': 'Compare Allan on the first evening with Allan on the next day. What changed, and why?',
     'premises': [
         {'text': 'The minstrel strummed his harp while his tenor voice rang out about the lassie who would wed him.', 'pg': 93},
         {'text': 'The next day he came drooping along in tatters and sighed at every step.', 'pg': 94},
         {'text': 'The woman he stood pledged to was to become an old knight’s bride that day.', 'pg': 95}],
     'starter': 'At first Allan... but the next day he... because...',
     'look': [
         {'point': 'You described his happy song on the first evening.', 'pg': 93},
         {'point': 'You described his torn clothes and sad manner the next day.', 'pg': 94},
         {'point': 'You linked the change to the wedding arranged for the old knight.', 'pg': 95}],
     'talk': 'Which details show his feelings without naming them?'},
    {'id': 'deep-whatif', 'level': 'whatif',
     'q': 'What might have happened if the onlookers had stayed in their pews when the archers rushed forward?',
     'premises': [
         {'text': 'The archers were blocked by onlookers who rose from their pews and crowded the aisles.', 'pg': 101},
         {'text': 'Meanwhile Robin leaped over the altar rail and stationed himself by the altar.', 'pg': 101}],
     'starter': 'If the aisles had stayed clear, the archers might have...',
     'look': [
         {'point': 'You explained how the crowd blocked the archers in the book.', 'pg': 101},
         {'point': 'You suggested what the archers might have done with a clear aisle.', 'pg': 101},
         {'point': 'You considered how Robin might have had to change his plan.', 'pg': '101-102'}],
     'talk': 'Which parts of Robin’s plan depended on other people’s reactions?'},
    {'id': 'deep-judge', 'level': 'judge',
     'q': 'Was Robin right to interrupt the wedding? Give your view and support it with two facts.',
     'premises': [
         {'text': 'The old Crusader coveted the lady’s land, and her brother wanted her to marry a nobleman with a title.', 'pg': 95},
         {'text': 'Robin drew his bow and threatened the first man to pass the altar rail.', 'pg': '101-102'},
         {'text': 'When asked whom she would choose, the bride walked over to Allan and clasped her arms about his neck.', 'pg': 102}],
     'starter': 'I think Robin was right / wrong, or partly right, because...',
     'look': [
         {'point': 'You stated your view; either side can be supported.', 'pg': '95-104'},
         {'point': 'You used a fact about the arranged wedding or the bride’s choice.', 'pg': '95-102'},
         {'point': 'You used another fact, perhaps Robin’s threat with his bow.', 'pg': '101-102'},
         {'point': 'You explained how your two facts support your view.', 'pg': '95-104'}],
     'talk': 'Can you approve of someone’s purpose and still question how they act?'},
]

fill = {
    'title': 'Fill in the blanks',
    'intro': 'Tap a word in the bank, then the blank where it belongs. Each blank needs one word; each bank has one extra word.',
    'banks': [
        {'id': 'book', 'title': 'Sentences from the book',
         'note': 'These are the Reader’s own sentences. Choose the word the book uses.',
         'extra': ['flowers'], 'items': [
             {'id': 'fill-mass', 'src': 'book', 'pg': 93, 'a': ['Mass'],
              's': 'And from then on they always had ___ on Sundays.'},
             {'id': 'fill-tatters', 'src': 'book', 'pg': 94, 'a': ['tatters'],
              's': 'But now he came drooping along, his clothes all in ___, and at every step he sighed.'},
             {'id': 'fill-ring', 'src': 'book', 'pg': 96, 'a': ['ring'],
              's': 'I have a little ___ of hers which I have kept for seven long years.'},
             {'id': 'fill-porridge', 'src': 'book', 'pg': 97, 'a': ['porridge'],
              's': 'Much, cook up some ___ for this youth!'},
             {'id': 'fill-harp', 'src': 'book', 'pg': 97, 'a': ['harp'],
              's': 'It was Robin Hood, who had borrowed Allan’s ___.'},
             {'id': 'fill-bugle', 'src': 'book', 'pg': 101, 'a': ['bugle'],
              's': 'And he drew his ___ from underneath his green cloak and blew three notes that made the church rafters ring.'},
             {'id': 'fill-chooses', 'src': 'book', 'pg': 102, 'a': ['chooses'],
              's': '“Before a maiden weds, she ___,” said Robin.'},
             {'id': 'fill-wife', 'src': 'book', 'pg': 104, 'a': ['wife'],
              's': 'And so the two were declared man and ___.'},
         ]},
        {'id': 'list2', 'title': 'List 2 words in this chapter',
         'note': 'Covet and vicinity are on the Teacher’s Guide List 2. These sentences come from Chapter 8 of the Reader. Coveted is the past-tense form of covet.',
         'extra': ['minstrel'], 'items': [
             {'id': 'fill-vicinity', 'src': 'book', 'pg': 97, 'a': ['vicinity'],
              's': 'All the gentry in the ___ were to attend.'},
             {'id': 'fill-coveted', 'src': 'book', 'pg': 95, 'a': ['coveted'],
              's': 'This old Crusader ___ the land where my lady dwells.'},
         ]},
    ],
}


def QQ(id, tgq, q, model, points, core=False):
    d = dict(id=id, tgq=tgq, q=q, model=model, modelSrc='sample',
             look=[dict(point=point, pg=pg) for point, pg in points])
    if core:
        d['core'] = True
    return d


qa = {
    'title': 'Answer in your own words',
    'intro': 'These questions are copied word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide gives no answers, so the samples were written for this comic from the Reader. Write your answer, then check which points you included. Your answers are saved on this computer.',
    'items': [
        QQ('qa-1', 1, 'Give two reasons the Friar’s presence is good for the band.',
           'Friar Tuck knew herbs and woodland things that made the stew taste good, so he and Much cooked a fine meal together. He also said grace over the food, and from then on the band always had Mass on Sundays.',
           [('He helps Much make tasty food with his knowledge of herbs', 92),
            ('He says grace and the band has Mass on Sundays', 93)]),
        QQ('qa-2', 2, 'Describe the man Robin sees in the woods.',
           'He was a sturdy yeoman with an honest face, dressed in scarlet though less finely than Will Scarlet. He seemed to be a strolling minstrel. He carried a harp, which he strummed, while his sweet tenor voice rang out with words about the woman he would wed.',
           [('Sturdy, with an honest face and scarlet clothes', 93),
            ('A strolling minstrel with a harp and a sweet voice', 93)]),
        QQ('qa-3', 3, 'Why does Robin not stop the minstrel the way he usually stops a stranger. What order concerning the minstrel does he give his men?',
           'After his meal Robin’s heart was full of love for other men. A memory of Marian came back to him, and he did not want to disturb a lover, so he let the minstrel pass. Back at camp he told his men to bring the minstrel to him if they saw him again, because he wanted to talk to him.',
           [('Robin’s heart is full of love, and a memory of Marian comes back to him', '93-94'),
            ('He does not want to disturb a lover', 94),
            ('He orders his men to bring the minstrel if they see him again', 94)], core=True),
        QQ('qa-4', 4, 'What is the minstrel’s problem?',
           'The minstrel had been pledged to a young woman and expected to marry her soon. Now she was being made to marry an old knight that very day, although she loved Allan.',
           [('He expected to marry the woman he loves', 95),
            ('She is being made to marry an old knight that day', 95),
            ('She still loves Allan', 96)], core=True),
        QQ('qa-5', 5, 'Why is the lady being forced to marry the old knight?',
           'The old Crusader coveted the land where the lady dwelt. Her estate was not large, but it was all her own. Her brother said she must marry a nobleman with a title, and he and the old knight had fixed it up for that day.',
           [('The knight wants her land', 95), ('Her brother wants her to marry a titled nobleman', 95),
            ('The brother and knight fixed it up for that day', 95)]),
        QQ('qa-6', 6, 'What orders does Robin give his men after he hears the minstrel’s tale?',
           'Robin told Will Stutely to bring twenty-four men to Plympton Church at three that afternoon. Much was to cook porridge for Allan, and Will Scarlet was to help him dress for his wedding. Friar Tuck was to be ready at the church with his book, perhaps going ahead of them all.',
           [('Will Stutely: twenty-four men at Plympton Church at three', 97),
            ('Much: porridge for Allan', 97), ('Will Scarlet: dress Allan for the wedding', 97),
            ('Friar Tuck: be ready at church with his book', 97)], core=True),
        QQ('qa-7', 7, 'When the bishop asks Robin what tunes he can play, what is Robin’s response?',
           'Robin says he can play a merry tune that makes a sad lover forget he is jilted, another that makes a bride leave her lord at the altar, and another that brings loving souls together even when they are five miles away from each other.',
           [('A tune to cheer a jilted lover', 98), ('A tune to make a bride leave her lord at the altar', 98),
            ('A tune to bring loving souls together from five miles away', 98)]),
        QQ('qa-8', 8, 'How does Robin change the wedding plans in the middle of the ceremony? Explain what happens after the bride and groom appear.',
           'Robin whispered courage to the bride and walked by her side up to the altar. He then blew three notes on his bugle. The bishop yelled for the men to seize him, but the archers were blocked by the onlookers. Robin leaped over the altar rail, drew his bow and said the bride would choose her own groom. His men seized the archers and her brother. Allan came in with Will Scarlet, and the bride walked over to Allan and clasped her arms about his neck. The bishop protested about the banns, so Little John called them three times in the bishop’s frock. Friar Tuck began the ceremony, with the bishop and old knight as witnesses; Robin answered that he gave the bride. The two were then declared man and wife.',
           [('Robin blew his bugle and drew his bow by the altar', '101-102'),
            ('His men seize the archers and the bride’s brother', 102),
            ('The bride chooses Allan', 102), ('Little John calls the banns', 103),
            ('Friar Tuck began the ceremony', '103-104')], core=True),
    ],
}

QAE = {
    'qa-1': [
        [92, 'Tuck was mightily pleased when he found a man in the forest who cooked so well, while Much marveled at the friar’s knowledge of herbs and woodland things that flavored a stew greatly.'],
        [93, 'And the friar said grace, too, over the food, and Robin said “Amen!” And from then on they always had Mass on Sundays.']],
    'qa-2': [
        [93, 'Like Will Scarlet, this fellow was clad in scarlet, though he did not look quite as fine a gentleman.'],
        [93, 'He was a sturdy yeoman of honest face, with a voice far sweeter than Will’s.'],
        [93, 'He seemed to be a strolling minstrel.'],
        [93, 'He carried a harp in his hand, which he strummed, while his tenor voice rang out with:'],
        [93, 'She will wed me, back in town!']],
    'qa-3': [
        [93, 'Robin walked in the wood that evening with his stomach full and his heart, therefore, full of love for other men.'],
        [93, 'He did not stop the first passerby, as he often did.'],
        [94, '“‘Tis not in me to disturb a lover this night,” he muttered, as a memory of Marian came back to him.'],
        [94, '“If any of you set eyes on him after this,” he said finally, “bring him to me, for I wish to talk with him.”']],
    'qa-4': [
        [95, 'Yesterday I stood pledged to a maid and thought I would marry her soon.'],
        [95, 'But she has been taken from me and is to become an old knight’s bride this very day.'],
        [96, '“She says she loves me right well,” said the minstrel.']],
    'qa-5': [
        [95, 'This old Crusader coveted the land where my lady dwells.'],
        [95, 'The estate is not large, but it is all her own.'],
        [95, 'Knowing this, her brother says she must marry a nobleman who has a title, and he and the old knight have fixed it up for today.']],
    'qa-6': [
        [97, 'Will Stutely, have twenty-four men over at Plympton Church at three this afternoon.'],
        [97, 'Much, cook up some porridge for this youth!'],
        [97, 'Will Scarlet, you will see to dressing him for his wedding.'],
        [97, 'And Friar Tuck, be ready, good book in hand, at the church—perhaps you had better go ahead of us all.']],
    'qa-7': [
        [98, '“I can play a tune so merry that a sad lover will forget he is jilted,” said Robin.'],
        [98, '“I can play another tune that will make a bride leave her lord at the altar.'],
        [98, 'I can play another tune that will bring loving souls together even though they were five miles away from each other.”']],
    'qa-8': [
        [99, '“Courage, lady!” he whispered, “there is another minstrel near who may play more to your liking.”'],
        [101, 'And he was allowed to walk by her side up to the altar.'],
        [101, 'And he drew his bugle from underneath his green cloak and blew three notes that made the church rafters ring.'],
        [101, '“Seize him!” yelled the Bishop.'],
        [101, 'But they were blocked by the onlookers, who rose from their pews in alarm and crowded the aisles.'],
        [101, 'Meanwhile Robin leaped lightly over the altar rail and stationed himself in a nook by the altar.'],
        [101, '“Stand where you are!” he shouted, drawing his bow.'],
        [102, 'We shall have one, but the bride shall choose her own groom!'],
        [102, 'They seized the ten archers and the bride’s scowling brother and bound them as prisoners.'],
        [102, 'Then in came Allan-a-Dale with Will Scarlet for his best man.'],
        [102, 'She answered not in words but smiled with a glad light in her eyes, walked over to Allan, and clasped her arms about his neck.'],
        [103, '“The banns must be cried three times in the church—such is the law of our land.”'],
        [103, 'he pulled off the bishop’s frock from his back and put it on Little John.'],
        [103, 'So Little John climbed awkwardly into the choir and he called the banns for the marriage of the maid and Allan-a-Dale once, twice, and thrice.'],
        [103, 'My lord Bishop shall be a witness and seal the papers, but you, good friar, bless this pair with your book and candle.'],
        [103, 'So Friar Tuck, who had been back in one corner of the church all along, came forward.'],
        [104, 'Allan and his maid kneeled before him, while the old knight, held unwilling as a witness, gnashed his teeth in helpless rage.'],
        [104, 'The friar began the ceremony.'],
        [104, 'When he asked: “Who gives this woman?” Robin stepped up and answered in a clear voice: “I do! I, Robin Hood of Sherwood! And anyone who takes her from Allan-a-Dale shall pay dearly.”'],
        [104, 'And so the two were declared man and wife.']],
}

KEYS = {
    'source': 'Teacher’s Guide to the Core Classics Edition of Robin Hood (Judy Gardner, 2003), Vocabulary List 2 (verified in work/tg-list2.txt). Covet/coveted and vicinity occur in Chapter 8; their definitions are authored for the comic. The broader TG exercise sentences are not used, so no official exercise answer is scored. All fill-ins are exact Reader sentences. The guide gives no chapter study-question answers; all Q&A models are authored samples. Boss and Fact-or-Fib items are practice, with Reader evidence.',
    'answers': {},
    'vocab': ['covet', 'vicinity'],
}

EXCEPTIONS = '''# All definitions below are authored for the child; they are not quoted book definitions.
vocab|grace|Child-level meaning of "said grace ... over the food" on Reader p. 93; the Reader uses the word without defining it.
vocab|yeoman|Child-level meaning of "a sturdy yeoman" on Reader p. 93; the Reader uses the word without defining it. It describes the term generally and does not claim Allan farms.
vocab|tatters|Child-level meaning of "his clothes all in tatters" on Reader p. 94.
vocab|pledged|Child-level meaning of "stood pledged to a maid and thought I would marry her soon" on Reader p. 95.
vocab|covet|Teacher Guide List 2 word; child-level definition. Reader p. 95 has the inflection "coveted the land where my lady dwells". The guide asks pupils to find a definition; the fill-in here is a Reader sentence, not a TG exercise.
vocab|estate|Child-level meaning of the lady's land, "The estate is not large, but it is all her own" on Reader p. 95.
vocab|pomp|Child-level meaning of "full of pomp" on Reader p. 97; no definition appears there.
vocab|gentry|Child-level meaning of "All the gentry in the vicinity were to attend" on Reader p. 97; no definition appears there.
vocab|vicinity|Teacher Guide List 2 word; child-level definition. Reader p. 97 uses "in the vicinity"; official List 2 Part II item 4 confirms neighborhood = vicinity. No TG exercise is scored here.
vocab|bugle|Child-level meaning of Robin's horn (Reader p. 101 says "horn" then "bugle").
vocab|choir|Child-level meaning of the church location Little John climbs into on Reader p. 103; not the group of singers.
'''

DATA = {
    'meta': {'standard': 2, 'pages': '92 to 104', 'requireRefs': True},
    'sections': sections, 'panels': panels, 'vocab': V, 'cards': cards, 'matchWords': True,
    'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'Can you follow Robin’s wedding plan? Test your Chapter 8 knowledge.', 'items': mc},
    'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Decide whether each statement matches the story. Check the book’s explanation after every answer.', 'items': tf},
    'order': order, 'bookQuotes': bookQuotes,
    'comicSays': {'panels': [6, 8, 9, 14, 15, 27, 30, 33, 35]},
    'deep': deep, 'fill': fill, 'qa': qa,
    'badge': {'name': 'True Lovers’ Ally'},
}


def main():
    layout = json.loads((HERE / 'layout-fixes.json').read_text())
    for panel in DATA['panels']:
        for bubble_index, placement in layout.get(Path(panel['img']).stem, {}).items():
            assert set(placement) <= {'x', 'y', 'w', 'sx', 'notail'}
            panel['bubbles'][int(bubble_index)].update(placement)
    OUT.mkdir(exist_ok=True)
    (OUT / 'data.js').write_text('window.LESSON = ' + json.dumps(DATA, ensure_ascii=False, indent=1) + ';\n')
    (HERE / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in SCENES))
    for name, obj in [('qa-evidence.json', QAE), ('keys.json', KEYS)]:
        (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')
    (HERE / 'align-exceptions.txt').write_text(EXCEPTIONS)
    counts = [(sec, sum(p['sec'] == sec for p in panels)) for sec in sections]
    plan = '# Chapter 8 panel plan\n\nReader order; 38 pictures, no maps.\n\n'
    plan += '\n'.join(f'- {sec}: {sections[sec]} — {count} pictures' for sec, count in counts)
    plan += f'\n\n{sum(bool(p.get("core")) for p in panels)} Quick-path panels, 20 Boss questions, 12 Fact-or-Fib items, 10 fill-ins, eight verbatim TG Q&A (four core), four Think deep questions.\n\n'
    plan += '| Panel | Scene | Reader page |\n|---|---|---|\n'
    plan += ''.join(f'| {p["n"]} | {p["img"]} | {p["pg"]} |\n' for p in panels)
    (HERE / 'panel-plan.md').write_text(plan)
    print(f'Wrote {OUT / "data.js"}: {len(panels)} panels, {sum(bool(p.get("core")) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fact-or-Fib, 10 fill-ins, {len(qa["items"])} Q&A; sections {counts}')


if __name__ == '__main__':
    main()
