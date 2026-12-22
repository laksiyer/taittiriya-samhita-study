from pathlib import Path
p=Path(__file__).with_name('build_sandhya.py')
s=p.read_text(encoding='utf-8')
# Add distinct ordinary-chant items, copied exactly from the checked Sanskrit primary source or user-provided verse.
needle='# Basic prayoga order is indexed from original end-of-chapter prose; not an invented full manual.'
addition='''# Non-Vedic recitations are editorial display cards, not Vedic svara reconstructions.
MANTRAS.extend([
 dict(key='पृथ्वि त्वया',label='पृथ्वि त्वया धृता लोका · आसनमन्त्रः',time='all',kind='shloka',source='संस्काररत्नमाला, आसनोपवेशनप्रयोगः; पूर्णपाठः पूर्वनिर्देशे',url='https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्',text='ॐ पृथ्वि त्वया धृता लोका देवि त्वं विष्णुना धृता ।\\nत्वं च धारय मां देवि पवित्रं कुरु चासनम् ॥',eng='O Earth, you support the worlds, O Goddess, and are yourself sustained by Viṣṇu. Sustain me also, O Goddess, and sanctify this seat.'),
 dict(key='यां सदा',label='यां सदा सर्वभूतानि · सन्ध्याप्रार्थना',time='evening',kind='shloka',source='संस्काररत्नमाला, सायंसन्ध्याप्रयोगः',url='https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्',text='यां सदा सर्वभूतानि स्थावराणि चराणि च ।\\nसायं प्रातर्नमस्यन्ति सा मा संध्याऽभिरक्षत्वों नमः ॥',eng='May Sandhyā, whom all beings, moving and unmoving, worship morning and evening, protect me. Oṃ, salutations.'),
 dict(key='मध्यसंध्याप्रयुक्तेन',label='जपनिवेदनम् · माध्याह्निकम्',time='noon',kind='shloka',source='संस्काररत्नमाला, माध्याह्निकप्रयोगः',url='https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्',text='मध्यसंध्याप्रयुक्तेन गायत्रीजपनेन च ।\\nअध्यष्टशतजप्येन रुद्रात्मा प्रीयतां रविः ॥',eng='May the Sun, in Rudra form, be pleased with the Gāyatrī recitation performed at midday, described here as 108 repetitions.'),
 dict(key='सायंसंध्याप्रयुक्तेन',label='जपनिवेदनम् · सायम्',time='evening',kind='shloka',source='संस्काररत्नमाला, सायंसन्ध्याप्रयोगः',url='https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्',text='सायंसंध्याप्रयुक्तेन गायत्रीजपनेन च ।\\nअध्यष्टशतजप्येन विष्ण्वात्मा प्रीयतां रविः ॥',eng='May the Sun, in Viṣṇu form, be pleased with this evening Gāyatrī recitation, described here as 108 repetitions.'),
 dict(key='प्रातःसंध्याप्रयुक्तेन',label='जपनिवेदनम् · प्रातः',time='morning',kind='shloka',source='संस्काररत्नमाला, प्रातःसन्ध्याप्रयोगः',url='https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्',text='प्रातःसंध्याप्रयुक्तेन गायत्रीजपनेन च ।\\nअध्यष्टशतजप्येन ब्रह्मात्मा प्रीयतां रविः ॥',eng='May the Sun, in Brahmā form, be pleased with the morning Gāyatrī recitation, described here as 108 repetitions.'),
])
'''
s=s.replace(needle,addition+needle)
s=s.replace("'With the vyāhṛtis and the verse beginning “pṛthvi tvayā dhṛtā lokāḥ,” take your seat, and then perform three prāṇāyāmas as previously described.',[])","'With the vyāhṛtis and the verse beginning “pṛthvi tvayā dhṛtā lokāḥ,” take your seat, and then perform three prāṇāyāmas as previously described.',['पृथ्वि त्वया'])")
s=s.replace("'Dedicate the fruit of the midday Gāyatrī japa to the Sun in Rudra form. The verse given mentions 108 recitations; do not silently alter it when following a different count.',[])","'Dedicate the fruit of the midday Gāyatrī japa to the Sun in Rudra form. The verse given mentions 108 recitations; do not silently alter it when following a different count.',['मध्यसंध्याप्रयुक्तेन'])")
s=s.replace("'Dedicate evening Gāyatrī japa to the Sun in Viṣṇu form.',[])","'Dedicate evening Gāyatrī japa to the Sun in Viṣṇu form.',['सायंसंध्याप्रयुक्तेन'])")
s=s.replace("'Dedicate the morning Gāyatrī japa to the Sun in Brahmā form.',[])","'Dedicate the morning Gāyatrī japa to the Sun in Brahmā form.',['प्रातःसंध्याप्रयुक्तेन'])")
s=s.replace("'Recite the prayer to Sandhyā revered at morning and evening by all moving and unmoving beings.',[])","'Recite the prayer to Sandhyā revered at morning and evening by all moving and unmoving beings.',['यां सदा'])")
# Add to morning and evening phases cross-reference to the midday seat mantra (not imply separate original text).
s=s.replace("'Perform the clockwise turning and the sequence through nyāsa as in the midday model, followed by Gāyatrī japa. In the invocation", "'Perform the clockwise turning and the sequence through nyāsa as in the midday model, followed by Gāyatrī japa. In the invocation")
# Specific CSS override after built-in CSS; low-distraction, contrast, measured phone typography.
css='''
/* v4 recitation-focused design. Relative sizes scale across phone widths. */
:root{--recitation-size:clamp(1.42rem,3vw,1.95rem);--verse:#805426}
body{font-size:16px} .mantra,.ritual-mantra{max-width:860px;margin:18px auto;padding:clamp(18px,3vw,30px);box-shadow:0 3px 20px rgba(55,45,36,.045);border-radius:15px;background:linear-gradient(115deg,#fffaf4,#fffefa)}
.mantra .sanskrit,.ritual-mantra .sanskrit{font-size:var(--recitation-size)!important;line-height:2.15!important;letter-spacing:.006em;white-space:pre-line;overflow-wrap:break-word;word-break:normal;color:#713342}
.mantra.shloka,.ritual-mantra.shloka{border-left:4px solid #b78743;background:linear-gradient(125deg,#fff9e9,#fffefa)}
.mantra.shloka .sanskrit,.ritual-mantra.shloka .sanskrit{color:var(--verse)}
.mantra h3{margin:5px 0 18px}.mantra .ref{border-top:1px solid #ece4d7;margin-top:16px;padding-top:12px;line-height:1.7}.ritual-source{font-size:clamp(1.07rem,2.1vw,1.26rem)!important;line-height:2.05!important}
.eyebrow{letter-spacing:.07em}.recite-toolbar{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:9px;margin:14px 0;padding:12px 16px;background:#f4f0e6;border:1px solid #ddd0b7;border-radius:12px}.recite-toolbar button{min-width:45px;min-height:43px;font-size:1rem}.recite-toolbar button:focus-visible,summary:focus-visible{outline:3px solid #a77942;outline-offset:3px}.recite-toolbar p{margin:0}
.ref a{overflow-wrap:anywhere}summary{min-height:40px;line-height:1.8}
@media(max-width:760px){header{padding:22px 16px}main{padding:10px}nav{gap:6px}nav button{min-height:44px;font-size:.87rem}.card,.sect,.step{padding:14px}.mantra,.ritual-mantra{padding:20px 14px;margin:13px 0}.mantra .sanskrit,.ritual-mantra .sanskrit{font-size:var(--recitation-size)!important;line-height:2.15!important}.mantra .ref{font-size:.86rem}.step .ritual-source{font-size:1.1rem!important}.timepanel{max-width:100%}}
'''
s=s.replace("script='''", "styles += "+repr(css)+"\nscript='''",1)
s=s.replace("const panels=[...document.querySelectorAll('section.panel')];",'''function changeMantraSize(n){const levels=['1.25rem','1.5rem','1.75rem','2rem','2.3rem'];const current=Number(document.documentElement.dataset.reciteLevel||'2');const next=Math.max(0,Math.min(4,current+n));document.documentElement.dataset.reciteLevel=next;document.documentElement.style.setProperty('--recitation-size',levels[next]);document.querySelectorAll('.recite-level').forEach(e=>e.textContent=(next+1)+'/5');}
const panels=[...document.querySelectorAll('section.panel')];''')
# insert toolbar after nav for all pages (available to readers throughout site)
needle="'</nav>'" # actual nav is in literal string split previously, use target where nav closed
s=s.replace("</button></nav>',", "</button></nav><div class=\"recite-toolbar\"><p class=\"quiet\">मन्त्राक्षरप्रमाणम् · Chant text size</p><div><button type=\"button\" onclick=\"changeMantraSize(-1)\" aria-label=\"Decrease chant text size\">A−</button> <span class=\"recite-level quiet\">3/5</span> <button type=\"button\" onclick=\"changeMantraSize(1)\" aria-label=\"Increase chant text size\">A+</button></div></div>',",1)
# Both catalog and inline recitation support shloka vs Vedic styling, and English per mantra.
s=s.replace("'<div class=\"mantra ritual-mantra\"><span class=\"eyebrow\">सम्पादकीयमन्त्रविस्तारः · External witness</span><p class=\"sanskrit\">'+clean(ms['text'])+", "'<div class=\"mantra ritual-mantra '+('shloka' if ms.get('kind')=='shloka' else 'vedic')+'\"><span class=\"eyebrow\">'+('श्लोकः · संस्काररत्नमालातः' if ms.get('kind')=='shloka' else 'सम्पादकीयमन्त्रविस्तारः · External witness')+'</span><p class=\"sanskrit\">'+clean(ms['text'])+")
s=s.replace("htmlparts.append('<div class=\"mantra\"><div class=\"eyebrow\">'", "htmlparts.append('<div class=\"mantra '+('shloka' if m.get('kind')=='shloka' else 'vedic')+'\"><div class=\"eyebrow\">'")
s=s.replace("+'</div><p class=\"ref\">'+clean(m['source'])", "+'</div>'+('<details class=\"en-translation\"><summary>English translation</summary><p>'+clean(m['eng'])+'</p></details>' if m.get('eng') else '')+'<p class=\"ref\">'+clean(m['source'])")
# audit notice: distinguish catalog covered from unresolved (do not claim all verse expansions collated)
needle="'<div class=\"warning\"><strong>Pending additional mantra collation:"
# Audit standalone panel added near mantra tab based on exact source abbreviations.
s=s.replace("'<section id=\"mantras\" class=\"panel\"><h2>मन्त्रविस्तारः · Verified editorial supplements</h2>","'<section id=\"mantras\" class=\"panel\"><h2>मन्त्रविस्तारः · Source-linked reading texts</h2>")
p.write_text(s,encoding='utf-8')
print('Patched build_sandhya.py',len(s))
