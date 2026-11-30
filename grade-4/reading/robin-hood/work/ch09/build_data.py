#!/usr/bin/env python3
"""Rebuild Ch9 content from the verified Reader (printed pp. 105–115).

Run: python3 -I grade-4/reading/robin-hood/work/ch09/build_data.py
No images are generated. Teacher Guide questions are verbatim; model answers are
samples written for this comic, not an official answer key. List 2 has no words
in this chapter, so vocabulary and fill-ins use the Reader only.
"""
import os
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIT = HERE.parent.parent
OUT = UNIT / 'ch09-guy-of-gisborne'
SCENES = []

SUFFIX = (' ONLY the people this scene names appear: no extra onlookers. '
          'No town, castle, houses or bridge anywhere unless this scene names them. '
          'Full-bleed painting to every edge: no border, frame line, white margin or text. '
          'Faces and main action below the upper quarter, with the same continuous scene above. '
          'No blood, visible wounds, dead bodies, cruel contact or injury detail.')


def speech(text, who, x=3, y=3, w=44):
    return dict(who=who, kind='speech', text=text, x=x, y=y, w=w)


def thought(text, who='Robin Hood', x=3, y=3, w=44):
    return dict(who=who, kind='thought', text=text, x=x, y=y, w=w, notail=True)


def P(sec, pg, slug, alt, caption, bubbles, book, scene, vocab=None, core=False):
    n = len(SCENES) + 1
    image = f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(image)[0], scene + SUFFIX))
    panel = dict(n=n, sec=sec, pg=pg, img=image, alt=alt, caption=caption,
                 bubbles=bubbles, book=book)
    if vocab:
        panel['vocab'] = vocab
    if core:
        panel['core'] = True
    return panel


sections = {
    'a': 'A hunter in horsehide',
    'b': 'Names and arrows',
    'c': 'Robin answers the hunter',
    'd': 'A cruel fight and a disguise',
    'e': 'The Sheriff makes a mistake',
}

