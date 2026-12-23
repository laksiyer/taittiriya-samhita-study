#!/usr/bin/env python3
"""v14: clean recitation heading; reuse midday punarmarjana under morning/evening's पूर्ववत्.
No changes to original SRM Markdown or the accented source witness. Run after v13.
"""
from pathlib import Path
from bs4 import BeautifulSoup
import copy
root=Path(__file__).resolve().parents[1]
page=root/'sandhyavandanam/index.html'
soup=BeautifulSoup(page.read_text(encoding='utf-8'),'html.parser')
comparison=soup.select_one('#punarmarjanaComparison')
assert comparison is not None
recitation=comparison.select_one('.expanded-recitation')
assert len(recitation.select('.recite-group'))==2
assert [len(g.select('.mantra')) for g in recitation.select('.recite-group')]==[4,7]
# Remove editorial-sounding recitation label and retain the genuine editorial note.
for heading in soup.select('.recite-group h4'):
    if 'पावमानीमन्त्राः · चयनितः कार्यपाठः' in heading.get_text():
        heading.string='पावमानीमन्त्राः'
# Fix provenance copy in all 3 cases; still honest that this is not a complete anuvaka.
for p in recitation.select('p.quiet'):
    if 'The following mantra cards' in p.get_text():
        p.string='हिरण्यवर्णामन्त्राणि पावमानीमन्त्राश्च स्वरचिह्नैः सह प्रदर्शिताः । पावमानीपाठस्य सम्पूर्णत्वपरीक्षणम् अवशिष्टम् ।'

def find_step(time,name):
    found=[step for step in soup.select(f'.timepanel[data-time="{time}"] .step') if (step.select_one('b.sanskrit') and step.select_one('b.sanskrit').get_text(strip=True)==name)]
    assert len(found)==1,(time,name,len(found))
    return found[0]

for time,name,orig_phrase in [
    ('morning','प्रातःप्राशनम् एवं अर्घ्यदानम्','पुनः प्रणवव्याहृतिगायत्र्याद्यैर्मार्जयित्वा'),
    ('evening','सायंसन्ध्याध्यानम् एवं उदकप्राशनम्','पुनः प्रणवव्याहृतिगायत्र्याद्यैर्मार्जयित्वा')]:
    step=find_step(time,name)
    assert orig_phrase in step.select_one('.ritual-source').get_text(),(time,'no SRM evidence')
    assert not step.select_one('.inherited-punarmarjana')
    wrap=soup.new_tag('section',attrs={'class':'inherited-punarmarjana','aria-label':'पुनर्मार्जनम्'})
    title=soup.new_tag('h3',attrs={'class':'sanskrit'})
    title.string='पुनर्मार्जनम् · पूर्ववद्विस्तारः'
    wrap.append(title)
    notice=soup.new_tag('p',attrs={'class':'sanskrit ritual-inheritance-note'})
    notice.string='अत्र «पुनः प्रणवव्याहृतिगायत्र्याद्यैर्मार्जयित्वा» इति गोपीनाथदीक्षितवचनम् । माध्याह्निकप्रयोगे निर्दिष्टं पुनर्मार्जनक्रमं पूर्ववत् अत्र प्रदर्शयामः । अयं न पृथक्कर्मविधिः ।'
    wrap.append(notice)
    div=copy.deepcopy(recitation)
    # Move the original accreditation into copy, adjust text to say inherited from midday
    for p in div.select('.rishyadi-provenance'):
        p.string='संस्काररत्नमाला, माध्याह्निकप्रयोगतः पूर्ववदनुसृतः पाठः । अत्र न पृथग् ऋष्यादिनिर्देशः ।'
    wrap.append(div)
    detail=soup.new_tag('details',attrs={'class':'en-translation'})
    summary=soup.new_tag('summary')
    summary.string='English · Why this sequence appears here'
    detail.append(summary)
    ep=soup.new_tag('p')
    ep.string='Gopīnātha’s morning and evening directions refer back to the earlier purification procedure. The fuller midday punarmārjana groups are displayed here to make the practice usable without switching sections. The seven Pāvamānī passages shown remain a collated selection, not yet verified as the entire prescribed anuvāka. Sprinkling at group endings and sprinkling with each mantra are alternatives, not cumulative procedures.'
    detail.append(ep)
    wrap.append(detail)
    # Add after the last recitation card in the compressed inherited step, not a new extra step.
    lastcard=step.select('div.mantra')[-1]
    lastcard.insert_after(wrap)

style=soup.new_tag('style')
style.string='''
/* v14: readable inherited punarmārjana, without extra artificial steps. */
.inherited-punarmarjana{margin:20px 0;padding:clamp(12px,2.5vw,22px);background:#f9f7f0;border:1px solid #e1d6c4;border-radius:14px;}
.inherited-punarmarjana>h3{margin:0 0 10px;color:#35584b;font-size:clamp(1.15rem,3vw,1.4rem)}
.ritual-inheritance-note{font-size:clamp(.97rem,2.4vw,1.12rem);line-height:1.95;margin:0 0 14px}
.inherited-punarmarjana .svara-witness .sanskrit{font-size:clamp(1.35rem,4vw,2rem);line-height:2.4;white-space:normal;overflow-wrap:anywhere;}
@media print{.inherited-punarmarjana{background:#fff;border:none;padding:0}.inherited-punarmarjana .svara-witness .sanskrit{font-size:17pt;line-height:2.1}.inherited-punarmarjana .en-translation:not([open]){display:none}}
'''
soup.head.append(style)
page.write_text(str(soup),encoding='utf-8')
# Validate three independent and correctly placed groups
out=BeautifulSoup(page.read_text(encoding='utf-8'),'html.parser')
assert len(out.select('.inherited-punarmarjana'))==2
for time in ['morning','noon','evening']:
    groups=out.select(f'.timepanel[data-time="{time}"] .expanded-recitation .recite-group')
    assert [len(g.select('.mantra')) for g in groups]==[4,7],(time,[len(g.select('.mantra')) for g in groups])
    assert groups[1].select_one('h4').get_text(strip=True)=='पावमानीमन्त्राः'
    assert len(groups[0].select('.rishyadi-recitation'))==1
    assert len(groups[1].select('.rishyadi-recitation'))==1
    assert all(('॒' in c.get_text() or '॑' in c.get_text()) for g in groups for c in g.select('.mantra'))
assert 'पावमानीमन्त्राः · चयनितः कार्यपाठः' not in out.get_text()
print('v14: all three times have 4+7 accented recitation cards, Sanskrit ṛṣyādi and clean heading; original source unchanged.')
