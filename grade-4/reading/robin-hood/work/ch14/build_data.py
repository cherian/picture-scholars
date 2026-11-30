#!/usr/bin/env python3
"""Rebuild Ch14 content from the audited Reader (printed177–191) and TG32–33.
Only writes work/ch14 artifacts and ch14-sir-richard/data.js. No image generation.
"""
import os
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CH = HERE.parent.parent / 'ch14-sir-richard'
SCENES = []
EDGE = (' ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them.'
        ' Full-bleed painting to every edge: no border, frame line, white margin or text. Faces and action below upper quarter; same scene continues above.'
        ' No gore, wounds, visible injuries, dead bodies, animal injury, or cruel contact.')
R = '{ROBIN}, wearing the green-and-gold tunic named in this chapter'
M = '{MARIAN_PAGE}; keep her page disguise throughout this chapter'
K = '{RICHARD_LEA}, wearing worn medieval mail and a simple battered helmet, with a bent helmet and his clothes torn; no plate armor'
KD = '{RICHARD_LEA}, in his torn medieval clothes, his heavy gear laid aside nearby, including worn mail and a bent simple helmet; no plate armor'

def s(text, who, x=3, y=4, w=44, sx=25):
    return dict(who=who,kind='speech',text=text,x=x,y=y,w=w,sx=sx)

def t(text, who='Robin Hood', x=3, y=4, w=44):
    return dict(who=who,kind='thought',text=text,x=x,y=y,w=w,notail=True)

def P(sec,pg,slug,alt,caption,bubble,book,scene,vocab=None,core=False):
    n=len(SCENES)+1
    image=f'{n:02d}-{slug}.webp'
    SCENES.append((os.path.splitext(image)[0],scene+EDGE))
    p=dict(n=n,sec=sec,pg=pg,img=image,alt=alt,caption=caption,bubbles=[bubble],book=book)
    if vocab:p['vocab']=vocab
    if core:p['core']=True
    return p

