#!/usr/bin/env python3
"""Integrate source-aware punarmarjana study panel in generated site, keeping base transcription unchanged."""
from pathlib import Path
from bs4 import BeautifulSoup
from html import escape
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'sandhyavandanam'/'index.html'
s=p.read_text(encoding='utf8')
if 'id="prayogaView"' in s: raise SystemExit('Already patched')
SRC_S='https://vishvasa.github.io/purANam/prakIrNam_kAvyam/padyam/stotrANi/sandhyAbhAShyasamuchchayaH/'
SRC_TS='https://yajurveda.sanatana.in/ts/anuvaka/5/6/1/'
SRC_TB='https://taittiriya.com/brahmana/ashtaka_1_prapathaka_4'
# Transcribed from the Samuccaya's readily readable contiguous verses. Accentless by editorial policy pending collation.
hiranya=[
'हिरण्यवर्णाः शुचयः पावका यासु जातः कश्यपो यास्विन्द्रः । अग्निं या गर्भं दधिरे विरूपास्ता न आपः शं स्योना भवन्तु ॥',
'यासां राजा वरुणो याति मध्ये सत्यानृते अवपश्यञ्जनानाम् । मधुश्चुतः शुचयो याः पावकास्ता न आपः शं स्योना भवन्तु ॥',
'यासां देवा दिवि कृण्वन्ति भक्षं या अन्तरिक्षे बहुधा भवन्ति । याः पृथिवीं पयसोन्दन्ति शुक्रास्ता न आपः शं स्योना भवन्तु ॥',
'शिवेन मा चक्षुषा पश्यतापः शिवया तनुवोपस्पृशत त्वचं मे । सर्वानग्नीनप्सुषदो हुवे वो मयि वर्चो बलमोजो निधत्त ॥'
]
pav=[
'पवमानः सुवर्जनः । पवित्रेण विचर्षणिः । यः पोता स पुनातु मा ॥',
'यः पावमानीरध्येति । ऋषिभिः संभृतं रसम् । सर्वं स पूतमश्नाति । स्वदितं मातरिश्वना ॥',
'पावमानीर्यो अध्येति । ऋषिभिः संभृतं रसम् । तस्मै सरस्वती दुहे । क्षीरं सर्पिर्मधूदकम् ॥',
'पावमानीः स्वस्त्ययनीः । सुदुघा हि पयस्वतीः । ऋषिभिः संभृतो रसः । ब्राह्मणेष्वमृतं हितम् ॥',
'पावमानीर्दिशन्तु नः । इमं लोकमथो अमुम् । कामान्समर्धयन्तु नः । देवीर्देवैः समाभृताः ॥',
'पावमानीः स्वस्त्ययनीः । सुदुघा हि घृतश्चुतः । ऋषिभिः संभृतो रसः । ब्राह्मणेष्वमृतं हितम् ॥',
'येन देवाः पवित्रेण । आत्मानं पुनते सदा । तेन सहस्रधारेण । पावमान्यः पुनन्तु मा ॥'
]
def render_cards(items,title,reference,url):
 return '<div class="recite-group"><h4 class="sanskrit">'+title+'</h4>'+''.join(f'<div class="mantra ritual-mantra vedic not-yet-accented"><span class="eyebrow">अस्वरितः कार्यपाठः · स्वरपरीक्षणमवशिष्टम् · {n}/{len(items)}</span><p class="sanskrit">{escape(v)}</p></div>' for n,v in enumerate(items,1)) + f'<p class="quiet">{reference} · <a href="{url}" target="_blank" rel="noopener">मूलप्रमाणम्</a>. Unaccented working transcription; selection may not be the entire prescribed anuvāka. Svara and sequence still require collation.</p></div>'
