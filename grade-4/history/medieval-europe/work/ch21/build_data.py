from pathlib import Path
import json,re
W=Path(__file__).resolve().parent;U=W.parent.parent;CH=U/'ch21-the-black-death';CH.mkdir(exist_ok=True)
# Every row: section, page, title, exact Reader passage, restrained illustration.
rows=[
('a',154,'A Market in Florence','Imagine that you are a ten-year-old child living in Florence, Italy, in the year 1348.','Exactly one ten-year-old child in plain wool clothing stands in a medieval Italian marketplace with exactly two adult men beside a wooden vegetable stall. All alive and healthy.'),
('a',154,'An Errand','You have been sent by your parents to a nearby market.','Exactly one child carrying an empty woven basket approaches one wooden vegetable stall in a medieval Italian marketplace; zero other people.'),
('a',154,'Worried Voices','As you wander about the busy marketplace, you overhear people talking.','Exactly one child pauses beside exactly two adult men talking with worried faces in a medieval Italian market beside one wooden stall.'),
('a',154,'A Question','“What are you talking about?”','Exactly one child looks up and gestures a question to exactly two adult men in plain wool clothing at a medieval Italian market stall.'),
('a',154,'A Warning','“It’s the Black Death, child. It’s coming. Now run home and tell your parents to get you and your brothers and sisters out of town.”','Exactly one adult man in a wool jacket gently gestures toward home while exactly one child listens in a medieval Italian marketplace. Everyone healthy; no running crowd.'),
('a',156,'Serious Illness','Some would fall into a deep sleep.','Exactly one living sick adult rests asleep under a wool blanket in a modest medieval room while exactly one caregiver sits nearby with a clay cup. Calm care scene, no visible symptoms or marks.'),
('b',156,'Florence Was Struck','The Black Death did come to Florence, and it killed more than half the people in the city.','Empty medieval Italian town street with closed wooden shutters and one abandoned vegetable stall. Zero people or animals. No bodies, graves or coffins.'),
('b',156,'An Uncertain Beginning','This plague seems to have started in Asia in the 1320s.','One medieval merchant ship at rest on open water beneath an overcast sky, zero people and animals. No identifiable coastline, map or symbols.'),
('b',156,'Fleas and Rodents','It is thought to have been carried by fleas nesting in the fur of rodents.','Close view of exactly one living brown rat on a plain timber surface, natural fur texture, zero people. No enlarged diagram, labels or disease marks.'),
('b',156,'Aboard Ships','These rodents crawled onto ships and brought the infected fleas with them to cities in southern Europe, especially to Sicily, in 1347.','Exactly one living rat climbs a wooden mooring rope onto one medieval merchant ship at a simple quay. Zero people, no maps or identifiable buildings.'),
('b',156,'Farther Inland','The next year it spread inland and around the Mediterranean.','Empty medieval country road leading from a small sea harbor toward distant inland hills. One wooden ship at the quay, zero people or animals. No arrows or map.'),
('b',156,'Beyond the South','The Black Death reached all the way to Iceland and Greenland.','One medieval wooden merchant vessel on a cold open sea beneath a gray sky. No people, animals, coastlines, icebergs, symbols or map.'),
('c',157,'Four Terrible Years','The worst outbreak of the Black Death lasted for four years, between 1347 and 1350.','Empty medieval European town square under a gray sky. Closed market stalls and stone houses. Zero people or animals, no bodies or funeral objects.'),
('c',157,'A Changed Europe','It is estimated that about 25 million people, or one-third of the population, died of the plague.','A quiet empty medieval village lane with closed wooden doors and untended garden. Zero people and animals, no bodies, coffins, graves or numeric symbols.'),
('c',157,'Uneven Losses','Some areas were hit harder than others.','One abandoned medieval cottage and its untended garden under a cloudy sky. Zero people or animals. No split panel or diagram.'),
('c',157,'Villages Disappeared','In England alone, about a thousand villages disappeared as a result of the plague.','An empty deserted medieval English village with small timber cottages and overgrown grass. Zero people, animals, graves, bodies or coffins.'),
('c',157,'Survivors Move','People who survived moved to larger towns.','Exactly two healthy adult villagers in plain wool clothing carry small bundles toward a medieval town gate. Zero other people, no carts, animals, weapons or bodies.'),
('c',157,'A Long Recovery','It took about 250 years for the population of Europe to recover.','An empty medieval village garden with young green plants beside a repaired timber cottage, gentle daylight. Zero people or animals. No time symbols or chart.'),
('d',158,'Rebuilding Communities','Once the Black Death had passed, people started to rebuild and restore their communities.','Exactly two healthy adult villagers repair a timber fence beside one medieval cottage, one holds a timber plank and the other a wooden mallet.'),
('d',158,'Too Few Workers','Because so many people had died, there was a labor shortage.','Exactly one healthy adult field worker stands beside a broad partially worked medieval field with a simple wooden hoe. Zero other people or animals, no bodies.'),
('d',158,'Bargaining for Better Conditions','Now serfs could bargain for better working conditions.','Exactly one adult serf in plain wool clothing and exactly one adult lord in a better-quality wool mantle stand as equals in conversation beside a medieval field; both alive, upright and empty handed.'),
('d',158,'Land and Freedom','Over time, serfs were able to buy their own land as well as their freedom.','Exactly one healthy adult former serf stands proudly beside a small cultivated medieval field, holding a simple hoe. No chains, documents, coins or extra people.'),
('d',158,'Serfdom Fades','Within a hundred years, serfdom had almost entirely disappeared from western Europe.','Exactly two healthy free adult farmers work beside one another in a medieval field with simple hand tools. No lord, chains, guards or extra people.'),
('d',159,'New Mills','New types of water mills and windmills were invented.','One medieval wooden water mill beside a stream, wheel clearly visible, zero people or animals. No invented machinery cutaway, labels or windmill in same scene.'),
('d',159,'Science and Medicine','Efforts to understand the horrors of the Black Death and to prevent it from happening encouraged an interest in science and medicine.','Exactly one medieval adult scholar studies a closed plain book and a clay medicine jar on a wooden table in a stone room. No writing, modern equipment or extra people.'),
('d',159,'Care and Hospitals','Governments took more responsibility for founding hospitals.','Exactly one caregiver offers a clay cup to exactly one living adult patient sitting upright in a simple medieval hospital bed under a wool blanket. No visible disease marks, blood, modern equipment or extra people.'),
('e',159,'Weaker Feudal Ties','The Black Death also helped weaken feudal ties.','Exactly one healthy adult farmer tends a small medieval field with a wooden hoe, with one modest cottage beyond. Zero other people, no weapons or chains.'),
('e',159,'Keeping Order','Instead of feudal lords, kings and their administrators helped keep law and order.','Exactly one generic medieval king in a plain gold circlet and exactly one adult administrator in a muted wool robe confer in a simple stone hall, empty hands and no writing.'),
('e',159,'Town Governments','City and town governments had gained more influence.','Exactly three adult medieval town officials in plain wool robes confer at a wooden table in a modest town hall. No king, weapons, documents or additional people.'),
('e',159,'More Places to Study','Universities were being established so that more people could study law, medicine, and other subjects.','Exactly one medieval adult teacher and exactly two adult students study closed plain books at a wooden table inside a university stone room. No writing or modern equipment.'),
('e',159,'The Renaissance Begins','In Italy, educated people had begun to look back to the writings and art produced by ancient Greeks and Romans thousands of years earlier.','Exactly one medieval Italian scholar examines a small plain classical stone sculpture beside a closed book in a simple study. No writing, map or additional people.'),
('e',159,'New Times','There were more cities and more trade.','Exactly one adult medieval merchant carries a small cloth bundle along a town street lined with simple shops. Zero other people or animals; no writing or modern items.'),
]
suffix=' One continuous child-safe serious graphic-novel illustration in muted earth tones. All faces and main action below upper quarter; natural setting extends edge to edge. No frame, border, inset, white margin, blank band, text, letters, numbers, signs, maps, gore, wounds, blood, bones, skulls, corpses or killing. ONLY people, animals and buildings explicitly named appear. No extra onlookers.'
panels=[];scenes=[]
for n,(sec,pg,title,book,scene) in enumerate(rows,1):
 slug=f'{n:02d}-'+re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
 # Caption and guide bubble paraphrases supplied below, never pictorial data claims.
 panels.append(dict(n=n,sec=sec,pg=pg,img=slug+'.webp',alt=title,caption=title,book=book,vocab=[],bubbles=[dict(who='Guide',kind='speech',text=title+'.',x=6,y=4,w=88,notail=True)]))
 scenes.append(slug+'\t'+scene+suffix)
