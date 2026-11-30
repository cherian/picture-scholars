from pathlib import Path
import json,re
W=Path(__file__).resolve().parent; U=W.parent.parent; CH=U/'ch19-the-hundred-years-war'; CH.mkdir(exist_ok=True)
sr=(W/'sr.txt').read_text(); pages=re.split(r'(?m)^\s*(136|137 137|138|139|140|141|142|143)\s*$',sr)
# Native extraction has end-page markers. Preserve its heading trimming, including final-page text.
out=[]; current=136
for i in range(0,len(pages),2):
    text=pages[i]; out.append(f'[p. {current}]\n'+text)
    if i+1<len(pages): current=int(pages[i+1].split()[0])+1
# The full-page illustration's duplicate marker denotes p137, not p138.
(W/'read.txt').write_text('\n'.join(out))
rows=[]
def r(sec,pg,slug,quote,caption,scene): rows.append((sec,pg,slug,quote,caption,scene))
r('a',136,'two-languages','For many generations the rulers of England spoke French better than they spoke English.','English rulers spoke French better than English for many generations.','Exactly one English ruler sits listening to exactly one noble in a stone hall. No speech text.')
r('a',136,'two-loyalties','To make things even more confusing, many English nobles were required to be loyal to the king of France, too.','Many English nobles owed loyalty to the French king too.','Exactly one English noble stands respectfully before exactly one French king in a hall.')
r('a',136,'earlier-grant','Many years earlier, the French ancestors of a number of English nobles had received land from the king of France.','Their French ancestors had received land from the French king.','An earlier French king hands a rolled blank parchment to exactly one noble beside a field. No writing.')
r('a',136,'heirs-and-land','As a result of the feudal system, this meant that they and their heirs continued to owe loyalty to the French king.','Under feudalism, the heirs still owed loyalty to France’s king.','Exactly one noble and one younger adult heir stand before one French king in a stone hall.')
r('a',138,'related-families','As a result, kings and nobles around Europe were often related to one another.','Royal and noble families around Europe were often related.','Exactly two adult nobles greet each other beside a stone doorway, no family tree or diagram.')
r('a',138,'empty-throne','In the early 1300s, the king of France died. He had no sons to take his place on the throne.','The French king died without sons to succeed him.','An empty wooden throne in a quiet stone hall. No people, body, funeral, coffin or portrait.')
r('a',138,'edwards-claim','However, the king of England, Edward III, was his nephew. Edward decided to take advantage of the relationship, and he claimed the throne of France.','Edward III claimed France’s throne because he was the king’s nephew.','Exactly one King Edward III {EDWARDIII} stands beside his throne, making a thoughtful gesture.')
r('a',138,'philip-becomes-king','But nobody in France accepted his claim. Instead, Philip of Valois (val WAH), a French nobleman who was also related to the dead king, became King Philip VI of France.','France rejected Edward’s claim. Philip of Valois became Philip VI.','Exactly one King Philip VI {PHILIPVI} sits on a wooden throne. No coronation, Edward, crowd or ceremony.')
r('b',138,'long-war','It lasted 116 years to be exact.','The Hundred Years’ War lasted 116 years.','Two small separate groups of French and English soldiers march in opposite distant directions across open country, no fighting.')
r('b',138,'several-wars','It was several smaller wars fought between England and France.','The name covers several smaller wars between England and France.','Exactly three English soldiers march along an open country track, weapons lowered, no enemy or battle.')
r('b',138,'long-truces','There were truces that lasted for up to twenty-five years.','Some truces stopped the fighting for up to twenty-five years.','Exactly one English and one French soldier stand apart with lowered weapons in a calm field, no handshake or document.')
r('b',139,'rich-france','When the Hundred Years’ War began, France was the richest and most powerful kingdom in Europe. It was rich in farming and grazing lands.','France began the war rich in farming and grazing land.','French farmland with grazing cattle and cultivated fields, exactly two peaceful farmers, no battle.')
r('b',139,'smaller-england','England, though not poor, was part of a small island with a harsher climate, fewer people, and less wealth than France.','England had fewer people and less wealth than France.','Windy English pasture with sheep and exactly one shepherd beneath a cloudy sky.')
r('b',139,'sheep-and-wool','The climate of England was challenging for growing crops but good for raising sheep. The wool from these sheep made lots of money.','English sheep supplied valuable wool.','Exactly one English shepherd tends five woolly sheep in green pasture.')
r('b',139,'flanders-craft','Highly skilled craftsmen and women in Flanders turned English wool into yarn that was used to make cloth.','Skilled workers in Flanders turned English wool into yarn for cloth.','Exactly one woman and one man in a modest medieval workshop spin wool into yarn. No modern spinning equipment or writing.')
r('b',139,'home-territory','First, most of the war was fought in France, so the French were fighting on their home territory.','Most fighting happened in France, on French home territory.','Exactly three French soldiers stand watch near a French village with stone houses. No battle or damaged homes.')
r('b',139,'crossing-costs','Second, it was very expensive for the English to ship armored knights and horses across the English Channel to France.','Shipping armored knights and horses across the Channel cost England dearly.','Exactly one medieval wooden ship carries exactly two armored knights and two horses on calm water. No maps or modern rigging.')
r('b',140,'longbow','With the longbow, archers could shoot arrows farther and with greater power.','English longbows shot arrows farther and with greater power.','Exactly one English archer in mail demonstrates a tall wooden longbow aimed at an empty straw practice target. No human target or injury.')
r('c',140,'cost-in-lives','Thousands of soldiers died on each side during the Hundred Years’ War.','Thousands of soldiers died on both sides. We show the sorrow without showing death.','Exactly two living uninjured medieval soldiers sit quietly looking worried in an empty camp. No bodies, blood, graves, injury, killing or battle.')
r('c',141,'agincourt','A large, powerful French army cornered a small English army.','At Agincourt, a large French army cornered a small English army.','Distant view of two intact armies on separate sides of an open field, French formation visibly larger than English, no combat, projectiles or injuries.')
r('c',141,'unexpected-outcome','But the superior tactics and powerful longbows of the English resulted in a terrible defeat for France.','English tactics and longbows led to a French defeat.','Exactly three uninjured English archers stand with lowered longbows in a quiet field. No celebration over bodies, enemy, combat or injuries.')
r('d',141,'new-ideas','This is because as each side tries to gain an advantage, they introduce new ideas and weapons.','The search for an advantage brought new weapons and ideas.','Exactly two French craft workers examine an unlit medieval cannon on a wheeled wooden carriage in a workshop, no plans or text.')
r('d',142,'french-cannons','The French developed cannons that were very powerful, easy to move around, and accurate.','French cannons were powerful, movable, and accurate.','Exactly two French soldiers carefully move an unlit medieval cannon on a wooden wheeled carriage across an empty field. No firing or targets.')
r('d',142,'advantage','These cannons gave the French a big advantage. Finally the fighting stopped.','French cannons gave France an advantage. Finally, the fighting stopped.','A silent medieval cannon in the lower foreground, exactly two French soldiers resting unharmed nearby, empty open countryside.')
r('d',142,'french-victory','The French had won. England was forced to give up almost all the territory it had controlled in France.','France won. England lost almost all its territory in France.','Exactly two English soldiers walk away toward a wooden ship on a quiet shore, no battle, flags, map or modern objects.')
r('e',142,'weakened-france','France was terribly weakened from all the fighting on French land.','Years of war weakened France terribly.','Exactly two worried French farmers stand beside a sparse field and a simple stone farmhouse, no injury, corpse, fire or fighting.')
r('e',143,'poorer-france','All this looting and ransoming left France poorer than it had been before the war.','Looting and village ransoms left France poorer.','Exactly one worried French villager looks into an almost empty wooden grain chest beside a modest stone cottage. No attackers, weapons, burning or violence.')
r('e',143,'english-cost','The war had been very costly on the English side, too. Thousands of soldiers had died. Trade had suffered.','England also lost soldiers, money, and trade.','Exactly two worried English merchants stand at a quiet market stall with few goods. No corpses, injury or soldiers.')
r('f',143,'noble-families','The deaths of so many knights weakened many noble families.','The loss of knights weakened noble families.','Exactly one living noble woman and one living noble man sit worried in a quiet hall beside an empty chair. No body, funeral or injury.')
r('f',143,'stronger-kings','The power of the noble barons was reduced, and kings in both countries became stronger.','Barons lost power while kings in both countries grew stronger.','Exactly one king stands beside his throne while exactly one noble listens in a simple stone hall.')
r('f',143,'towns-grow','Towns and cities began to grow in size and power.','Towns and cities grew bigger and more powerful.','Medieval town street with stone shops and exactly four living peaceful townspeople trading cloth and baskets.')
r('f',143,'new-loyalty','Loyalty to feudal nobles declined, but a sense of loyalty to king and country grew.','Loyalty shifted from feudal nobles toward king and country.','Exactly three townspeople stand respectfully before one king in a town square with stone shops, no flags or modern symbols.')
r('f',143,'shared-language','During the war the rulers of England and most educated and wealthy people stopped speaking French and began speaking English. Books and documents began to be written in English. People began to feel more united around a common language and culture.','English speech and writing helped people feel more united.','Exactly two English scholars and one ruler converse around closed blank-covered books in a study. No visible writing, letters or symbols.')
SUFFIX=' Fourteenth- to fifteenth-century medieval Europe. Main action and all faces below upper quarter. Same continuous sky or room to every edge, no blank band, frame, border, inset or white margin. No gore, blood, corpses, wounded people, killing or burning people. ONLY named people appear, no extra onlookers. No town, castle, houses or bridge unless named. ABSOLUTELY NO TEXT, numbers, labels or readable writing.'
panels=[]; scenes=[]
for n,(sec,pg,slug,book,caption,scene) in enumerate(rows,1):
 slug=f'{n:02d}-{slug}'; panels.append(dict(n=n,sec=sec,pg=pg,img=slug+'.webp',alt=caption,caption=caption,book=book,bubbles=[dict(who='Guide',kind='speech',text=caption.split('. ')[0]+('.' if '. ' in caption else ''),x=5,y=3,w=90,notail=True)])); scenes.append((slug,scene+SUFFIX))