panels = [
    P('a', 105, 'king-orders', 'The Sheriff looks troubled by the King’s order.',
      'The King had heard about Robin Hood. He ordered the Sheriff to capture Robin—or lose his job.',
      [thought('Capture Robin, or lose my office!', 'The Sheriff')],
      'Robin Hood’s name and deeds had reached the King’s ears in London, and he sent word to the Sheriff to capture the outlaw, or lose his office.',
      '{SHERIFF} stands alone, troubled and tense, in a plain medieval stone room. No other person, no letter or writing.', core=True),
    P('a', 105, 'forest-search', 'The Sheriff searches the forest without finding Robin.',
      'The Sheriff tried to catch Robin by surprise in the forest. Every try failed.',
      [thought('Where is that outlaw?', 'The Sheriff')],
      'So the Sheriff tried to surprise Robin Hood in the forest, but always without success.',
      '{SHERIFF} peers impatiently around an oak trunk in {SHERWOOD}. He is the only visible person; Robin is not visible.'),
    P('a', 105, 'greater-reward', 'The Sheriff hopes a larger reward will attract a skilled hunter.',
      'The Sheriff increased the reward for catching Robin. He hoped the best men in the kingdom would try.',
      [thought('A greater reward may bring the best men.', 'The Sheriff')],
      'He also increased the price put on Robin’s head, in the hope that the best men of the kingdom would try to capture him.',
      '{SHERIFF} stands alone in a plain medieval room, one hand raised as he considers his next move. No money, writing, notices or other people.'),
    P('a', '105-106', 'hired-knight', 'Guy of Gisborne carries his bow and sword.',
      'Guy of Gisborne was a hired knight in the King’s army. He was skilled with both bow and sword, but the book calls him <b>treacherous</b>.',
      [thought('I will hunt Robin Hood.', 'Sir Guy')],
      'Sir Guy was one of the best men with a bow or sword in all the King’s service, but his heart was black and treacherous.',
      '{GUY} stands alone with a longbow in his hand and a sheathed sword at his side, a hard and watchful expression. Simple medieval setting, no horsehide disguise yet.', vocab=['treacherous'], core=True),
    P('a', 106, 'alone', 'Guy tells the Sheriff he will hunt Robin alone.',
      'With the King’s permission, Guy came to Nottingham. He meant to capture Robin, dead or alive. The Sheriff offered men, but Guy said he must go alone.',
      [speech('How many men do you need?', 'The Sheriff'), speech('None. I must go alone.', 'Sir Guy', x=53)],
      '“None,” replied Sir Guy. “I must go alone.',
      '{SHERIFF} at left and {GUY} at right face one another in a plain medieval stone room. Guy carries a bow and a sheathed sword; no horsehide disguise yet.'),
    P('a', 106, 'silver-signal', 'Guy shows the Sheriff his silver bugle.',
      'Guy told the Sheriff to keep his men ready at Barnesdale. A blast on Guy’s <b>silver bugle</b> would call them.',
      [speech('Listen for my silver bugle.', 'Sir Guy', x=53)],
      'But you hold your men in readiness at Barnesdale, and when you hear a blast from this silver bugle, come quickly, for I shall have the sly Robin within my clutches.',
      '{GUY} at right shows a small silver bugle to {SHERIFF} at left in a plain medieval stone room. Exactly these two men, no horsehide disguise yet.', vocab=['bugle'], core=True),
    P('a', 106, 'almost-quarrel', 'Robin and Little John each want to approach the stranger.',
      'That morning Robin and Little John nearly quarreled. Each wanted to challenge a curious stranger alone. Robin insisted on going himself.',
      [speech('I will approach him myself.', 'Robin Hood')],
      'Now as it happened, Robin Hood and Little John had come near having a quarrel that morning because both had seen a curious-looking fellow, and each wanted to challenge him alone.',
      '{ROBIN} at left and {JOHN} at right stand facing one another in {SHERWOOD}, each gesturing toward the same offscreen path. The stranger is outside the picture. No fighting or threatening contact.', vocab=['quarrel']),
    P('a', 107, 'horsehide', 'The stranger wears a dried horsehide with a head, mane and tail.',
      'The stranger seemed to have <b>three legs</b>! Really, he wore a dried horse skin over his ragged clothes. Its head was his helmet; its tail looked like an extra leg.',
      [thought('A horsehide! That explains the strange shape.')],
      'The skin of the head made a helmet, while the tail gave the odd three-legged appearance.',
      '{ROBIN} at left looks at {GUY} at right wearing {HORSEHIDE}, holding a longbow, in {SHERWOOD}. Show the whole costume with two human legs and the tail hanging behind. No living horse, no extra legs.', vocab=['disguise'], core=True),

    P('b', 107, 'lost-way', 'Robin greets the stranger, who says he is lost.',
      'Robin greeted the stranger and noticed his bow. The stranger said he was a fairly good archer—but had lost his way.',
      [speech('You look like a good archer.', 'Robin Hood'), speech('I have lost my way.', 'Sir Guy', x=53)],
      '“Fairly good,” said the stranger. “But it’s not archery that I am thinking of this morning. I have lost my way.”',
      '{ROBIN} at left greets {GUY} at right wearing {HORSEHIDE} and carrying a longbow on a path in {SHERWOOD}.'),
    P('b', 108, 'ranger-claim', 'Robin hides his name while talking with the stranger.',
      'Robin hid who he was. He claimed to be one of the King’s Rangers, guarding the deer. The stranger said he was seeking Robin Hood on the King’s business.',
      [speech('I am one of the King’s Rangers.', 'Robin Hood')],
      '“I am one of the King’s Rangers,” replied Robin, “set here to guard his deer.”',
      '{ROBIN} at left speaks calmly to {GUY} at right wearing {HORSEHIDE}, on the wooded path. Both hold their bows lowered. No deer or other people.', vocab=['ranger'], core=True),
    P('b', 108, 'offer-archery', 'Robin suggests an archery contest before showing any hideaways.',
      'Robin understood what the stranger wanted. He offered to show Robin’s hideaways later, then suggested they test their archery.',
      [speech('First, let us try our shooting.', 'Robin Hood')],
      'Meanwhile let us try our mastery at shooting arrows.',
      '{ROBIN} at left gestures toward an open space between the trees, speaking to {GUY} at right wearing {HORSEHIDE}. Their bows are lowered, in {SHERWOOD}.', vocab=['mastery']),
    P('b', 108, 'willow-targets', 'Two willow branches have been set up as archery targets.',
      'They cut down two willow branches and set them up <b>sixty yards</b> away. The stranger asked Robin to shoot first.',
      [speech('I will follow you.', 'Sir Guy', x=53)],
      'The other agreed, and they cut down two willow branches and set them up at a distance of sixty yards.',
      'A wide view along a forest shooting lane: {ROBIN} at lower left and {GUY} wearing {HORSEHIDE} at lower right stand well back from exactly two upright slender willow branches used as targets. No circular archery boards or markings.'),
    P('b', 109, 'robin-first-shot', 'Robin’s first arrow misses the willow branch by an inch.',
      'Robin shot carelessly. His first arrow missed the branch by just an inch.',
      [thought('Close—but I missed it.')],
      'So Robin stepped forward and carelessly sent his shaft whizzing toward the wand, missing it by just an inch.',
      'Close view of one slender upright willow target. An arrow passes just beside the branch, missing it narrowly; no person visible. Leafy forest surrounds the target, no measurements or lettering.', vocab=['shaft', 'wand']),
    P('b', 109, 'guy-first-shot', 'Guy takes more care but misses by a wider margin.',
      'The stranger took more care with his first shot. Yet his arrow missed by more than Robin’s had.',
      [thought('I must aim carefully.', 'Sir Guy')],
      'The stranger in the horsehide followed with more care, yet missed by a wider margin.',
      '{GUY} wearing {HORSEHIDE} alone in the near foreground has just released an arrow toward one distant slender willow target. His arrow passes clearly to the side of the target. The view follows the shooting lane, no other people.'),
    P('b', 109, 'garland-hit', 'Guy’s second arrow lands inside the garland.',
      'On the second round, Guy shot first. His arrow landed neatly inside the little <b>garland</b> at the top of the target.',
      [thought('That shot is better.', 'Sir Guy')],
      'On the second round the stranger led off and landed neatly within the small garland at the top of the target, but Robin shot far better and split the branch itself clean down the middle.',
      'Close view of one upright willow target in a forest clearing. A single arrow is lodged within the small leafy garland at its top. The willow branch is still whole and unsplit. No people visible.', vocab=['garland']),
    P('b', 109, 'split-branch', 'Robin’s next arrow splits the willow branch down the middle.',
      'Robin did even better: he split the branch down the middle! The stranger praised him as perhaps better than Robin Hood himself.',
      [speech('You may be better than Robin Hood!', 'Sir Guy', x=53)],
      'but Robin shot far better and split the branch itself clean down the middle.',
      'Close view of the other slender willow target in a forest clearing. Robin’s arrow has split the branch straight down its middle, with splinters opening around the shaft. No people visible, no circular archery board.', core=True),
    P('b', 109, 'guy-names-himself', 'Guy proudly gives his name while Robin listens quietly.',
      'Robin kept his name secret until the stranger gave his own. Guy proudly named himself and called Robin a coward, forgetting that he had just lost the contest.',
      [speech('I am Guy of Gisborne.', 'Sir Guy', x=53)],
      'He said this with a great show of pride, and he strutted back and forth, forgetful that he had just been beaten at archery.',
      '{GUY} at right wearing {HORSEHIDE} struts proudly before {ROBIN} at left, who watches quietly in the forest clearing. Both bows are lowered.'),

    P('c', 110, 'highway-robber', 'Guy calls Robin a robber, and Robin questions him.',
      'Robin asked what harm Robin Hood had done Guy. Guy avoided that question and called him a <b>highway robber</b>.',
      [speech('What harm has Robin done you?', 'Robin Hood'), speech('He is a highway robber.', 'Sir Guy', x=53)],
      '“He is a highway robber,” said Sir Guy, evading the question.',
      '{ROBIN} at left questions {GUY} at right wearing {HORSEHIDE} on a forest path. Guy turns his face aside impatiently; both weapons are lowered.', vocab=['evading']),
    P('c', 110, 'robin-defense', 'Robin defends his treatment of poor and helpless people.',
      'Robin defended his name. He said he gave what he took from the rich to the poor, protected women and children, and sided with the weak and helpless.',
      [speech('Does he not side with the weak and helpless?', 'Robin Hood')],
      '“Has he ever taken anything from the rich that he did not give again to the poor? Does he not protect the women and children and side with the weak and helpless? Is not his greatest crime shooting a few of the King’s deer?”',
      '{ROBIN} at left speaks earnestly with an open hand to {GUY} at right wearing {HORSEHIDE}, who listens impatiently in {SHERWOOD}. No imagined poor people, children, coins or deer appear.', core=True),
    P('c', 110, 'reward-offer', 'Guy offers part of his reward and explains the bugle signal.',
      'Guy explained his plan: once he had Robin, a long blast would summon the Sheriff. He offered the supposed Ranger <b>half his forty-pound reward</b>.',
      [speech('Show him to me, and share my reward.', 'Sir Guy', x=53)],
      'And if you show him to me I’ll give you half of my forty-pound reward.',
      '{GUY} at right wearing {HORSEHIDE} holds up his silver bugle while speaking to {ROBIN} at left in {SHERWOOD}. No money is being exchanged.', vocab=['summon', 'reward']),
    P('c', 110, 'true-name', 'Robin reveals who he is.',
      'Robin said he would not help hang a man even for ten times that reward. Then he told Guy the truth: <b>“I myself am Robin Hood.”</b>',
      [speech('I myself am Robin Hood.', 'Robin Hood')],
      '“I would not help hang a man for ten times forty pounds,” said the outlaw. “Yet will I point out Robin to you for the reward I find at my sword’s point. I myself am Robin Hood.”',
      '{ROBIN} at left stands firmly and reveals his identity to {GUY} at right wearing {HORSEHIDE}, who looks alert and surprised in the forest clearing. Swords are still sheathed, no attack yet.', core=True),

    P('d', '110-111', 'unfair-start', 'Guy draws his sword before Robin is ready.',
      'Guy struck before Robin had time to guard himself. Robin dodged and drew his sword. He called the surprise attack a foul trick.',
      [speech('A foul trick!', 'Robin Hood')],
      'His sword came from beneath the horse’s hide with the speed that comes from long practice, and before Robin had chance to guard himself, Sir Guy slashed at him.',
      '{GUY} at right wearing {HORSEHIDE} has drawn his sword and holds it away from the other man; {ROBIN} at left steps back, hand just reaching for his own sword. Capture the tense moment before contact, with clear distance between them in {SHERWOOD}.'),
    P('d', 111, 'long-duel', 'Robin and Guy face each other in a long sword fight.',
      'They fought for two full hours. Robin fought for his life. Guy fought for the reward and the King’s favor.',
      [thought('I am fighting for my life.')],
      'One was fighting for his life, the other for a reward and the King’s favor.',
      '{ROBIN} at left and {GUY} at right wearing {HORSEHIDE} face one another with swords held ready but not touching in a sunlit forest clearing. Wide space between them. No contact, no wounds or fallen person.', vocab=['parry'], core=True),
    P('d', 111, 'tree-root', 'Robin’s boot catches on a tree root.',
      'Then Robin stumbled over a tree root. A fair knight would have let him recover, but Guy attacked him while he was down and wounded his left side.',
      [thought('A tree root!')],
      'Neither had yet touched the other, until Robin unluckily stumbled over the root of a tree, and Sir Guy, instead of giving him the chance to recover himself, as any true knight would have done, struck Robin while he was down and wounded him in the left side.',
      'Close view of {ROBIN} from the knees down: his boot catches on an exposed tree root on the forest floor at the moment of stumbling. No second person, no weapons, no injury or fallen body visible.'),
    P('d', '111-112', 'prayer', 'Robin looks upward as he asks for protection.',
      'Robin prayed for protection. Then he sprang up and fought back.',
      [speech('Shield me now!', 'Robin Hood')],
      '“Ah, dear Lady in Heaven,” gasped Robin, uttering his favorite prayer, “shield me now! ‘Twas never a man’s destiny to die before his day.”',
      'A close portrait of {ROBIN}, face and shoulders only, gazing upward with urgency beneath the leafy canopy of {SHERWOOD}. His lower body and the fight are outside the picture; no other person or weapon visible.'),
    P('d', 112, 'regret', 'Robin looks down with regret after the fight.',
      'Robin’s next stroke killed Guy. Robin looked at him regretfully and said he would not willingly have killed him.',
      [speech('I would not willingly have killed you.', 'Robin Hood')],
      'Robin looked at the slain man regretfully.',
      'A close portrait of {ROBIN} alone, head and shoulders only, looking downward with sadness and regret in {SHERWOOD}. Everything he is looking at is outside the picture. No sword, no body, no wound, no blood.', core=True),
    P('d', 112, 'changed-disguise', 'Robin puts on the horsehide, which hides most of his face.',
      'Robin bound his cut, which was not serious. He hid Guy in the bushes, disguised himself in Guy’s horsehide, and put his own cloak on Guy. He also made Guy’s face hard to recognize.',
      [thought('This horsehide will hide my face.')],
      'Then he dragged the dead body into the bushes, took off the horse’s hide, and put it upon himself.',
      '{ROBIN} alone wearing {HORSEHIDE} over his Lincoln-green tunic, adjusting the dry horse-head hood so that most of his face is hidden. He stands well away from dense bushes in {SHERWOOD}. Nothing is visible inside or behind the bushes; no second figure, cloak on the ground, corpse or weapon.', vocab=['disguise']),
    P('d', 112, 'long-blast', 'Robin blows Guy’s silver bugle while wearing the horsehide.',
      'Robin blew one long blast on Guy’s silver bugle. In twenty-five minutes, a <b>score</b>—twenty—of the Sheriff’s best archers arrived.',
      [thought('Now for Guy’s signal.')],
      'Pulling the horsehide well over himself, so that the helmet hid most of his face, Robin seized the silver bugle and blew a long blast.',
      '{ROBIN} alone wearing {HORSEHIDE} with the hood hiding most of his face, blowing a small silver bugle in {SHERWOOD}. This is the moment he calls: nobody has arrived yet. Show no other horn.', vocab=['score'], core=True),

    P('e', 114, 'sheriff-greeting', 'The Sheriff mistakes the disguised Robin for Guy.',
      'The Sheriff called the horsehide-wearing man <b>Sir Guy</b>. He had not recognized Robin.',
      [speech('What news, Sir Guy?', 'The Sheriff', x=53)],
      '“What news, Sir Guy?” said the Sheriff.',
      '{ROBIN} at left wearing {HORSEHIDE}, face hidden by the horse-head hood, meets {SHERIFF} at right, who is a little out of breath. Tight two-person view in {SHERWOOD}; the archers are outside this picture.'),
    P('e', 114, 'careful-truth', 'Robin carefully describes the fight to the Sheriff.',
      'Robin said that he and Guy had fought, and that the man wearing Robin’s cloak lay nearby. Those words were true—but he let the Sheriff think Robin was dead.',
      [speech('He that wears Robin’s cloak lies yonder.', 'Robin Hood')],
      '“Robin Hood and Guy of Gisborne had a fight, and he that wears Robin’s cloak lies yonder.”',
      '{ROBIN} at left wearing {HORSEHIDE} with face hidden, speaks to {SHERIFF} at right and gestures toward an offscreen place in the forest. Do not show the place he points at, any body or a cloak on the ground.', core=True),
    P('e', 114, 'delighted-sheriff', 'The Sheriff rubs his hands with delight.',
      'The delighted Sheriff believed Robin had been killed. He ordered one man to give the supposed Guy a horse and told the others to bury the man in Robin’s cloak.',
      [speech('The best news I have heard!', 'The Sheriff', x=53)],
      '“The best news I have heard in all my life!” exclaimed the Sheriff, rubbing his hands.',
      'Close view of {SHERIFF} alone, rubbing his hands with a delighted grin in {SHERWOOD}. No burial, horse, body or other people visible.'),
    P('e', 114, 'ride-back', 'Robin rides beside the Sheriff toward Nottingham.',
      'They rode back toward Nottingham. Robin made himself talk merrily as they went.',
      [thought('I must keep talking merrily.')],
      'So they put spurs to their horses, and as they rode, Robin forced himself to talk merrily.',
      '{ROBIN} at left wearing {HORSEHIDE} and {SHERIFF} at right ride side by side on two separate ordinary horses along a woodland road. Robin’s disguise is clearly a costume worn above the saddle, not part of his mount. Tight two-rider view; no other people or town buildings visible.'),
    P('e', 114, 'town-gates', 'At Nottingham’s gates, the Sheriff offers a greater reward.',
      'At the town gates Robin asked a favor. The Sheriff offered double the reward. Robin replied that no man had taken Robin yesterday, and none would take him tomorrow.',
      [speech('You may ask for double your reward.', 'The Sheriff', x=53)],
      '“You can ask for double your reward, and it will be yours. It isn’t every man that can take Robin Hood.”',
      '{ROBIN} at left wearing {HORSEHIDE} and {SHERIFF} at right, still mounted on their two separate horses, speak just outside {NOTTINGHAM_GATE}. No other people in this tight view.', vocab=['boasting']),
    P('e', 115, 'own-horn', 'Robin blows his own horn at the town gates.',
      'Robin suddenly blew <b>three loud blasts on his own horn</b>, drew his bow, and sent arrows among the astonished Sheriff’s men.',
      [thought('Now my own horn!')],
      'Then he blew three loud blasts upon his own horn, drew out his own bow, and before the astonished Sheriff and his men could defend themselves, arrows were whistling in their midst.',
      'Close view of {ROBIN} wearing {HORSEHIDE}, blowing his own simple curved hunting horn just outside {NOTTINGHAM_GATE}. Show only his face, shoulders and horn, with the horsehide hood still present. This horn is plain and distinct from Guy’s small silver bugle. No arrows in flight or other people visible.', core=True),
    P('e', 115, 'friends-arrive', 'Will Scarlet and Will Stutely join Robin as the Sheriff’s force flees.',
      'Will Scarlet and Will Stutely had been watching. They arrived in time, and the Sheriff’s surprised force ran away. Robin and his men shot after them and laughed to see them go.',
      [thought('They are running!')],
      'Will Scarlet and Will Stutely had been watching ever since the Sheriff and Robin rode back toward Nottingham. Now in good time they came and the Sheriff’s surprised force turned tail and ran, while Robin and his men sped swift arrows after them and laughed to see them go.',
      'Close upper-body view of {ROBIN} wearing {HORSEHIDE} at center, {WILL} at left and {STUTELY} at right holding their longbows as they watch the Sheriff’s force flee offscreen beyond the picture. Crop below their upper bodies: Robin is still mounted, with his saddle and horse entirely outside the lower crop; do not show him standing on foot. Robin and his two friends laugh in relief. Nottingham’s stone gates stand behind these three men. No other people visible, no arrow impacts or injuries.', core=True),
]