captions=[
'Imagine being a ten-year-old child in Florence, Italy, in 1348.',
'Your parents have sent you to a nearby market.',
'You overhear worried people talking. Their guesses are rumors, not the Reader’s explanation of the plague’s origin.',
'You ask the men what they are talking about.',
'One man warns that the Black Death is coming and tells you to take the warning home.',
'People became terribly ill. Some died quickly; others lingered for days, developed growths and red and black spots, or fell into a deep sleep.',
'The Black Death reached Florence and killed more than half the city’s people.',
'This plague seems to have started in Asia in the 1320s. Notice the Reader’s word “seems.”',
'It is thought to have been carried by fleas nesting in rodents’ fur. The Reader does not say people knew this then.',
'Rodents crawled onto ships. They brought infected fleas to southern European cities, especially Sicily, in 1347.',
'The next year the plague spread inland and around the Mediterranean, reaching southern England, France, Italy, Spain, northern Africa, and Greece.',
'It eventually reached northern Germany, northern England, Scotland, Norway, Sweden, Iceland, and Greenland.',
'The worst outbreak lasted four years, between 1347 and 1350.',
'It is estimated that about 25 million people—one-third of Europe’s population—died. This is an estimate.',
'Some regions lost as many as two-thirds of their people. Losses were not the same everywhere.',
'In England alone, about a thousand villages disappeared because of the plague.',
'Survivors moved to larger towns. Some places had too few people to bury the dead or conduct funeral services.',
'It took about 250 years for Europe’s population to recover.',
'After the Black Death passed, people began rebuilding and restoring their communities.',
'So many people had died that there was a shortage of workers.',
'With fewer workers available, serfs could bargain for better working conditions.',
'Over time, serfs could buy their own land and freedom.',
'Within a hundred years, serfdom had almost entirely disappeared from western Europe.',
'The shortage of workers inspired efforts to invent labor-saving devices, including new water mills and windmills.',
'Efforts to understand and prevent the plague encouraged interest in science and medicine. Cities developed more organized public-health systems.',
'Governments took more responsibility for founding hospitals.',
'The Hundred Years’ War and the Black Death both helped weaken feudal ties.',
'Instead of feudal lords, kings and their administrators helped keep law and order.',
'By 1500, city and town governments had more influence. Knights and armor were fading as cannons and cannonballs became more important.',
'New universities allowed more people to study law, medicine, and other subjects.',
'In Italy, educated people looked back to ancient Greek and Roman writing and art. The Renaissance had begun.',
'Cities and trade grew. Some traders looked beyond Europe, venturing to Africa and then the Americas. The feudal world slowly faded away.'
]
for panel,caption in zip(panels,captions):panel['caption']=caption;panel['alt']=caption
vocab={k:dict(w=k,d=v) for k,v in {
'plague':'a highly contagious, usually fatal disease that affects large numbers of people',
'rodent':'a gnawing mammal, such as a rat, mouse, gerbil, or hamster',
'labor-saving':'requiring a smaller amount of work or effort to get the same job done',
'Renaissance':'a trend in reviving classical art and literature in Europe, beginning in the 1300s'}.items()}
mc=[]
def q(id,sec,pg,ask,opts,a,ev,why,src='Practice'):
 mc.append(dict(id='mc-'+id,sec=sec,pg=pg,q=ask,o=opts,a=a,evidence=ev,why=why+f' (p. {pg})',src=src))
