from pathlib import Path
p=Path(__file__).with_name('build_data.py');s=p.read_text().replace('Keep the Reader’s careful wording.','Use words from the Reader.')
marker="vocab={k:dict"
insert='''captions=[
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
'''
s=s.replace(marker,insert+marker)
# Precise question copied across a printed line break from the Guide.
s=s.replace("'Using the map on page 158, can you describe how the Black Death got to and spread throughout Europe?'", "'Using the map on page 158, can you describe how the Black Death got to and spread throughout Europe?'")
p.write_text(s)
