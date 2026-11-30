from pathlib import Path
p=Path(__file__).with_name('build_data.py');s=p.read_text();s=s.replace("'The imagined child lives in Florence, Italy.'","'Imagine living in Florence, Italy.'")
s=s.replace("qae={'qa-bq':", """for key,ask,model,idxs in [
('spread','Using the map on page 158, can you describe how the Black Death got to and spread throughout Europe?','It is thought to have been carried by fleas nesting in the fur of rodents. Rodents crawled onto ships and brought infected fleas to cities in southern Europe, especially Sicily, in 1347. The next year it spread inland and around the Mediterranean.',[8,9,10]),
('portion','What portion of the European population died from the Black Death?','It is estimated that about25million people, or one-third of the population, died of the plague.',[13]),
('feudalism','How did the Black Death affect feudalism?','There was a labor shortage. Serfs could bargain for better working conditions and buy land and freedom. Within a hundred years, serfdom had almost entirely disappeared from western Europe.',[19,20,21,22])]:
 qa.append(dict(id='qa-'+key,core=True,q=ask,model=model.replace('about25million','about 25 million'),modelSrc='sample',look=[dict(point='Use the Reader’s facts to explain your answer.',pg=rows[idxs[0]][1]),dict(point='Keep the Reader’s careful wording.',pg=rows[idxs[-1]][1])]))
qae={'qa-bq':""")
s=s.replace("deep=[]", """qae.update({'qa-spread':[[rows[i][1],rows[i][3]] for i in [8,9,10]],'qa-portion':[[157,rows[13][3]]],'qa-feudalism':[[158,rows[i][3]] for i in [19,20,21,22]]})
panels[6]['vocab']=['plague'];panels[8]['vocab']=['rodent'];panels[23]['vocab']=['labor-saving'];panels[30]['vocab']=['Renaissance']
deep=[]""")
s=s.replace("(W/'read.txt').write_text((W/'sr.txt').read_text())", """raw=(W/'sr.txt').read_text();starts=[(154,'Chapter 21'),(155,'155\\nPeople in the markets'),(156,'156\\nBefore much time'),(157,'157\\nDisappearing Villages'),(158,'158\\nLong-Term Effects'),(159,'159\\ndevices.')]
for pg,start in starts: raw=raw.replace(start,f'[p. {pg}]\\n'+start,1)
(W/'read.txt').write_text(raw)""")
p.write_text(s)