VOCAB_ROWS = [
    ('treacherous', 'treacherous', 'Willing to betray or trick someone who trusts you.', 106),
    ('bugle', 'bugle', 'A horn used to give a signal.', 106),
    ('quarrel', 'quarrel', 'An angry disagreement.', 106),
    ('disguise', 'disguise', 'A change in appearance that hides who you are.', 106),
    ('ranger', 'Ranger', 'A person who guards the King’s deer.', 108),
    ('mastery', 'mastery', 'Great skill at doing something.', 108),
    ('shaft', 'shaft', 'An arrow.', 109),
    ('wand', 'wand', 'Here, a slender branch used as a target.', 109),
    ('garland', 'garland', 'A ring of leaves or flowers.', 109),
    ('evading', 'evading', 'Avoiding a direct answer.', 110),
    ('summon', 'summon', 'To call someone to come.', 110),
    ('reward', 'reward', 'Something offered for doing a particular task.', 110),
    ('parry', 'parry', 'To ward off a weapon or a blow.', 111),
    ('score', 'score', 'Twenty.', 112),
    ('boasting', 'boasting', 'Speaking too proudly about yourself.', 114),
]
vocab = {k: dict(w=w, d=d, src=f'The book (p. {pg})' if k in {'parry', 'score'}
                else f'Word from the book (p. {pg}); meaning written for this comic')
         for k, w, d, pg in VOCAB_ROWS}