sections={
    'a':'A new king, a new danger','b':'Danger in the glade','c':'Marian finds a home',
    'd':'An unwilling guest','e':'A costly family trouble','f':'A loan and a promise',
}
panels=[
 P('a',177,'winter-cave','Robin and his men warm themselves beside their woodland cave.',
   'Winter dragged through Sherwood. Robin and his men gathered by crackling fires outside their cave. Nearby, Friar Tuck lived with his dogs in a little <b>hermitage</b>.',
   t('These fires bring us some cheer.'),
   'Robin Hood and his merry men found what cheer they could in the big crackling fires before their woodland cave. Friar Tuck had built a little hermitage not far away, where he lived comfortably with his numerous dogs.',
   '{ROBIN}, {JOHN}, {WILL}, and a small group of {OUTLAWS} warm themselves at a large crackling fire before their woodland cave in winter Sherwood. No hermitage or friar is visible in this view.',vocab=['hermitage'],core=True),
 P('a','177-178','seasons-pass','Robin’s band gathers in the greenwood after the seasons change.',
   'Spring came and went. Another summer passed. The band grew to seven companies, each with its own lieutenant. They still took from the rich and aided the poor.',
   t('Our band has grown.'),
   'The band had been increased from time to time by picked men such as Arthur-a-Bland until it now numbered a full seven companies, each with its lieutenant serving under Robin Hood.',
   '{ROBIN} with a small gathering of {OUTLAWS} in summer {SHERWOOD}. Show a few members of the much larger band, not an attempt to depict all seven companies. No parade, uniform badges or written symbols.'),
 P('a',178,'henrys-successor','Robin and companions sit together in Sherwood.',
   'King Henry died. Richard the Lion Hearted was proclaimed his successor—the next king. This change spared the Sheriff from probably losing his office.',
   t('England has a new king.'),
   'Indeed, the Sheriff would probably have lost his office had it not been for the fact of the King’s death. Henry passed away, as all kings will, like ordinary men, and Richard the Lion Hearted was proclaimed as his successor.',
   '{ROBIN}, {JOHN}, {WILL}, and {STUTELY} seated together before their Sherwood cave in earnest discussion. Depict only the outlaws in the forest; neither king, a coronation nor a death scene appears.',vocab=['successor'],core=True),
 P('a',178,'royal-foresters','Robin discusses a message with Will Scarlet, Will Stutely and Little John.',
   'The outlaws hoped for the new king’s mercy. They would swear <b>allegiance</b> and ask to become Royal Foresters. Will Scarlet, Will Stutely and Little John carried the message to London, first for Marian.',
   s('Let us ask to be Royal Foresters.','Robin Hood'),
   'Then Robin and his men, after earnest debate, resolved to throw themselves upon the mercy of the new King, swear allegiance, and ask to be accepted as Royal Foresters. So Will Scarlet and Will Stutely and Little John were sent to London with this message, which they were first to give privately to Maid Marian.',
   'Exactly four people in {SHERWOOD}: {ROBIN} on the left speaks earnestly with {WILL}, {STUTELY}, and {JOHN} grouped on the right, preparing to carry his spoken message. No scroll, writing, royal official or London building.',vocab=['allegiance'],core=True),
 P('a','178-179','bad-tidings','The three messengers return and tell Robin troubling news.',
   'The messengers returned with bad news. King Richard was away on a <b>Crusade</b> in the Holy Land. His brother, Prince John, was cruel and treacherous. He seized whatever property he could.',
   s('King Richard is still away.','Little John',x=53,sx=75),
   'But they soon returned with bad tidings. The new King was still gone on a Crusade to the Holy Land, and Prince John, his brother, was impossible to deal with—being crafty, cruel, and treacherous.',
   'Exactly four people in {SHERWOOD}: {JOHN} on the right reports with a grave expression to {ROBIN} on the left; {WILL} and {STUTELY} stand beside John. No king, prince, battlefield or distant-land inset.',vocab=['Crusade']),
 P('a','178-179','marians-peril','Robin looks worried as he hears about the Huntingdon lands.',
   'Marian’s father, the Earl of Huntingdon, had also died. Prince John took her <b>estates</b>. Marian had lost the former Queen’s protection. John thought he could carry her away to a castle with no one stopping him.',
   t('Marian may be in danger.'),
   'He was laying his hands upon all the property that could easily be seized, including the estates of the Earl of Huntingdon, Robin’s old enemy and Marian’s father, who had lately died. Marian herself was in trouble. Her estates had been taken away.',
   'A close view of {ROBIN} in {SHERWOOD}, looking deeply concerned while listening to {JOHN}, whose shoulder is visible on the right. Keep this a forest conversation; do not illustrate Prince John’s coercion, a kidnapping, a death or a castle.',vocab=['estate'],core=True),
 P('a',179,'autumn-thoughts','Robin walks by an autumn glade while does feed at its far edge.',
   'Robin knew about the seized lands, but had not heard the full danger Marian faced. He worried about her. One autumn morning, he walked by a <b>glade</b>, scarcely noticing the does feeding across it.',
   t('How is Marian faring?'),
   'The peace of the woods was upon him, despite his broodings over Marian, and he paid little notice to a group of does quietly feeding at the far edge of the glade.',
   R+' walks alone at the near edge of a small glade in early-autumn {SHERWOOD}, thoughtful. A group of does feeds peacefully at the far edge. Leaves are just turning gold at their edges. No stag yet.',vocab=['glade']),

 P('b','179-180','sudden-stag','A stag emerges from the trees as Robin notices it.',
   'A wild, furious stag dashed from the trees and scattered the does. It saw Robin’s green-and-gold tunic, lowered its head and charged.',
   t('A stag!'),
   'But suddenly a stag, wild and furious, dashed from among the trees, scattering the does. The vicious beast eyed Robin’s green-and-gold tunic and, lowering its head, charged at him.',
   R+' at the left edge of the glade turns toward one live stag emerging from the trees on the far right. Does move away in the distant background. Show wide separation before the charge reaches Robin; no contact or injury.'),
 P('b',180,'behind-tree','Robin shelters behind a tree and sets an arrow to his bow.',
   'The attack came too suddenly for Robin to ready his bow. He sprang behind a tree and fitted an arrow. The stag crashed into the trunk, shaking leaves down over him.',
   t('Behind this tree!'),
   'So sudden was its attack that Robin had no time to bend his bow. He sprang behind a tree while he fixed an arrow upon the string.',
   R+' shelters behind a broad oak trunk at the edge of the glade, fitting one arrow to his longbow. Show falling leaves and the trunk; the stag remains entirely outside the frame, so no collision or animal injury is depicted.'),
 P('b',180,'page-in-bushes','Marian steps from the bushes in her page disguise.',
   'The stag turned toward some bushes. A slight figure stepped through: Marian, disguised as a page! She had come back to Sherwood, unaware of the danger.',
   t('Marian!',x=53),
   'These were parted by a delicate hand and through the opening appeared the slight figure of a page. It was Maid Marian, who had come back to Sherwood!',
   M+' steps through parted bushes at the edge of the glade, her longbow slung over her shoulder and her small sword sheathed. View her alone from Robin’s direction; Robin and the stag are outside the frame.'),
 P('b',180,'blocked-shot','Robin keeps his bow steady while Marian stands in the glade.',
   'Robin could not safely shoot: Marian stood directly in line with the stag. Her bow was on her shoulder. Her small sword could not stop the animal’s charge.',
   t('I dare not shoot while she is in line.'),
   'She was directly in line with the animal, so Robin dared not launch an arrow. Her own bow was slung across her shoulder, and her small sword would be useless against the beast’s charge.',
   R+' stands by the oak in the near left foreground, holding his longbow without drawing it. '+M+' stands farther away at the edge of the bushes, longbow slung over shoulder. The live stag stands between Robin and Marian, with a clear gap from her. Establish Robin–stag–Marian alignment before the stag charges Marian, with no arrow released and no contact.',core=True),
 P('b','180-181','marian-in-danger','Marian begins stepping aside as the stag approaches from a distance.',
   'Marian sprang aside, but an antler struck her and knocked her down. The stag turned to attack again. Her life was in danger, and she struggled to rise.',
   t('Get out of its path!',who='Maid Marian',x=53),
   'She sprang to one side as it charged down upon her, but a glancing blow from its antlers stretched her upon the ground. The stag stopped, turned, and lowered its head, preparing to gore her to death.',
   'Show the safe instant BEFORE contact: '+M+' remains upright and begins stepping sideways beside the bushes. A single live stag is several body-lengths away, moving toward the clearing. Robin is outside this framing. Do not show an antler touching Marian, a fall, injury or a body on the ground.'),
 P('b',181,'down-marian','Robin calls out with his bow ready, the target beyond the frame.',
   '“Down, Marian!” Robin cried. She obeyed. His arrow passed close above her head and killed the stag. It fell across Marian, who had fainted.',
   s('Down, Marian!','Robin Hood'),
   '“Down, Marian!” he cried, and the girl instinctively obeyed, just as the shaft from Robin’s bow went whizzing close above her head and struck with terrific force full in the center of the stag’s forehead. The beast stumbled and fell dead, across Marian’s body. She had fainted.',
   'Close view of '+R+' calling urgently from beside the oak, longbow raised toward the right edge of the frame, arrow still nocked. Show only Robin and the trees in this instant before release. Marian and the stag are entirely offscreen; no flying arrow, impact, animal body or wound.',core=True),
 P('b',181,'cool-brook','Robin tends Marian beside a cool woodland brook.',
   'Robin pulled the stag off Marian and carried her to a brook. He splashed cool water on her face, afraid she had died. Then her eyelids trembled. She gasped—and Robin nearly cried with joy.',
   t('Her eyelids moved!'),
   'He dashed cool water upon her face, roughly almost, in his agony of fear that she was already dead, and he nearly shed tears of joy to see those poor, closed eyelids tremble. Presently she gave a little gasp.',
   'Exactly two people beside a small brook in {SHERWOOD}: '+R+' kneels on the left, cupping cool water in one hand beside '+M+' who is resting safely on the grassy bank with her eyes beginning to open and her face visibly alerting. No injury or antlers; the stag is wholly absent. This is care at the brook after the rescue.',core=True),

 P('c',182,'recognition','Marian sits up and recognizes Robin beside the brook.',
   'Marian opened her eyes and sat up. At first she thanked the stranger who had rescued her. Then she recognized Robin! Smiling with relief, she rested her head on his shoulder.',
   s('Oh, Robin, it is you!','Maid Marian',x=53,sx=74),
   'Then she recognized Robin for the first time and a radiant smile came over her face. Her head sank upon his shoulder with a little tremble and sigh of relief.',
   'Exactly two people beside the woodland brook: '+R+' sits on the left supporting '+M+' who sits upright beside him, smiling with recognition and resting her head lightly on his shoulder. Both are awake, calm and visibly unharmed.'),
 P('c',182,'on-her-feet','Marian stands lightly to show that she can walk.',
   'Robin suddenly remembered to ask whether any bones were broken. Marian said no and sprang to her feet. Robin asked her to stay a little and tell him the news.',
   s('We can now go on our way.','Maid Marian',x=53,sx=75),
   '“No,” she answered, springing lightly to her feet to show him. “That foolish dizziness overcame me for the moment, but we can now go on our way.”',
   'Exactly two people at the brook: '+M+' stands lightly and comfortably on the right, her small sword still sheathed; '+R+' sits on the left, looking relieved. No bandage, injury or stag.'),
 P('c','182-183','unwanted-proposal','Marian explains her troubles to Robin beside the brook.',
   'Marian told how Prince John took her father’s lands. He offered to return them if she would listen to his proposal. She knew he meant her no good: he was already asking to marry a princess.',
   s('His proposal was not honest.','Maid Marian',x=53,sx=75),
   'So she told him that the Prince had seized her father’s lands and promised to restore them to her if she would listen to his proposal, and how she knew that he meant her no good, for he was even then asking for a Princess’s hand.',
   'Exactly two people beside the woodland brook: '+M+' on the right speaks gravely to '+R+' on the left. Show their conversation only. No Prince John, princess, castle, forced contact or imagined flashback.',core=True),
 P('c',183,'page-escape','Marian gestures to the page clothing she used to escape to Sherwood.',
   'That was why Marian put on her page’s costume and came to Robin. Her disguise had helped her leave London and reach the greenwood.',
   s('That is why I came to you.','Maid Marian',x=53,sx=75),
   '“That is all, Robin,” she ended simply, “and that is why I put on my page’s costume and came to you.”',
   'Exactly two people at the brook: '+M+' on the right lightly gestures to her own page tunic as she explains her arrival to '+R+' on the left. Keep the same cap, tunic, hose and sheathed small sword; no gown or separate male page.'),
 P('c',183,'queens-sword','Robin places a hand on his sword hilt while promising to protect Marian.',
   'Robin put his hand on the sword Queen Eleanor had given him. He spoke <b>impetuously</b>—with sudden, strong feeling. He promised that Prince John and his armies would not harm Marian.',
   s('I promise that he shall not harm you.','Robin Hood'),
   '“By this sword that Queen Eleanor gave me!” he said impetuously, “and which is devoted to the service of all women, I promise that Prince John and all his armies shall not harm you!”',
   'Exactly two people near the brook: '+R+' on the left rests one hand firmly on the hilt of his fully sheathed sword and speaks earnestly to '+M+' on the right. No drawn sword, attacking army, prince or contact.',vocab=['impetuous']),
 P('c',183,'greenwood-welcome','Marian is warmly welcomed by the band and Allan-a-Dale’s wife.',
   'Marian came to live in the greenwood. The whole band welcomed her gladly. Allan-a-Dale’s wife helped her feel at home.',
   t('I have friends here.',who='Maid Marian',x=53),
   'So that is how Maid Marian came to live in the greenwood, where the whole band of yeomen welcomed her gladly and Allan-a-Dale’s wife made her fully at home.',
   M+' is warmly welcomed by {BRIDE}, now in a simple everyday medieval gown rather than her wedding gown, with '+R+' and a few {OUTLAWS} beside their woodland cave. No new house or wedding scene. Marian remains in the page costume she has not yet changed.',core=True),

 P('d',183,'watching-road','Little John, Much and Will Scarlet watch the high road.',
   'Meanwhile, Little John, Much and Will Scarlet watched the high road to Barnesdale. They hoped to meet a knight or priest whose purse was too full.',
   t('Let us watch the high road.',who='Little John'),
   'While Robin and Marian were having their encounter with the stag, Little John, Much the miller’s son, and Will Scarlet had gone to watch the high road leading to Barnesdale, on the chance they might meet a knight or priest whose wallet was too full.',
   'Exactly three people at a woodland roadside: {JOHN}, {MUCH}, and {WILL} wait together among trees and watch the high road leading to Barnesdale. No signpost, traveler, town, castle or village yet.'),
 P('d','183-184','sad-knight','Sir Richard rides slowly along the road in bent armor and torn clothes.',
   'Before long, they spotted a knight riding by. He looked very sad. His appearance did not tell them how much money he had.',
   t('A knight is coming.',who='Little John'),
   'They had scarcely watched the great road for many minutes, when they spied a knight riding by in a very sad manner.',
   K+' rides a single horse along the woodland high road, shoulders drooping and expression sad. The three watchers are outside this close framing. His worn gear and torn clothes look poor, not splendid.'),
 P('d',184,'invitation','Little John holds the knight’s bridle while inviting him to dinner.',
   'Little John bowed and invited the knight to dine with Robin Hood. Then he held the horse’s bridle. With Much and Will approaching, the knight saw that this invitation could hardly be refused.',
   s('My master expects you to dine with him.','Little John'),
   '“Robin Hood,” replied Little John, laying his hand upon the knight’s bridle. Seeing the other two outlaws approaching, the knight shrugged his shoulders and replied carelessly.',
   'Exactly four people and one horse on the woodland road: {JOHN} stands on the left holding the bridle of the horse ridden by '+K+'. {MUCH} and {WILL} approach from behind John. John speaks politely; no weapon is drawn or pointed.',core=True),
 P('d','184-186','marian-recognizes','Marian notices the arriving knight while still dressed as a page.',
   'The knight had planned to dine at Doncaster, but let them lead him into Sherwood. Marian recognized Sir Richard of the Lea from court. Still disguised, she agreed to act as Robin’s page.',
   t('I know Sir Richard from court.',who='Maid Marian',x=53),
   'Marian had not yet had time to change her page’s costume when the three escorts of the knight came in sight. She recognized their captive as Sir Richard of the Lea, whom she had often seen at court and, fearing he might recognize her, she turned to leave.',
   'At the woodland hideaway, '+M+' stands in the near right foreground beside '+R+'. In the distance {JOHN}, {MUCH}, and {WILL} lead the single horse carrying '+K+'. Marian glances toward the guest; no change into a gown.'),
 P('d',186,'forest-dinner','Marian fills cups behind Robin while Sir Richard shares dinner.',
   'Sir Richard put aside his heavy gear and washed. He joined Robin and the men for a plentiful dinner. Marian stood behind Robin, filling his cup and the guest’s.',
   s('Welcome, Sir Knight.','Robin Hood'),
   'So while his horse was cared for, the knight laid aside his heavy gear, washed his face and hands, and sat down with Robin and all his men to a plentiful dinner of venison, swans, pheasants, various small birds, cakes, and ale. Marian stood behind Robin and filled his cup and that of the guest.',
   'A meal at the forest hideaway: '+R+' sits on the left opposite '+KD+' on the right, with {JOHN}, {WILL} and some {OUTLAWS} seated nearby. '+M+' stands BEHIND Robin and pours into his cup. Platters show cooked slices of meat and cakes, no intact bird or animal bodies. No indoor hall.'),
 P('d',186,'knight-brightens','The knight thanks his hosts with a brighter expression.',
   'The good meal lifted Sir Richard’s spirits. He had not enjoyed such a dinner for nearly three weeks! He promised to offer them as fine a meal if they visited his lands.',
   s('You shall dine as well on my lands.','Sir Richard',x=53,sx=75),
   'After eating heartily, the knight brightened up greatly and vowed that he had not enjoyed so good a dinner for nearly three weeks. He also said that if ever Robin and his fellows should come to his lands, he would set them down to as good a dinner.',
   'At the woodland meal, '+KD+' on the right looks brighter and speaks warmly across to '+R+' on the left. '+M+' stands behind Robin holding a cup. A few cooked food portions remain; no additional guests in this close view.'),

 P('e','186-187','expected-payment','Robin talks with the knight after dinner.',
   'Robin had expected payment, not an invitation in return. He said a yeoman could hardly give such a dinner to a knight as charity. Sir Richard admitted he had almost no money.',
   s('I have so little to offer you.','Sir Richard',x=53,sx=75),
   'But this was not exactly the sort of payment that Robin expected. He thanked the knight, but reminded him that a yeoman like himself could hardly offer such a dinner to a knight as a gift of charity.',
   'Exactly three people in a close view of the woodland meal: '+R+' on the left speaks with '+KD+' on the right; '+M+' stands quietly behind Robin. The knight looks embarrassed. No money has yet been displayed.'),
 P('e',187,'ten-pennies','Sir Richard gives his small pouch to Little John.',
   'Sir Richard had only <b>ten silver pennies</b>. He offered them and wished they were ten times as many. He handed his pouch to Little John.',
   s('I have ten silver pennies.','Sir Richard',x=53,sx=75),
   '“I have ten silver pennies,” said the knight. “Here they are, and I wish they were ten times as many.” He handed Little John his pouch, and Robin nodded carelessly.',
   'Exactly three people at the woodland meal: '+KD+' on the right hands a small closed coin pouch to {JOHN} standing at the center. '+R+' sits on the left and watches. No extra purse or visible gold.',core=True),
 P('e',187,'counting-silver','Little John empties the pouch onto his cloak.',
   'Robin asked Little John to count. John emptied the pouch onto his cloak. The knight had told the truth: ten silver pennies were all he had.',
   s('It is true, as the knight said.','Little John'),
   '“What is the total, Little John?” he asked. “It’s true enough, as the knight has said,” responded the big fellow, emptying the contents on his cloak.',
   'Close view of {JOHN} emptying one small pouch onto his spread cloak, with exactly ten small silver pennies resting on the cloth, clearly separated and no other coins. '+R+' watches from the left and '+KD+' from the right. No gold.'),
 P('e',187,'worn-armor','Robin asks about the knight’s bent armor and torn clothes.',
   'Robin noticed the bent armor and torn clothes. He remembered seeing the knight looking more prosperous at court. Had he wasted money in lawsuits? Robin invited him to explain.',
   s('Why these sorry times?','Robin Hood'),
   '“Sir Knight!” cried the merry outlaw, “why these sorry times? I see that your armor is bent and that your clothes are torn. Yet I think I saw you at court, once upon a day, and looking more prosperous.”',
   'Exactly three people at the woodland meal: '+R+' on the left asks an earnest question of '+KD+' on the right. '+M+' stands behind Robin with a cup. The bent gear laid beside the guest and torn fabric are visible; no flashback to court.'),
 P('e','187-188','saxon-family','Sir Richard tells Robin about his family and his return from the Crusade.',
   'He was Sir Richard of the Lea, a Saxon knight. His castle had belonged to his family for generations. He had gone on a Crusade with King Richard and had recently returned. Now his wealth was gone.',
   s('My family has long held our castle.','Sir Richard',x=53,sx=75),
   'My name is Sir Richard of the Lea, and I dwell in a castle, not far from one of the gates of Nottingham, which has belonged to my father, and his father, and his father’s father before him.',
   'Close view of '+KD+' seated on the right, telling his story to '+R+' seated on the left in the woodland dining place. Keep it a conversation; no castle, ancestral portraits, Crusade battle or distant land appears.'),
 P('e',188,'sons-accident','The knight explains his son’s costly accident while Robin listens.',
   'His son had trained as a <b>squire</b>. In a tournament, he accidentally killed a knight. To save his son, Sir Richard sold land and <b>mortgaged</b> the castle. He also borrowed from the Bishop at high <b>interest</b>.',
   s('I sold my lands to save my son.','Sir Richard',x=53,sx=75),
   'But he had the ill luck to accidentally kill a knight in the open lists. To save the boy, I had to sell my lands and mortgage my family’s castle, and, this not being enough, in the end I have had to borrow money, at a very high interest, from my lord of Hereford.',
   'Exactly two people at the woodland meal: '+KD+' on the right speaks sadly with open hands to '+R+' on the left, who listens closely. Show only this present-day conversation, absolutely no tournament, son, opponent, fighting, falling person, death, weapon contact or imagined flashback.',vocab=['squire','mortgage','interest'],core=True),
 P('e',189,'castle-at-risk','Sir Richard tells Robin that his castle may be taken for his debt.',
   'The debt was <b>four hundred pounds</b>. The Bishop threatened to take Sir Richard’s castle if he failed to pay promptly. No friend would guarantee the debt for him. If only good King Richard were there!',
   s('The Bishop swears he will take my castle.','Sir Richard',x=53,sx=75),
   '“Four hundred pounds,” said Sir Richard, “and the Bishop swears he will take my castle if they are not paid promptly.”',
   'Exactly three people at the woodland meal: '+KD+' on the right explains his trouble to '+R+' on the left; '+M+' stands behind Robin and listens. No Bishop, castle, written debt note or gold is present.',core=True),

 P('f',189,'quiet-word','Robin quietly speaks to Marian behind his seat.',
   'Robin invited the knight to fill his goblet again. Then he whispered to Marian. What plan was taking shape?',
   s('Fill your goblet again, Sir Knight.','Robin Hood'),
   '“Fill your goblet again, Sir Knight,” said Robin, and he turned to whisper a word in Marian’s ear.',
   'At the woodland meal, '+R+' on the left turns toward '+M+' standing just behind him, speaking quietly. '+KD+' remains seated on the right with his cup. Show no written message.'),
 P('f',189,'marian-consults','Marian draws Little John and Will Scarlet aside for a quiet talk.',
   'Marian nodded. She drew Little John and Will Scarlet aside and spoke earnestly to them in a low voice.',
   t('A quiet word with John and Will.',who='Maid Marian'),
   'She nodded, drew Little John and Will Scarlet aside, and talked earnestly with them, in a low tone.',
   'Exactly three people just aside from the woodland dining place: '+M+' speaks quietly to {JOHN} and {WILL}. They lean in to listen. Robin and the knight are outside this close framing.'),
 P('f',189,'gallant-robin','Sir Richard raises his goblet and thanks Robin for his hospitality.',
   'Sir Richard raised his goblet to Robin’s health and prosperity. He called Robin <b>gallant</b>—noble and generous. He hoped to repay the welcome better on his next visit.',
   s('Health and prosperity to you, gallant Robin.','Sir Richard',x=53,sx=75),
   '“Here is health and prosperity to you, gallant Robin,” said Sir Richard, tilting his goblet. “I hope I may repay your hospitality more worthily the next time I ride by.”',
   'Exactly two people in a close view of the woodland meal: '+KD+' on the right tilts his goblet in a grateful toast to '+R+' on the left. No extra cups or hidden gold; his expression is warm and thankful.',vocab=['gallant']),
 P('f',189,'band-agrees','Little John and Will Scarlet consult the other outlaws.',
   'Little John and Will Scarlet consulted the others. The men nodded their agreement. The help would come from the band.',
   t('The men agree.',who='Little John'),
   'Will Scarlet and Little John meanwhile consulted the other outlaws, who nodded their heads.',
   '{JOHN} and {WILL} speak with a small gathering of {OUTLAWS} near the woodland cave. The listening outlaws nod quietly in agreement. No Marian, knight, Bishop or royal messenger appears in this view.'),
 P('f',189,'bag-of-gold','Little John and Will Scarlet bring a bag of gold before the knight.',
   'The two men went into the cave and returned with a bag of gold. They counted <b>four hundred gold pieces</b> before the astonished knight. The Reader gives his debt as four hundred pounds.',
   t('A bag of gold—for my debt?',who='Sir Richard',x=53),
   'Then Little John and Will Scarlet went into the cave near by and presently returned bearing a bag of gold. Then they counted out four hundred gold pieces before the astonished knight.',
   '{JOHN} and {WILL} stand at the left of the woodland meal with a single open bag of gold pieces, counting its contents before the astonished '+KD+' seated on the right. '+R+' is seated beside the guest. Show a large heap partly inside the bag, not a claimed visually countable set of four hundred individual coins.',core=True),
 P('f',191,'loan-for-debt','Robin explains the loan while the grateful knight listens.',
   'Robin offered the money as a <b>loan</b> to pay the Bishop. Sir Richard was exchanging <b>creditors</b>—the people he owed. The knight’s eyes filled with grateful tears.',
   s('Take this loan and pay your debt.','Robin Hood'),
   '“Take this loan from us, Sir Knight, and pay your debt to the Bishop,” said Robin. “And you owe us no thanks. You are only exchanging creditors.”',
   'Exactly three people at the woodland meal: '+R+' on the left gestures toward the bag of gold already on the ground by '+KD+' seated on the right, whose eyes are moist with gratitude. '+M+' stands behind Robin. Show no written contract or additional handover.',vocab=['loan','creditor'],core=True),
 P('f',191,'steadfast-friend','Robin and Sir Richard shake hands before the knight leaves.',
   'Robin would wait here twelve months and accept repayment if Sir Richard had prospered. The knight promised to return the money within the year. He pledged to be a <b>steadfast</b> friend, then rode away with an outlaw guiding him.',
   s('Count on me as a steadfast friend.','Sir Richard',x=53,sx=75),
   '“We shall wait for you twelve months from today, here in this place,” said Robin, shaking him by the hand, “and then you will repay us the loan if you have prospered.” “I shall return it to you within the year, upon my honor as Sir Richard of the Lea. And for all time, count on me as a steadfast friend.”',
   'Exactly two people at the woodland hideaway before departure: '+R+' stands on the left and '+KD+' stands on the right, shaking hands warmly. The knight’s torn clothing remains clear; his heavy gear rests nearby. No horse or extra guide in this handshake moment.',vocab=['steadfast'],core=True),
]