vdefs={'generation':'all the people born and living at around the same time, equal to about twenty-five years','ancestor':'a relative who lived a long time ago','truce':'an agreement to stop fighting','economy':'the way a country manages its money and resources to produce, buy, and sell goods and services','territory':'an area of land','longbow':'a large bow pulled by hand and used to shoot a long, feathered arrow','cannon':'a very large gun that fires iron balls'}
vocab={k:dict(w=k,d=v) for k,v in vdefs.items()}
qs=[(2,'Who else required loyalty from many English nobles?','The king of France',['A Roman emperor','A town apprentice','A monastery cook']),(7,'What was Edward III’s relationship to the dead French king?','His nephew',['His son','His father','His brother']),(8,'Who became king of France?','Philip VI',['Edward III','John','Henry II']),(9,'How long did the war last?','116 years',['100 years','25 years','10 years']),(11,'How long could a truce last?','Up to twenty-five years',['One day only','Two months only','A thousand years']),(15,'What did workers in Flanders make from English wool?','Yarn used to make cloth',['Iron balls','Stone walls','Leather boots']),(18,'What weapon helped English archers?','The longbow',['A cannon','A siege tower','A stone axe']),(20,'Which army was larger at Agincourt?','The French army',['The English army','Both were equally large','Neither had soldiers']),(21,'What helped the English defeat France at Agincourt?','Superior tactics and powerful longbows',['A French surrender before arrival','A fleet of ships','A lack of French soldiers']),(22,'Why did armies introduce new ideas and weapons?','To gain an advantage',['To end all trade','To grow wool','To choose a language']),(23,'What weapons did the French develop?','Powerful, movable, accurate cannons',['Wooden slings','Small crossbows','Bronze axes']),(25,'Who won the war?','The French',['The English','The Romans','The Vikings']),(26,'What happened to France during the fighting?','It was terribly weakened',['It became untouched by war','It gained endless money','It stopped farming forever']),(27,'What left France poorer?','Looting and ransoming',['Successful harvests','Peaceful markets','New sheep farms']),(28,'What suffered in England?','Trade',['A Roman road','A crusade fleet','The silk harvest']),(30,'Whose power grew as barons lost power?','Kings in both countries',['Serfs alone','Barons alone','Foreign merchants alone']),(32,'What loyalty grew as feudal loyalties declined?','Loyalty to king and country',['Loyalty to feudal nobles','Loyalty only to villages','Loyalty only to a guild']),(33,'What language did England’s rulers begin speaking?','English',['French','Latin alone','Greek'])]
mc=[]
# Three checkpoints per Reader section, remaining questions still Boss items.
seen={}
for i,(pn,q,a,wrong) in enumerate(qs):
 p=panels[pn-1]; opts=[a]+wrong; shift=i%4; opts=opts[shift:]+opts[:shift]; sec=p['sec']; seen[sec]=seen.get(sec,0)+1
 item=dict(id=f'mc-practice-{i+1}',q=q,o=opts,a=opts.index(a),why=a+f'. (p. {p["pg"]})',src='Practice',evidence=p['book'])
 if seen[sec]<=3: item['sec']=sec
 mc.append(item)
