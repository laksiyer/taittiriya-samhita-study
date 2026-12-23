from pathlib import Path
from bs4 import BeautifulSoup as BS
page=Path(__file__).resolve().parents[1]/'sandhyavandanam/index.html'
s=BS(page.read_text(encoding='utf8'),'html.parser')
def el(x):return BS(x,'html.parser').find()
s.head.append(el('<link rel="stylesheet" href="art/folio.css"/>'))
rays=''.join(f'<path transform="rotate({i*7.5} 70 52)" d="M70 23V{5 if i%2==0 else 14}"/>' for i in range(-11,12))
sun=f'<svg viewBox="0 0 140 68" width="114" aria-hidden="true" stroke="#ac5029" stroke-width="1.9" stroke-linecap="round">{rays}<path fill="#d86332" d="M47 52a23 23 0 0 1 46 0Z"/><path d="M5 52H135M28 58H112M50 64H90"/></svg>'
s.header.replace_with(el(f'<header>{sun}<h1>सन्ध्यावन्दनम्</h1><p>श्रीगोपीनाथदीक्षितविरचिता संस्काररत्नमाला</p><div>तैत्तिरीयशाखा</div></header>'))
s.select_one('.notice').replace_with(el('<details class="edition"><summary>सम्पादकीयम् · Editorial note</summary><p>The editor checked the Sanskrit against the printed Saṃskāraratnamālā. Sulabhapāṭha adds space at punctuation for reading. The expanded recitations draw on the witnesses linked alongside them. Please check accents and local practice with your teacher.</p></details>'))
meta=el('<div class="meta"></div>')
s.nav.insert_after(meta)
for k in ['#gratitude','.edition','.recite-toolbar']:meta.append(s.select_one(k).extract())
meta.summary['style']=''
s.select_one('#source h2').string='संस्काररत्नमाला · सन्ध्योपासनप्रकरणम्'
s.select_one('#prayoga h2').string='सन्ध्यावन्दनप्रयोगः'
a=s.select_one('#prayoga h2')
group=el('<div class="choices"></div>')
a.insert_before(group)
group.insert_before(a.extract())
for k in ['#time','#prayogaView']:group.append(s.select_one(k).parent.extract())
p=s.select_one('#prayoga > p')
p.replace_with(el('<details><summary>प्रयोगपरिचयः · Reading guide</summary><p>Gopīnātha gives the fullest instructions at noon. The morning and evening procedures expand his cross-references so each can be read on its own. Use the comparison view for textual notes. Open English explanations individually as needed.</p></details>'))
s.select_one('#printPrayoga').string='Print / Save PDF'
page.write_text(str(s),encoding='utf8')