V={
 'hermitage':{'w':'hermitage','d':'A small, quiet home apart from other people.'},
 'successor':{'w':'successor','d':'Someone who takes another person’s place in an office or job.'},
 'allegiance':{'w':'allegiance','d':'Loyalty to a ruler or country.'},
 'Crusade':{'w':'Crusade','d':'A medieval military journey fought for religious aims, here in the Holy Land.'},
 'estate':{'w':'estate','d':'Land and other property belonging to someone.'},
 'glade':{'w':'glade','d':'An open place among trees in a wood.'},
 'impetuous':{'w':'impetuous','d':'Acting suddenly, with strong feeling and little time for thought. Impetuously means acting in that way.'},
 'squire':{'w':'squire','d':'A young man training to become a knight.'},
 'mortgage':{'w':'mortgage','d':'To promise a lender your property if you cannot repay a loan.'},
 'interest':{'w':'interest','d':'Extra money charged for borrowing money.'},
 'gallant':{'w':'gallant','d':'Noble, brave, and courteous.'},
 'loan':{'w':'loan','d':'Something lent with a promise that it will be returned or repaid.'},
 'creditor':{'w':'creditor','d':'A person to whom someone owes money.'},
 'steadfast':{'w':'steadfast','d':'Firm and loyal; keeping true to a promise or a friend.'},
}