tf=[]
for n in [1,6,14,16,19,24,29,31]:
 p=panels[n-1]; stmt=p['caption']; tf.append([stmt,True,f'True. {stmt} (p. {p["pg"]})',dict(id=f'tf-{n}',evidence=p['book'])])
# Fact or Fib includes genuine false statements.
for n,stmt in [(9,'The war lasted exactly one hundred years.'),(25,'England won the war.'),(32,'Loyalty to feudal nobles grew during the war.')]:
 p=panels[n-1]; tf.append([stmt,False,f'Fib. {p["caption"]} (p. {p["pg"]})',dict(id=f'tf-fib-{n}',evidence=p['book'])])
fills=[]
for n,word in [(9,'years'),(14,'wool'),(15,'yarn'),(25,'won'),(28,'Trade')]:
 p=panels[n-1]; sentence=p['book']; fills.append(dict(id=f'fill-{n}',s=re.sub(r'\b'+word+r'\b','____',sentence,count=1),a=[word],src='book',pg=p['pg']))
deep=[]
for level,q,ns,starter,talk in [('why','Why did loyalty to king and country grow as feudal power declined?',[30,32],'Loyalty changed because…','Connect the barons’ reduced power with the stronger kings.'),('compare','Compare the advantages of France and England early in the war.',[16,17,18],'France had… England had…','Which advantage seems most useful to you? Explain.'),('whatif','What might have happened if the French had never improved their weapons?',[18,23],'Without better weapons, France might…','This is a possibility, not a fact from the Reader.'),('judge','Which change seems more lasting: stronger kings or a shared language?',[30,33],'I think… because…','Either answer can work. Give a reason for the other choice too.')]:
 deep.append(dict(id='deep-'+level,level=level,q=q,premises=[dict(text=panels[n-1]['caption'],pg=panels[n-1]['pg']) for n in ns],starter=starter,look=[dict(point=('Maybe ' if level=='whatif' else 'Use this fact: ')+panels[n-1]['caption'],pg=panels[n-1]['pg']) for n in ns],talk=talk))