cards = ['treacherous', 'bugle', 'disguise', 'ranger', 'shaft', 'wand', 'garland',
         'evading', 'summon', 'reward', 'parry', 'score']


def Q(id, sec, q, options, answer, why, evidence):
    item = dict(id=id, q=q, o=options, a=answer, why=why, src='Practice', evidence=evidence)
    if sec:
        item['sec'] = sec
    return item


mc = [
    Q('mc-1', 'a', 'What did the King order the Sheriff to do?',
      ['Capture the outlaw, or lose his office', 'Invite the outlaw to a feast', 'Give the forest to the outlaws', 'Send a minstrel to London'], 0,
      'The King told the Sheriff to capture the outlaw, or lose his office (p. 105).',
      'Robin Hood’s name and deeds had reached the King’s ears in London, and he sent word to the Sheriff to capture the outlaw, or lose his office.'),
    Q('mc-2', 'a', 'Where did Guy tell the Sheriff to keep his men ready?',
      ['London', 'Barnesdale', 'Gamewell Lodge', 'Fountain’s Abbey'], 1,
      'Guy told the Sheriff to hold his men in readiness at Barnesdale (p. 106).',
      'But you hold your men in readiness at Barnesdale, and when you hear a blast from this silver bugle, come quickly, for I shall have the sly Robin within my clutches.'),
    Q('mc-3', 'a', 'Why did Robin and Little John nearly quarrel?',
      ['They had lost their bows', 'They each wanted the greater reward', 'Each wanted to challenge the curious fellow alone', 'Each wanted to go back to Nottingham'], 2,
      'Both had seen the curious-looking fellow, and each wanted to challenge him alone (p. 106).',
      'Now as it happened, Robin Hood and Little John had come near having a quarrel that morning because both had seen a curious-looking fellow, and each wanted to challenge him alone.'),
    Q('mc-4', None, 'What gave the stranger his odd three-legged appearance?',
      ['A walking staff', 'A branch caught in his belt', 'An extra boot', 'The horsehide’s tail'], 3,
      'The tail gave the odd three-legged appearance (p. 107).',
      'The skin of the head made a helmet, while the tail gave the odd three-legged appearance.'),
    Q('mc-5', 'b', 'What did the men use as targets?',
      ['Two willow branches', 'A pair of round shields', 'Apples on a wall', 'Painted boards'], 0,
      'They cut down two willow branches and set them sixty yards away (p. 108).',
      'The other agreed, and they cut down two willow branches and set them up at a distance of sixty yards.'),
    Q('mc-6', 'b', 'How close was Robin’s first shot?',
      ['It split the branch', 'It missed by just an inch', 'It hit the center of the garland', 'It fell halfway along the path'], 1,
      'Robin missed the wand by just an inch (p. 109).',
      'So Robin stepped forward and carelessly sent his shaft whizzing toward the wand, missing it by just an inch.'),
    Q('mc-7', 'b', 'What did Robin do on the second round?',
      ['He broke his bowstring', 'He gave up the contest', 'He split the branch clean down the middle', 'He shot into the grass'], 2,
      'Robin split the branch itself clean down the middle (p. 109).',
      'On the second round the stranger led off and landed neatly within the small garland at the top of the target, but Robin shot far better and split the branch itself clean down the middle.'),
    Q('mc-8', None, 'What name did the stranger give?',
      ['Will Gamewell', 'Much the miller’s son', 'Friar Tuck', 'Guy of Gisborne'], 3,
      'He said, “I am Guy of Gisborne” (p. 109).',
      'I am Guy of Gisborne.'),
    Q('mc-9', 'c', 'How did Robin defend taking things from the rich?',
      ['He gave them again to the poor', 'He bought fine horses', 'He kept all the money', 'He sent gifts to Guy'], 0,
      'Robin asked whether he had taken anything from the rich that he did not give again to the poor (p. 110).',
      'Has he ever taken anything from the rich that he did not give again to the poor?'),
    Q('mc-10', 'c', 'What would a long blast on Guy’s silver bugle do?',
      ['Call the King’s deer', 'Summon the Sheriff and all his men', 'Begin the wedding', 'Bring Little John with a quarterstaff'], 1,
      'A long blast would summon the Sheriff and all his men (p. 110).',
      'A long blast upon it will summon the Sheriff and all his men once I have Robin within my grasp.'),
    Q('mc-11', 'c', 'What did Guy offer for being shown Robin Hood?',
      ['His horse and sword', 'A place in the King’s army', 'Half of his forty-pound reward', 'All the arrows in his quiver'], 2,
      'Guy offered half of his forty-pound reward (p. 110).',
      'And if you show him to me I’ll give you half of my forty-pound reward.'),
    Q('mc-12', None, 'What did Robin say about helping to hang a man?',
      ['He would do it for a horse', 'He would help Guy for the reward', 'He would ask the Sheriff for more money', 'He would not help hang a man for ten times forty pounds'], 3,
      'Robin said he would not help hang a man for ten times forty pounds (p. 110).',
      '“I would not help hang a man for ten times forty pounds,” said the outlaw.'),
    Q('mc-13', 'd', 'What made Guy’s first sword attack unfair?',
      ['He slashed before Robin had a chance to guard himself', 'He used a wooden sword', 'He asked Robin to put his bow away', 'He waited until both men were ready'], 0,
      'Guy slashed before Robin had a chance to guard himself (pp. 110–111).',
      'His sword came from beneath the horse’s hide with the speed that comes from long practice, and before Robin had chance to guard himself, Sir Guy slashed at him.'),
    Q('mc-14', 'd', 'What was Guy fighting for?',
      ['His family’s freedom', 'A reward and the King’s favor', 'A place in Robin’s band', 'A garland from the contest'], 1,
      'Robin fought for his life; Guy fought for a reward and the King’s favor (p. 111).',
      'One was fighting for his life, the other for a reward and the King’s favor.'),
    Q('mc-15', 'd', 'How did Robin look at Guy after Guy died?',
      ['Proudly', 'Carelessly', 'Regretfully', 'Merrily'], 2,
      'Robin looked at the slain man regretfully (p. 112).',
      'Robin looked at the slain man regretfully.'),
    Q('mc-16', None, 'What did Robin put on to disguise himself after the fight?',
      ['The Sheriff’s robes', 'A friar’s cloak', 'A scarlet hat', 'The horse’s hide'], 3,
      'Robin took off the horse’s hide and put it upon himself (p. 112).',
      'Then he dragged the dead body into the bushes, took off the horse’s hide, and put it upon himself.'),
    Q('mc-17', 'e', 'Who did the Sheriff think he was greeting?',
      ['Sir Guy', 'Little John', 'Will Scarlet', 'The King'], 0,
      'The Sheriff asked, “What news, Sir Guy?” (p. 114).',
      '“What news, Sir Guy?” said the Sheriff.'),
    Q('mc-18', 'e', 'How did Robin describe the man who lay nearby?',
      ['The man who guards the deer', 'He that wears Robin’s cloak', 'The man who cooks for the outlaws', 'The man who sang at the wedding'], 1,
      'Robin said that he who wore Robin’s cloak lay yonder (p. 114).',
      '“Robin Hood and Guy of Gisborne had a fight, and he that wears Robin’s cloak lies yonder.”'),
    Q('mc-19', 'e', 'What did Robin blow at the town gates?',
      ['A whistle for the dogs', 'One long blast on the silver bugle', 'Three loud blasts on his own horn', 'A tune on a flute'], 2,
      'He blew three loud blasts upon his own horn (p. 115).',
      'Then he blew three loud blasts upon his own horn, drew out his own bow, and before the astonished Sheriff and his men could defend themselves, arrows were whistling in their midst.'),
    Q('mc-20', None, 'Which two friends had been watching the ride toward Nottingham?',
      ['Little John and Much', 'Allan-a-Dale and Friar Tuck', 'The King and the Bishop', 'Will Scarlet and Will Stutely'], 3,
      'Will Scarlet and Will Stutely had been watching since the Sheriff and Robin rode toward Nottingham (p. 115).',
      'Will Scarlet and Will Stutely had been watching ever since the Sheriff and Robin rode back toward Nottingham.'),
]