def Q(number,sec,q,right,wrong,why,ev):
    index=(number-1)%4
    options=list(wrong); options.insert(index,right)
    item=dict(id=f'mc-{number}',q=q,o=options,a=index,why=why,src='Practice',evidence=ev)
    if sec:item['sec']=sec
    return item

mc=[
 Q(1,'a','Who was proclaimed king after Henry died?','Richard the Lion Hearted',
   ['The Sheriff of Nottingham','Sir Richard of the Lea','The Bishop of Hereford'],
   'Richard the Lion Hearted was proclaimed Henry’s successor (p. 178).',
   'Henry passed away, as all kings will, like ordinary men, and Richard the Lion Hearted was proclaimed as his successor.'),
 Q(2,'a','What did Robin and his men ask to become?','Royal Foresters',
   ['Palace cooks','Keepers of the Bishop’s horses','London merchants'],
   'They would swear allegiance and ask to be accepted as Royal Foresters (p. 178).',
   'Then Robin and his men, after earnest debate, resolved to throw themselves upon the mercy of the new King, swear allegiance, and ask to be accepted as Royal Foresters.'),
 Q(3,'b','Why did Robin dare not shoot when Marian first appeared?','She was directly in line with the animal',
   ['His bowstring had broken','He had given his arrows to Much','The Sheriff was watching him'],
   'She was directly in line with the animal, so Robin dared not launch an arrow (p. 180).',
   'She was directly in line with the animal, so Robin dared not launch an arrow.'),
 Q(4,'b','Where did Robin spring when the stag first charged?','Behind a tree',
   ['Inside Friar Tuck’s home','Across a stone bridge','Under a wagon'],
   'He sprang behind a tree while he fixed an arrow upon the string (p. 180).',
   'He sprang behind a tree while he fixed an arrow upon the string.'),
 Q(5,'c','What did Prince John promise Marian if she would listen to his proposal?','To restore her father’s lands to her',
   ['To free the Sheriff’s prisoners','To teach her archery','To make Little John a knight'],
   'He promised to restore her father’s lands if she would listen to his proposal (pp. 182–183).',
   'So she told him that the Prince had seized her father’s lands and promised to restore them to her if she would listen to his proposal, and how she knew that he meant her no good, for he was even then asking for a Princess’s hand.'),
 Q(6,'c','What costume did Marian wear when she came to Robin?','Her page’s costume',
   ['The Bishop’s robes','A cook’s apron','A knight’s helmet and armor'],
   'She put on her page’s costume and came to Robin (p. 183).',
   '“That is all, Robin,” she ended simply, “and that is why I put on my page’s costume and came to you.”'),
 Q(7,'d','Which road did Little John, Much and Will Scarlet watch?','The high road leading to Barnesdale',
   ['The road through London market','The path inside Nottingham castle','The bridge beyond the Holy Land'],
   'They watched the high road leading to Barnesdale (p. 183).',
   'While Robin and Marian were having their encounter with the stag, Little John, Much the miller’s son, and Will Scarlet had gone to watch the high road leading to Barnesdale, on the chance they might meet a knight or priest whose wallet was too full.'),
 Q(8,'d','What did Marian do during dinner?','Stood behind Robin and filled his cup and the guest’s',
   ['Watched the high road with Much','Carried the knight’s horse to London','Played a harp for the Bishop'],
   'Marian stood behind Robin and filled his cup and the guest’s cup (p. 186).',
   'Marian stood behind Robin and filled his cup and that of the guest.'),
 Q(9,'e','What did Little John empty onto his cloak?','The contents of the knight’s pouch',
   ['A bag of flour','A basket of apples','A quiver of arrows'],
   'Little John emptied the pouch’s contents onto his cloak (p. 187).',
   '“It’s true enough, as the knight has said,” responded the big fellow, emptying the contents on his cloak.'),
 Q(10,'e','What happened to Sir Richard’s son in the open lists?','He accidentally killed a knight',
   ['He won the Queen’s ring','He became the Sheriff’s cook','He joined Robin’s band'],
   'He had the ill luck to accidentally kill a knight in the open lists (p. 188).',
   'But he had the ill luck to accidentally kill a knight in the open lists.'),
 Q(11,'f','Who fetched the bag of gold from the cave?','Little John and Will Scarlet',
   ['The Sheriff and Much','Allan-a-Dale and Friar Tuck','Prince John and the Bishop'],
   'Little John and Will Scarlet went into the cave and returned with a bag of gold (p. 189).',
   'Then Little John and Will Scarlet went into the cave near by and presently returned bearing a bag of gold.'),
 Q(12,'f','What did Robin tell the knight to do with the loan?','Pay his debt to the Bishop',
   ['Buy the Sheriff a new horse','Enter another archery contest','Build a bridge across the brook'],
   'Robin told the knight to take the loan and pay his debt to the Bishop (p. 191).',
   '“Take this loan from us, Sir Knight, and pay your debt to the Bishop,” said Robin.'),
 Q(13,None,'Where did Friar Tuck live with his dogs?','In a little hermitage not far away',
   ['In the Queen’s palace','In a tent at Finsbury Field','In the Sheriff’s kitchen'],
   'Friar Tuck lived in a little hermitage with his numerous dogs (p. 177).',
   'Friar Tuck had built a little hermitage not far away, where he lived comfortably with his numerous dogs.'),
 Q(14,None,'Who was the Earl of Huntingdon?','Marian’s father',
   ['The keeper of Robin’s cave','Little John’s brother','The Sheriff’s cook'],
   'The Earl of Huntingdon was Marian’s father and had lately died (pp. 178–179).',
   'He was laying his hands upon all the property that could easily be seized, including the estates of the Earl of Huntingdon, Robin’s old enemy and Marian’s father, who had lately died.'),
 Q(15,None,'Who had given Robin the sword he named in his promise?','Queen Eleanor',
   ['The Sheriff’s daughter','The tinker Middle','Sir Richard’s son'],
   'Robin named the sword Queen Eleanor had given him (p. 183).',
   '“By this sword that Queen Eleanor gave me!” he said impetuously, “and which is devoted to the service of all women, I promise that Prince John and all his armies shall not harm you!”'),
 Q(16,None,'How did the knight feel after eating heartily?','He brightened up greatly',
   ['He hurried away in anger','He fell asleep in his saddle','He challenged Little John to fight'],
   'After eating heartily, the knight brightened up greatly (p. 186).',
   'After eating heartily, the knight brightened up greatly and vowed that he had not enjoyed so good a dinner for nearly three weeks.'),
 Q(17,None,'What did Sir Richard mortgage to help save his son?','His family’s castle',
   ['Robin’s greenwood cave','The Queen’s jewels','Little John’s bow'],
   'He had to sell his lands and mortgage his family’s castle to save the boy (p. 188).',
   'To save the boy, I had to sell my lands and mortgage my family’s castle, and, this not being enough, in the end I have had to borrow money, at a very high interest, from my lord of Hereford.'),
 Q(18,None,'What did the Bishop threaten?','Sir Richard’s castle',
   ['The Queen’s harp','Robin’s sword','The Sheriff’s office'],
   'The Bishop swore he would take Sir Richard’s castle (p. 189).',
   '“Four hundred pounds,” said Sir Richard, “and the Bishop swears he will take my castle if they are not paid promptly.”'),
 Q(19,None,'Where had Marian often seen Sir Richard before?','At court',
   ['At Friar Tuck’s hermitage','At the Blue Boar Inn','At a mill with Much'],
   'Marian had often seen Sir Richard of the Lea at court (p. 184).',
   'She recognized their captive as Sir Richard of the Lea, whom she had often seen at court and, fearing he might recognize her, she turned to leave.'),
 Q(20,None,'What lasting promise did Sir Richard make?','To be a steadfast friend',
   ['To capture all the outlaws','To work as the Bishop’s cook','To give Prince John Robin’s sword'],
   'He said they could count on him as a steadfast friend (p. 191).',
   'And for all time, count on me as a steadfast friend.'),
]