lesson=dict(meta=dict(pages='136 to 143',standard=2),sections=dict(a='An Unstable Situation',b='A Misleading Name',c='Bloody Battlefields',d='The End of the War',e='Effects of the War',f='A Different World'),panels=panels,vocab=vocab,cards=list(vocab),matchWords=True,mc=dict(mode='boss',items=mc,intro='Use the Reader’s facts.'),tf=dict(mode='fib',items=tf),fill=dict(title='Words from the Reader',banks=[dict(id='reader-words',title='Choose a short word',items=fills)]),deep=deep,badge=dict(name='Changing Loyalties Explorer'),bq=dict(question='How did the decline of the feudal system change people’s loyalties?',placeholder='Think about nobles, kings, country, language and culture.',boardTitle='A changing world',reasons=[['Weaker nobles','Noble barons lost power.',29],['Stronger kings','Kings in both countries became stronger.',30],['A country together','Loyalty to king and country grew.',32]],summary='The war weakened noble families and the feudal system. Kings became stronger, towns and cities grew, and loyalty to king and country increased. English people felt more united around a shared language and culture.'),timeline=[dict(year='1453',text='The Hundred Years’ War ended. This long, costly war weakened the feudal system.')])
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n'); (W/'scenes.tsv').write_text(''.join(a+'\t'+b+'\n' for a,b in scenes)); (W/'qa-evidence.json').write_text('{}\n'); (W/'keys.json').write_text(json.dumps(dict(source='Native CKHG extract.py report: no activity page or chapter-specific multiple-choice assessment. Official Timeline Image Card: 1453. Reader-based practice only.',answers={},vocab=list(vocab),bqPoints=3,timelineYears=['1453']),indent=2)+'\n')
print(len(panels),'panels',len(mc),'Boss')
# Provenance and answer precision adjustments.
for p in panels: p['vocab']=[]
for word,n in [('generation',1),('ancestor',3),('truce',11),('economy',14),('territory',16),('longbow',18),('cannon',23)]: panels[n-1]['vocab'].append(word)
mc[2]['evidence']='Instead, Philip of Valois (val WAH), a French nobleman who was also related to the dead king, became King Philip VI of France.'
mc[7]['o']=['The French army','A Roman legion','A Viking fleet','A town guild']; mc[7]['a']=0
mc[16]['o']=['Loyalty to king and country','Loyalty only to a guild','Loyalty to a monastery','Loyalty only to villages']; mc[16]['a']=0
mc[17]['o']=['English','Greek','Arabic','Italian']; mc[17]['a']=0
mc[3]['o']=['116 years','A decade','Two centuries','One year']; mc[3]['a']=0
for item in tf:
 if item[3]['id']=='tf-19': item[0]='Thousands of soldiers died on both sides.'; item[2]='True. Thousands of soldiers died on both sides. (p. 140)'
 if item[3]['id']=='tf-fib-32': item[2]='Fib. Loyalty to feudal nobles declined, but loyalty to king and country grew. (p. 143)'