q('florence','a',154,'Where does the Reader ask you to imagine living?', ['Florence, Italy','London, England','Paris, France','Rome, Italy'],0,rows[0][3],'Imagine living in Florence, Italy.')
q('errand','a',154,'Where have the parents sent the child?', ['A university','A nearby market','A royal court','A monastery'],1,rows[1][3],'The child has been sent to a nearby market.')
q('sleep','a',156,'What happened to some people with the illness?', ['They grew wings.','They became kings.','They fell into a deep sleep.','They learned to sail.'],2,rows[5][3],'Some fell into a deep sleep.')
q('origin','b',156,'Where does the plague seem to have started?', ['England','Norway','France','Asia'],3,rows[7][3],'It seems to have started in Asia.')
q('fleas','b',156,'What is thought to have carried the plague?', ['Fleas nesting in the fur of rodents','Books carried by scholars','Seeds carried by farmers','Coins carried by lords'],0,rows[8][3],'It is thought to have been carried by fleas nesting in rodents’ fur.')
q('ships','b',156,'How did the rodents reach cities in southern Europe?', ['They flew over the mountains.','They crawled onto ships.','They rode in royal carriages.','They walked from Greenland.'],1,rows[9][3],'Rodents crawled onto ships and brought infected fleas.')
q('years','c',157,'How long did the worst outbreak last?', ['One year','Ten years','Four years','A hundred years'],2,rows[12][3],'The worst outbreak lasted four years.')
q('estimate','c',157,'What share of Europe’s population is estimated to have died?', ['One-tenth','All of it','Two-thirds everywhere','One-third'],3,rows[13][3],'The Reader estimates about one-third of the population.')
q('move','c',157,'Where did survivors move?', ['Larger towns','Only Greenland','Royal bedrooms','Empty ships'],0,rows[16][3],'Survivors moved to larger towns.')
q('rebuild','d',158,'What did people do once the Black Death had passed?', ['Stopped all farming','Rebuilt and restored their communities','Closed every town','Abandoned all mills'],1,rows[18][3],'People rebuilt and restored their communities.')
q('buy','d',158,'What could serfs buy over time?', ['Crowns and armies','Only books','Their own land and freedom','Ships and cannons'],2,rows[21][3],'Serfs could buy their own land and freedom.')
q('unit-q25','d',158,'How did the Black Death help improve working conditions for serfs?', ['The death of so many people meant that serf labor was now more valuable, so serfs could demand better treatment.','Many lords gave their manors to serfs because they were afraid of getting sick.','The manor lords became more religious and kinder to their serfs.','The monks who helped the poor became the most powerful people.'],0,'Because so many people had died, there was a labor shortage. Now serfs could bargain for better working conditions.','A labor shortage allowed serfs to bargain for better working conditions.','Unit test')
q('order','e',159,'Who helped keep law and order instead of feudal lords?', ['Kings and their administrators','Only village children','Only foreign traders','Only university students'],0,rows[27][3],'Kings and their administrators helped keep law and order.')
q('influence','e',159,'Which governments had gained more influence?', ['Only manor governments','City and town governments','Only ancient Roman governments','Only monastery governments'],1,rows[28][3],'City and town governments gained more influence.')
q('study','e',159,'Why were universities being established?', ['To replace fields','To train only knights','So more people could study law, medicine, and other subjects','To stop trade'],2,rows[29][3],'Universities allowed more people to study law, medicine, and other subjects.')
# Only three checkpoint tags per section. Extra Boss items have no sec.
for id,pg,ask,opts,a,ev,why in [
('mills',159,'What new types of devices were invented?',['Steam trains','Electric pumps','Motor cars','Water mills and windmills'],3,rows[23][3],'New types of water mills and windmills were invented.'),
('recovery',157,'About how long did Europe’s population take to recover?',['250 years','Four years','Ten years','One year'],0,rows[17][3],'It took about 250 years to recover.'),
('trade',159,'What increased with these new times?',['Only castles','Cities and trade','Only feudal ties','Only serfdom'],1,rows[31][3],'There were more cities and more trade.')]:
 q(id,'',pg,ask,opts,a,ev,why);mc[-1].pop('sec')