def F(number,sec,statement,value,why,evidence):
    info=dict(id=f'tf-{number}',evidence=evidence)
    if sec:info['sec']=sec
    return [statement,value,why,info]

tf=[
 F(1,'a','The new King Richard was away on a Crusade to the Holy Land.',True,
   'Fact. The new King was still gone on a Crusade to the Holy Land (p. 178).',
   'The new King was still gone on a Crusade to the Holy Land, and Prince John, his brother, was impossible to deal with—being crafty, cruel, and treacherous.'),
 F(2,'b','Robin hid behind a rock when the stag first charged.',False,
   'Fib. He sprang behind a tree while he fixed an arrow upon the string (p. 180).',
   'He sprang behind a tree while he fixed an arrow upon the string.'),
 F(3,'c','Marian came to Robin dressed in a princess’s gown.',False,
   'Fib. She put on her page’s costume and came to him (p. 183).',
   '“That is all, Robin,” she ended simply, “and that is why I put on my page’s costume and came to you.”'),
 F(4,'d','Marian filled Robin’s cup and the guest’s cup at dinner.',True,
   'Fact. She stood behind Robin and filled his cup and that of the guest (p. 186).',
   'Marian stood behind Robin and filled his cup and that of the guest.'),
 F(5,'e','The Bishop threatened to take Sir Richard’s castle if the debt was not paid promptly.',True,
   'Fact. Sir Richard said the Bishop would take his castle if the four hundred pounds were not paid promptly (p. 189).',
   '“Four hundred pounds,” said Sir Richard, “and the Bishop swears he will take my castle if they are not paid promptly.”'),
 F(6,'f','Robin described the money for Sir Richard as a gift.',False,
   'Fib. Robin said to take the loan and pay the debt to the Bishop (p. 191).',
   '“Take this loan from us, Sir Knight, and pay your debt to the Bishop,” said Robin.'),
 F(7,None,'Friar Tuck lived with numerous dogs in a little hermitage not far away.',True,
   'Fact. He lived comfortably with his numerous dogs at the little hermitage (p. 177).',
   'Friar Tuck had built a little hermitage not far away, where he lived comfortably with his numerous dogs.'),
 F(8,None,'Prince John was King Richard’s brother.',True,
   'Fact. The book names Prince John as the new King’s brother (p. 178).',
   'The new King was still gone on a Crusade to the Holy Land, and Prince John, his brother, was impossible to deal with—being crafty, cruel, and treacherous.'),
 F(9,None,'Allan-a-Dale’s wife made Marian feel at home in the greenwood.',True,
   'Fact. The whole band welcomed Marian and Allan-a-Dale’s wife made her fully at home (p. 183).',
   'So that is how Maid Marian came to live in the greenwood, where the whole band of yeomen welcomed her gladly and Allan-a-Dale’s wife made her fully at home.'),
 F(10,None,'Little John emptied the knight’s pouch onto a cloak.',True,
   'Fact. He emptied the contents on his cloak and said it was true, as the knight had said (p. 187).',
   '“It’s true enough, as the knight has said,” responded the big fellow, emptying the contents on his cloak.'),
 F(11,None,'Robin asked Sir Richard to return the loan the next morning.',False,
   'Fib. Robin said they would wait twelve months and the knight would repay the loan if he had prospered (p. 191).',
   '“We shall wait for you twelve months from today, here in this place,” said Robin, shaking him by the hand, “and then you will repay us the loan if you have prospered.”'),
 F(12,None,'Sir Richard’s son killed the knight on purpose in the open lists.',False,
   'Fib. He accidentally killed a knight in the open lists (p. 188).',
   'But he had the ill luck to accidentally kill a knight in the open lists.'),
]