for d in deep:
 d['premises']=[dict(text=panels[n-1]['book'],pg=panels[n-1]['pg']) for n in {'why':[30,32],'compare':[16,17,18],'whatif':[18,23],'judge':[30,33]}[d['level']]]
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
# Preserve the key connecting facts without adding unsafe battle art.
for n,extra in [(8,'This conflict over the French throne triggered a war that became known as the Hundred Years’ War.'),(9,'War did not go on all the time during the 116 years from 1337 to 1453.'),(13,'However, because of these age-old family ties, England also controlled lands in the western part of France.'),(15,'England needed to control Flanders. Not surprisingly, the people of Flanders were loyal to the English.'),(18,'In fact, arrows shot from a longbow could cut through armor.'),(27,'English soldiers had held entire villages for ransom. They would capture a village, then threaten to burn it and kill everyone if people didn’t give them money.')]: panels[n-1]['book']+=' '+extra
panels[8]['caption']='The war lasted 116 years, from 1337 to 1453. Fighting did not happen all the time.'
panels[12]['caption']='England had fewer people and less wealth, but controlled lands in western France.'
panels[14]['caption']='Flanders made yarn from English wool. Its people were loyal to the English.'
panels[17]['caption']='English longbows shot farther and with greater power. Their arrows could cut through armor.'
panels[26]['caption']='English soldiers looted and demanded money from captured villages. These ransoms left France poorer.'
qa=[]; ev={}
for qid,q,ns,model in [
 ('nobles','How would you describe the nobility of France and England during this era?',[2,3,4,5],'Many English nobles had French ancestors who received land from the French king. They and their heirs continued to owe loyalty to him. Kings and nobles around Europe were often related.'),
 ('claim','What was Edward III’s basis for claiming the throne of France?',[7],'Edward III was the nephew of the French king who had died without sons. Edward used that relationship to claim the throne.'),
 ('name','Why is the Hundred Years’ War not an accurate name?',[9,10,11],'It lasted 116 years, from 1337 to 1453. It was several smaller wars, with truces that could last up to twenty-five years.'),
 ('longbow','Why was the longbow important?',[18,21],'With longbows, English archers could shoot arrows farther and with greater power. Arrows could cut through armor. Superior tactics and powerful longbows helped the English defeat the French at Agincourt.'),
 ('change','How did the Hundred Years’ War change Europe?',[25,29,30,31,32,33],'France won, and England lost almost all its territory in France. Noble families weakened and kings grew stronger. Towns and cities grew, loyalty to feudal nobles declined, and loyalty to king and country grew. In England, people felt more united around a common language and culture.')]:
 id='qa-'+qid; qa.append(dict(id=id,core=True,q=q,model=model,modelSrc='sample',look=[dict(point='Use a fact from the Reader.',pg=panels[n-1]['pg']) for n in ns[:2]])); ev[id]=[[panels[n-1]['pg'],panels[n-1]['book']] for n in ns]