tf=[]
for i,(stmt,a,idx,why) in enumerate([
('The child in the opening scene lives in Florence.',True,0,'Imagine living in Florence, Italy.'),
('The child was sent to a nearby university.',False,1,'The child was sent to a nearby market.'),
('Rodents crawled onto ships.',True,9,'Rodents crawled onto ships and brought infected fleas.'),
('The plague seems to have started in Norway.',False,7,'It seems to have started in Asia.'),
('Some areas were hit harder than others.',True,14,'Some areas were hit harder than others.'),
('Survivors moved to smaller villages.',False,16,'Survivors moved to larger towns.'),
('Serfs could bargain for better working conditions.',True,20,'Serfs could bargain for better working conditions.'),
('Governments took less responsibility for founding hospitals.',False,25,'Governments took more responsibility for founding hospitals.'),
('Town governments gained more influence.',True,28,'City and town governments gained more influence.'),
('The Black Death helped strengthen feudal ties.',False,26,'The Black Death helped weaken feudal ties.')],1):
 tf.append([stmt,a,('True. ' if a else 'Fib. ')+why+f' (p. {rows[idx][1]})',dict(id=f'tf-{i}',evidence=rows[idx][3])])
fills=[]
for i,word in [(1,'market'),(7,'Asia'),(9,'ships'),(16,'towns'),(19,'labor'),(21,'land'),(25,'more'),(31,'trade')]:
 s=rows[i][3];fills.append(dict(id=f'fill-{i}',s=re.sub(r'\b'+word+r'\b','____',s,count=1),a=[word],src='book',pg=rows[i][1]))