order={'title':'Put the rescue in order','prompt':'Follow the events from Robin’s first escape to Marian’s recognition.','steps':[
 {'id':'o1','text':'Robin springs behind a tree and fixes an arrow to his bow.','evidence':'He sprang behind a tree while he fixed an arrow upon the string.'},
 {'id':'o2','text':'Marian appears through the bushes in a page’s disguise.','after':'o1','evidence':'These were parted by a delicate hand and through the opening appeared the slight figure of a page. It was Maid Marian, who had come back to Sherwood!'},
 {'id':'o3','text':'The stag knocks Marian to the ground.','after':'o2','evidence':'She sprang to one side as it charged down upon her, but a glancing blow from its antlers stretched her upon the ground.'},
 {'id':'o4','text':'Robin calls to Marian to get down and shoots the stag.','after':'o3','evidence':'“Down, Marian!” he cried, and the girl instinctively obeyed, just as the shaft from Robin’s bow went whizzing close above her head and struck with terrific force full in the center of the stag’s forehead.'},
 {'id':'o5','text':'Robin carries Marian to a brook.','after':'o4','evidence':'Picking her up in his strong arms he carried her swiftly to the side of one of the brooks which watered the vale.'},
 {'id':'o6','text':'Marian opens her eyes and sits up.','after':'o5','evidence':'She opened her eyes and sat up.'},
 {'id':'o7','text':'Marian recognizes Robin and smiles.','after':'o6','evidence':'Then she recognized Robin for the first time and a radiant smile came over her face.'},
]}
cause=[
 {'id':'c1','cause':'The stag’s attack was sudden.','effect':'Robin had no time to bend his bow.',
  'evidence':'So sudden was its attack that Robin had no time to bend his bow.'},
 {'id':'c2','cause':'Marian was directly in line with the animal.','effect':'Robin dared not launch an arrow.',
  'evidence':'She was directly in line with the animal, so Robin dared not launch an arrow.'},
 {'id':'c3','cause':'The knight ate heartily.','effect':'He brightened up greatly.',
  'evidence':'After eating heartily, the knight brightened up greatly and vowed that he had not enjoyed so good a dinner for nearly three weeks.'},
]
bookQuotes=[
 {'id':'quote-john','quote':'Robin Hood','who':'Little John','options':['Little John','Robin Hood','Sir Richard','Maid Marian'],'pg':184,
  'attribution':'“Robin Hood,” replied Little John, laying his hand upon the knight’s bridle.'},
 {'id':'quote-richard','quote':'Four hundred pounds','who':'Sir Richard','options':['Little John','Robin Hood','Sir Richard','Maid Marian'],'pg':189,
  'attribution':'“Four hundred pounds,” said Sir Richard, “and the Bishop swears he will take my castle if they are not paid promptly.”'},
 {'id':'quote-robin','quote':'Take this loan from us, Sir Knight, and pay your debt to the Bishop','who':'Robin Hood','options':['Little John','Robin Hood','Sir Richard','Maid Marian'],'pg':191,
  'attribution':'“Take this loan from us, Sir Knight, and pay your debt to the Bishop,” said Robin.'},
]

fill={'title':'Fill in the blanks','intro':'Choose the exact word used in the Reader. Each bank has one word you will not need.','banks':[
 {'id':'rescue','title':'Changes and a rescue','note':'These are the Reader’s own words.','extra':['castle'],'items':[
  {'id':'fill-successor','src':'book','pg':178,'a':['successor'],'s':'Henry passed away, as all kings will, like ordinary men, and Richard the Lion Hearted was proclaimed as his ___.'},
  {'id':'fill-tree','src':'book','pg':180,'a':['tree'],'s':'He sprang behind a ___ while he fixed an arrow upon the string.'},
  {'id':'fill-eyes','src':'book','pg':182,'a':['eyes'],'s':'She opened her ___ and sat up.'},
  {'id':'fill-costume','src':'book','pg':183,'a':['costume'],'s':'“That is all, Robin,” she ended simply, “and that is why I put on my page’s ___ and came to you.”'},
  {'id':'fill-cup','src':'book','pg':186,'a':['cup'],'s':'Marian stood behind Robin and filled his ___ and that of the guest.'},
 ]},
 {'id':'loan','title':'A guest and his promise','note':'The debt is four hundred pounds; the men count four hundred gold pieces.','extra':['silver'],'items':[
  {'id':'fill-pennies','src':'book','pg':187,'a':['pennies'],'s':'“I have ten silver ___,” said the knight.'},
  {'id':'fill-pounds','src':'book','pg':189,'a':['pounds'],'s':'“Four hundred ___,” said Sir Richard, “and the Bishop swears he will take my castle if they are not paid promptly.”'},
  {'id':'fill-gold','src':'book','pg':189,'a':['gold'],'s':'Then they counted out four hundred ___ pieces before the astonished knight.'},
  {'id':'fill-loan','src':'book','pg':191,'a':['loan'],'s':'“Take this ___ from us, Sir Knight, and pay your debt to the Bishop,” said Robin.'},
  {'id':'fill-steadfast','src':'book','pg':191,'a':['steadfast'],'s':'And for all time, count on me as a ___ friend.'},
 ]},
]}

def QQ(n,q,model,look,core=False,note=None):
    result=dict(id=f'qa-{n}',tgq=n,q=q,model=model,modelSrc='sample',look=[dict(point=p,pg=g) for p,g in look])
    if core:result['core']=True
    if note:result['note']=note
    return result