def F(id, statement, answer, why, evidence):
    return [statement, answer, why, dict(id=id, evidence=evidence)]


tf = [
    F('tf-1', 'The Sheriff hoped a greater reward would bring the best men to hunt Robin.', True,
      'True. He hoped the best men of the kingdom would try to capture Robin (p. 105).',
      'He also increased the price put on Robin’s head, in the hope that the best men of the kingdom would try to capture him.'),
    F('tf-2', 'Guy wore a deer skin as his disguise.', False,
      'Fib. He wore the sun-dried skin of a horse, complete with head, tail and mane (p. 107).',
      'He seemed to be a three-legged creature at first sight, but on coming nearer Robin saw that it was really nothing but a poorly-clad man, who had covered up his rags with the sun-dried skin of a horse, complete with the head, tail, and mane.'),
    F('tf-3', 'Robin claimed to be one of the King’s Rangers.', True,
      'True. Robin said he was one of the King’s Rangers, set to guard the deer (p. 108).',
      '“I am one of the King’s Rangers,” replied Robin, “set here to guard his deer.”'),
    F('tf-4', 'Guy split the branch down the middle in the second round.', False,
      'Fib. Guy hit within the garland, but Robin split the branch (p. 109).',
      'On the second round the stranger led off and landed neatly within the small garland at the top of the target, but Robin shot far better and split the branch itself clean down the middle.'),
    F('tf-5', 'Guy called Robin a highway robber.', True,
      'True. Guy called him a highway robber while evading Robin’s question (p. 110).',
      '“He is a highway robber,” said Sir Guy, evading the question.'),
    F('tf-6', 'Robin stumbled over a stone during the sword fight.', False,
      'Fib. Robin stumbled over the root of a tree (p. 111).',
      'Neither had yet touched the other, until Robin unluckily stumbled over the root of a tree, and Sir Guy, instead of giving him the chance to recover himself, as any true knight would have done, struck Robin while he was down and wounded him in the left side.'),
    F('tf-7', 'Robin looked at Guy regretfully after killing him.', True,
      'True. Robin looked at the slain man regretfully (p. 112).',
      'Robin looked at the slain man regretfully.'),
    F('tf-8', 'Robin used Guy’s silver bugle to call the Sheriff’s men.', True,
      'True. Wearing the horsehide, Robin seized the silver bugle and blew a long blast (p. 112).',
      'Pulling the horsehide well over himself, so that the helmet hid most of his face, Robin seized the silver bugle and blew a long blast.'),
    F('tf-9', 'The Sheriff offered to double the supposed Guy’s reward.', True,
      'True. The Sheriff said he could ask for double the reward (p. 114).',
      'You can ask for double your reward, and it will be yours.'),
    F('tf-10', 'Will Scarlet and Little John had been watching the ride toward Nottingham.', False,
      'Fib. The two watchers were Will Scarlet and Will Stutely (p. 115).',
      'Will Scarlet and Will Stutely had been watching ever since the Sheriff and Robin rode back toward Nottingham.'),
]

