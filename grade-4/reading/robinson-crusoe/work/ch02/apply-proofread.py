from pathlib import Path
import re
U=Path(__file__).resolve().parents[2]
p=U/'work/ch01/build_data.py';s=p.read_text()
s=s.replace("(14,'He asked his parents before leaving Hull.',False)","(14,'Crusoe left after asking his parents.',False)")
s=s.replace('People hurry along the shore to help. The men reach land and walk to Yarmouth, where they are treated kindly.','Crusoe is <b>safe on land</b> after the rescue.')
s=s.replace('V={};vdata=',"tf[3][2]='Fib. Crusoe leaves without asking his parents or even sending word. (p. 5).'\nV={};vdata=")
a=s.index("fill=dict(title='Fill in the blanks'");b=s.index('\n',a)
s=s[:a]+'''# Small rounds prevent plausible alternatives and prevent the two middle-way sentences revealing each other.
def bank(id,title,items,extra,src='book'):
 return dict(id=id,title=title,note=('Find the missing word in these book sentences.' if src=='book' else 'Choose the word that completes each Teacher’s Guide sentence.'),extra=extra,items=items)
fb={x['id']:x for x in fillitems};ft={x['id']:x for x in modern}
fill=dict(title='Fill in the blanks',intro='Work through these short word-bank rounds. Each round has its own choices.',banks=[
 bank('book-reflection','From worry to thought',[fb['fill-l1e3-1'],fb['fill-l1e3-4']],['aboard']),
 bank('book-conscience','Advice and conscience',[fb['fill-l1e3-2'],fb['fill-l1e3-5']],['seasick']),
 bank('book-middle','The middle way',[fb['fill-l1e3-3']],['sick']),
 bank('book-promise','A promise forgotten',[fb['fill-l1e3-6']],['aboard']),
 bank('book-sailor','A sailor’s work and feelings',[fb['fill-l1e3-7'],fb['fill-l1e3-8']],['seasick']),
 bank('today-work','Work, feelings and advice',[ft['fill-l1e2-1'],ft['fill-l1e2-2'],ft['fill-l1e2-5'],ft['fill-l1e2-15']],['hold','vow'],'tg'),
 bank('today-balance','Hardship and balance',[ft['fill-l1e2-3'],ft['fill-l1e2-9']],['reflected','reproached'],'tg'),
 bank('today-habits','Careful habits',[ft['fill-l1e2-13']],['reflected','reproached'],'tg'),
 bank('today-regret','Regret after harm',[ft['fill-l1e2-14']],['reflected','reproached'],'tg'),
])'''+s[b:]
p.write_text(s)
p=U/'work/ch02/build_data.py';s=p.read_text().replace('Thank you for this food.','We thank them with signs.')
s=s.replace("('b-liberty',20,'liberty','He offered me sixty pieces of gold for Xury, but I was very reluctant to sell the poor boy’s liberty.')","('b-leopard',19,'leopard','It was a leopard, spotted and fine looking.')")
a=s.index("fill=dict(title='Fill in the blanks'");b=s.index('\n',a)
s=s[:a]+'''fb={x['id']:x for x in fillitems}
fill=dict(title='Fill in the blanks',intro='Work through these short word-bank rounds. Each round has its own choices.',banks=[
 dict(id='book-voyage',title='The voyage and the boat',note='Find the missing word in these book sentences.',extra=['corn'],items=[fb['fill-l1e3-9'],fb['fill-l1e3-10'],fb['fill-b-slave'],fb['fill-b-cabin'],fb['fill-b-south']]),
 dict(id='book-discovery',title='Learning and discovering',note='Find the missing word in these book sentences.',extra=['embarked'],items=[fb['fill-b-navigation'],fb['fill-b-leopard']]),
 dict(id='book-freedom',title='Thoughts of freedom',note='Find the missing word in this book sentence.',extra=['steered'],items=[fb['fill-b-escape']]),
 dict(id='today',title='Use the words today',note='Two sentences from the Teacher’s Guide.',extra=['cabin','south'],items=modern),
])'''+s[b:]
# Replace only the approved proofread image scenes, keeping all recurring full descriptions via existing expansion.
a=s.index("sections={'a':")
s=s[:a]+'''DRY_COAST='Dry North African Atlantic coast near Sallee: pale sandy ground, bare rocky slopes, sparse scrub and at most two date palms. No lush greenery, jungle, rainforest, tropical island, coconut palms or banana plants. '
SCENE_REVISIONS={
12: DRY_COAST+'An unoccupied BOAT floats beside a dry sandy shore. Clear low side view: one mast, little low central cabin, no people, no extra vessel or buildings.',
13: DRY_COAST+'CRUSOE alone stands beside BOAT checking provisions and exactly THREE long seventeenth-century muskets secured inside the hull beside its low central cabin. One person and one boat only.',
16: DRY_COAST+'Seen well offshore on calm open sea: CRUSOE and MOOR sit inside BOAT while XURY sits at the stern tiller. Exactly three people. The dry shore is distant, not a jungle beach.',
17: DRY_COAST+'Wide view of calm water: MOOR swims steadily toward the dry sandy shore, head and shoulders above water. Far offshore behind him BOAT contains only CRUSOE and XURY, tiny seated figures. Exactly three people total; no weapon aimed, no struggle or harm.',
18: DRY_COAST+'CRUSOE and XURY sit facing each other inside BOAT well offshore on calm sea, speaking peacefully; Xury alert and dignified. Exactly two people. Dry shoreline distant; no threatened or injured person.',
23: 'Wide African beach seen from the water: BOAT stays clearly OFFSHORE with a wide visible stretch of sea between its hull and the beach. CRUSOE and XURY remain seated inside it; Crusoe gestures toward his mouth to ask for food. SHORE_PEOPLE stand well up the beach at a distance, not at the waterline. Exactly five people total, no contact, no extra boats or weapons.',
27: 'A clean rolled leopard skin and corn lie unattended on dry sand in the foreground. SHORE_PEOPLE have stepped far back inland and are small distant figures. BOAT floats in shallow water clearly separated from shore; CRUSOE and XURY remain physically INSIDE it looking toward the skin. Exactly five people total. Nobody hands anything directly to anybody; no one from the boat stands ashore. No carcass, blood, raw meat or harm.',
}
for pn,scene in SCENE_REVISIONS.items():rows[pn-1]['scene']=scene
'''+s[a:]
p.write_text(s)