qa={'title':'Answer in your own words',
 'intro':'These five questions are copied word for word from the Teacher’s Guide (Judy Gardner, 2003). The guide supplies no answers, so these sample answers were written for this comic. Its three discussion questions appear word for word in Think deep. Use the Reader to support your answer.',
 'items':[
 QQ(1,'In this chapter, which noble dies?',
   'King Henry dies, and Richard the Lion Hearted is proclaimed his successor. The chapter also tells us that the Earl of Huntingdon, Marian’s father, has lately died.',
   [('King Henry dies and Richard is proclaimed his successor',178),('The Earl of Huntingdon, Marian’s father, has also died','178-179')],
   note='The next question follows the change of kings. This chapter also reports the death of Marian’s father.'),
 QQ(2,'After the noble dies, who is left in power? Who is really in power?',
   'Richard the Lion Hearted is proclaimed king after Henry dies. But Richard is away on a Crusade to the Holy Land. Prince John, his brother, has power while Richard is gone and seizes property.',
   [('Richard the Lion Hearted is the new king',178),('Richard is away, and Prince John takes property while his brother is gone','178-179')],core=True),
 QQ(3,'How do Robin and his men react to the new noble in power?',
   'They discuss asking the new king for mercy. They want to swear allegiance and be accepted as Royal Foresters. Will Scarlet, Will Stutely and Little John are sent to London with this message, first to be given privately to Marian. The men return with bad news because Richard is away and Prince John is cruel and treacherous.',
   [('They want mercy, allegiance to the new king, and work as Royal Foresters',178),('Will Scarlet, Will Stutely and Little John carry the message to London',178),('The three men return with bad news: Richard is away and Prince John is cruel',178)],core=True),
 QQ(4,'In what ways is Prince John a menace to Maid Marian?',
   'Prince John takes Marian’s estates and torments her with his attentions. She has lost the former Queen’s protection. John thinks he can carry her to one of his castles without anyone stopping him. He promises to return her lands if she will listen to his proposal, although he is also asking for a princess’s hand.',
   [('He seizes her estates and thinks he can carry her away to a castle',179),('She has lost the former Queen’s protection',179),('He promises to return her lands if she will listen to his proposal, while he is asking for a princess’s hand','182-183')],core=True),
 QQ(5,'How did Maid Marian come to live in the greenwood?',
   'Marian puts on her page’s costume and comes to Robin because Prince John means her no good. In Sherwood, a glancing blow from the stag’s antlers leaves her upon the ground. Her life is in danger. Robin shoots the stag to save her, then carries her to a brook and dashes cool water upon her face. She comes back to consciousness. She explains her troubles, and Robin promises to protect her. The whole band welcomes her, and Allan-a-Dale’s wife makes her feel at home.',
   [('She comes to Robin dressed as a page because of Prince John’s actions','182-183'),('Robin saves her from the stag and cares for her at the brook','180-182'),('Robin promises protection, and the band and Allan-a-Dale’s wife welcome her',183)],core=True),
]}
QAE={
 'qa-1':[
  [178,'Henry passed away, as all kings will, like ordinary men, and Richard the Lion Hearted was proclaimed as his successor.'],
  [178,'He was laying his hands upon all the property that could easily be seized, including the estates of the Earl of Huntingdon, Robin’s old enemy and Marian’s father, who had lately died.'],
 ],
 'qa-2':[
  [178,'Henry passed away, as all kings will, like ordinary men, and Richard the Lion Hearted was proclaimed as his successor.'],
  [178,'The new King was still gone on a Crusade to the Holy Land, and Prince John, his brother, was impossible to deal with—being crafty, cruel, and treacherous.'],
  [178,'He was laying his hands upon all the property that could easily be seized, including the estates of the Earl of Huntingdon, Robin’s old enemy and Marian’s father, who had lately died.'],
 ],
 'qa-3':[
  [178,'Then Robin and his men, after earnest debate, resolved to throw themselves upon the mercy of the new King, swear allegiance, and ask to be accepted as Royal Foresters.'],
  [178,'So Will Scarlet and Will Stutely and Little John were sent to London with this message, which they were first to give privately to Maid Marian.'],
  [178,'But they soon returned with bad tidings. The new King was still gone on a Crusade to the Holy Land, and Prince John, his brother, was impossible to deal with—being crafty, cruel, and treacherous.'],
 ],
 'qa-4':[
  [179,'Marian herself was in trouble. Her estates had been taken away. She had lost the protection of the former Queen, and the evil Prince John tormented her with his attentions.'],
  [179,'He thought that since Marian was defenseless, he could carry her away to one of his castles and no one could prevent him.'],
  [182,'So she told him that the Prince had seized her father’s lands and promised to restore them to her if she would listen to his proposal, and how she knew that he meant her no good, for he was even then asking for a Princess’s hand.'],
 ],
 'qa-5':[
  [182,'So she told him that the Prince had seized her father’s lands and promised to restore them to her if she would listen to his proposal, and how she knew that he meant her no good, for he was even then asking for a Princess’s hand.'],
  [183,'“That is all, Robin,” she ended simply, “and that is why I put on my page’s costume and came to you.”'],
  [180,'She sprang to one side as it charged down upon her, but a glancing blow from its antlers stretched her upon the ground.'],
  [181,'The stag stopped, turned, and lowered its head, preparing to gore her to death.'],
  [181,'“Down, Marian!” he cried, and the girl instinctively obeyed, just as the shaft from Robin’s bow went whizzing close above her head and struck with terrific force full in the center of the stag’s forehead.'],
  [181,'Picking her up in his strong arms he carried her swiftly to the side of one of the brooks which watered the vale.'],
  [181,'He dashed cool water upon her face, roughly almost, in his agony of fear that she was already dead, and he nearly shed tears of joy to see those poor, closed eyelids tremble.'],
  [183,'“By this sword that Queen Eleanor gave me!” he said impetuously, “and which is devoted to the service of all women, I promise that Prince John and all his armies shall not harm you!”'],
  [183,'So that is how Maid Marian came to live in the greenwood, where the whole band of yeomen welcomed her gladly and Allan-a-Dale’s wife made her fully at home.'],
 ],
}
deep=[
 {'id':'deep-compare','level':'compare',
  'q':'Describe the terrifying life and death incident that Marian experiences in this chapter. Can you compare it to any fear you have experienced?',
  'source':'Teacher’s Guide, Chapter14, Question for Further Discussion1; question copied word for word.',
  'premises':[{'text':'A glancing blow from the antlers stretched Marian upon the ground. The stag prepared to gore her to death.','pg':'180-181'},
              {'text':'Robin cried to Marian to get down and shot the stag.','pg':181}],
  'starter':'Marian faces danger when... A fear I can compare with hers is...',
  'look':[{'point':'You described the danger and how Robin rescued Marian.','pg':'180-181'},
          {'point':'You compared Marian’s fear with a feeling of your own. The events do not need to be the same.','pg':'180-182'}],
  'talk':'How can a story help us understand another person’s fear?'},
 {'id':'deep-why','level':'why',
  'q':'Describe the feelings that you think Robin might have experienced as he helped Marian come back to consciousness.',
  'source':'Teacher’s Guide, Chapter14, Question for Further Discussion2; question copied word for word.',
  'premises':[{'text':'Robin feared that Marian was already dead as he dashed cool water upon her face.','pg':181},
              {'text':'He nearly shed tears of joy when her eyelids trembled.','pg':181}],
  'starter':'At first Robin might have felt... When her eyelids moved, he...',
  'look':[{'point':'You explained his fear using Marian’s faint and his care at the brook.','pg':181},
          {'point':'You explained his joy when she showed signs of waking. Other feelings you suggest should fit those facts.','pg':'181-182'}],
  'talk':'Which words in the Reader show how strongly Robin feels?'},
 {'id':'deep-judge','level':'judge',
  'q':'Why do you think Robin Hood chose to loan money to Sir Richard of Lea? Was it unusual for Robin to lend money/aid to such men of status? Why was this situation different?',
  'source':'Teacher’s Guide, Chapter14, Question for Further Discussion3; question copied word for word.',
  'premises':[{'text':'The outlaws relieved the rich of their purses and aided the poor.','pg':178},
              {'text':'Sir Richard had only ten silver pennies and had borrowed money to save his son.','pg':'187-188'},
              {'text':'The Bishop would take his castle if the debt was not paid promptly.','pg':189}],
  'starter':'I think Robin chose to help because... Although Sir Richard is a knight,...',
  'look':[{'point':'You compared Robin’s usual treatment of the rich with this knight’s need.','pg':'178-189'},
          {'point':'You supported your view with the pennies, the son’s accident, or the threatened castle. Different views can use these facts.','pg':'187-189'}],
  'talk':'Should a person’s rank decide whether someone helps them? Use this story to explain your view.'},
 {'id':'deep-whatif','level':'whatif',
  'q':'Suppose Sir Richard returned after twelve months but had not prospered. What might Robin do? Use his words to support your idea.',
  'premises':[{'text':'Robin said the knight would repay the loan if he had prospered.','pg':191},
              {'text':'Sir Richard promised to return the money within the year and be a steadfast friend.','pg':191}],
  'starter':'Robin might... His words make me think this because...',
  'look':[{'point':'You used Robin’s condition that the knight repay if he had prospered.','pg':191},
          {'point':'You treated what Robin might do as a possibility, not as an event the chapter tells us happened.','pg':191}],
  'talk':'How is a promise of friendship different from a promise to repay money?'},
]