insert='''<div class="card compare-panel" id="punarmarjanaComparison"><h3 class="sanskrit">पुनर्मार्जनम् · प्रमाणसमन्वयः</h3>
<p class="sanskrit compare-lead">अत्र हिरण्यवर्णामन्त्रचतुष्टयं पवमानानुवाकश्च गोपीनाथदीक्षितेन निर्दिष्टौ । मन्त्रपाठविस्तारः सन्ध्याभाष्यसमुच्चयादिभ्यः पृथक् सङ्गृहीतः ।</p>
<div class="source-note"><span class="eyebrow">संस्काररत्नमाला · मुख्यप्रमाणम्</span><p class="sanskrit">हिरण्यवर्णा इति मन्त्रचतुष्टयस्याग्निरापस्त्रिष्टुप् । पवमानानुवाकमन्त्राणां प्रजापतिर्ऋषिः ... सर्वेषां मार्जने विनियोगः ।</p><p class="sanskrit">ओमिति प्रणवान्ते मार्जयित्वा व्याहृत्यन्ते द्वितीयं मार्जनं कृत्वा गायत्र्यन्ते तृतीयमवशिष्टमन्त्रान्ते चतुर्थमिति मार्जयेत् । प्रतिमन्त्रं मार्जनमिति केचित् ।</p><p class="quiet">The ellipsis in this panel abbreviates a source *quotation for comparison only*. The full unchanged paragraph is shown immediately above in the original prayoga text and in मूलपाठः.</p></div>
<div class="expanded-recitation"><p class="quiet">प्रयोगे उपयोगार्थं मन्त्रपाठाः अधः प्रदर्शिताः । Unaccented witness text is clearly distinguished from fully collated Vedic chanting text.</p>'''+render_cards(hiranya,'हिरण्यवर्णाः · चत्वारो मन्त्राः','तैत्तिरीयसंहिता ५.६.१; सन्ध्याभाष्यसमुच्चयः',SRC_TS)+render_cards(pav,'पावमानीमन्त्राः · चयनितः कार्यपाठः','तैत्तिरीयब्राह्मणम् १.४.८; सन्ध्याभाष्यसमुच्चयः',SRC_S)+'''</div>
<details class="comparative-notes" open><summary class="sanskrit">सन्ध्याभाष्यसमुच्चयः · प्रमाणभेदः तथा व्याख्या</summary>
<p class="sanskrit">हिरण्यवर्णाः इत्यत्र आपां शुद्धत्वं पावकत्वं च प्रतिपाद्यते । पावमानीभिः शुद्धिः प्रार्थ्यते ।</p>
<p>Gopīnātha establishes ritual inclusion, ṛṣi/devatā/metre, and the alternative sprinkling distributions. The <em>Sandhyābhāṣyasamuccaya</em> provides the accompanying mantra texts and traditional Sanskrit interpretations, but this does not create an additional, separate mandatory mārjana rite. The commentary discusses the auspicious, purifying waters and the benefits attributed to the Pāvamānī verses.</p>
<p>Sources: <a href="'''+SRC_S+'''" target="_blank" rel="noopener">Sandhyābhāṣyasamuccaya, Vāsuki transcription</a>; <a href="'''+SRC_TB+'''" target="_blank" rel="noopener">Taittirīya Brāhmaṇa 1.4</a>; <a href="'''+SRC_TS+'''" target="_blank" rel="noopener">Taittirīya Saṃhitā 5.6.1</a>. Individual commentary attribution and accented text await print/source collation.</p></details>
<details class="en-translation"><summary>English · Ritual meaning and the two alternatives</summary><p>The fuller purification (punarmārjana) includes the Hiraṇyavarṇā four-mantra group and Pāvamānī passages. The four Hiraṇyavarṇā verses appeal to the purifying, auspicious waters. The Pāvamānī passages extol purification and invoke the power of sacred recitation. Gopīnātha describes one pattern of sprinkling at set group-endings and reports another opinion favoring sprinkling at each mantra. They are alternatives, not cumulative demands.</p></details>
</div>'''
# The site script itself is assembled from string expressions, so surgically add a generated HTML fragment to the builder directly after rendering the main noon punarmarjana card. 
# Rebuildable insertion: target only the block for midday step named पुनर्मार्जनम्, before its English translation details.
needle="        htmlparts.append('<details class=\"en-translation\"><summary>English translation &amp; explanation</summary><p>'+html.escape(translation)+'</p></details></div>')"
builder=ROOT/'tools'/'build_sandhya.py'
b=builder.read_text(encoding='utf8')
marker='        if t=="noon" and name=="पुनर्मार्जनम्":\n            htmlparts.append(MARJANA_COMPARISON_HTML)\n'
if marker not in b:
 b=b.replace(needle,marker+needle,1)
 # Insert constant as triple-quoted using Python repr to prevent delimiter trouble
 pos=b.index('# Direct escaped paragraphs, identical Unicode to source.')
 b=b[:pos]+'MARJANA_COMPARISON_HTML='+repr(insert)+'\n\n'+b[pos:]
 builder.write_text(b,encoding='utf8')
