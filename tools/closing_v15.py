"""Expand cross-references without changing the print-checked transcription."""
from pathlib import Path
from bs4 import BeautifulSoup as BS
root=Path(__file__).resolve().parents[1]/'sandhyavandanam'
page=root/'index.html'
s=BS(page.read_text(encoding='utf8'),'html.parser')
src=(root/'sources/SRM-Sandhya-Print-Checked.md').read_text(encoding='utf8').splitlines()
def line(key): return next(x for x in src if x.startswith(key))
mnu,sam,dik=["https://sanskritdocuments.org/doc_upanishhat/mahAnArAyaNopaniShatsasvarA.html","https://vishvasa.github.io/purANam/prakIrNam_kAvyam/padyam/stotrANi/sandhyAbhAShyasamuchchayaH/","https://vishvasa.github.io/devaH/AryaH/hindukaH/classes/dik/yajuH/namaH_prAchyai/"]
pdf='https://sanskritdocuments.org/doc_veda/Sandhyavandanam.pdf#page=21'
def node(x): return BS(x,'html.parser').find()
def en(t):return f'<details class="en-translation"><summary>English</summary><p>{t}</p></details>'
def card(label,t,kind='vedic'):return f'<div class="mantra ritual-mantra {kind}"><span class="eyebrow">{label}</span><p class="sanskrit">{t}</p></div>'
def note(t):return f'<p class="sanskrit">{t}</p>'
def intro(key):
 t=line(key).split('--')[0]
 return f'<div class="rishyadi-step-note"><h5 class="recite-kicker sanskrit">ऋष्यादिस्मरणम् · विनियोगः</h5><p class="sanskrit recite-source">{t} ।</p></div><h5 class="recite-kicker sanskrit mantra-heading">मन्त्रपाठः</h5>'
def ref(url,t):return f'<a href="{url}">{t}</a>'
def add(title,body,original=''):
 n=len(p.select('.step'))+1
 orig=f'<div class="sanskrit ritual-source">{original}</div>' if original else ''
 p.append(node(f'<div class="step completion {"" if original else "expanded-recitation"}"><span class="badge">{n:02}</span> <b class="sanskrit">{title}</b>{orig}<div class="expanded-recitation">{body}</div></div>'))
s.head.append(node('''<style>
html:not([data-prayoga-view="source"]):not([data-prayoga-view="compare"]) .completion>.ritual-source{display:none}
.completion .sanskrit{overflow-wrap:anywhere}
.completion .eyebrow{letter-spacing:normal;font-size:1rem}
.completion .recite-kicker,.completion .rishyadi-step-note{break-after:avoid}
.completion .ref{font-size:1rem}
@media print{#printSheet .completion{break-inside:auto!important;page-break-inside:auto!important}}
</style>'''))
atma=intro('अन्तश्चरति भूतेष्वित्यादि')+card('१ · द्विपदा गायत्री','ॐ अन्तश्चरति॑ भूते॒षु गु॒हायां वि॑श्वमू॒र्तिषु ।')+card('२ · यजुः','त्वं यज्ञस्त्वं वषट्कारस्त्वमिन्द्रस्त्वꣳ रुद्रस्त्वं विष्णुस्त्वं ब्रह्म त्वं॑ प्रजापतिः ।<br>त्वं त॑दाप॒ आपो॒ ज्योती॒ रसो॒ऽमृतं॒ ब्रह्म॒ भूर्भुवः॒ सुव॒रोम् ॥')+ref(mnu,'महानारायणोपनिषत् ६८.२')+en('The Self moves within beings, in the secret chamber of all forms. You are the sacrifice, the vaṣaṭ call, Indra, Rudra, Viṣṇu, Brahman and Prajāpati. You are That, the waters. Waters, light, essence, immortality, Brahman, earth, midspace, heaven, Om. Gopīnātha treats the opening verse and the following yajus as two mantras within this passage.')
prayer=card('सन्ध्याप्रार्थना',line('"यां सदा')[1:]+'<br>'+line('सायं प्रातर्नमस्यन्ति सा').replace('"',''),'shloka')+en('May Sandhyā, whom all beings, moving and still, salute at dusk and dawn, protect me. Om, homage.')
directions=intro('नमः प्राच्यै दिश इत्यादिमन्त्राणां')+note('प्राचीमारभ्य तत्तद्दिशं तदधिपतिं तद्वासिदेवताश्चोपतिष्ठेत ।')
for i,(name,start) in enumerate(zip('प्राची दक्षिणा प्रतीची उदीची ऊर्ध्वा अधरा अवान्तरा'.split(),['ॐ नमः॒ प्राच्यै॑','नमो॒ दक्षि॑णायै','नमः॒ प्रती॑च्यै','नम॒ उदी॑च्यै','नम॑ ऊ॒र्ध्वायै॑','नमोऽध॑रायै','नमो॑ऽवान्त॒रायै॑'])):
 if i==6:directions+=note('अवान्तरदिशां मन्त्रं चतुर्वारं सकृद्वा पठेत् ।')
 directions+=card('१२३४५६७'[i]+' · '+name,start+' दि॒शे याश्च॑ दे॒वता॑ ए॒तस्यां॒ प्रति॑वसन्त्ये॒ताभ्य॑श्च॒ '+('नमो॒' if i<6 else 'नमः॑ ॥'))