# Proofread fixes (coordinator, 2026-11-15): "land" also fit fill-9 ("crawled onto land"); several nouns fit "more cities and more ____".
fills[5]=dict(id='fill-21',s='Over time, serfs were able to buy their own land as well as their ____.',a=['freedom'],src='book',pg=158)
fills[7]=dict(id='fill-31',s='Some traders began to look for more ways to ____ with people outside of Europe.',a=['trade'],src='book',pg=159)
qa=[dict(id='qa-bq',core=True,q='Why do you think having a smaller population in Europe helped improve working conditions for serfs, as well as weaken the feudal system?',model='Because so many people had died, there was a labor shortage. Serfs could bargain for better working conditions. Over time, serfs were able to buy their own land and freedom. Serfdom almost entirely disappeared from western Europe within a hundred years.',modelSrc='sample',look=[dict(point='Explain the labor shortage.',pg=158),dict(point='Connect bargaining, land, and freedom.',pg=158)])]
for key,ask,model,idxs in [
('spread','What was the Black Death, and when did It occur?','The Black Death was a plague. It seems to have started in Asia in the 1320s. The worst outbreak lasted four years, between 1347 and 1350.',[7,12]),
('portion','What portion of the European population died from the Black Death?','It is estimated that about25million people, or one-third of the population, died of the plague.',[13]),
('feudalism','How did the Black Death affect feudalism?','There was a labor shortage. Serfs could bargain for better working conditions and buy land and freedom. Within a hundred years, serfdom had almost entirely disappeared from western Europe.',[19,20,21,22])]:
 qa.append(dict(id='qa-'+key,core=True,q=ask,model=model.replace('about25million','about 25 million'),modelSrc='sample',look=[dict(point='Use the Reader’s facts to explain your answer.',pg=rows[idxs[0]][1]),dict(point='Use words from the Reader.',pg=rows[idxs[-1]][1])]))
qae={'qa-bq':[[158,rows[i][3]] for i in [19,20,21,22]]}
qae.update({'qa-spread':[[rows[i][1],rows[i][3]] for i in [7,12]],'qa-portion':[[157,rows[13][3]]],'qa-feudalism':[[158,rows[i][3]] for i in [19,20,21,22]]})
panels[23]['pg']='158-159'
panels[6]['vocab']=['plague'];panels[8]['vocab']=['rodent'];panels[23]['vocab']=['labor-saving'];panels[30]['vocab']=['Renaissance']
deep=[]
for level,ask,idxs,starter,look,talk in [
('why','Why could serfs bargain for better conditions after the plague?',[19,20],'Serfs could bargain because…','Explain how a shortage of workers changed conditions.','How did this help weaken serfdom?'),
('compare','Compare the effects on villages and the effects on serfs who survived.',[15,21],'Villages… Surviving serfs…','Use a fact about villages and a fact about serfs.','How could the same event have such different effects?'),
('whatif','What might have happened if there had been enough workers after the plague?',[19,20],'If there had been enough workers, serfs might…','Maybe bargaining for better conditions would have been harder.','Explain why that might change the outcome.'),
('judge','Which change seems more helpful to rebuilding communities: better working conditions or more hospitals?',[20,25],'I think… because…','Support either choice with both facts.','What is a good reason for the other choice?')]:
 deep.append(dict(id='deep-'+level,level=level,q=ask,premises=[dict(text=rows[i][3],pg=rows[i][1]) for i in idxs],starter=starter,look=[dict(point=look,pg=rows[idxs[0]][1]),dict(point='Use the other fact too.',pg=rows[idxs[1]][1])],talk=talk))