KEYS={
 'source':'Teacher’s Guide to the Core Classics Edition of Robin Hood, Judy Gardner, 2003: Ch14 study questions on PDF32–33; Vocabulary List2 on PDF46 and official LIST II key on PDF60. No official exercise is used. All fill-ins quote the Reader, and all MC/TF items are Practice. Study models are authored samples because the guide gives no study answers.',
 'answers':{},
 'vocab':['impetuous','steadfast','gallant'],
 'verified_key_reference_not_used_as_scored_items':{
   'List2_PartI_3':'gallant','List2_PartI_8':'steadfast','List2_PartI_10':'impetuous',
   'source_pdf_page':60,
 },
}
EXCEPTIONS='''# Authored child-level definitions; exact words and senses checked in the Reader. No factual or missing-evidence waivers.
vocab|hermitage|Authored definition for Tuck’s small home, Reader177; the Reader gives no definition.
vocab|successor|Authored definition for Richard taking Henry’s place as king, Reader178.
vocab|allegiance|Authored definition for the loyalty Robin’s band proposes to swear, Reader178.
vocab|Crusade|Authored definition of the medieval religious military journey named on Reader178 and188.
vocab|estate|Authored definition for the land/property seized from Marian, Reader178–179.
vocab|glade|Authored definition for the woodland clearing on Reader179–180.
vocab|impetuous|TG List2 word; the Reader183 uses impetuously for Robin’s sudden vow. TG46 supplies no definition; official ListII key60 was verified.
vocab|squire|Authored definition for Sir Richard’s son’s training before the knightly games, Reader188.
vocab|mortgage|Authored definition for promising the family castle as security for money, Reader188–189.
vocab|interest|Authored definition for the additional charge on borrowed money, Reader188.
vocab|gallant|TG List2 word; Sir Richard calls his host gallant on Reader189. TG46 supplies no definition; official ListII key60 was verified.
vocab|loan|Authored definition for money to be repaid, as Robin explains on Reader191.
vocab|creditor|Authored definition for the person owed money, Reader191; Robin says the knight is exchanging creditors.
vocab|steadfast|TG List2 word; the knight pledges to be a steadfast friend on Reader191. TG46 supplies no definition; official ListII key60 was verified.
neg|mc-3|The evidence’s negative says Robin dared not shoot; the marked answer gives the positive cause, Marian standing in line with the animal. Both agree with Reader180.
neg|mc-5|The marked answer identifies Prince John’s promise to restore the lands. The evidence’s later no good describes Marian’s justified distrust, not a negation of that promise; Reader182–183.
neg|mc-16|The marked answer gives the knight’s brighter mood. The later not enjoyed so good a dinner for nearly three weeks explains it and does not negate it; Reader186.
neg|mc-17|The answer identifies the family castle that was mortgaged. The evidence’s not being enough explains why the knight also borrowed from Hereford; Reader188.
'''

# These two questions need only their directly relevant Reader wording.
mc[14]['evidence']='“By this sword that Queen Eleanor gave me!”'
mc[17]['o'][mc[17]['a']]='Take his castle if the debt was not paid promptly'
# Keep a clear source statement without suggesting the disguise’s unreported practical success.
panels[17]['caption']='That was why Marian put on her page’s costume and came to Robin. She arrived in Sherwood still dressed as a page.'

data={
 'meta':{'standard':2,'pages':'177 to 191'},
 'sections':sections,'panels':panels,'vocab':V,'cards':list(V),'matchWords':True,
 'mc':{'mode':'boss','title':'Boss quiz','intro':'Follow the rescue, the knight’s trouble, and the band’s decision.','items':mc},
 'tf':{'mode':'fib','title':'Fact or Fib','intro':'Use the Reader to tell facts from fibs.','items':tf},
 'order':order,'cause':cause,'comicSays':{'panels':[15,19,23,28,36,39,40]},'bookQuotes':bookQuotes,
 'deep':deep,'fill':fill,'qa':qa,'badge':{'name':'Steadfast Story Reader'},
}
layout_path=HERE/'layout-fixes.json'
if layout_path.exists():
    layout=json.loads(layout_path.read_text())
    for p in panels:
        for index,placement in layout.get(Path(p['img']).stem,{}).items():
            assert set(placement)<={'x','y','w','sx','notail'}
            p['bubbles'][int(index)].update(placement)

CH.mkdir(exist_ok=True)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')
(HERE/'scenes.tsv').write_text(''.join(f'{slug}\t{scene}\n' for slug,scene in SCENES))
(HERE/'keys.json').write_text(json.dumps(KEYS,ensure_ascii=False,indent=1)+'\n')
(HERE/'qa-evidence.json').write_text(json.dumps(QAE,ensure_ascii=False,indent=1)+'\n')
(HERE/'align-exceptions.txt').write_text(EXCEPTIONS)
counts={sec:sum(p['sec']==sec for p in panels) for sec in sections}
plan=['# Chapter 14 panel plan','', 'Reader printed177–191 / PDF191–205. All forty panels follow Reader order; sectionD returns to the men’s simultaneous road watch, as the Reader does.','', '| Section | Panels | Count | Reader pages |','|---|---|---:|---|']
for sec,title in sections.items():
    items=[p for p in panels if p['sec']==sec]
    plan.append(f"| {sec.upper()}: {title} | {items[0]['n']}–{items[-1]['n']} | {len(items)} | {items[0]['pg']} to {items[-1]['pg']} |")
plan += ['',f"Total: {len(panels)} panels; {sum(bool(p.get('core')) for p in panels)} core Quick-path panels. Study: {len(mc)} Boss, {len(tf)} Fact or Fib, 10 Reader fill-ins, all 5 TG study questions / 4 core, all 3 TG discussion questions within 4 Think-deep prompts. Each section has 2 Boss items and 1 Fact-or-Fib checkpoint item.",'', '## Art decisions','', '- Marian remains MARIAN_PAGE throughout; she has not had time to change before the guest arrives.', '- Sir Richard arrives in bent armor and torn clothes. At dinner he has laid aside his heavy gear. No plate armor.', '- Robin’s green-and-gold tunic is specified from the glade onward.', '- Panels8–13 show the moments before contact, cover behind a tree, or a close view of Robin. No stag injury, corpse, or harmful antler contact is pictured.', '- Panel14 shows Marian beginning to wake safely by the brook. The captions retain the deadly danger, the shot, the dead stag and her faint.', '- King Henry’s and the Earl’s deaths, Prince John’s coercion, and the son’s accidental killing remain text. Pictures show present conversations instead of invented flashbacks.', '- Panel29 explicitly calls for ten silver pennies. Panel38 shows a bag/heap of gold without claiming that hundreds of individually visible coins can be counted.', '- The money is a loan, the debt is four hundred pounds, and the counted payment is four hundred gold pieces, using the Reader’s own terms.', '', '## Panels', '', '| # | Slug | Page | Core |','|---:|---|---|---|']
for p in panels:plan.append(f"| {p['n']} | {Path(p['img']).stem} | {p['pg']} | {'yes' if p.get('core') else ''} |")
(HERE/'PANEL-PLAN.md').write_text('\n'.join(plan)+'\n')
print(f"Wrote Ch14: {len(panels)} panels, {sum(bool(p.get('core')) for p in panels)} core, {len(mc)} Boss, {len(tf)} Fib, 10 fill-ins, {len(qa['items'])} Q&A, {len(deep)} deep. Sections: {counts}")