directions+=note('प्राङ्मुखो मुनीनुपतिष्ठेत ।')+card('मुन्युपस्थानम्','नमो गङ्गायमुनयोर्मध्ये ये॑ वस॒न्ति॒ ते मे प्रसन्नात्मानश्चिरं जीवितं व॑र्धय॒न्ति॒ ।<br>नमो गङ्गायमुनयोर्मुनि॑भ्यश्च॒ नमो॒ नमो गङ्गायमुनयोर्मुनि॑भ्यश्च॒ नमः ॥')+ref(dik,'दिग्मन्त्राः · मूलम्')+' · '+ref(sam,'सन्ध्याभाष्यसमुच्चयः · चतुर्थो गुच्छः')+en('Salute each direction, its ruler and the deities dwelling there. Proceed east, south, west, north, above, below and between. Recite the last formula once or four times. The first six cards run together in continuous recitation. Face east to salute the sages dwelling between the Gaṅgā and Yamunā. May they look kindly on me and prolong my life. Homage again to those sages. The sages’ text combines the two Samuccaya passages, reading मे in place of the apparent transcription error भे.')
end=note('समष्ट्यभिवादनम् · विस्तृतः पाठः । अत्र सन्ध्यायै नम इति सकृदेव ।')+card('प्राङ्मुखः','सन्ध्यायै नमः ।','shloka')+card('दक्षिणाभिमुखः','सावित्र्यै नमः ।','shloka')+card('प्रत्यङ्मुखः','गायत्र्यै नमः ।','shloka')+card('उदङ्मुखः','सरस्वत्यै नमः ।','shloka')+card('प्रत्यङ्मुखः','सर्वेभ्यो देवताभ्यो नमः ।','shloka')+card('कामः · मन्युः','कामोऽका॑र्षीन्नमो॒ नमः ।<br>मन्युरका॑र्षीन्नमो॒ नमः ।')+ref(sam,'सन्ध्याभाष्यसमुच्चयः')+' · '+ref(pdf,'समष्ट्यभिवादनम् · यजुर्वेदसन्ध्यावन्दनम्')+en('Face east for Sandhyā, south for Sāvitrī, west for Gāyatrī, north for Sarasvatī and west for all deities. “Desire acted. Anger acted.” Repeated homage to each. The two accented formulas follow the Samuccaya. This expanded salutation follows a separate practice manual. For Gopīnātha’s shorter reading, salute Sandhyā once and continue directly to the teachers and parents.')+card('गुरुवन्दनम् · मातापितृवन्दनम्','गुरुभ्यो नमः । मातापितृभ्यां नमः ।','shloka')+note('इत्यभिवाद्य सकृदेव पूर्ववदाचम्य प्राणानायम्य विष्णुं स्मरेत् ।')+en('Homage to the teachers and to mother and father. Having saluted them, perform ācamana once as before, practise prāṇāyāma and remember Viṣṇu.')
for p in s.select('.timepanel'):
 time=p['data-time']
 steps=p.select('.step')
 if time=='morning':
  steps[-1].select_one('.mantra').insert_before(node(card('मित्रस्य · '+ref(sam,'सन्ध्याभाष्यसमुच्चयः'),'ॐ मि॒त्रस्य॑ चर्षणी॒धृतोऽवो॑ दे॒वस्य॑ सान॒सि । द्यु॒म्नं चि॒त्रश्र॑वस्तमम् ॥')))
 for t in steps[{'noon':-2,'evening':-3,'morning':len(steps)}[time]:]:t.decompose()
 if time!='noon':
  add('सन्ध्याप्रार्थना',prayer, line('"यां सदा')+' '+line('सायं प्रातर्नमस्यन्ति सा') if time=='evening' else '')
 add('आत्मोपस्थानम्',('' if time=='noon' else note('विकल्पः · माध्याह्निकात् सङ्गृहीतः पाठः । स्वपरम्परानुसारं पठेत् ।')+en('Optional here. Gopīnātha gives this passage at midday.'))+atma,line('अन्तश्चरति भूतेष्वित्यादि') if time=='noon' else '')
 add('दिग्देवतावन्दनम् · मुन्युपस्थानम्',(note('माध्याह्निके सन्ध्याभाष्यसमुच्चयानुसारं दिग्वन्दनम् ।')+en('At noon the directional salutations follow the Samuccaya’s instruction for all three times. Gopīnātha proceeds directly from worship of the Self to the closing salutations.') if time=='noon' else '')+directions+('' if time=='noon' else note('केचित्तु प्रतीच्यादिक्रमोऽत्रेत्याहुः । अत्र वा संध्याविसर्जनम् ।')+en('Some begin in the west. If Sandhyā was not dismissed earlier, she may be dismissed here.')),line('नमः प्राच्यै दिश इत्यादिमन्त्राणां') if time=='evening' else '')
 add('नमस्कारः · विष्णुस्मरणम्',end,line('ततः संध्यायै नमः') if time=='noon' else '')
page.write_text(str(s),encoding='utf8')