order = {'title': 'Put it in order', 'prompt': 'Put these events in the order they happened.', 'steps': [
    {'id': 'o1', 'text': 'Guy tells the Sheriff to listen for his silver bugle.',
     'evidence': 'But you hold your men in readiness at Barnesdale, and when you hear a blast from this silver bugle, come quickly, for I shall have the sly Robin within my clutches.'},
    {'id': 'o2', 'text': 'Robin and the stranger set up willow targets.', 'after': 'o1',
     'evidence': 'The other agreed, and they cut down two willow branches and set them up at a distance of sixty yards.'},
    {'id': 'o3', 'text': 'Robin reveals his true name.', 'after': 'o2',
     'evidence': 'I myself am Robin Hood.'},
    {'id': 'o4', 'text': 'Guy and Robin fight with swords.', 'after': 'o3',
     'evidence': 'Then neither spoke more but fell to work sternly—lunge and thrust and parry.'},
    {'id': 'o5', 'text': 'Robin wears the horsehide and blows the silver bugle.', 'after': 'o4',
     'evidence': 'Pulling the horsehide well over himself, so that the helmet hid most of his face, Robin seized the silver bugle and blew a long blast.'},
    {'id': 'o6', 'text': 'Robin rides toward Nottingham with the Sheriff.', 'after': 'o5',
     'evidence': 'So they put spurs to their horses, and as they rode, Robin forced himself to talk merrily.'},
    {'id': 'o7', 'text': 'Robin blows his own horn at the town gates.', 'after': 'o6',
     'evidence': 'Then he blew three loud blasts upon his own horn, drew out his own bow, and before the astonished Sheriff and his men could defend themselves, arrows were whistling in their midst.'},
]}

bookQuotes = [
    {'id': 'quote-ranger', 'quote': 'I am one of the King’s Rangers', 'who': 'Robin Hood',
     'options': ['Robin Hood', 'Sir Guy', 'Little John', 'The Sheriff'], 'pg': 108,
     'attribution': '“I am one of the King’s Rangers,” replied Robin, “set here to guard his deer.”'},
    {'id': 'quote-robber', 'quote': 'He is a highway robber', 'who': 'Sir Guy',
     'options': ['Sir Guy', 'Robin Hood', 'Little John', 'The Sheriff'], 'pg': 110,
     'attribution': '“He is a highway robber,” said Sir Guy, evading the question.'},
    {'id': 'quote-news', 'quote': 'What news, Sir Guy?', 'who': 'The Sheriff',
     'options': ['The Sheriff', 'Robin Hood', 'Little John', 'Will Stutely'], 'pg': 114,
     'attribution': '“What news, Sir Guy?” said the Sheriff.'},
]

deep = [
    {'id': 'deep-why', 'level': 'why', 'q': 'Why did the Sheriff increase the reward for catching Robin?',
     'premises': [{'text': 'The King told the Sheriff to capture the outlaw or lose his office.', 'pg': 105},
                  {'text': 'The Sheriff tried to surprise Robin in the forest, but always without success.', 'pg': 105},
                  {'text': 'He hoped that the best men of the kingdom would try to capture Robin.', 'pg': 105}],
     'starter': 'The Sheriff increased the reward because he hoped...',
     'look': [{'point': 'You explained that the Sheriff wanted the best men to try.', 'pg': 105},
              {'point': 'You connected that hope with his failed attempts and the King’s order.', 'pg': 105}],
     'talk': 'Why might a bigger reward make someone try a difficult task?'},
    {'id': 'deep-compare', 'level': 'compare', 'q': 'Compare the first and second rounds of the archery contest.',
     'premises': [{'text': 'Robin missed the wand by just an inch; the stranger missed by a wider margin.', 'pg': 109},
                  {'text': 'On the second round the stranger hit within the garland, but Robin split the branch.', 'pg': 109}],
     'starter': 'In the first round... In the second round...',
     'look': [{'point': 'You described both men missing in the first round.', 'pg': 109},
              {'point': 'You described Guy’s garland shot and Robin’s split branch in the second.', 'pg': 109},
              {'point': 'You used the results to compare their skill.', 'pg': 109}],
     'talk': 'How does the contest make Guy’s proud behavior seem foolish?'},
    {'id': 'deep-whatif', 'level': 'whatif', 'q': 'What if the Sheriff had asked who was inside the horsehide before trusting him?',
     'premises': [{'text': 'The horsehide helmet hid most of Robin’s face.', 'pg': 112},
                  {'text': 'The Sheriff greeted Robin as Sir Guy.', 'pg': 114}],
     'starter': 'If the Sheriff had asked to see his face, Robin might...',
     'look': [{'point': 'You used the hidden face as a fact to start from.', 'pg': 112},
              {'point': 'You suggested what Robin or the Sheriff might do, using “might” or “perhaps.”', 'pg': 114},
              {'point': 'You kept your imagined event separate from what the book says happened.', 'pg': 114}],
     'talk': 'When is it wise to check what you think you know?'},
    {'id': 'deep-judge', 'level': 'judge', 'q': 'Robin told the Sheriff true words but let him believe something false. Was Robin right to do that? Use two facts.',
     'premises': [{'text': 'Robin put his own cloak upon Sir Guy.', 'pg': 112},
                  {'text': 'He told the Sheriff that he who wore Robin’s cloak lay yonder.', 'pg': 114},
                  {'text': 'The Sheriff called it the best news of his life and wished he could have saved Robin for hanging.', 'pg': 114}],
     'starter': 'I think Robin was / was not right to mislead the Sheriff because...',
     'look': [{'point': 'You gave your opinion and explained it.', 'pg': 114},
              {'point': 'You used the cloak and Robin’s careful words as evidence.', 'pg': '112-114'},
              {'point': 'You considered the danger Robin faced; either opinion can be supported.', 'pg': 114}],
     'talk': 'Can words be true and still lead someone to a false belief?'},
]