# To integrate mode toolbar, source-based descriptions, and stylistic behavior as a postbuild patch.
# This function is executed after build_portal.py has generated and print-enhanced the full page.
s=s.replace('<section id="prayoga" class="panel">','''<section id="prayoga" class="panel"><div class="card view-mode-toolbar"><label for="prayogaView" class="sanskrit">प्रयोगपाठस्य विस्तारः</label><select id="prayogaView" aria-label="Choose ritual presentation"><option value="full" selected>विस्तृतप्रयोगः · Full recitation</option><option value="source">मूलग्रन्थानुसारः · Gopīnātha</option><option value="compare">तुलनात्मकाध्ययनम् · Comparison</option></select><p class="quiet" id="prayogaViewHelp">Complete recitation groups and original SRM instruction are shown. English is optional.</p></div>''',1)
style='''\n/* v11: visible provenance and recitation completeness */
.view-mode-toolbar{display:flex;flex-wrap:wrap;gap:8px 15px;align-items:center;margin:14px 0}.view-mode-toolbar label{font-size:1.08rem;font-weight:650}.view-mode-toolbar select{max-width:100%;min-height:44px;flex:1 1 240px}.view-mode-toolbar .quiet{flex-basis:100%;margin:0}
.compare-panel{border:1px solid #c7b596;margin:17px 0;padding:clamp(14px,3vw,25px);background:#fffcf4}.compare-panel h3{margin:0 0 9px;color:#274f43}.compare-panel .source-note{margin:12px 0}.compare-panel .sanskrit{line-height:1.95}.compare-panel .recite-group{border-top:1px solid #ded5c0;padding-top:10px;margin-top:19px}.compare-panel .recite-group h4{font-size:1.15rem;color:#583d2c}.compare-panel .mantra{margin:12px 0}.not-yet-accented{border-left:4px solid #a8793d!important;background:#fdf8ef!important}.compare-panel .eyebrow{white-space:normal;line-height:1.6}.comparative-notes{margin:16px 0;background:#f6f4eb;padding:12px}.comparative-notes summary{cursor:pointer;color:#274f43;font-weight:650}
html[data-prayoga-view="source"] .expanded-recitation,html[data-prayoga-view="source"] .comparative-notes,html[data-prayoga-view="full"] .comparative-notes{display:none!important}
@media print {#printSheet .compare-panel{break-before:auto;break-inside:auto!important}#printSheet .recite-group{break-inside:auto!important}#printSheet .mantra{break-inside:avoid-page!important}#printSheet .comparative-notes{display:none!important}#printSheet .view-mode-toolbar{display:none!important}#printSheet .not-yet-accented{border:1px solid #bbb!important}}
'''
s=s.replace('</style>',style+'</style>',1)
js='''\n// Source-aware alternatives, never silently combining mutually alternative ritual actions.
const pv=document.getElementById('prayogaView');
const pvHints={full:'Full documented mantra groups and original instructions. Check the amber unaccented witness label before reciting.',source:'Gopīnātha’s original directions remain visible; editorial expanded groups are hidden.',compare:'Both Gopīnātha’s instructions and the Samuccaya witness and explanation are visible.'};
function setPrayogaMode(){document.documentElement.dataset.prayogaView=pv.value;document.getElementById('prayogaViewHelp').textContent=pvHints[pv.value];}
pv.addEventListener('change',setPrayogaMode);setPrayogaMode();
'''
s=s.replace('</script></body></html>',js+'</script></body></html>',1)
p.write_text(s,encoding='utf8')
assert s.count('id="prayogaView"')==1 and 'पावमानीमन्त्राः · चयनितः' in s
print('Integrated v11 source-aware study UI:',len(s),'chars')