lesson=dict(meta=dict(pages='154 to 159',standard=2),sections=dict(a='A Terrible Way to Die',b='Nowhere to Run, Nowhere to Hide',c='Disappearing Villages',d='Long-Term Effects',e='The End of the Middle Ages'),panels=panels,vocab=vocab,cards=list(vocab),matchWords=True,
 bq=dict(question=qa[0]['q'],placeholder='Think about workers, bargaining, land, and freedom.',boardTitle='How a labor shortage changed serfdom',reasons=[['Fewer workers','So many people had died that there was a labor shortage.',20],['Better conditions','Serfs could bargain for better working conditions.',21],['Land and freedom','Serfs could buy their own land and freedom.',22]],summary=qa[0]['model']),
 cause=[dict(id='cause-labor',cause='So many people had died.',effect='There was a labor shortage.',evidence=rows[19][3]),dict(id='cause-bargain',cause='There was a labor shortage.',effect='Serfs could bargain for better working conditions.',evidence=rows[19][3]+' '+rows[20][3]),dict(id='cause-hospitals',cause='Efforts to understand the horrors of the Black Death and to prevent it from happening.',effect='An interest in science and medicine.',evidence=rows[24][3])],
 mc=dict(mode='boss',title='Boss Quiz',intro='Follow the Reader’s facts and its careful words such as seems and estimated.',items=mc),tf=dict(mode='fib',title='Fact or Fib?',intro='Check each claim against the Reader.',items=tf),fill=dict(title='Words from the Reader',intro='Complete each sentence with a short word.',banks=[dict(id='words',title='Choose a word',items=fills)]),qa=dict(title='Talk it through',intro='The Teacher Guide’s Big Question, answered from the Reader.',items=qa),deep=deep,badge=dict(name='Changing Europe Explorer'))
keys=dict(source='CKHG Medieval Europe Teacher Guide Unit Assessment Q25 printed194/PDF200; official answer a printed214/PDF220. Native extract.py CKHG extraction. No activity page.',answers={'mc-unit-q25':0},vocab=list(vocab),bqPoints=3,officialTimelineCards=[dict(text='Between 1347 and 1351, the plague, or Black Death, may have killed half the population of Europe.',displayed=False,reason='Reader instead says worst outbreak 1347–1350 and estimates about25million or one-third. Reader is law.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n');(W/'scenes.tsv').write_text('\n'.join(scenes)+'\n');(W/'keys.json').write_text(json.dumps(keys,indent=2)+'\n');(W/'qa-evidence.json').write_text(json.dumps(qae,indent=2)+'\n');raw=(W/'sr.txt').read_text();starts=[(154,'Chapter 21'),(155,'155\nPeople in the markets'),(156,'156\nBefore much time'),(157,'157\nDisappearing Villages'),(158,'158\nLong-Term Effects'),(159,'159\ndevices.')]
for pg,start in starts: raw=raw.replace(start,f'[p. {pg}]\n'+start,1)
(W/'read.txt').write_text(raw)
(W/'source-notes.md').write_text('''# Ch21 source decisions
- Reader printed154–159, native heading-trimmed sr.txt copied to read.txt.
- Reader worst outbreak1347–1350 and estimated25million/one-third take precedence over Teacher Guide timeline1347–1351/possibly half. Official timeline retained unscored in keys.json; no conflicting timeline shown.
- No activity page. Official Q25 retains wording, options and key a. Other items are Reader practice.
- Rumors in the imagined marketplace are not taught as the origin. Preserve seems and thought for Asia/fleas; estimated/about for losses. Illustrated illness uses living resting patients and care; no symptoms, bodies, self-harm or killing are shown.
- No map: illustrations do not encode geographic routes. Reader text supplies the places. Cannon sentence is omitted from illustrations because unit art bans gunpowder; book covers it in original reading.
''')
print('Wrote',len(panels),'pictures;',len(mc),'Boss;',len(tf),'Fib; checkpoints3 per section')