fill = {'title': 'Fill in the blanks',
        'intro': 'Choose a word, then choose its blank. Each answer is the word used in the book. One word will be left over.',
        'banks': [{'id': 'book', 'title': 'Sentences from the book',
                   'note': 'These are the Reader’s own words from Chapter 9.', 'extra': ['quarrel'], 'items': [
            {'id': 'fill-treacherous', 'src': 'book', 'pg': 106, 'a': ['treacherous'],
             's': 'Sir Guy was one of the best men with a bow or sword in all the King’s service, but his heart was black and ___.'},
            {'id': 'fill-disguise', 'src': 'book', 'pg': 106, 'a': ['disguise'],
             's': 'And he gave such orders, and Guy of Gisborne left Nottingham in ___.'},
            {'id': 'fill-helmet', 'src': 'book', 'pg': 107, 'a': ['helmet'],
             's': 'The skin of the head made a ___, while the tail gave the odd three-legged appearance.'},
            {'id': 'fill-willow', 'src': 'book', 'pg': 108, 'a': ['willow'],
             's': 'The other agreed, and they cut down two ___ branches and set them up at a distance of sixty yards.'},
            {'id': 'fill-shaft', 'src': 'book', 'pg': 109, 'a': ['shaft'],
             's': 'So Robin stepped forward and carelessly sent his ___ whizzing toward the wand, missing it by just an inch.'},
            {'id': 'fill-evading', 'src': 'book', 'pg': 110, 'a': ['evading'],
             's': '“He is a highway robber,” said Sir Guy, ___ the question.'},
            {'id': 'fill-parry', 'src': 'book', 'pg': 111, 'a': ['parry'],
             's': 'Then neither spoke more but fell to work sternly—lunge and thrust and ___.'},
            {'id': 'fill-regretfully', 'src': 'book', 'pg': 112, 'a': ['regretfully'],
             's': 'Robin looked at the slain man ___.'},
            {'id': 'fill-cloak', 'src': 'book', 'pg': 114, 'a': ['cloak'],
             's': '“Robin Hood and Guy of Gisborne had a fight, and he that wears Robin’s ___ lies yonder.”'},
            {'id': 'fill-merrily', 'src': 'book', 'pg': 114, 'a': ['merrily'],
             's': 'So they put spurs to their horses, and as they rode, Robin forced himself to talk ___.'},
        ]}]}


def QQ(id, tgq, question, model, look, core=False, note=None):
    item = dict(id=id, tgq=tgq, q=question, model=model, modelSrc='sample',
                look=[dict(point=point, pg=page) for point, page in look])
    if core:
        item['core'] = True
    if note:
        item['note'] = note
    return item


qa = {'title': 'Answer in your own words',
      'intro': ('These questions come from the Teacher&rsquo;s Guide (Judy Gardner, 2003). '
                'The guide gives no answers, so the sample answers were written for this comic. '
                'Write two or three sentences, then check the facts you included. '
                'The last question asks for your interpretation: the book does not state Robin&rsquo;s reason.'),
      'items': [
    QQ('qa-1', 1, 'What kind of person is Guy of Gisborne? Why does he decide to hunt Robin Hood?',
       'Guy is a hired knight, one of the best men with a bow or sword, but the book calls his heart black and treacherous. He hunts Robin for a reward and the King’s favor. The way he fights also shows that he does not fight fairly.',
       [('One of the best with a bow or sword, but treacherous', 106),
        ('He seeks a reward and the King’s favor', 111),
        ('He does not fight fairly', '110-111')], core=True),
    QQ('qa-2', 2, 'Why do Robin Hood and Little John come near to having a quarrel?',
       'Both men see the curious-looking stranger, and each wants to challenge him alone. Robin will not give way to Little John and approaches the stranger himself.',
       [('Each wants to challenge the stranger alone', 106),
        ('Robin will not give way and approaches him himself', 106)]),
    QQ('qa-3', 3, 'Describe the strange looking creature they encounter.',
       'He has an odd three-legged appearance, but he is really a poorly dressed man covered in a sun-dried horse skin. It includes the head, mane and tail. The head serves as a helmet, and the tail gives the three-legged appearance.',
       [('A man in rags covered by a horse skin', 107),
        ('The skin has the head, mane and tail', 107),
        ('The head is a helmet; the tail gives the three-legged appearance', 107)]),
    QQ('qa-4', 4, 'Describe their archery contest.',
       'They set up two willow branches sixty yards away. Robin shoots first and misses by an inch; Guy takes more care but misses by more. In the second round Guy’s arrow lands within the small garland, but Robin splits the branch down the middle. Robin is the better archer.',
       [('Two willow branches set sixty yards away', 108),
        ('Both miss in the first round; Robin misses by less', 109),
        ('Guy’s arrow lands within the garland, then Robin splits the branch', 109)], core=True),
    QQ('qa-5', 5, 'When Guy of Gisborne calls Robin a “highway robber,” how does Robin defend his reputation?',
       'Robin says he gives to the poor what he takes from the rich. He also protects women and children and sides with the weak and helpless. He says his greatest crime is shooting a few of the King’s deer.',
       [('Gives to the poor what he takes from the rich', 110),
        ('Protects women and children; sides with the weak and helpless', 110),
        ('Says his greatest crime is shooting some of the King’s deer', 110)]),
    QQ('qa-6', 6, 'How does Guy of Gisborne show at the start of the sword fight that he does not fight fairly? How does he prove this again in the course of the fight?',
       'Guy strikes before Robin has a chance to guard himself. Later Robin stumbles over a tree root. Instead of letting him recover as a true knight would, Guy strikes him while he is down and wounds his left side.',
       [('He strikes before Robin has a chance to guard himself', '110-111'),
        ('He strikes Robin while Robin is down after stumbling', 111)], core=True),
    QQ('qa-7', 7, 'How does Robin Hood feel after he kills his opponent?',
       'Robin feels regret. He looks at the slain man regretfully and says, “I would not willingly have killed you.”',
       [('He looks at Guy regretfully', 112),
        ('He says he would not willingly have killed him', 112)]),
    QQ('qa-8', 8, 'Look carefully at Robin Hood’s speech to the Sheriff as he reports the results of the fight. Does he tell the truth? Explain.',
       'His words are true, but they lead the Sheriff to a false belief. Robin and Guy did fight, and the man wearing Robin’s cloak does lie nearby. That man is Guy, because Robin put his cloak on him. The Sheriff thinks Robin is dead.',
       [('The fight really happened', '110-112'),
        ('Guy is wearing Robin’s cloak', 112),
        ('The words let the Sheriff think that Robin is dead', 114)], core=True),
    QQ('qa-9', 9, 'Why do you think Robin does not have his men kill the Sheriff while he has the chance?',
       'The book does not tell us why. I think Robin may have wanted the Sheriff to run away rather than be killed. Robin regretted killing Guy, and the Sheriff’s force turned tail and ran. The book’s words support my idea, but they do not prove it.',
       [('Said that the book does not give Robin’s reason', 115),
        ('A reason that could fit, with may, might or perhaps', 115),
        ('A book sentence such as Robin’s regret or the Sheriff’s force running away', '112-115')],
       note='This is an interpretation. The book describes what happens but does not tell us why Robin lets the Sheriff live. Other reasons can fit if you support them with the text.'),
]}