lesson['qa']=dict(title='Talk it through',intro='Teacher Guide questions with Reader-based sample answers.',items=qa)
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n'); (W/'qa-evidence.json').write_text(json.dumps(ev,ensure_ascii=False,indent=2)+'\n')
(W/'source-notes.md').write_text('''# Ch19 source notes
Native extract.py CKHG Teacher Guide extraction only. Reader pp136–143 is law. No activity page or scored chapter multiple-choice key exists; vocabulary matching Q32 is not presented as a four-choice official item. Timeline 1453 is officially keyed. TG longbow model adds easy operation and comparative firing time; Reader does not state these, so sample answer keeps only Reader facts. Reader Flanders geography and loyalty wording retained without importing modern geographic corrections. No AI maps. Battle art depicts only living unharmed people, quiet equipment and noncombat scenes; the prose retains the Reader’s losses and ransom threats without depicting them.
''')
# End-page number 136 occurs before its sidebar; following numbered lines open the next page.
read=sr.replace('\n136\n','\n',1).replace('\n137 137\n','\n[p. 137]\n')
for pg in range(138,144): read=re.sub(r'(?m)^'+str(pg)+r'$',f'[p. {pg}]',read)
(W/'read.txt').write_text('[p. 136]\n'+read)
qa[1]['look']=[dict(point='Name the family relationship.',pg=138),dict(point='Explain what Edward claimed.',pg=138)]
qa[-1]['core']=False
# Two nonadjacent excerpts must remain separate evidence entries.
ev['qa-name']=[[138,'It lasted 116 years to be exact.'],[138,'War did not go on all the time during the 116 years from 1337 to 1453.'],[138,panels[9]['book']],[138,panels[10]['book']]]
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n'); (W/'qa-evidence.json').write_text(json.dumps(ev,ensure_ascii=False,indent=2)+'\n')
for item,points in zip(qa,[['Explain where many English nobles’ ancestors came from.','Explain why heirs owed loyalty to France’s king.'],['Name the family relationship.','Explain what Edward claimed.'],['Give the actual length of the war.','Explain the smaller wars and long truces.'],['Describe the longbow’s range and power.','Explain its effect against armor and at Agincourt.'],['Describe England’s loss of territory.','Explain the changes in noble power and loyalty.']]):
 for look,point in zip(item['look'],points): look['point']=point
panels[18]['caption']='Thousands of soldiers died on both sides during the long war.'; panels[18]['alt']=panels[18]['caption']
deep[2]['look']=[dict(point='Maybe the English longbow advantage would have lasted longer.',pg=140),dict(point='Maybe France would have found another way to gain an advantage.',pg=142)]
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
qa[0]['look'][1]['point']='Explain why heirs continued to owe loyalty to France’s king.'
qa[2]['look'][0]['point']='Give the length of the war.'
qa[3]['look'][0]['point']='Describe how far and with what power arrows could shoot.'
qa[4]['look'][0]['point']='Describe what territory England gave up.'
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
panels[4]['book']='Here was another complicated part of feudalism: these nobles and monarchs could marry only other monarchs and high-ranking nobles. '+panels[4]['book']
panels[4]['caption']='Monarchs and high-ranking nobles married within those groups. Europe’s royal and noble families were often related.'
panels[15]['book']+=' Finally, in most battles, the French had many more knights than the English.'
panels[15]['caption']='France fought on home territory and usually had many more knights than England.'
panels[14]['caption']='England needed Flanders for its wool trade. Flanders made yarn from English wool, and its people were loyal to England.'
for p in panels:
 if p['n'] in [5,15,16]: p['alt']=p['caption']
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
for i,(slug,scene) in enumerate(scenes):
 if slug.startswith(('22-','23-','24-')):
  scenes[i]=(slug,scene+' HISTORICAL EXCEPTION required by this chapter: include the explicitly named French medieval cannon, which the Reader says was developed around 1400. Override the generic no-guns/no-gunpowder style ban ONLY for this unlit medieval cannon. No modern firearms, ammunition cartridges or firing.')
(W/'scenes.tsv').write_text(''.join(a+'\t'+b+'\n' for a,b in scenes))
qa[3]['look']=[dict(point='Describe how far and with what power arrows could shoot.',pg=140),dict(point='Explain how arrows could cut through armor.',pg=140),dict(point='Explain how longbows helped the English at Agincourt.',pg=141)]
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
# Keep the page143 caption entirely on that printed page.
panels[26]['caption']='English soldiers held villages for ransom. Looting and ransoming left France poorer.'
panels[26]['alt']=panels[26]['caption']
(CH/'data.js').write_text('window.LESSON = '+json.dumps(lesson,ensure_ascii=False,indent=2)+';\n')
