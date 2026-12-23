#!/usr/bin/env python3
"""Set source-verifiable Taittirīya svaras in v11 selected mantra cards.
Run after integrate_samuccaya_v11.py. Keep print-checked SRM unchanged.
Source: https://taittiriya.com/suktani/pavamana_suktam.html (TS 5.6.1, TB 1.4.8).
"""
from pathlib import Path
from bs4 import BeautifulSoup
from html import escape
ROOT=Path(__file__).resolve().parents[1]
page=ROOT/'sandhyavandanam'/'index.html'
source='https://taittiriya.com/suktani/pavamana_suktam.html'
# 4 TS 5.6.1 recitation units, copy source orthography, do not impose normalization of g/ꣳ symbols.
hiranya=[
'''हिर॑ण्यवर्णा॒श्शुच॑यः पाव॒का यासु॑ जा॒तः क॒श्यपो॒ यास्विन्द्रः॑ । अ॒ग्निं या गर्भ॑न्दधि॒रे विरू॑पा॒स्ता न॒ आप॒श्शग्ग् स्यो॒ना भ॑वन्तु ॥''',
'''यासा॒ग्ं॒ राजा॒ वरु॑णो॒ याति॒ मध्ये॑ सत्यानृ॒ते अ॑व॒पश्य॒ञ्जना॑नाम् । म॒धु॒श्चुत॒श्शुच॑यो॒ याः पा॑व॒कास्ता न॒ आप॒श्शग्ग् स्यो॒ना भ॑वन्तु ॥''',
'''यासा᳚न्दे॒वा दि॒वि कृ॒ण्वन्ति॑ भ॒ख्‍षं या अ॒न्तरि॑ख्‍षे बहु॒धा भव॑न्ति । याः पृ॑थि॒वीम्पय॑सो॒न्दन्ति शु॒क्रास्ता न॒ आप॒श्शग्ग् स्यो॒ना भ॑वन्तु ॥''',
'''शि॒वेन॑ मा॒ चख्‍षु॑षा पश्यतापश्शि॒वया॑ त॒नुवोप॑ स्पृशत॒ त्वच॑ओ मे । सर्वाग्॑ओ अ॒ग्नीꣳ र॑प्सु॒षदो॑ हुवे वो॒ मयि॒ वर्चो॒ बल॒मोजो॒ निध॑त्त ॥'''
]
# Seven specific selected cards used in v11, NOT the entire TB 1.4.8 passage.
pav=[
'''पव॑मान॒स्सुव॒र्जनः॑ । प॒वित्रे॑ण॒ विच॑र्​षणिः । यः पोता॒ स पु॑नातु मा ॥''',
'''यः पा॑वमा॒नीर॒द्ध्येति॑ । ऋषि॑भि॒स्सम्भृ॑त॒ग्ं॒ रसम्᳚ । सर्व॒ग्ं॒ स पू॒तम॑श्नाति । स्व॒दि॒तम्मा॑त॒रिश्व॑ना ॥''',
'''पा॒व॒मा॒नीर्यो अ॒ध्येति॑ । ऋषि॑भि॒स्सम्भृ॑त॒ग्ं॒ रसम्᳚ । तस्मै॒ सर॑स्वती दुहे । ख्‍षी॒रꣳ स॒र्पिर्मधू॑द॒कम् ॥''',
'''पा॒व॒मा॒नीस्स्व॒स्त्यय॑नीः । सु॒दुघा॒हि पय॑स्वतीः । ऋषि॑भि॒स्सम्भृ॑तो॒ रसः॑ । ब्रा॒ह्म॒णेष्व॒मृतग्॑ओ हि॒तम् ॥''',
'''पा॒व॒मा॒नीर्दि॑शन्तु नः । इ॒मं लो॒कमथो॑ अ॒मुम् । कामा॒न्‍थ्सम॑र्धयन्तु नः । दे॒वी‍र्दे॒वैस्स॒माभृ॑ताः ॥''',
'''पा॒व॒मा॒नीस्स्व॒स्त्यय॑नीः । सु॒दुघा॒हि घृ॑त॒श्चुतः॑ । ऋषि॑भि॒स्सम्भृ॑तो॒ रसः॑ । ब्रा॒ह्म॒णेष्व॒मृतग्॑ओ हि॒तम् ॥''',
'''येन॑ दे॒वाः प॒वित्रे॑ण । आ॒त्मान॑म्पु॒नते॒ सदा᳚ । तेन॑ स॒हस्र॑धारेण । पा॒व॒मा॒न्यः पु॑नन्तु मा ॥'''
]
html=page.read_text(encoding='utf8')
soup=BeautifulSoup(html,'html.parser')
section=soup.select_one('#punarmarjanaComparison')
assert section is not None,'v11 comparison panel not found'
groups=section.select('.recite-group')
assert len(groups)==2
for group, verses, reference in zip(groups,[hiranya,pav],['तैत्तिरीयसंहिता ५.६.१','तैत्तिरीयब्राह्मणम् १.४.८']):
 cards=group.select('.mantra')
 assert len(cards)==len(verses),(len(cards),len(verses))
 for i,(card,verse) in enumerate(zip(cards,verses),1):
  card['class']=[x for x in card['class'] if x!='not-yet-accented'] + ['svara-witness']
  card.select_one('.eyebrow').string=f'स्वरितः स्रोतपाठः · {reference} · {i}/{len(verses)}'
  card.select_one('p.sanskrit').string=verse
  assert '॑' in verse or '॒' in verse
 note=group.select_one('p.quiet')
 assert note is not None
 note.clear();note.append(f'{reference} · Accents transcribed from taittiriya.com. This is a selected set, not the full Pāvamānī anuvāka. Preserve the source-specific unusual glyphs and confirm against recitation tradition. ')
 a=soup.new_tag('a',href=source,target='_blank',rel='noopener');a.string='स्वरयुक्तः स्रोतपाठः';note.append(a)
# correct inherited v11 disclaimer in this comparison panel only
for para in section.select('p.quiet'):
 if 'Unaccented witness text' in para.get_text():para.string='The following mantra cards retain Vedic accent signs from the source. The selected Pāvamānī cards are not the complete anuvāka.'
 if 'Individual commentary attribution and accented text await' in para.get_text():
  para.string='Individual commentary attribution and printed-edition collation remain pending. The displayed chanting accents are sourced to taittiriya.com.'
# repair previous amber style label and emit precise source note
style=soup.new_tag('style');style.string='''
/* v12 sourced accents, improved reading on phones and in print */
#punarmarjanaComparison .svara-witness{border-left:4px solid #537263!important;background:#fafdf9!important}
#punarmarjanaComparison .svara-witness .sanskrit{font-size:clamp(1.3rem,3.7vw,1.95rem);line-height:2.3;white-space:normal;overflow-wrap:anywhere;word-break:normal}
@media print{#punarmarjanaComparison .svara-witness .sanskrit{font-size:17pt;line-height:2.25}}
'''
(soup.head or soup).append(style)
page.write_text(str(soup),encoding='utf8')
print('Accented',len(hiranya),'Hiraṇyavarṇā and',len(pav),'selected Pāvamānī mantra cards')