qa_evidence = {
    'qa-1': [
        [105, 'There was a certain Guy of Gisborne, a hired knight of the King’s army, who heard of Robin and of the price on his head.'],
        [106, 'Sir Guy was one of the best men with a bow or sword in all the King’s service, but his heart was black and treacherous.'],
        [111, 'One was fighting for his life, the other for a reward and the King’s favor.'],
        [110, 'His sword came from beneath the horse’s hide with the speed that comes from long practice, and before Robin had chance to guard himself, Sir Guy slashed at him.'],
        [111, 'Neither had yet touched the other, until Robin unluckily stumbled over the root of a tree, and Sir Guy, instead of giving him the chance to recover himself, as any true knight would have done, struck Robin while he was down and wounded him in the left side.'],
    ],
    'qa-2': [
        [106, 'Now as it happened, Robin Hood and Little John had come near having a quarrel that morning because both had seen a curious-looking fellow, and each wanted to challenge him alone.'],
        [106, 'But Robin would not give way to his lieutenant and approached the curious-looking stranger himself.'],
    ],
    'qa-3': [
        [107, 'He seemed to be a three-legged creature at first sight, but on coming nearer Robin saw that it was really nothing but a poorly-clad man, who had covered up his rags with the sun-dried skin of a horse, complete with the head, tail, and mane.'],
        [107, 'The skin of the head made a helmet, while the tail gave the odd three-legged appearance.'],
    ],
    'qa-4': [
        [108, 'The other agreed, and they cut down two willow branches and set them up at a distance of sixty yards.'],
        [109, 'So Robin stepped forward and carelessly sent his shaft whizzing toward the wand, missing it by just an inch.'],
        [109, 'The stranger in the horsehide followed with more care, yet missed by a wider margin.'],
        [109, 'On the second round the stranger led off and landed neatly within the small garland at the top of the target, but Robin shot far better and split the branch itself clean down the middle.'],
    ],
    'qa-5': [
        [110, '“Has he ever taken anything from the rich that he did not give again to the poor? Does he not protect the women and children and side with the weak and helpless? Is not his greatest crime shooting a few of the King’s deer?”'],
    ],
    'qa-6': [
        [110, 'His sword came from beneath the horse’s hide with the speed that comes from long practice, and before Robin had chance to guard himself, Sir Guy slashed at him.'],
        [111, 'Neither had yet touched the other, until Robin unluckily stumbled over the root of a tree, and Sir Guy, instead of giving him the chance to recover himself, as any true knight would have done, struck Robin while he was down and wounded him in the left side.'],
    ],
    'qa-7': [
        [112, 'Robin looked at the slain man regretfully.'],
        [112, '“You did bring it upon yourself,” said he; “I would not willingly have killed you.”'],
    ],
    'qa-8': [
        [112, 'He placed his own cloak upon Sir Guy and marked his face so no one might tell who had been slain.'],
        [114, '“Robin Hood and Guy of Gisborne had a fight, and he that wears Robin’s cloak lies yonder.”'],
        [114, '“The best news I have heard in all my life!” exclaimed the Sheriff, rubbing his hands. “I wish that we could have saved him for hanging—though I cannot now complain.”'],
    ],
    'qa-9': [
        [112, 'Robin looked at the slain man regretfully.'],
        [112, '“You did bring it upon yourself,” said he; “I would not willingly have killed you.”'],
        [115, 'Now in good time they came and the Sheriff’s surprised force turned tail and ran, while Robin and his men sped swift arrows after them and laughed to see them go.'],
    ],
}

data = {
    'meta': {'standard': 2, 'pages': '105 to 115'},
    'sections': sections,
    'panels': panels,
    'vocab': vocab,
    'cards': cards,
    'matchWords': True,
    'mc': {'mode': 'boss', 'title': 'Boss quiz', 'intro': 'How well do you know Chapter 9?', 'items': mc},
    'tf': {'mode': 'fib', 'title': 'Fact or Fib', 'intro': 'Which statements match the book?', 'items': tf},
    'order': order,
    'bookQuotes': bookQuotes,
    'deep': deep,
    'fill': fill,
    'qa': qa,
    'badge': {'name': 'Careful Reader'},
}

keys = {
    'source': ('Teacher’s Guide to the Core Classics Edition of Robin Hood (Judy Gardner, 2003), '
               'Study Questions for Chapter 9. The guide gives no model answers for these questions. '
               'No Vocabulary List 2 words occur in this chapter’s Reader text. This chapter uses '
               'Reader-grounded vocabulary and fill-ins, and every graded quiz or Fact-or-Fib item '
               'is Practice with verbatim Reader evidence; no official scored key is claimed.'),
    'answers': {},
    'vocab': [],
}

layout = json.loads((HERE / 'layout-fixes.json').read_text())
for panel in data['panels']:
    for bubble_index, placement in layout.get(Path(panel['img']).stem, {}).items():
        assert set(placement) <= {'x', 'y', 'w', 'sx', 'notail'}
        panel['bubbles'][int(bubble_index)].update(placement)

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'data.js').write_text('window.LESSON = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n', encoding='utf-8')
for name, obj in [('qa-evidence.json', qa_evidence), ('keys.json', keys)]:
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(HERE / 'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug, scene in SCENES), encoding='utf-8')

exceptions = ['# kind|key|reason — verified against Ch9 read.txt and sr.txt, 2026-10-31']
for key, word, definition, page in VOCAB_ROWS:
    if key in {'parry', 'score'}:
        continue
    exceptions.append(f'vocab|{key}|Reader word on printed p. {page}; child-level meaning written for this comic because the Reader does not supply a definition. In context: {word}.')
exceptions.append('neg|mc-9|The Reader’s rhetorical question says that Robin gives what he takes from the rich to the poor. Its “did not give” is inside that question; the positive answer preserves Robin’s stated defense.')
(HERE / 'align-exceptions.txt').write_text('\n'.join(exceptions) + '\n', encoding='utf-8')

counts = Counter(p['sec'] for p in panels)
plan = ['# Chapter 9 panel plan', '', 'Approved plan, Step 4. Reader order; no pictures generated during authoring.', '',
        '| Section | Printed pages | Pictures |', '|---|---|---:|']
for sec, pages in [('a', '105–107'), ('b', '107–109'), ('c', '110'), ('d', '110–112'), ('e', '114–115')]:
    plan.append(f'| {sections[sec]} | {pages} | {counts[sec]} |')
plan.extend(['', f'**Total: {len(panels)} pictures; {sum(p.get("core", False) for p in panels)} Quick-path panels.**', '',
             f'Study layer: {len(mc)} Boss questions, {len(tf)} Fact-or-Fib items, 3 checkpoints per section, '
             f'{sum(len(bank["items"]) for bank in fill["banks"])} Reader fill-ins, all 9 TG study questions (4 core), '
             'word match, seven-step order game, three real-book-quote questions and four Think deep prompts.', '',
             'Pictures show no injury detail or bodies. The killing remains clear in the text; panel 26 shows Robin’s regret. '
             'The early silver-bugle call is distinct from the later three blasts on Robin’s own horn. '
             'The Sheriff-motive question is explicitly interpretation because the Reader gives no reason.'])
(HERE / 'panel-plan.md').write_text('\n'.join(plan) + '\n', encoding='utf-8')

assert len(panels) == 35 and len(SCENES) == 35
assert sum(q.get('core', False) for q in qa['items']) == 4
assert 8 <= sum(p.get('core', False) for p in panels) <= 16
print(f'Wrote {OUT / "data.js"}: {len(panels)} panels, {len(mc)} Boss, {len(tf)} Fact or Fib, '
      f'{sum(len(bank["items"]) for bank in fill["banks"])} fill-ins, {len(qa["items"])} Q&A; '
      f'{sum(p.get("core", False) for p in panels)} Quick path.')


