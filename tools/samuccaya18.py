from pathlib import Path
from bs4 import BeautifulSoup as BS
import json,re,html
root=Path(__file__).resolve().parents[1]/'sandhyavandanam'
page=root/'index.html'
s=BS(page.read_text(encoding='utf8'),'html.parser')
def load(name):return json.loads((root/'sources/samuccaya'/(name+'.json')).read_text(encoding='utf8'))
src,av,rv=map(load,['source','av','rv'])
def el(x):return BS(x,'html.parser').find()
def details(title,body,cl=''):
 return f'<details class="{cl}"><summary>{title}</summary>{body}</details>'
def en(t):return details('English',f'<p>{t}</p>','en-translation')
def card(ref,t):return f'<div class="mantra ritual-mantra vedic"><span class="eyebrow">{ref}</span><p class="sanskrit">{t}</p></div>'
def cite(i,label='मूलम्'):return f'<button type="button" class="readbase" onclick="readBase({i})">{label} §{i}</button>'
# Parallel readings, never overwrite the supplied witness
a=s.select_one('#atharva')
a.select_one('.av-bar span').string='सस्वरपाठः · वैदिकसम्पदा । पूर्वपाठः स्वराङ्कितो रोमनलिपिपाठश्च अधः ।'
a.select_one('.av-bar').insert_after(el(en('Accented Devanāgarī follows the Vedic Heritage Portal, Śaunaka Saṃhitā. The earlier Devanāgarī and accented Roman witnesses are preserved separately. Sandhi, wording and accent may differ. A direct conversion would need to distinguish udātta, independent svarita and the surrounding syllables. This is a study edition.')))
def put(box,keys,short=False):
 old=box.select_one('.av-verse')
 if old:
  old.wrap(el('<details class="av-old"><summary>पूर्वपाठः · देवनागरी</summary></details>'))
  old['class']=['sanskrit'];point=old.parent
 else:point=box.select_one('.av-pending')
 for key in keys:
  url,lines=av[key]
  if short and key=='19.69':lines=lines[:1]
  if key=='13.2' and not old:
   point.insert_before(el('<p>परिशिष्टे निर्दिष्टयोः प्रतीकयोः सम्भावितौ पाठौ ।</p>'))
  if key=='19.67':point.insert_before(el('<p class="variant">पाठभेदः · ८ · शतात् / शतम्</p>'))
  point.insert_before(el(f'<a class="av-ref" href="{url}">AVŚ {key} · सस्वरपाठः ↗</a>'))
  for n,t in enumerate(lines):
   if key=='13.2':point.insert_before(el('<small> · '+['१६','३५'][n]+'</small>'))
   point.insert_before(el('<p class="sanskrit av-verse">'+t+'</p>'))
 if not old:point.wrap(el('<details><summary>पाठटिप्पणी</summary></details>'))
for b,k in zip(a.select('article>section'),['19.69','1.5','19.66','19.65','13.2','7.53','20.7','19.15','19.67 19.70','19.71','19.72']):put(b,k.split(),True)
a.select('article>section')[4].h3.span.string='AVŚ 13.2.16, 13.2.35 · सम्भावितौ पाठौ'
for b,key in zip(a.select('#av-primary .av-block'),av):put(b,[key])
for p in a.select('.av-info p'):
 if 'Devanāgarī' in p.text and ('accent' in p.text or 'svara' in p.text):p.insert_before(el('<small>पूर्वसंस्करणम् · Earlier edition note</small>'))
# Source reader
sam='https://vishvasa.github.io/purANam/prakIrNam_kAvyam/padyam/stotrANi/sandhyAbhAShyasamuchchayaH/'
veda='https://github.com/VedaWebProject/vedaweb-data/blob/main/rigveda/versions/aufrecht.csv'
groups=[(3,'ग्रन्थपरिचयः'),(14,'बह्वृचः · खण्डराजदीक्षितः · दीपिका तथा प्रभा'),(354,'बह्वृचः · सन्ध्यापद्धतिभाष्यम्'),(619,'बह्वृचः · सन्ध्यामन्त्रवृत्तिः · मध्वाचार्यः'),(883,'तैत्तिरीयः · श्रीकृष्णपण्डितः · १'),(1027,'श्रीकृष्णपण्डितः · २'),(1085,'श्रीकृष्णपण्डितः · ३'),(1309,'श्रीकृष्णपण्डितः · ४'),(1519,'श्रीकृष्णपण्डितः · परिशिष्टम्'),(1569,'तैत्तिरीयः · भट्टोजिदीक्षितः'),(1619,'तैत्तिरीयः · सायणाचार्यनाम्ना निर्दिष्टम्'),(1768,'टिप्पण्यः')]
reader='<section id="sbs" class="panel school"><h2>सन्ध्याभाष्यसमुच्चयः</h2><div class="card"><p>बह्वृचभाष्याणि · तैत्तिरीयभाष्याणि</p>'+f'<a href="{sam}">विश्वासवासुकिः · ईभारतीसम्पत् · आनन्दाश्रमः ↗</a>'+en('Reading text from the Sanskrit transcription hosted by Vishvas Vasuki, citing eBhārati Sampat. The site lists a 1919 printing. Section numbers here identify digital paragraphs, not printed pages. Images and missing figures are omitted. Apparent transcription errors remain. The attribution of the final text follows its heading. Search uses exact spelling.')+'<label>ग्रन्थविभागः<select id="sbbook" onchange="readBase(+this.value,false)">'
for i,t in groups:reader+=f'<option value="{i}">{t}</option>'
reader+='</select></label><input id="sbfind" type="search" placeholder="सर्वत्र अन्वेषणम्" aria-label="सर्वत्र अन्वेषणम्" oninput="filterBase(this.value)"><output id="sbcount"></output> <button id="sbback" hidden onclick="returnBase()">पूर्वस्थानम्</button></div>'
for i,t in enumerate(src):
 if not t or i<3 or t in ['[',']','[TABLE]']:continue
 reader+=f'<p class="sanskrit sbtext" id="sb{i}" data-book="{max(j for j,_ in groups if j<=i)}"><small>§{i}</small> {html.escape(t)}</p>'
s.main.footer.insert_before(el(reader+'</section>'))
s.nav.select_one('[data-tab=prayoga]').insert_after(el('<button data-tab="sbs">भाष्यसमुच्चयः</button>'))
s.select_one('#prayoga h2').insert_after(el('<p class="schooljump">गोपीना‍थदीक्षितः · संस्काररत्नमाला　<button onclick="show(\'sbs\');document.querySelector(\'.yguide\').open=true">भट्टोजिदीक्षितस्य प्रयोगः ↗</button></p>'.replace('‍','')))
def ch(k):
 url,dev,lat=rv[k]
 return card(f'ऋग्वेदः {k} · <a href="{url}">देवनागरी ↗</a>',dev)+details('VedaWeb · '+k,f'<p class="latin">{lat}</p><a href="{veda}">Köln · Aufrecht ↗</a>')
def take(t,i):
 p=s.select(f'.timepanel[data-time={t}] .mantra p.sanskrit')[i]
 return card('तैत्तिरीयपाठः',p.decode_contents())
def noon(i):return take('noon',i)
def raw(*ids):
 t=' '.join(src[i] for i in ids).split('(तै')[0].split(' तै०')[0]
 return card('समुच्चयपाठः · परीक्षणीयः '+cite(ids[0]),re.sub(r'\s+',' ',re.sub(r'-\s*','',t)))
def step(n,h,i,sa,eng,body=''):
 return f'<div class="step"><span class="badge">{n:02}</span> <b class="sanskrit">{h}</b> {cite(i)}<div class="sanskrit">{sa}</div>'+en(eng)+body+'</div>'
def choice(k):
 return f'<label>कालः<select id="{k}time" onchange="chooseTime(\'{k}\')"><option value="m">प्रातःसन्ध्या</option><option value="n">माध्याह्निकम्</option><option value="e">सायंसन्ध्या</option></select></label>'
def vary(m,n,e):return ''.join(f'<div data-hour="{k}">{v}</div>' for k,v in zip('mne',[m,n,e]))
def refpass(i):return details('ग्रन्थपाठः '+str(i),'<p class="sanskrit">'+html.escape(src[i])+'</p>')
gay=card('गायत्री','ॐ भूर्भुवः सुवः । '+s.select_one('.timepanel .mantra p.sanskrit').text.splitlines()[1])
water=vary(take('morning',0),noon(4),take('evening',0))
# Bhaṭṭoji's seven stages. Keep divergent material in named disclosures.
def yn(t):return '<p class="sanskrit">'+t+'</p>'
def ysrc(i,*more):
 t=' '.join(src[j] for j in (i,)+more)
 t=re.split(r'\s*\(\s*(?:तै|अथर्व)',t)[0]
 t=re.sub(r'\s+',' ',re.sub(r'\s*-\s*','',t)).strip()
 t=re.sub(r'([॒॑])ः',r'ः\1',t)
 return card('समुच्चयपाठः '+cite(i),t.replace('।',' ।\n').replace('॥',' ॥\n').strip())
def ylink(path,label):return f'<a href="https://taittiriya.com/{path}" target="_blank" rel="noopener">{label} ↗</a>'
def yset(*refs):return ''.join(ysrc(*((j,) if isinstance(j,int) else j)) for j in refs)
def ytime(*texts):return vary(*(yn(t) for t in texts))
def yhead(title,txt,i):
 return '<div class="rishyadi-step-note"><h5 class="recite-kicker sanskrit">'+title+'</h5><p class="sanskrit recite-source">'+txt+' '+cite(i)+'</p></div>'
def ynames(k,second,third):
 return card('सङ्कल्पः · पदविस्तारः','मम दुरितक्षयार्थं परमेश्वरप्रीत्यर्थं '+k+'सन्ध्याङ्गत्वेन तर्पणं करिष्ये ।')+card('तर्पणम्','सन्ध्यां तर्पयामि ।\n'+second+' तर्पयामि ।\n'+third+' तर्पयामि ।\nनिमृजीं तर्पयामि ।')
ta10=ylink('aranyaka/prapathaka_10','तैत्तिरीयारण्यकम् १०')
ts34=ylink('samhita/kanda_3_prashna_4','तैत्तिरीयसंहिता ३.४.११')
ta4=ylink('aranyaka/prapathaka_4','तैत्तिरीयारण्यकम् ४.४२')
pavref=ylink('suktani/pavamana_suktam.html','पवमानसूक्तम्')
y='<div id="bhatta" class="school"><h3>तैत्तिरीयसन्ध्याप्रयोगः · भट्टोजिदीक्षितः</h3>'+choice('y')
y+=yn('भट्टोजिदीक्षितस्य क्रमः । श्रीकृष्णपण्डितस्य सायणाचार्यस्य च विशेषाः पृथग्दर्शिताः । मुद्रणात्पूर्वमभीष्टान् पाठान् उद्घाटयेत् ।')
y+=en('Bhaṭṭoji’s short commentary supplies the order. The named supplements show other Taittirīya readings. Open the ones you use before printing. The links marked मूलम् lead to the unedited Samuccaya paragraphs. Spacing and punctuation in the recitation text have been edited.')
y+=details('पाठप्रमाणानि',yn(cite(1573,'भट्टोजिदीक्षितः')+cite(1030,'श्रीकृष्णपण्डितः')+cite(1622,'सायणाचार्यः'))+yn(' · '.join([ts34,ta4,ta10,pavref,ylink('brahmana/ashtaka_2_prapathaka_6','तैत्तिरीयब्राह्मणम् २.६.६'),ylink('samhita/kanda_1_prashna_5','तैत्तिरीयसंहिता १.५.११'),ylink('samhita/kanda_2_prashna_5','तैत्तिरीयसंहिता २.५.१२')]))+en('The book attributes the last commentary to Sāyaṇa. See the qualification at §1631. Its additional morning readings are offered for comparison. Accent and sandhi variants should be checked against your own recitation.'))
prana=cite(1120)+noon(0).replace('ओꣳसुवः','ओꣳ सुवः')
ash=card('भस्मग्रहणम् · पाठान्तरम् '+cite(1637),'अग्निरिति भस्म । वायुरिति भस्म । जलमिति भस्म । स्थलमिति भस्म । व्योमेति भस्म । सर्वं ह वा इदं भस्म । मन एतानि चक्षूंषि भस्मानि ॥')+yn('<a href="https://sanskritdocuments.org/doc_upanishhat/atharvashira.html">अथर्वशिरः ↗</a> · <a href="https://www.mpssbhopal.org/pp2021/Std-9%20Pourhityam_Sanskrit%20Medium.pdf#page=18">भस्मग्रहणम् ↗</a> · भस्मानीति पाठान्तरम् ।')+refpass(1637)
ash+=card('मा नस्तोके '+cite(1640),'मा न॑स्तो॒के तन॑ये॒ मा न॒ आयु॑षि॒ मा नो॒ गोषु॒ मा नो॒ अश्वे॑षु रीरिषः ।\nवी॒रान्मा नो॑ रुद्र भामि॒तो व॑धीर्ह॒विष्म॑न्तो॒ नम॑सा विधेम ते ॥')+yn('<a href="https://sanskritdocuments.org/doc_upanishhat/mahAnArAyaNopaniShatsasvarA.html">महानारायणोपनिषत् ↗</a>')
openers=details('सायणभाष्यम् · भस्मलेपनम् · ग्रन्थपाठः परीक्षणीयः',cite(1623)+yset(1624,1626,1628,1633,1635)+ash+refpass(1631))
openers+=yhead('स्मार्ताचमनम्','ब्रह्मतीर्थेन त्रिस्तूष्णीं पिबेत् ।',1045)+details('आचमनक्रमः · श्रीकृष्णपण्डितः',cite(1030)+''.join(yn(src[j]) for j in range(1050,1057))+en('Sip three times silently. Clean the mouth, rinse the hands, sprinkle the feet and head, and touch the prescribed parts as described here. Śrīkṛṣṇa distinguishes this from ācamana with the names of Keśava.'))
openers+=yn('प्राणायामः । '+cite(1596))+prana
openers+=vary(*(card('सङ्कल्पः '+cite(i),t+' ।') for i,t in [(1573,'प्रातःसन्ध्यामुपासिष्ये'),(1249,'माध्याह्निकसन्ध्यामुपासिष्ये'),(1137,'ममोपात्तदुरितक्षयार्थमिष्टदेवताप्रीत्यर्थं सायंसन्ध्यामुपासिष्ये')]))
openers+=details('श्रीकृष्णपण्डितः · जलाभिमन्त्रणम्',cite(1137)+cite(1140)+gay+en('Consecrate the water with the three utterances and Gāyatrī.'))
openers+=yn('मार्जनम् । '+cite(1574)+cite(1575))+noon(2)
openers+=details('सायणभाष्यम् · आपो वा इदम्',cite(1657)+noon(3))
y+=step(1,'आचमनम् · सङ्कल्पः · मार्जनम्',1573,'आचम्य प्राणानायम्य सङ्कल्पं कुर्यात् ।','Sip silently, perform prāṇāyāma and state the resolve for the selected time. Sprinkle with the three water verses.',openers)
y+=step(2,'मन्त्राचमनम्',1577,'मन्त्रेण जलं पीत्वा द्विराचामेत् ।','Drink with the prayer for the selected time, then perform ācamana twice.',vary(cite(1577),cite(1578),cite(1579))+water)
dadh=card('दधिक्राव्णः '+cite(1210),'दधि॒क्राव्णो॑ अकारिषं जि॒ष्णोरश्व॑स्य वा॒जिनः॑ ।\nसु॒र॒भि नो॒ मुखा॑ कर॒त्प्रण॒ आयू॑ꣳषि तारिषत् ॥')
pav_readings=[(1669, 'पव॑मान॒स्सुव॒र्जनः॑ ।\nप॒वित्रे॑ण॒ विच॑र्\u200bषणिः ।\nयः पोता॒ स पु॑नातु मा ॥'), (1671, 'पु॒नन्तु॑ मा देवज॒नाः ।\nपु॒नन्तु॒ मन॑वो धि॒या ।\nपु॒नन्तु॒ विश्व॑ आ॒यवः॑ ॥'), (1673, 'जात॑वेदः प॒वित्र॑वत् ।\nप॒वित्रे॑ण पुनाहि मा ।\nशु॒क्रेण॑ देव॒दीद्य॑त् ।\nअग्ने॒ क्रत्वा॒ क्रतू॒ग्ं॒ रनु॑ ॥'), (1676, 'यत्ते॑ प॒वित्र॑म॒र्चिषि॑ ।\nअग्ने॒ वित॑तमन्त॒रा ।\nब्रह्म॒ तेन॑ पुनीमहे ॥'), (1678, 'उ॒भाभ्या᳚न्देवसवितः ।\nप॒वित्रे॑ण स॒वेन॑ च ।\nइ॒दम्ब्रह्म॑ पुनीमहे ॥'), (1680, 'वै॒श्व॒दे॒वी पु॑न॒ती दे॒व्यागा᳚त् ।\nयस्यै॑ ब॒ह्वीस्त॒नुवो॑ वी॒तपृ॑ष्ठाः ।\nतया॒ मद॑न्तस्सध॒माद्ये॑षु ।\nव॒यग्ग् स्या॑म॒ पत॑यो रयी॒णाम् ॥'), (1683, 'वै॒श्वा॒न॒रो र॒श्मिभि॑र्मा पुनातु ।\nवातः॑ प्रा॒णेने॑षि॒रो म॑यो॒ भूः ।\nद्यावा॑पृथि॒वी पय॑सा॒ पयो॑भिः ।\nऋ॒ताव॑री य॒ज्ञिये॑ मा पुनीताम् ॥'), (1686, 'बृ॒हद्भि॑स्सवित॒स्तृभिः॑ ।\nवर्\u200dषि॑ष्ठैर्देव॒मन्म॑भिः ।\nअग्ने॒ दख्\u200dषैः᳚ पुनाहि मा ॥'), (1688, 'येन॑ दे॒वा अपु॑नत ।\nयेनापो॑ दि॒व्यङ्कशः॑ ।\nतेन॑ दि॒व्येन॒ ब्रह्म॑णा ।\nइ॒दम्ब्रह्म॑ पुनीमहे ॥'), (1691, 'यः पा॑वमा॒नीर॒द्ध्येति॑ ।\nऋषि॑भि॒स्सम्भृ॑त॒ग्ं॒ रसम्᳚ ।\nसर्व॒ग्ं॒ स पू॒तम॑श्नाति ।\nस्व॒दि॒तम्मा॑त॒रिश्व॑ना ॥'), (1694, 'पा॒व॒मा॒नीर्यो अ॒ध्येति॑ ।\nऋषि॑भि॒स्सम्भृ॑त॒ग्ं॒ रसम्᳚ ।\nतस्मै॒ सर॑स्वती दुहे ।\nख्\u200dषी॒रꣳ स॒र्पिर्मधू॑द॒कम् ॥'), (1697, 'पा॒व॒मा॒नीस्स्व॒स्त्यय॑नीः ।\nसु॒दुघा॒हि पय॑स्वतीः ।\nऋषि॑भि॒स्सम्भृ॑तो॒ रसः॑ ।\nब्रा॒ह्म॒णेष्व॒मृतग्॑ओ हि॒तम् ॥'), (1700, 'पा॒व॒मा॒नीर्दि॑शन्तु नः ।\nइ॒मं लो॒कमथो॑ अ॒मुम् ।\nकामा॒न्\u200dथ्सम॑र्धयन्तु नः ।\nदे॒वी\u200dर्दे॒वैस्स॒माभृ॑ताः ॥'), (1703, 'पा॒व॒मा॒नीस्स्व॒स्त्यय॑नीः ।\nसु॒दुघा॒हि घृ॑त॒श्चुतः॑ ।\nऋषि॑भि॒स्सम्भृ॑तो॒ रसः॑ ।\nब्रा॒ह्म॒णेष्व॒मृतग्॑ओ हि॒तम् ॥'), (1706, 'येन॑ दे॒वाः प॒वित्रे॑ण ।\nआ॒त्मान॑म्पु॒नते॒ सदा᳚ ।\nतेन॑ स॒हस्र॑धारेण ।\nपा॒व॒मा॒न्यः पु॑नन्तु मा ॥'), (1709, 'प्रा॒जा॒प॒त्यम्प॒वित्रम्᳚ ।\nश॒तोद्या॑मꣳ हिर॒ण्मयम्᳚ ।\nतेन॑ ब्रह्म॒ विदो॑ व॒यम् ।\nपू॒तम्ब्रह्म॑ पुनीमहे ॥'), (1712, 'इन्द्र॑स्सुनी॒ती स॒हमा॑ पुनातु ।\nसोम॑स्स्व॒स्त्या व॑रुणस्स॒मीच्या᳚ ।\nय॒मो राजा᳚ प्रमृ॒णाभिः॑ पुनातु मा ।\nजा॒तवे॑दा मो॒र्जय॑न्त्या पुनातु ॥')]
pavs=details('सायणभाष्यम् · पावमानीमन्त्राः',yn(pavref+' · '+cite(1669)+cite(1712))+en('The recitation uses the accented Pavamāna text at taittiriya.com. The selection follows the commentary attributed to Sāyaṇa, through Indraḥ sunītī. Bhaṭṭoji proceeds directly to Drupadād iva.')+''.join(card('पावमान्यः '+cite(idx),t) for idx,t in pav_readings))
y+=step(3,'पुनर्मार्जनम्',1580,'दधिक्राव्ण इति । पुनरापो हि ष्ठेति तिस्रः । ततो हिरण्यवर्णा इति चतस्रः ।','Sprinkle with Dadhikrāvan. Repeat the three water verses as §1582 expressly directs, then recite the four Hiraṇyavarṇā verses.',dadh+cite(1582)+noon(2)+yn('हिरण्यवर्णाः · चतस्र ऋचः । '+cite(1583)+cite(1586))+''.join(cite(i)+noon(j).replace('त्वच॑ओ मे','त्वचं॑ मे').replace('सर्वाग्॑ओ अ॒ग्नीꣳ','सर्वाँ॑ अ॒ग्नीꣳ') for i,j in zip([1219,1224,1227,1232],range(6,10)))+pavs)
drup=card('अघमर्षणम् '+cite(1238),'द्रु॒प॒दादि॒वेन्मु॑मुचा॒नः । स्वि॒न्नः स्ना॒त्वी मला॑दिव ।\nपू॒तं प॒वित्रे॑णे॒वाज्य᳚म् । आपः॑ शुन्धन्तु॒ मैन॑सः ॥')
drup+=en('May the waters cleanse me of guilt, as one slips free of wooden stocks, as bathing removes grime, and as a strainer purifies ghee. The reading āpaḥ śundhantu agrees with §1587 and Taittirīya Brāhmaṇa 2.6.6.')
drup+=details('श्रीकृष्णपण्डितः · कालातिक्रमे प्रायश्चित्तार्घ्यम्',cite(1264)+cite(1274)+card('सङ्कल्पः','मम कालातिक्रमणदोषपरिहारार्थं प्रायश्चित्तार्घ्यदानपुरःसरमर्घ्यदानं करिष्ये ।')+prana+en('Only if the proper time has passed, precede the usual offerings with the expiatory offering, using Gāyatrī with the utterances and head formula.'))
drup+=yn('अर्घ्यदानम् · श्रीकृष्णपण्डितोक्तः सङ्ख्याविशेषः । '+cite(1264)+cite(1272))
drup+=vary(yn('प्रातस्त्रीण्यर्घ्याणि ।')+gay,yn('मध्याह्ने सकृदर्घ्यम् । '+cite(1590))+noon(26),yn('सायं त्रीण्यर्घ्याणि ।')+gay)
y+=step(4,'अघमर्षणम् · अर्घ्यदानम्',1587,'अघमर्षणं कृत्वा कालानुसारमर्घ्यं दद्यात् । '+cite(1588),'After purification offer water. Śrīkṛṣṇa specifies three offerings with Gāyatrī at dawn and dusk, and one with Haṃsaḥ śuciṣat at midday.',drup)
tarpa=details('श्रीकृष्णपण्डितः · सन्ध्याङ्गतर्पणम्',yn('प्रदक्षिणानन्तरमाचम्य तर्पणं कुर्यात् । '+cite(1282)+cite(1286)+cite(1288))+vary(ynames('प्रातः','गायत्रीं','ब्राह्मीं'),ynames('माध्याह्निक','सावित्रीं','रौद्रीं'),ynames('सायं','सरस्वतीं','वैष्णवीं'))+en('After circumambulation and ācamana, offer water to each of the four deities for the selected time. The resolve is expanded from the evening model. The spelling Nimṛjī follows this transcription.'))
circ=card('प्रदक्षिणा '+cite(1259),'असावा॑दि॒त्यो ब्र॒ह्म ।')+tarpa
circ+=details('श्रीकृष्णपण्डितः · गायत्रीहृदयम्',cite(1311)+card('ओमित्येकाक्षरम् '+cite(1314),'ओमित्येकाक्ष॑रं ब्र॒ह्म । अग्निर्देवता ब्रह्म॑ इत्या॒र्षम् ।\nगायत्रं छन्दं परमात्मं॑ सरू॒पम् । सायुज्यं वि॑नियो॒गम् ॥'))
circ+=yn('गायत्र्यावाहनम् । '+cite(1593))+noon(20)+details('श्रीकृष्णपण्डितः · जुषस्व मे',ysrc(1324,1326)+en('Bhaṭṭoji explains naḥ. Śrīkṛṣṇa reads me here.'))
circ+=cite(1594)+noon(21).replace('छन्दर्हीन','छन्दर्षीन')
circ+=card('ऋष्यादिस्मरणम् · आवाहनस्य उत्तरभागः '+cite(1333)+cite(1716),'गायत्रिया गायत्री छन्दो विश्वामित्र ऋषिः सविता देवता ।\nअग्निर्मुखं ब्रह्मा शिरो विष्णुर्हृदयꣳ रुद्रः शिखा पृथिवी योनिः ।\nप्राणापानव्यानोदानसमाना सप्राणा श्वेतवर्णा साङ्ख्यायनसगोत्रा गायत्री चतुर्विꣳशत्यक्षरा त्रिपदा॑ षट्कु॒क्षिः॒ पञ्चशीर्षोपनयने वि॑नियो॒गः॒ ॥')
circ+=en('The sun is Brahman. Invoke Gāyatrī, Sāvitrī, Sarasvatī, the seers of the metres and Śrī. The continuation names Viśvāmitra as seer, Gāyatrī as metre and Savitṛ as deity, and describes the twenty-four syllables and three feet.')
circ+=yn('त्रिः प्राणायामं कुर्यात् । '+cite(1596)+cite(1597))+prana+yn('ततो गायत्रीं जपेत् । '+cite(1598))
circ+=details('आपस्तम्बीयानां जपसङ्कल्पः · श्रीकृष्णपण्डितः',cite(1391)+yn('सङ्ख्यानुसारमन्यतमः सङ्कल्पः ।')+''.join(card('जपः','ममोपात्तदुरितक्षयार्थं गायत्रीजपं '+t+' करिष्ये ।') for t in ('शतवारं','सहस्रवारं','अपरिमितवारं')))
y+=step(5,'प्रदक्षिणा · आवाहनम् · जपः',1592,'प्रदक्षिणं कृत्वा गायत्रीमावाहयेत् ।','Circumambulate, invoke Gāyatrī, perform prāṇāyāma three times and then repeat Gāyatrī.',circ+gay)
mit=card('मित्रस्य '+cite(1456)+cite(1600),'मि॒त्रस्य॑ चर्षणी॒धृतः॒ श्रवो॑ दे॒वस्य॑ सान॒सिम् ।\nस॒त्यं चि॒त्रश्र॑वस्तमम् ॥')+cite(1601)+take('morning',19)+cite(1602)+take('morning',20)
vr=card('यच्चिद्धि '+cite(1615),'यच्चि॒द्धि ते॒ विशो॑ यथा॒ प्र दे॑व वरुण व्र॒तम् ।\nमि॒नी॒मसि॒ द्यवि॑द्यवि ॥')
vr+=card('यत्किञ्च '+cite(1616),'यत्किञ्चे॒दं व॑रुण॒ दैव्ये॒ जने॑ऽभिद्रो॒हं म॑नु॒ष्या᳚श्चरा॑मसि ।\nअचि॑त्ती॒ यत्तव॒ धर्मा॑ युयोपि॒म मा न॒स्तस्मा॒देन॑सो देव रीरिषः ॥')
vr+=card('कितवासः '+cite(1617),'कि॒त॒वासो॒ यद्रि॑रि॒पुर्न दी॒वि यद्वा॑ घा स॒त्यमु॒त यन्न वि॒द्म ।\nसर्वा॒ ता वि ष्य॑ शिथि॒रेव॑ दे॒वाथा॑ ते स्याम वरुण प्रि॒यासः॑ ॥')
vr+=en('Varuṇa, whatever law we break day by day, whatever wrong we commit knowingly or unwittingly, do not harm us for it. Loosen all those bonds, so that we may be dear to you.')
morningY=yn('मैत्रोपस्थानम् ।')+mit+details('सायणभाष्यम् · प्रातरेव वारुण्यस्तिस्र ऋचः',cite(1722)+cite(1723)+cite(1724)+vr+yn('यां सदा इति मन्त्रः श्रीकृष्णपण्डितपाठेऽपि दृश्यते । सकृदेव पठनीयः ।')+'<div class="yFirstPrayer">'+ysrc(1501,1503)+'</div>'+cite(1725))
sunY=yn('माध्याह्निकम् · ऊर्ध्वबाहुः सूर्यमुपतिष्ठेत । '+cite(1605))+card('आ सत्येन '+cite(1606),'आ स॒त्येन॒ रज॑सा॒ वर्त॑मानो निवे॒शय॑न्न॒मृतं॒ मर्त्यं॑ च ।\nहि॒र॒ण्यये॑न सवि॒ता रथे॒नाऽऽदे॒वो या॑ति॒ भुव॑ना वि॒पश्य॑न् ॥')
sunY+=''.join(cite(i)+noon(j) for i,j in [(1608,23),(1609,24),(1610,25)])
sunY+=card('तच्चक्षुः '+cite(1611)+cite(1482),'तच्चक्षु॑र्दे॒वहि॑तं पु॒रस्ता᳚च्छु॒क्रमु॒च्चर॑त् ।\n'+''.join(w+' श॒रदः॑ '+('श॒तꣳ' if w=='भवा॑म' else 'श॒तम्')+'\n' for w in ['पश्ये॑म','जीवे॑म','नन्दा॑म','मोदा॑म','भवा॑म','शृ॒णवा॑म','प्रब्र॑वाम','अजी॑ताः स्याम'])+'ज्योक्च॒ सूर्यं॑ दृ॒शे ॥')
sunY+=card('य उदगात् · श्रीकृष्णपण्डितः '+cite(1484)+cite(1486),'य उद॑गान्मह॒तोऽर्णवा᳚द्वि॒भ्राज॑मानः सरि॒रस्य॒ मध्या॒त्स मा॑ वृष॒भो लो॑हिता॒क्षः सूर्यो॑ विप॒श्चिन्मन॑सा पुनातु ॥')
sunY+=en('May we see, live, rejoice, delight, thrive, hear, speak and remain undefeated for a hundred autumns. May we long behold the sun. May the radiant, wise sun rising from the great waters purify me. The ending includes sūryam from Taittirīya Āraṇyaka 4.42. Śrīkṛṣṇa supplies the following prayer.')
agniY=card('त्वं नो अग्ने '+cite(1757),'त्वं नो॑ अग्ने॒ वरु॑णस्य वि॒द्वान्दे॒वस्य॒ हेडोऽव॑ यासिसीष्ठाः ।\nयजि॑ष्ठो॒ वह्नि॑तमः॒ शोशु॑चानो॒ विश्वा॒ द्वेषा॑ꣳसि॒ प्र मु॑मुग्ध्य॒स्मत् ॥')
agniY+=card('स त्वं नो अग्ने '+cite(1760),'स त्वं नो॑ अग्नेऽव॒मो भ॑वो॒ती नेदि॑ष्ठो अ॒स्या उ॒षसो॒ व्यु॑ष्टौ ।\nअव॑ यक्ष्व नो॒ वरु॑ण॒ꣳ॒ ररा॑णो वी॒हि मृ॑डी॒कꣳ सु॒हवो॑ न एधि ॥')
agniY+=en('Agni, avert Varuṇa’s displeasure and release us from all hostility. Be close to us with protection at dawn, win Varuṇa’s favour and respond kindly to our call.')
evenY=yn('वारुणोपस्थानम् । '+cite(1612))+take('evening',18)+cite(1614)+take('evening',19)+details('सायणभाष्यम् · अग्निवरुणौ · ऋग्द्वयम्',agniY+cite(1763))+vr
morningY+=en('Mitra sustains the peoples, watches over them without blinking and protects the mortal who honours his ordinance. The first verse reads śravas and satyam here.')
sunY+=en('Savitṛ comes in his golden chariot, surveying the worlds. We rise above darkness to the highest light. The rays lift the sun into view, the eye of Mitra, Varuṇa and Agni, the self of all that moves and stands still.')
evenY=evenY.replace(take('evening',19),take('evening',19)+en('Hear my call, Varuṇa, and be gracious today. I approach you with reverence, asking that you spare our life.'))
y+=step(6,'सूर्योपस्थानम्',1599,'ततः सूर्योपस्थानं कुर्यात् ।','Address Mitra at dawn, raise the arms for the solar verses at midday, and address Varuṇa at dusk. The extra readings in the Sāyaṇa commentary are marked separately.',vary(morningY,sunY,evenY))
directions=yn('सप्त दिशः · मुनिवन्दनम् । '+cite(1488)+cite(1489))+''.join(noon(i) for i in range(31,39)).replace('नमः॑ ॥','नमो॒').replace('।नमो',' ।\nनमो')
directions+=en('Salute the deities of the east, south, west, north, above, below and the intermediate directions, then the sages between the Gaṅgā and Yamunā. Read the cards continuously.')
directions+=details('प्रयोगान्तरम् · सन्ध्यादिवन्दनम्',yn('प्रचलितः पाठः ।')+''.join(noon(i) for i in range(39,44))+en('These conventional salutations are supplied separately. Bhaṭṭoji gives only the opening of the directional sequence.'))
directions+=details('श्रीकृष्णपण्डितः · कामोऽकार्षीत् · वासुदेववन्दनम् · यां सदा',yset(1494,1495)+card('पञ्चभूतवन्दनम् · पदविस्तारः '+cite(1497),'या पृथिवी या आपो यत्तेजो यो वायुर्यदाकाशम् । तेभ्यः पञ्चभूतेभ्यो नमोऽस्तु ।')+card('वासुदेववन्दनम्','ॐ नमो भगवते वासुदेवाय ।')+'<div class="ySecondPrayer">'+ysrc(1501,1503)+'</div>'+en('Homage to desire and anger, to the five elements and to Vāsudeva. May Sandhyā, honoured morning and evening by all beings, protect me. The five-element salutation is expanded from the explanation at §1497.'))
directions+=card('गायत्रीविसर्जनम् '+cite(1604)+cite(1505),'उ॒त्तमे॑ शिख॑रे जा॒ते॒ भू॒म्यां प॑र्वत॒मूर्ध॑नि ।\nब्रा॒ह्मणे᳚भ्योऽभ्य॑नुज्ञा॒ता॒ ग॒च्छ दे॑वि य॒थासु॑खम् ॥')
directions+=en('Born on the highest peak, on the mountain summit upon earth, go at your pleasure, O goddess, with the leave of the Brāhmaṇas. Śrīkṛṣṇa marks this as the end of Sandhyā proper.')
directions+=details('पाठान्तरम् · उत्तमे शिखरे देवि · स्तुतो मया',noon(27)+en('An alternative dismissal from the existing Taittirīya collection. The main reading follows §§1505 and 1730.'))
directions+=vary(details('सायणभाष्यम् · स्तुतो मया · घृणिः सूर्यः · वषट्ते',yset(1733,1736,1739).replace('वर्ध॑न्तुत्वा सुष्टृ॒तयो॒','वर्ध॑न्तु त्वा सुष्टु॒तयो॒')+cite(1742)),'','')
directions+=details('श्रीकृष्णपण्डितः · विसर्जनानन्तरम्',cite(1507)+ysrc(1510)+card('केशववन्दनम् '+cite(1513)+cite(600),'आकाशात्पतितं तोयं यथा गच्छति सागरम् ।\nसर्वदेवनमस्कारः केशवं प्रति गच्छति ॥')+card('आशीर्वचनम् '+cite(603),'चतुःसागरपर्यन्तं गोब्राह्मणेभ्यः शुभं भवतु ।')+yn('स्वप्रवरगोत्रनामान्युक्त्वा यथासम्प्रदायमभिवादयेत् । '+cite(1515))+en('Invoke Heaven and Earth for protection. As rain reaches the ocean, homage to all the gods reaches Keśava. Wish well to cows and Brāhmaṇas everywhere. The two openings in §1513 are completed from §§600 and 603. Follow your own lineage for the personal greeting.'))
y+=step(7,'दिग्वन्दनम् · विसर्जनम्',1603,'दिशो मुनींश्च नमस्कृत्य गायत्रीं विसर्जयेत् ।','Śrīkṛṣṇa explicitly prescribes the directions at all three times. The common dismissal here follows the order Bhaṭṭoji gives after the morning verses.',directions)+'</div>'
s.select_one('#sbs h2').insert_after(el(details('तैत्तिरीयप्रयोगः · भट्टोजिदीक्षितः',y,'yguide')))
r='<section class="panel school" id="rig"><h2>बह्वृचसन्ध्याप्रयोगः</h2><p>सन्ध्यामन्त्रवृत्तिः · अध्ययनपाठः　'+cite(620)+'　'+cite(14,'मन्त्रार्थदीपिका')+'　'+cite(355,'पद्धतिभाष्यम्')+'</p>'+choice('r')
r+=en('Working sequence based on the third Bahvṛca text, attributed to Madhvācārya in the collection. It gives a detailed morning account and a shorter midday account. Shared steps at other times are editorial cross-references. The evening Varuṇa pair and four morning Mitra verses come from Khaṇḍarāja. For the non-Ṛgvedic formulas, follow your own tradition. Any Taittirīya parallels below are for comparison only.')
r+=details('पाठप्रमाणम् · VedaWeb',f'<p>Each numbered Ṛc includes the accented Roman reading from <a href="{veda}">Cologne VedaWeb, Aufrecht version</a>, modified by Dieter Gunkel and Kevin M. Ryan, CCeH. Line breaks and punctuation added. <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> applies to these excerpts. The linked Sanskrit Wikisource readings supply the Devanāgarī. The two witnesses may differ in accent, sandhi and spelling.</p>')
# The three Bahvrca witnesses differ in placement and extent.
def chant(i,title):
 t=re.sub(r'-\s*','',src[i]).replace('\n\n',' ').replace('श्चमा ','श्च मा ').replace('यदह्नापाप','यदह्ना पाप').replace('योनौसूर्ये','योनौ सूर्ये').replace('।',' । ').replace('॥',' ॥')
 t=re.sub(r' +',' ',t).replace(' । ',' ।\n')
 return card(title+' '+cite(i),t)
def recall(t,i):
 return '<div class="rishyadi-step-note"><h5 class="recite-kicker sanskrit">ऋष्यादिस्मरणम् · विनियोगः</h5><p class="sanskrit recite-source">'+t+' '+cite(i)+'</p></div><h5 class="recite-kicker sanskrit mantra-heading">मन्त्रपाठः</h5>'
drink=vary(recall('नारायण ऋषिः । सूर्यो देवता । अनुष्टुप्छन्दः । जलाभिमन्त्रणे विनियोगः ।',721),'','')+vary(*(chant(i,'बह्वृचसन्ध्यापद्धतिभाष्यम्') for i in (486,607,613)))
invite=recall(src[767].split(' इति')[0],767)+chant(132,'गायत्र्यावाहनम् · दीपिका')+en('May the boon-giving goddess come. May Gāyatrī, mother of the metres, accept this prayer of mine.')
dismiss=recall('वामदेव ऋषिः । अनुष्टुप् छन्दः । श्रीलक्ष्मीर्गायत्री च देवता । गायत्र्युद्वासने विनियोगः ।',849)+chant(208,'गायत्र्युद्वासनम् · दीपिका')+cite(584,'पद्धतिभाष्यम्')+cite(212,'दीपिका')+en('O goddess, born on the highest peak, on the summit of the mountain upon earth, take leave of the Brāhmaṇas and go at your pleasure. Both Bahvṛca witnesses read śikhare jāte. The recitation follows §208, and the seer, metre and deity follow §849.')
extra=card('तच्छं योः · दीपिका '+cite(173)+' '+cite(174),'तच्छं योरावृणीमहे गातुं यज्ञाय गातुं यज्ञपतये ।\nदैवी स्वस्तिरस्तु नः स्वस्तिर्मानुषेभ्यः ।\nऊर्ध्वं जिगातु भेषजं शं नो अस्तु द्विपदे शं चतुष्पदे ॥')+chant(179,'ब्रह्मादिवन्दनम् · दीपिका')
names=['प्राची','दक्षिणा','प्रतीची','उदीची','ऊर्ध्वा','अधरा','अवान्तरा']
starts=['नमः॒ प्राच्यै॑','नमो दक्षिणा॑यै','नमः॒ प्रती॑च्यै','नम॒ उदी॑च्यै','नम॑ ऊ॒र्ध्वायै॑','नमोऽध॑रायै','नमो॑ऽवान्त॒रायै॑']
longform='<p class="sanskrit">दीपिका · दिग्वन्दनं मुनिवन्दनं च । '+cite(185)+' '+cite(186)+'</p>'
for j,(name,start) in enumerate(zip(names,starts)):
 text=start+' दि॒शे याश्च॑ दे॒वता॑ ए॒तस्यां॒ '+('प्रति' if j==2 else 'प्रति॑')+'वसन्त्ये॒ताभ्य॑श्च॒ '+('नमो' if j==4 else 'नमो॒')
 longform+=card(name,text)
longform+=card('मुनिवन्दनम्','नमो गङ्गायमुनयोर्मध्ये ये॑ वस॒न्ति॒ ते मे प्रसन्नात्मानश्चिरं जीवितं व॑र्धय॒न्ति॒ ।\nनमो गङ्गायमुनयोर्मुनि॑भ्यश्च॒ नमो॒ नमो गङ्गायमुनयोर्मुनि॑भ्यश्च॒ नमः ॥')
longform+=en('Salute the east, south, west, north, the directions above, below and between, and their resident deities. Continue into the homage to the sages between the Gaṅgā and Yamunā. May they graciously prolong my life. Read the cards continuously. The Dīpikā gives this before Mitra and cites the Taittirīya Āraṇyaka. Its placement here follows the closing order of the Mantravṛtti. For the sages we read °यमुनयोर्मध्ये and वसन्ति for the apparent transcription errors in §185. Check the accents against print.')
shortform='<p class="sanskrit">मन्त्रवृत्तिः · चतुर्दिग्वन्दनम् । पदविस्तारः । '+cite(846)+'</p>'+card('प्राच्यादिदिशः','ॐ प्राच्यै दिशे नमः ।\nॐ दक्षिणायै दिशे नमः ।\nॐ प्रतीच्यै दिशे नमः ।\nॐ उदीच्यै दिशे नमः ।')+en('These four formulas expand the instruction in §846 using the dative, beginning with Oṃ and ending with namaḥ. They are editorial expansions.')
# Bahvrca readings. Keep longer parallel sequences distinct from the short order.
def passage(title,*ids):
 t=' '.join(src[i].split('(तै')[0].split('(क्र.')[0] for i in ids)
 t=re.sub(r'\s+',' ',re.sub(r'-\s*','',t)).strip().replace('“','').replace('”','').removesuffix(' इति।')
 t=re.sub('([॒॑])ः',r'ः\1',t)
 return card(title+' '+cite(ids[0]),t.replace('।',' ।\n').replace('॥',' ॥\n').strip())
refs184={'1.50':[215,218,221,226,238,243,246,250,254,258,264,267,271],'1.115':[277,285,291,297,304,310],'1.25':[316,319,322,325,328,331,334,337,341,344]}
def series(h,a,b):
 return ''.join((cite(refs184[h][i-1]) if h in refs184 else '')+ch(h+'.'+str(i)) for i in range(a,b+1))
def note(t):return '<p class="sanskrit">'+t+'</p>'
r+=details('पाठभेदाः · परीक्षणीयांशाः',note('त्रिष्वपि कालेषु सामान्यक्रमः प्रातःसन्ध्यामनुसृत्य दर्शितः । दीपिकायाः पद्धतिभाष्यस्य च अतिरिक्तपाठाः स्वसम्प्रदायानुसारं ग्राह्याः । मुद्रणात्पूर्वमभीष्टान् पाठान् उद्घाटयेत् ।')+note('ग्रन्थे त्रुटिः '+cite(783)+' । प्रोद्यदादित्यवर्ण इति प्रतीकमात्रम् '+cite(839)+' । पृथिव्या इति न्यासे '+cite(765)+' । सर्ववेदेषु यत्पुण्यमिति '+cite(858)+' । यस्य स्मृत्या चेति '+cite(603)+' । प्रयोगान्तराणां पाठाः सप्रमाणं दर्शिताः । पञ्चाङ्गन्यासक्रमः परीक्षणीयः । तर्पणेऽभिवादने च स्वशाखाक्रमोऽनुसर्तव्यः ।')+en('The short sequence follows the Mantravṛtti. Open additional readings before printing if your tradition uses them. The source has a break at §783. It names the meditation at §839 by its opening words. The three meditations below are separate verses. The two closing verses follow a separate Ṛgvedic manual. The seat prayer and the proposed solar meditation are parallels. The five-part nyāsa remains unresolved.'))
# Parallel witnesses, independent of the Samuccaya transcription.
rgmanual='https://sanskritdocuments.org/doc_veda/rgsandhya.html'
rgpdf='https://sanskritdocuments.org/doc_veda/rgsandhya.pdf#page=31'
laghu='https://vishvasa.github.io/rAmAnujIyam/kriyA/venkaTa-nAtha-shAkhA/gopAla-deshika-shAkhA/koLHiyAla-ranga-rAmAnujaH/laghv-Ahnikam/06_sandhyAjapavidhiH/'
mvquote='https://anandsp1.wordpress.com/wp-content/uploads/2010/08/madhwa-vijaya-gist-in-english.pdf#page=155'
def witness(url,title):
 return f'<a href="{url}" target="_blank" rel="noopener">{title} ↗</a>'
rgref=witness(rgmanual,'ऋग्वेदीय सन्ध्यावन्दनम्')
seat=note('आसनशुद्धिः · ऋग्वेदीयप्रयोगान्तरम् । '+cite(765))
seat+=recall('पृथ्वीति मन्त्रस्य मेरुपृष्ठ ऋषिः । कूर्मो देवता । सुतलं छन्दः । आसने विनियोगः ।',765).replace(cite(765),witness(rgmanual,'१०.१'))
seat+=card('आसनवन्दनम्','अनन्तासनाय नमः । कूर्मासनाय नमः ।')
seat+=card('भूमिप्रार्थना · १०.२','पृथिवी त्वया धृता लोका देवि त्वं विष्णुना धृता ।\nत्वं च धारय मां देवि पवित्रं कुरु चासनम् ॥\nमां च पूतं कुरु धरे नतोऽस्मि त्वां सुरेश्वरि ॥')
seat+=note('पञ्चाङ्गन्यासस्य क्रमो गुरुमुखादवगन्तव्यः ।')
seat+=en('Salutations to the seats of Ananta and Kūrma. Earth, you uphold the worlds and Viṣṇu upholds you. Support me too, purify my seat and purify me. I bow to you, queen of the gods. This prayer accompanies preparation of the seat. The five placements mentioned at §765 remain unverified.')
seat+=details('पाठभेदः · पृथ्वि त्वया',note(rgref+' · १०.१–२ । '+witness(laghu,'लघ्वाह्निकम् · सन्ध्याजपविधिः'))+note('लघ्वाह्निके “आसनमन्त्रस्य पृथिव्या मेरुपृष्ठ ऋषिः” इति । मन्त्रारम्भे “पृथ्वि त्वया” इति पाठः ।')+en('The Śrīvaiṣṇava parallel on Vishvas Vasuki’s site uses pṛthivyā in the introductory formula. The Ṛgvedic manual gives a six-part nyāsa separately at 11.2. Its six placements cannot establish the five intended here.'))
solarMeditation=card('नारायणध्यानम् · सम्भावितः पाठः '+cite(839),'प्रोद्यदादित्यवर्णाभः सूर्यमण्डलमध्यगः ।\nचक्रशङ्खधरोऽङ्कस्थदोर्द्वयो ध्येय एव च ॥')
solarMeditation+=en('Meditate on the Lord who shines like the rising sun, seated at the centre of the solar disc, bearing the discus and conch, with both arms resting in his lap.')
solarMeditation+=details('पाठप्रमाणम् · सन्ध्योपासनविधिः',note(witness(mvquote,'मध्वविजयः · आङ्ग्लसारः')+' · “ध्येयः सदा” इत्यनन्तरम् । '+cite(532)+cite(533))+en('The English gist of Madhva Vijaya quotes this verse under The Sandhyaa Kaala, citing Sandhyopāsanavidhi. The Roman reading dharoMkastha dordvayo is rendered here with normalized sandhi. The opening matches §839, but the complete reading needs independent confirmation.'))
praise=card('जनार्दनस्तुतिः '+cite(858),'सर्ववेदेषु यत्पुण्यं सर्वतीर्थेषु यत्फलम् ।\nतत्फलं समवाप्नोति स्तुत्वा देवं जनार्दनम् ॥')
praise+=en('By praising Lord Janārdana one obtains the merit of all the Vedas and the fruit of visiting all sacred places.')
praise+=details('पाठप्रमाणम् · सर्ववेदेषु',note(witness(rgpdf,'ऋग्वेदीय सन्ध्यावन्दनम् · मुद्रितपाठः')+' · सर्वतीर्थेषु ।')+en('The PDF supplies tīrtheṣu. The HTML has tīrtheśu. The manual places this before Ākāśāt patitaṃ, while §858 associates it with the greeting below.'))
dedicate=card('समर्पणम् '+cite(603),'यस्य स्मृत्या च नामोक्त्या तपस्सन्ध्याक्रियादिषु ।\nन्यूनं सम्पूर्णतां याति सद्यो वन्दे तमच्युतम् ॥')
dedicate+=note('तत उदकं गृहीत्वा हरये समर्पयेत् ।')
dedicate+=en('I bow to Acyuta. Remembering him and uttering his name immediately makes good any deficiency in austerity, Sandhyā and other rites. Then take water and offer it to Hari.')
dedicate+=details('पाठप्रमाणम् · यस्य स्मृत्या',note(rgref+' · तपस्सन्ध्याक्रियादिषु ।')+en('The Sandhyā-specific wording follows the HTML edition. The Paddhatibhāṣya supplies the opening and the instruction to offer water.'))

ac=en('Perform each sequence twice. Sip with the first three formulas, then follow the body cues. For the finger positions see §§691 and 701.')+note('केशवादिनामभिर्द्विराचम्य श्रुत्याचमनं द्विः कुर्यात् । '+cite(699))
ac+=card('जलप्राशनम् '+cite(691),'ॐ श्रीकेशवाय स्वाहा । नारायणाय स्वाहा । माधवाय स्वाहा ।')
for pos,words in [
 ('हस्तौ','गोविन्दाय विष्णवे'),('नासिकाधरोष्ठाधःप्रदेशौ','मधुसूदनाय त्रिविक्रमाय'),('हनुदेशौ','वामनाय श्रीधराय'),('हस्तौ','हृषीकेशाय'),('पादौ','पद्मनाभाय'),('शिरः','दामोदराय'),('नासिकाधः','संकर्षणाय'),('नासिकापुटौ','वासुदेवाय प्रद्युम्नाय'),('नेत्रे','अनिरुद्धाय पुरुषोत्तमाय'),('श्रवणे','अधोक्षजाय नारसिंहाय'),('नाभिः','अच्युताय'),('हृदयम्','जनार्दनाय'),('शिरः','उपेन्द्राय'),('दक्षिणबाहुमूलम्','हरये'),('वामबाहुमूलम्','श्रीकृष्णाय')]:
 ac+=card(pos,('ॐ ' if words=='श्रीकृष्णाय' else '')+' '.join(w+' नमः ।' for w in words.split()))
ac+=note('श्रुत्याचमनम् · द्विः । '+cite(701))
for pos,t in [
 ('जलप्राशनम्','तत्सवितुर्वरेण्यं स्वाहा । ॐ भर्गो देवस्य धीमहि स्वाहा । ॐ धियो यो नः प्रचोदयात्स्वाहा'),
 ('हस्तौ','आपो हि ष्ठा मयोभुवस्ता न ऊर्जे दधातन'),('हनू','महे रणाय चक्षसे । ॐ यो वः शिवतमो रसः'),('ओष्ठौ','तस्य भाजयतेह नः । ॐ उशतीरिव मातरः'),('करतलम्','तस्मा अरं गमाम वः'),('पादौ','यस्य क्षयाय जिन्वथ'),('शिरः','आपो जनयथा च नः'),('नासिकाधः','भूः'),('नासिकापुटौ','भुवः । ॐ स्वः'),('नेत्रे','महः । ॐ जनः'),('श्रवणे','तपः । ॐ सत्यम्'),('नाभिः','तत्सवितुर्वरेण्यम्'),('हृदयम्','भर्गो देवस्य धीमहि'),('शिरः','धियो यो नः प्रचोदयात्'),('दक्षिणबाहुमूलम्','आपो ज्योती रसोऽमृतम्'),('वामबाहुमूलम्','ब्रह्म भूर्भुवः स्वरोम्')]:
 ac+=card(pos,'ॐ '+t+' ।')
late=details('प्रातःकालातिक्रमे · चतुर्थार्घ्यम्',note('कालातीतदोषप्रायश्चित्तार्थम् । '+cite(747)+cite(748)+cite(765))+ch('8.93.4')+en('The Mantravṛtti specifies this verse for an offering when the morning time has passed.'))
sun=details('दीपिका · हंसः शुचिषत् · आ कृष्णेन',cite(114)+ch('4.40.5')+cite(126)+ch('1.35.2'))
argh=vary(late+sun,details('दीपिका · आ कृष्णेन',cite(126)+ch('1.35.2')),sun)
argh+=details('हृदयस्था तु गायत्री',passage('मन्त्रवृत्तिः',750))+passage('गायत्र्युपसंहारः',764)+card('प्रदक्षिणा '+cite(753)+cite(765),'असावादित्यो ब्रह्म ।')+note('तत आचम्य यथासम्प्रदायं तर्पणं कुर्यात् ।')
argh+=en('Rise, O goddess, to depart and return again. Enter my heart and remain there. Circumambulate with the declaration that the sun is Brahman, then sip and follow the tarpaṇa of your tradition.')+details('पद्धतिभाष्यम् · जपात्पूर्वम्',cite(527)+ch('5.69.3')+passage('आगच्छ वरदे',529)+passage('ध्यानम्',532,533)+cite(763))
invite+=passage('दीपिका · यदह्नात्',138,143)+recall('प्रजापतिर्ऋषिः । पङ्क्तिश्छन्दः । परब्रह्म देवता ।',787)+passage('दीपिका · ओजोऽसि',145,146)
invite+=en('May one be released from the wrongs of day and night. You are vigour, endurance and strength. I invoke Gāyatrī, Sāvitrī, Sarasvatī, the seers of the metres and Śrī. The Dīpikā then describes Gāyatrī and her twenty-four syllables.')
invite+=details('पद्धतिभाष्यम् · आवाहनपाठभेदाः',passage('आयातु वरदा',538)+refpass(542)+refpass(545)+passage('अजरे अमरे',549)+passage('ओजोऽसि तेजोऽसि',552)+passage('आवाहनम्',554,555)+passage('अग्निर्मुखम्',559)+passage('गायत्री',563)+en('This reading adds tejo’si and an invocation of Hrī. The first two paragraphs have uncertain readings.'))
med=note('ततः प्राणायामं कृत्वा ध्यायेत् । '+cite(839))+vary(passage('प्रभाते · गायत्री',803),passage('मध्यन्दिने · सावित्री · पाठः परीक्षणीयः',804),passage('सायम् · सरस्वती · पाठः परीक्षणीयः',805,806))
med+=vary(en('At dawn contemplate the red maiden in the solar disc, seated on a swan, holding a rosary, associated with the Ṛgveda and Brahmā.'),en('At noon contemplate Sāvitrī in the solar disc, associated with the Yajurveda and Rudra. The source marks a doubtful reading.'),en('At dusk contemplate Sarasvatī in the sun, aged and four-armed, bearing conch and discus, associated with the Sāmaveda and Viṣṇu. The colour reading is uncertain.'))
med+=details('माधवध्यानम् · विस्तरः', ''.join(passage('ध्यानम्',i) for i in range(810,825)))
med+=solarMeditation+note('गायत्रीं पादशो जपेत् । '+cite(836))+ch('3.62.10').replace('ण्यं॒ भर्गो','ण्यं॒<br>भर्गो')
post=details('दीपिका · मा नस्तोके · त्र्यम्बकम् · समानी वः',cite(158)+ch('1.114.8')+cite(165)+ch('7.59.12')+cite(169)+ch('10.191.4'))
peace=extra+cite(855)+cite(856)+details('शान्तिः · पद्धतिभाष्यम्',passage('शान्तिः',573))
mitra=note('दीपिका · मैत्र्यश्चतस्र ऋचः । '+''.join(cite(i) for i in (188,190,194,197)))+series('3.59',6,9)
solar=cite(875)+ch('1.50.1')+details('दीपिका · उदु त्यम् · द्वादश ऋचः',series('1.50',2,13))+ch('1.115.1')+details('दीपिका · चित्रम् · पञ्च ऋचः',series('1.115',2,6))+cite(876)+ch('7.66.16')+ch('4.40.5')+note('गायत्र्या यथाशक्ति दिवाकरमुपतिष्ठेत । '+cite(877))+ch('3.62.10')
varuna=cite(201)+ch('1.25.19')+cite(204)+ch('1.24.11')+details('दीपिका · यच्चिद्धि ते · दश ऋचः',series('1.25',1,10)+cite(347))
tail=details('पद्धतिभाष्यम् · स्तुतो मया · हिरण्यगर्भः · भद्रं कर्णेभिः',passage('स्तुतो मया · पाठः परीक्षणीयः',587)+cite(590)+ch('10.121.1')+cite(592)+series('1.22',16,17)+cite(595)+ch('1.22.15')+card('प्रणवः '+cite(597),'ॐ')+ch('1.89.8'))+praise+passage('केशववन्दनम्',600)+passage('वासुदेववन्दनम्',602)
tail+=card('आशीर्वचनम् '+cite(603),'चतुःसागरपर्यन्तं गोब्राह्मणेभ्यः शुभं भवतु ।')+note('स्वगोत्रं नाम चोक्त्वा यथासम्प्रदायं सूर्यमभिवादयेत् ।')+details('अभिवादनम् · ग्रन्थपाठः',refpass(858)+refpass(860)+refpass(603))+dedicate
closing=card('देवतावन्दनम् · पदविस्तारः '+cite(845),'सर्वाभ्यो देवताभ्यो नमः ।')+card('पद्धतिभाष्यम् '+cite(580),'कामोऽकार्षीत् । मन्युरकार्षीत् ।')+details('पद्धतिभाष्यम् · उत्तरपाठः',card('उत्तरभागः '+cite(580),re.sub(r'-\s*','',src[580].split('मन्युरकार्षीत्।')[1]))+vary(passage('सन्ध्यावन्दनम्',582),'',passage('सन्ध्यावन्दनम्',582)))
closing+='<label class="sanskrit">दिग्वन्दनम् · अन्यतरः पाठः<select id="rigDik" onchange="document.getElementById(\'dikLong\').hidden=this.value!==\'long\';document.getElementById(\'dikShort\').hidden=this.value!==\'short\'"><option value="long">दीपिका · सप्त दिशः</option><option value="short">मन्त्रवृत्तिः · चतस्रो दिशः</option></select></label><div id="dikLong">'+longform+'</div><div id="dikShort" hidden>'+shortform+'</div>'
closing+='<p class="sanskrit">अन्तरिक्षं च भूमिं च दण्डवत्प्रणमेत् ।</p>'+cite(847)+details('पाठान्तरम् · पद्धतिभाष्यम्', ''.join(refpass(i) for i in range(575,580)))

r+=step(1,'आचमनम्',691,'प्रक्षालितपाणिपादः प्राङ्मुख आसीन आचामेत् । आचमनक्रमौ ग्रन्थे द्रष्टव्यौ ।','Wash hands and feet and sit facing east. The commentary describes the Keśava names and the Vedic form. See the complete instructions below, including the repetition rule.',ac+refpass(691)+refpass(699)+refpass(701))
r+=step(2,'प्राणायामः',702,'व्याहृतिपूर्विकां गायत्रीं शिरसा सह जपेत् ।','Recite the Gāyatrī preceded by the vyāhṛtis and followed by the head formula. See the source for the threefold repetition.',card('ऋष्यादिस्मरणम्',src[702].split('—',1)[1].split('प्राणायामलक्षण')[0])+note('त्रिरावर्तयेत् । '+cite(703)+cite(704)+cite(705))+card('व्याहृतयः · पदविस्तारः','ॐ भूः । ॐ भुवः । ॐ स्वः । ॐ महः । ॐ जनः । ॐ तपः । ॐ सत्यम् ।')+card('प्रणवः','ॐ')+ch('3.62.10')+card('शिरः · समुच्चयः §७४७','ओमापो ज्योती रसोऽमृतं ब्रह्म भूर्भुवः स्वरोम् ।')+refpass(711))
r+=step(3,'मार्जनम्',713,'आपो हि ष्ठेति तिसृभिर्ऋग्भिर्मार्जनम् ।','Sprinkle with the opening three verses of the water hymn.', ''.join(ch('10.9.'+str(i)) for i in range(1,4)))
r+=step(4,'जलप्राशनम्',718,vary('सूर्यश्चेति ।','आपः पुनन्त्विति ।','अग्निश्चेति ।')+'तत आचमनम् ।','Drink water with the formula for the time of day, then sip as prescribed. The expanded Yajurvedic parallel is supplied separately for comparison.',drink+refpass(720)+refpass(721)+details('तुलनार्थम् · तैत्तिरीयपाठः',water))
r+=step(5,'आपः · उत्तराः षडृचः',723,'शं नो देवीरित्याद्याः षडृचः । ततः सस्रुषीरिति परिशिष्टमन्त्रः ।','Continue with verses 4–9. The supplementary Sasruṣīḥ follows §93. The transcription needs checking.', ''.join(ch('10.9.'+str(i)) for i in range(4,10))+passage('परिशिष्टमन्त्रः · दीपिका · पाठः परीक्षणीयः',93)+refpass(511)+refpass(732))
r+=step(6,'अघमर्षणम्',733,'जलपूर्णं हस्तं नासिकाग्रे समर्प्य ऋतं चेति तिस्र ऋचः पठित्वा जलं वामे क्षितौ क्षिपेत् ।','Bring the hand holding water near the nose. After the three verses, cast the water on the ground to the left.',recall('अघमर्षण ऋषिः । भाववृतो देवता । अनुष्टुप्छन्दः । जलप्रक्षेपणे विनियोगः ।',733)+refpass(733)+''.join(ch('10.190.'+str(i)) for i in range(1,4)))
r+=step(7,'अर्घ्यदानम्',738,'आचम्य प्राणानायम्य तिष्ठन्नर्घ्यत्रयं दद्यात् । '+vary('अप्सु ।','अप्सु ।','भूमौ ।')+'प्रत्यर्घ्यं प्रति चक्ष्वेति ।','After ācamana and prāṇāyāma, stand and give three offerings. Direct them into water at dawn and noon, onto the ground at dusk. The commentary cites Prati cakṣva for each. A fourth is discussed separately for a missed time.',refpass(738)+refpass(751)+card('प्रत्यर्घ्यम् '+cite(535),'ॐ भूर्भुवः स्वः ।')+ch('3.62.10')+ch('7.104.25')+refpass(746)+argh+refpass(765))
r+=step(8,'आवाहनम् · गायत्रीजपः',766,'आयात्विति गायत्रीमावाह्य न्यासं ध्यानं च कृत्वा गायत्रीं जपेत् ।','Prepare the seat, invoke Gāyatrī and follow the nyāsa and meditation of your lineage. The extended treatment occupies §§766–839. The commentary distinguishes the three pādas.',seat+invite+refpass(768)+cite(769,'न्यासध्यानक्रमः')+refpass(835)+refpass(836)+med+details('तुलनार्थम् · तैत्तिरीयपाठः',noon(20)))
r+=step(9,'उद्वासनम् · उपस्थानम्',839,'उत्तमे शिखर इति गायत्रीमुपसंहरेत् । '+vary('जातवेदसे इति । ततः सन्ध्यादिदेवताः प्रणम्य मित्रस्येति प्राङ्मुखः सूर्यमुपतिष्ठेत ।','ऊर्ध्वबाहुः समाहितः सौरमन्त्रान् जपेत् ।','वारुण्यावृचौ · खण्डराजदीक्षितमतम् ।'),'Dismiss Gāyatrī with Uttame śikhare. Morning follows §§839–845 with four Mitra verses from §§188–197. At noon see §§875–877. For evening see §§201–204 of the Dīpikā.',dismiss+details('तुलनार्थम् · तैत्तिरीयपाठः',noon(27))+vary(recall('कश्यप ऋषिः । जातवेदा अग्निर्देवता । त्रिष्टुप्छन्दः । सन्ध्योपस्थाने विनियोगः ।',854)+card('प्रणवः · पद्धतिभाष्यम् '+cite(565),'ॐ')+ch('1.99.1')+post+peace+refpass(842)+card('सन्ध्यादिवन्दनम् · पदविस्तारः','ॐ सन्ध्यायै नमः । ॐ गायत्र्यै नमः । ॐ सावित्र्यै नमः । ॐ सरस्वत्यै नमः ।')+mitra,solar,varuna))
r+=step(10,'नमस्कारः',845,'देवताः प्रणम्य प्राच्यादिदिशो नमस्कुर्यात् ।','The morning conclusion is shown here as a reference at all times. Salute the deities and directions, then prostrate. See the commentary for the further salutations.',vary('',details('तच्छं योः · नमो ब्रह्मणे · प्रातःसन्ध्यावत्',peace),details('तच्छं योः · नमो ब्रह्मणे · प्रातःसन्ध्यावत्',peace))+closing+tail+refpass(845)+refpass(846)+refpass(847)+cite(849,'उत्तरग्रन्थः'))+'</section>'
s.select_one('#rig').replace_with(el(r))
js=s.body.find('script').string
js.replace_with(js.replace("'atharva','rig'","'sbs','atharva','rig'").replace("const av=id==='atharva';","const av=id==='atharva';").replace("document.querySelector('header p').textContent=av?", "document.querySelector('header p').textContent=id==='sama'?'सामवेदः · कौथुमशाखा':id==='rig'?'सन्ध्याभाष्यसमुच्चयः · सन्ध्यामन्त्रवृत्तिः':id==='sbs'?'सन्ध्याभाष्यसमुच्चयः':av?").replace("document.querySelector('header div').textContent=av?", "document.querySelector('header div').textContent=id==='sama'?'स्मार्तसन्ध्यावन्दनम्':id==='rig'?'बह्वृचपरम्परा':id==='sbs'?'बह्वृचाः · तैत्तिरीयाः':av?")+'''
function chooseTime(k){
 const t=document.getElementById(k+'time').value;
 document.querySelectorAll((k==='r'?'#rig':k==='a'?'#avguide':k==='s'?'#svguide':'#bhatta')+' [data-hour]').forEach(a=>a.hidden=a.dataset.hour!==t)
}
let sbfrom=null;
function filterBase(q){
 let count=0;const b=document.querySelector('#sbbook').value;
 document.querySelectorAll('.sbtext').forEach(p=>{
 p.hidden=q?!p.textContent.includes(q):p.dataset.book!==b;
 if(!p.hidden)count++;
 });
 document.getElementById('sbcount').textContent=q?' · '+count:'';
}
function readBase(i,move=true){
 if(move){
 sbfrom=[document.querySelector('section.panel.active').id,window.scrollY,document.querySelector('.yguide').open];
 show('sbs');document.querySelector('.yguide').open=false;
 document.getElementById('sbback').hidden=false;
 }
 const t=document.getElementById('sb'+i);
 document.querySelectorAll('.sbmark').forEach(p=>p.classList.remove('sbmark'));
 document.getElementById('sbfind').value='';
 if(t)document.getElementById('sbbook').value=t.dataset.book;
 filterBase('');
 if(move&&t){t.classList.add('sbmark');t.scrollIntoView();t.append(document.getElementById('sbback'))}
}
function returnBase(){
 const [id,y,o]=sbfrom;
 document.querySelector('.yguide').open=o;
 show(id);window.scrollTo(0,y);document.getElementById('sbback').hidden=true;
}
filterBase('');chooseTime('r');chooseTime('y');
''')
s.head.append(el('''<style>
.school{max-width:990px;margin:auto;overflow-wrap:anywhere}
.school [hidden]{display:none!important}
.school .sbtext{white-space:pre-line;border-bottom:1px solid var(--line);padding:1em 0;scroll-margin-top:85px}
.sbtext small,.school .readbase{font:14px Georgia;color:#804225}
.school .readbase{float:right;margin:3px}
.school .sbmark{background:#f5e4bf}
.school .latin{white-space:pre-line;font:1.28rem/1.85 Georgia,serif}
.school .eyebrow{letter-spacing:normal;text-transform:none}
.schooljump,.variant{color:#843527}
#atharva .av-old p{white-space:pre-line}
#sbback{display:block;margin:1em auto}
#atharva .av-block .av-verse{margin-top:4px}
@media(min-width:1051px){main nav button{padding-inline:6px;font-size:1rem}}
</style>'''))
# AV Pariśiṣṭa 41. Keep the earlier dossier, with the new boundary at 41.3.2.
primary=a.select_one('#av-primary')
blocks=primary.select('.av-block')
av10='https://vedicheritage.gov.in/hi/samhitas/atharvaveda-samhitas/shaunaka-samhita/kanda-10-sukta-005/'
kau='https://advocatetanmoy.com/atharvavediya-koushik-paddhati-by-keshav-acharya/'
kausav='https://vishvasa.github.io/vedAH/atharva/meta/articles/kastUriH/kaushika-sAvitrI/'
nagar='https://animeshnagarblog.wordpress.com/2014/09/04/atharva-veda-pratah-sandhya-prayoga/'
av['10.5']=[av10,['सूर्य॑स्या॒वृत॑म॒न्वाव॑र्ते॒ दक्षि॑णा॒मन्वा॒वृत॑म् ।\nसा मे॒ द्रवि॑णं यच्छतु॒ सा मे॑ ब्राह्मणवर्च॒सम् ॥३७॥']]
def avchant(key,index=0):
 url,lines=av[key]
 t=lines[index]
 num=re.search('॥([०-९]+)॥',t)
 assert num,(key,t)
 return card(witness(url,'AVŚ '+key+'.'+str(int(num[1]))),t).replace('sanskrit">','sanskrit av-verse">')
def avseries(key,n):return ''.join(avchant(key,i) for i in range(n))
avroman=details('IAST · AVŚ 10.5.37','<p>sū́ryasyāvŕ̥tam anvā́varte dákṣiṇām ánv āvŕ̥tam |<br>sā́ me dráviṇaṃ yachatu sā́ me brāhmaṇavarcasám ||37||</p>','av-iast')
blocks[12].insert_before(el('<div class="av-block"><h3>सूर्यस्यावृतम्</h3>'+avchant('10.5')+avroman+en('I follow the circuit of the sun, following its course to the right. May it grant me prosperity and sacred learning’s radiance. Kauśikasūtra 1.6.15 cites this very opening.')+'</div>'))
blocks[12].find_next_sibling('details').replace_with(el(en('Read asapatnaṃ purastāt separately. The preceding āvṛtam completes sūryasyāvṛtam in AVŚ 10.5.37.')))
blocks[11].find_next_sibling('details').replace_with(el(en('The first two words udīrāṇā uta occur together in AVŚ 12.1.28. The next citation begins with sūryasya.')))
primary.select('.av-prose')[23].find_next_sibling().replace_with(el(en('Dismiss with Stutā mayā, then offer homage with Udīrāṇā uta, Sūryasyāvṛtam, Asapatnaṃ purastāt and Yasmāt kośāt. This division follows the matching Śaunaka verses.')))
for sub in primary.select('h3'):
 sub['id']='avp-'+sub.text.translate(str.maketrans('०१२३४५६७८९.','0123456789-'))
for p in primary.select('p'):
 if p.text.startswith('Prayoga status:'):p.string='The accented verses are aligned with their cited openings. See the three-time guide for the invocation and Sāvitrī parallels.'
 if p.text.startswith('Not yet established:'):p.string='The precise local recitation of the invocation, vyāhṛtis and prāṇāyāma, and the extent of some hymns, remain open.'
def avstep(n,title,ref,sa,eng,body):
 target='avp-'+ref
 assert primary.find(id=target),target
 return f'<div class="step" id="avstage{n}"><span class="badge">{n:02}</span> <b class="sanskrit">{title}</b> <button type="button" class="readbase" onclick="avRead(\'{target}\')">मूलम् {ref.replace("-",".")}</button>'+(sa if sa.startswith('<div') else yn(sa))+en(eng)+body+'</div>'
avintro='<div class="school" id="avguide"><h3>शौनकसन्ध्याप्रयोगः</h3>'+choice('a')
avintro+='<div class="avtimes">'+''.join(f'<button type="button" onclick="avChoose(\'{k}\')" data-at="{k}">{t}</button>' for k,t in zip('mne',['प्रातःसन्ध्या','माध्याह्निकम्','सायंसन्ध्या']))+'</div>'
avintro+=yn('परिशिष्टम् ४१ · सस्वरपाठः । मुद्रणात्पूर्वमभीष्टान् पाठान् उद्घाटयेत् ।')
avintro+='<div class="avjumps">'+''.join(f'<button onclick="document.getElementById(\'avstage{i}\').scrollIntoView()">{v}</button>' for i,v in [(1,'आचमनम्'),(4,'सौरमन्त्राः'),(6,'गायत्रीजपः'),(8,'विसर्जनम्')])+'</div>'
avintro+=details('पाठप्रमाणानि · प्रयोगभेदाः',yn('अथर्ववेदपरिशिष्टम् ४१ । शौनकसंहितायाः सस्वरपाठः · '+witness(av10,'वैदिकसम्पदा')+' । '+witness(kau,'कौशिकसूत्रम् १.६.१५')+' । '+witness(kausav,'सावित्री · विश्वासटिप्पन्यः')+' । '+witness(nagar,'आधुनिकः प्रातःप्रयोगः')+' ।')+en('The three views follow Pariśiṣṭa 41. The text specifies midday solar verses at 41.1.5 and three times at 41.6.1–3, but stresses dawn and dusk elsewhere. Shared actions at noon are an editorial arrangement. Animesh Nagar records additional customs. His separate water-drinking rite is not prescribed in 41.1.3. The source dossier below retains the earlier readings and IAST.'))
avintro+=avstep(1,'आचमनम्','41-1-3','शुचौ देशे पाणिपादवदनानि प्रक्षाल्य प्राङ्मुखो वीरासने उपविश्याचामेत् ।','Wash hands, feet and face. Sit facing east with the knees raised, as defined in 41.2.1. Sip with Jīvā stha. The opening identifies the hymn without fixing how many verses to use.',avchant('19.69')+en('You are alive. May I live out my entire span of life.')+details('जीवा स्थ · सूक्तशेषः', ''.join(avchant('19.69',i) for i in (1,2,3))))
avintro+=avstep(2,'अभ्युक्षणम्','41-1-3','आपो हि ष्ठेति जलेनात्मानमभ्युक्षेत् ।','Sprinkle with the three water verses. The waters bring refreshment and strength. We ask to share their nourishing essence, as children share a mother’s care. The fourth stanza completes the hymn and is available separately.',avseries('1.5',3)+details('सूक्तशेषः · चतुर्थी ऋक्',card(witness(av['1.5'][0],'AVŚ 1.5.4'),'ईशा॑ना॒ वार्या॑णां॒ क्षय॑न्तीश्चर्षणी॒नाम् । अ॒पो या॑चामि भेष॒जम् ॥४॥')+en('I ask the waters, rulers of precious things and of peoples, for healing.')))
avintro+=avstep(3,'प्राणायामः · पुनराचमनम् · जलोत्सर्गः','41-1-3','प्राणायामान् कृत्वा पुनराचामेत् ।','Perform prāṇāyāma according to your tradition. The text gives no formula or count here. The second sip is shown with the earlier formula by reference. Rise and release the water from your right hand in several streams.',yn('प्राणायामस्य मन्त्रः सङ्ख्या चात्र नोक्तौ । पुनराचमनं पूर्ववत् ।')+avchant('19.69')+yn('उत्तिष्ठन् दक्षिणहस्तस्थं जलं बहुधोत्सृजेत् ।')+avchant('19.66')+en('I deliver those who move with iron nets and snares to your burning power, Jātavedas. Protect us against adversaries.'))
am=yn('प्रातः · हरिः सुपर्णः ।')+avchant('19.65')+en('Ascend to heaven with your flame, O Sun. Strike down those who would hinder your ascent.')
an=yn('मध्यन्दिने · उदु त्यम् । चित्रं देवानाम् । परिशिष्टम् ४१.१.५ ।')+avseries('13.2',2)+en('The rays bear the sun aloft for all to see. The radiant face of the gods has risen, the eye of Mitra, Varuṇa and Agni, the self of all that moves and stands still. The two openings also occur in 20.47.13 and 20.107.14. The pair printed here follows book 13.')
ae=yn('सायम् · अस्तमिते सूर्ये आसीनो जपेत् । परिशिष्टम् ४१.१.८ ।')+avchant('20.7')+en('Seated after sunset, address the sun as it approaches the renowned and mighty one.')
solarj=yn('सौरजपः · परिशिष्टम् ४१.१.६–७ ।')+avchant('7.53')+en('Rising beyond darkness to the highest heaven, we have reached the sun among the gods, the highest light. This is the Śaunaka reading rohanto nākam uttamam.')
avintro+=avstep(4,'सौरमन्त्राः','41-1-4','अथ कालानुसारं सौरमन्त्रान् जपेत् ।','The Pariśiṣṭa allows further solar verses at will. It names Ud vayam between the midday and sunset passages. Its use outside midday is left open.',vary(am+details('सौरजपः · उद्वयम्',solarj),an+solarj,ae+details('सौरजपः · उद्वयम्',solarj)))
avintro+=avstep(5,'अभयोपस्थानम्','41-2-2','प्रत्युत्थायाभयं पश्चादित्युपतिष्ठेत ।','Rise for the prayer for safety. The excerpt quoted in the Pariśiṣṭa begins in the second half of the verse. May the space between heaven and earth, and both heaven and earth, give us safety behind and before, from north and south.',avchant('19.15'))
inv=yn('आवाहनम् · तैत्तिरीयपाठः । शौनकपाठोऽत्रानिश्चितः ।')+ysrc(1324,1326).replace('समुच्चयपाठः '+cite(1324),ta10+' · ३४')
inv+=en('May the boon-giving goddess come. Mother of metres, accept this prayer of mine. May wrongdoing by day and night be released. Pariśiṣṭa 41.2.4 quotes only Āyātu varadā. The fuller reading and its accents are a Taittirīya parallel from the Samuccaya, §§1324 and 1326.')
inv+=yhead('ऋष्यादिस्मरणम्','गायत्रं छन्दः । सविता देवता । विश्वामित्र ऋषिः ।',0).replace(cite(0),'४१.२.५')
inv+=details('अक्षरदेवताः · ४१.५.७',yn(primary.select('.av-prose')[47].text)+yn('सावित्र्याः स्वरूपम् · ४१.६.४–५ ।')+yn(' '.join(p.text for p in primary.select('.av-prose')[-2:])))
inv+=details('सावित्र्यन्ते · ४१.१.९',yn('सावित्र्यन्ते वाञ्जलयो जपश्च ।')+en('The passage mentions joined hands and recitation. The precise connection with the Sāvitrī is uncertain.'))
inv+=yn('अक्षरदेवताः स्वरूपं च ध्यात्वा महाव्याहृतिभिः सह गायत्रीं जपेत् ।')+card('महाव्याहृतयः · प्रचलितः पाठः','ॐ भूः । भुवः । स्वः ।')+card(witness(rv['3.62.10'][0],'सावित्री · ऋग्वेदः ३.६२.१० · ऋग्वेदीयस्वराः'),rv['3.62.10'][1])+details('IAST · VedaWeb',f'<p>{rv["3.62.10"][2]}</p>'+witness(veda,'Köln · Aufrecht')+' · '+witness('https://creativecommons.org/licenses/by-nc-sa/4.0/','CC BY-NC-SA 4.0'),'av-iast')
inv+=en('The metre is Gāyatrī, the deity Savitṛ and the seer Viśvāmitra. Contemplate the deities of the syllables and the form of Sāvitrī. We meditate on the choice radiance of divine Savitṛ. May he inspire our thoughts. The three utterances are a conventional example. Follow your teacher for their form and accent. The verse carries Ṛgvedic accents.')
inv+=yn('जपसङ्ख्या · ८, ११, १२, १५, १००, १००० इत्यासामन्यतमा । ४१.२.७–१३ ।')+vary(yn('अक्षमालायां शतवारम् · ४१.४.५ ।'),'',yn('अक्षमालायां शतवारम् · ४१.४.५ ।'))
inv+=en('Choose one count from 41.2.7. Verse 41.4.5 separately mentions one hundred repetitions with a rosary at dawn and dusk. The wording at 41.1.9 is uncertain, so no additional round of Sāvitrī has been imposed.')
avintro+=avstep(6,'आवाहनम् · सावित्रीजपः','41-2-4',vary('प्रातः प्राङ्मुखस्तिष्ठेत् ।','मध्याह्ने · सामान्यक्रमः ।','सायम् · सामान्यक्रमः ।'),'Invoke Gāyatrī. The instruction to stand facing east at 41.2.3 is specific to the morning.',inv)
avintro+=avstep(7,'आशिषः','41-3-1','जपानन्तरमाशिषः प्रार्थयेत ।','May we see, live, understand, grow, thrive and flourish for a hundred autumns and longer. Live, Indra. Live, Sun. Live, gods. May I live a full lifetime.',avseries('19.67',8)+details('अष्टमः पाठः · पाठभेदः',yn('वैदिकसम्पदायां शतात् । रोमनलिपिपाठे शतम् ।'))+avchant('19.70'))
avintro+=avstep(8,'गायत्रीविसर्जनम्','41-3-2','स्तुता मया वरदेति विसृजेत् ।','The boon-giving mother of the Vedas has been praised. Grant me life, breath, progeny, livestock, fame, wealth and sacred radiance, then return to the world of Brahman.',avchant('19.71'))
end=avchant('12.1')+en('Whether rising, sitting, standing or walking, may our right and left feet remain steady on the earth.')+avchant('10.5')+avroman+en('I follow the sun’s course to the right. May it grant me prosperity and sacred radiance.')+avchant('19.16')+en('May there be no rival before us and no fear behind. May Savitṛ protect me on the south and Indra on the north.')
end+=details('असपत्नम् · सूक्तशेषः',card(witness(av['19.16'][0],'AVŚ 19.16.2'),'दि॒वो मा॑दि॒त्या र॑क्षन्तु॒ भूम्या॑ रक्षन्त्व॒ग्नयः॑ ।\nइ॒न्द्रा॒ग्नी र॑क्षतां मा पु॒रस्ता॑द॒श्विना॑व॒भितः॒ शर्म॑ यच्छताम् ।\nति॒र॒श्चीन॒घ्न्या र॑क्षतु जा॒तवे॑दा भूत॒कृतो॑ मे स॒र्वतः॑ सन्तु॒ वर्म॑ ॥२॥'))
end+=avchant('19.72')+en('We return the Veda to the treasury from which we drew it. Through the power of sacred knowledge our offering is complete. Gods, protect me here through tapas.')
avintro+=avstep(9,'उपस्थानम् · समापनम्','41-3-2','उदीराणा उत । सूर्यस्यावृतम् । असपत्नं पुरस्तात् । यस्मात् कोशात् ।','The four openings have been separated by comparison with the Śaunaka verses. Kauśikasūtra 1.6.15 independently identifies Sūryasyāvṛtam as 10.5.37.',end)+'</div>'
for p in a.select('.av-pending'):
 p.parent.decompose()
old=a.article.select('section.av-block')
for j,key,head in [(9,'12.1','उदीराणा उत'),(10,'10.5','सूर्यस्यावृतम्'),(11,'19.16','असपत्नम्')]:
 tag='av-chant-extra'+str(j)
 old[-1].insert_before(el(f'<section class="av-block mantra"><h3 id="{tag}" tabindex="-1">{head}</h3>'+avchant(key)+'</section>'))
 a.select_one('#av-jump option:last-child').insert_before(el(f'<option value="{tag}">{head}</option>'))
a.select_one('#av-jump').find('option',value='av-chant-10').extract()
a.select_one('#av-jump').append(el('<option value="av-chant-10">यस्मात् कोशात्</option>'))
a.select_one('#av-jump option[value="av-chant-8"]').string='आशिषः'
for d in a.select('article>details.av-info'):
 d.summary.string='पूर्वसंस्करणम् · '+d.summary.text
legacy=el('<details id="avarchive"><summary>मन्त्रसङ्ग्रहः · पूर्वपाठाः · IAST</summary></details>')
for obj in list(a.article.find_all(recursive=False)):
 if obj is not primary:legacy.append(obj.extract())
a.article.append(legacy)
for x in a.select('article #avarchive .av-info'):
 if 'Further study' in x.summary.text:
  x.replace_with(el(details('परीक्षणीयांशाः',yn('आवाहनस्य शाखाविशिष्टः पाठः । प्राणायाममन्त्रः । महाव्याहृतीनां क्रमः । मध्यन्दिने सौरमन्त्रयोः पाठविस्तारः ।')+en('The order of the two midday citations and their extent should be checked with a practitioner. The sequence at 41.3.2 now includes AVŚ 10.5.37.'))))

a.article.insert(0,el(avintro))
primary.summary.insert_after(el('<button type="button" id="avback" hidden onclick="avReturn()">प्रयोगं प्रति निवर्तताम् ↑</button>'))
s.head.append(el("""<style>
#avguide{overflow-wrap:anywhere}
#avguide .avtimes,#avguide .avjumps{display:flex;gap:6px;justify-content:center;margin:.75em 0}
#avguide .avtimes button{flex:1;min-width:0;font:clamp(.82rem,3.7vw,1.32rem)/1.6 var(--text);padding:10px 2px;background:#fffaf0;color:#184545;border:1px solid #b09261}
#avguide .avtimes button[aria-pressed=true]{background:#173f49;color:#fff3d9;box-shadow:inset 0 -4px #c79454}
#avguide .avjumps{flex-wrap:wrap;gap:0 8px}
#avguide .avjumps button{font:1rem/1.6 var(--text);background:none;color:#20505a;text-decoration:underline;padding:6px}
#avguide .schoolprint{flex-wrap:wrap}
#avguide .step,#av-primary h3{scroll-margin-top:80px}
#avguide .mantra p,#printSheet .schoolcopy .av-verse{white-space:pre-line}
#avguide .step details{border-top:1px solid #eadbc0}
#avguide .avtimes button:focus-visible{outline:2px solid #ac6223}
</style>"""))
s.body.append(el("""<script>
let avPosition;
function avRead(target){
 avPosition=scrollY;
 const p=document.getElementById('av-primary'),b=document.getElementById('avback'),h=document.getElementById(target);
 p.open=true;b.hidden=false;h.after(b);h.scrollIntoView()
}
function avReturn(){document.getElementById('av-primary').open=false;scrollTo(0,avPosition)}
function avChoose(code){
 const x=document.getElementById('atime');x.value=code;chooseTime('a');
 document.querySelectorAll('[data-at]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.at===code))
}
document.getElementById('atime').parentElement.hidden=true;
avChoose('m')
</script>"""))
# Kauthuma study guide. Keep the practical witness distinct from the mantra text.
svpanel=s.select_one('#sama')
svpanel.clear()
svpanel['class']=['panel','school']
svlinks=' · '.join(witness('https://www.vaidhikadharma.org/samaveda-sandhyavandanam/'+path+'/',title) for path,title in [('prata','प्रातः'),('madhyahnika','मध्याह्ने'),('sayam','सायम्')])
svmb=witness('https://sa.wikisource.org/wiki/मन्त्रब्राह्मणम्','मन्त्रब्राह्मणम् २.५.९–१४')
svvas=witness('https://vishvasa.github.io/rAmAnujIyam/kriyA/venkaTa-nAtha-shAkhA/gopAla-deshika-shAkhA/gopAla-deshikaH/Ahnikam_AhnikArtha-prakAshikA/02_abhigamanam/16_sandhyAvandanam/','विश्वासवासुकिसङ्ग्रहः · आह्निकार्थप्रकाशिका')
sv='<div id="svguide" class="school"><h2>सामवेदः · कौथुमशाखा</h2>'+yn('स्मार्तप्रयोगः । त्रिकालसन्ध्या । अध्ययनार्थं स्वरचिह्नरहितो मन्त्रपाठः ।')
sv+=details('प्रमाणानि · पाठभेदाः',yn('प्रयोगक्रमः · वैदिकधर्मः · '+svlinks)+yn('सूर्योपस्थानम् · '+svmb)+yn('गायत्रीविसर्जनस्य तुलनार्थम् · '+svvas)+en('The three Vaidika Dharma guides supply this Smārta sequence. Mantrabrāhmaṇa readings are marked separately. The Śrīvaiṣṇava comparison in Vishvas Vasuki’s collection cites Uttame śikhare for dismissal. Its ritual order is independent. This is a reading text without verified Sāmavedic accent numbers or musical notation. Spacing and sandhi have been edited. Check the marked passages with a teacher.')+yn('अग्रिमपरीक्षायै · '+witness('https://sa.wikisource.org/wiki/गोभिलगृह्यसूत्रम्/तृतीयः_प्रपाठकः','गोभिलः')+' · '+witness('https://sa.wikisource.org/wiki/खादिरगृह्यसूत्रम्','खादिरः')+' · '+witness('https://archive.org/details/sandhyavandanam00aiyagoog','B. V. Kamesvara Aiyar')))
sv+=choice('s')+'<div class="svtimes">'+''.join(f"""<button type="button" data-svt="{k}" onclick="svChoose('{k}')">{t}</button>""" for k,t in zip('mne',['प्रातःसन्ध्या','माध्याह्निकम्','सायंसन्ध्या']))+'</div>'
sv+='<div class="svjump">'+''.join(f"""<button onclick="document.getElementById('sv{i}').scrollIntoView()">{t}</button>""" for i,t in [(1,'आरम्भः'),(7,'अर्घ्यम्'),(11,'जपः'),(12,'उपस्थानम्'),(13,'दिग्वन्दनम्')])+'</div>'
def svstep(i,h,sa,eng,body):
 return f'<div class="step" id="sv{i}"><span class="badge">{i:02}</span> <b class="sanskrit">{h}</b><div class="sanskrit">{sa}</div>'+en(eng)+body+'</div>'
def sr(t):return '<div class="svr"><small>ऋष्यादिस्मरणम्</small>'+yn(t)+'</div>'
def sc(t,h='मन्त्रपाठः'):return card(h,t.replace('\n','<br/>'))
def st(*args):return vary(*(yn(t) for t in args))
sg='तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि ।\nधियो यो नः प्रचोदयात् ॥'
sgfull='ॐ भूर्भुवस्सुवः । '+sg
sp=sc('ॐ भूः । ॐ भुवः । ॐ सुवः । ॐ महः । ॐ जनः । ॐ तपः । ॐ सत्यम् ।\nॐ '+sg+'\nॐ आपो ज्योती रसोऽमृतं ब्रह्म भूर्भुवस्सुवरोम् ॥','प्राणायामः')
ssh=sc('शुक्लाम्बरधरं विष्णुं शशिवर्णं चतुर्भुजम् ।\nप्रसन्नवदनं ध्यायेत् सर्वविघ्नोपशान्तये ॥','ध्यानम्')
swater=sc('आपो हि ष्ठा मयोभुवः । ता न ऊर्जे दधातन । महे रणाय चक्षसे ।\nयो वः शिवतमो रसः । तस्य भाजयतेह नः । उशतीरिव मातरः ।\nतस्मा अरं गमाम वः । यस्य क्षयाय जिन्वथ । आपो जनयथा च नः ॥')
def sresolve(end):
 return vary(*(sc('ममोपात्तसमस्तदुरितक्षयद्वारा श्रीपरमेश्वरप्रीत्यर्थं '+t+end,'सङ्कल्पः') for t in ['प्रातःसन्ध्या','माध्याह्निकसन्ध्या','सायंसन्ध्या']))
def sgny(use):return sr('सावित्र्या विश्वामित्र ऋषिः । निचृद्गायत्री छन्दः । सविता देवता । '+use+' विनियोगः ।')
sv+=svstep(1,'आचमनम्',st('प्रातः स्नात्वा प्राङ्मुख उपविशेत् ।','मध्याह्ने उदङ्मुख उपविशेत् ।','सूर्यास्तात्पूर्वमुदङ्मुख उपविशेत् ।')+'द्विराचामेत् । प्रतिनाम जलं पिबेत् ।','Sit facing east at dawn and north at noon or before sunset. Perform two rounds of ācamana. Sip once per name, wipe the lips twice, then touch each pair right side first. Use the thumb for cheeks, ring finger for eyes, index for nostrils, little finger for ears, middle finger for shoulders and all fingers for heart and head.',sc('ॐ अच्युताय नमः । ॐ अनन्ताय नमः । ॐ गोविन्दाय नमः ॥')+yn('द्विरोष्ठौ परिमृज्य प्रथमं दक्षिणं ततो वाममङ्गं स्पृशेत् ।')+''.join(sc(t,h) for h,t in [('अङ्गुष्ठेन कपोलौ','ॐ केशव । ॐ नारायण ।'),('अनामिकया नेत्रे','ॐ माधव । ॐ गोविन्द ।'),('तर्जन्या नासापुटे','ॐ विष्णो । ॐ मधुसूदन ।'),('कनिष्ठिकया कर्णौ','ॐ त्रिविक्रम । ॐ वामन ।'),('मध्यमया स्कन्धौ','ॐ श्रीधर । ॐ हृषीकेश ।'),('सर्वाङ्गुलीभिर्हृदयं शिरश्च','ॐ पद्मनाभ । ॐ दामोदर ॥')])+ssh)
sv+=svstep(2,'प्राणायामः','यथोपदेशं मनसा मन्त्रं जपेत् ।','Recite mentally during prāṇāyāma as taught.',sp)
sv+=svstep(3,'सङ्कल्पः','दक्षिणोरौ वामहस्तं निधाय दक्षिणहस्तेनाच्छादयेत् ।','Rest the left palm face up on the right thigh, cover it with the right hand and state the resolve. Trace Oṃ in water and touch the water between the eyebrows.',sresolve('म् उपासिष्ये ।')+yn('जले प्रणवं लिखित्वा तज्जलं भ्रूमध्ये धारयेत् ।')+sc('ॐ श्रीकेशवाय नमः ॥'))
sv+=svstep(4,'मार्जनम्','ऋषिस्मरणे शिरः, छन्दःस्मरणे नासिकां देवतास्मरणे हृदयं स्पृशेत् । प्रतिपादं शिरसि प्रोक्षेत् ।','Touch head, nose and heart for seer, metre and deity. Sprinkle the head at each of the nine phrases.',sr('सिन्धुद्वीप ऋषिः । देवी गायत्री छन्दः । आपो देवताः । मार्जने विनियोगः ।')+swater+sc('ॐ भूर्भुवस्सुवः ॥'))
sv+=svstep(5,'प्राशनम्','दक्षिणहस्तेन जलं गृहीत्वा मन्त्रान्ते पिबेत् । ततो द्विराचामेत् ।','Sip the water at the end of the formula, then perform ācamana twice. The morning witness flags its reading. The noon reading असतां differs from the web transcription सतां.',vary(sc('अहश्च मा आदित्यश्च पुनातु स्वाहा ॥','प्रातः · पाठः परीक्ष्यः'),sr('विश्वेदेवा ऋषयः । अनुष्टुप् छन्दः । आपो देवताः । प्राशने विनियोगः ।')+sc('आपः पुनन्तु पृथिवीं पृथिवी पूता पुनातु माम् ।\nपुनन्तु ब्रह्मणस्पतिर्ब्रह्म पूता पुनातु माम् ।\nयदुच्छिष्टमभोज्यं यद्वा दुश्चरितं मम ।\nसर्वं पुनन्तु मामापोऽसतां च प्रतिग्रहं स्वाहा ॥','मध्याह्ने · असतामिति पाठान्तरम्'),sc('रात्रिश्च मा वरुणश्च पुनातु स्वाहा ॥','सायम्')))
sv+=svstep(6,'पुनर्मार्जनम्','आदावेकादशभिः पादैः शिरसि, ततः पादयोः, अन्ते पुनः शिरसि प्रोक्षेत् ।','Sprinkle the head for four phrases of Dadhikrāvṇo and seven of Āpo hi ṣṭhā. Sprinkle the feet at Yasya and the head again at Āpo janayathā.',sr('वामदेव ऋषिः । अनुष्टुप् छन्दः । विश्वेदेवा देवताः । पुनर्मार्जने विनियोगः ।')+sc('दधिक्राव्णो अकारिषं जिष्णोरश्वस्य वाजिनः ।\nसुरभि नो मुखा करत्प्र ण आयूंषि तारिषत् ॥')+swater)
sv+=svstep(7,'अर्घ्यप्रदानम्',st('प्राङ्मुखस्तिष्ठन् त्रिरर्घ्यं दद्यात् ।','सूर्याभिमुखो द्विरर्घ्यं दद्यात् ।','सायं सूर्याभिमुखस्त्रिरर्घ्यं दद्यात् ।'),'Offer water in cupped hands, repeating the whole mantra for each offering. Give three facing east at dawn, two towards the sun at noon and three towards the setting sun.',sgny('अर्घ्यप्रदाने')+sc(sgfull))
sv+=svstep(8,'प्रायश्चित्तार्घ्यम्','सकृत्प्राणायामं कृत्वा सङ्कल्प्यैकमर्घ्यं दद्यात् ।','Perform one prāṇāyāma, resolve to make the expiatory offering and offer once. Sprinkle water around yourself with the vyāhṛtis, then contemplate the identity of the sun, Brahman and the self.',sp+sgny('प्रायश्चित्तार्घ्यप्रदाने')+sc(sgfull)+sc('ॐ भूर्भुवस्सुवः ।','परिषेचनम्')+sc('असावादित्यो ब्रह्म ब्रह्मैवाहमस्मि ॥','ध्यानम्'))
sv+=svstep(9,'तर्पणम्','प्रतिनामाङ्गुल्यग्रैर्जलं विसृजेत् । ततः सकृदाचामेत् ।','Release water through the fingertips with each name. Perform ācamana once after both sets.', ''.join(sc('\n'.join(t+' तर्पयामि ।' for t in names.split()),h) for h,names in [('नवग्रहाः','आदित्यं सोमं अङ्गारकं बुधं बृहस्पतिं शुक्रं शनैश्चरं राहुं केतुं'),('केशवादयः','केशवं नारायणं माधवं गोविन्दं विष्णुं मधुसूदनं त्रिविक्रमं वामनं श्रीधरं हृषीकेशं पद्मनाभं दामोदरं')]))
sv+=svstep(10,'आसनं जपसङ्कल्पश्च',st('प्राङ्मुख उपविशेत् ।','उदङ्मुखस्तिष्ठेत् ।','प्रत्यङ्मुख उपविशेत् ।')+'पुरतो जलपात्रं स्थापयेत् ।','Sit facing east in the morning, stand facing north at noon or sit facing west in the evening. Place the vessel in front. Honour the seat and the earth, meditate, perform prāṇāyāma and make the resolve for japa.',sc('आब्रह्मलोकादाशेषादालोकालोकपर्वतात् ।\nये वसन्ति द्विजा देवास्तेभ्यो नित्यं नमो नमः ॥\nयस्याज्ञया जगत्स्रष्टा विरिञ्चः पालको हरिः ।\nसंहर्ता कालरुद्राख्यो नमस्तस्मै पिनाकिने ॥')+sr('मेरुपृष्ठ ऋषिः । सुतलं छन्दः । कूर्मो देवता । आसने विनियोगः ।')+sc('पृथ्वि त्वया धृता लोका देवि त्वं विष्णुना धृता ।\nत्वं च धारय मां देवि पवित्रं कुरु चासनम् ॥')+details('आसनमन्त्रान्तरम् · पाठः परीक्ष्यः',yn('अपसर्पन्तु ते भूता ये भूता भुवि संस्थिताः । ये भूता विघ्नकर्तारः ते कश्यन्तु शिवाज्ञया ॥ पद्मासनाय नमः । कूर्मासनाय नमः । आसने कूर्ममण्डले आसनाय ॐ भट् स्वाहा ॥')+en('The readings कश्यन्तु and भट् are uncertain in the transcription. Check the printed manual before using them.'))+ssh+sp+sresolve('गायत्रीमहामन्त्रजपं करिष्ये ।'))
sv+=svstep(11,'गायत्रीजपः','न्यासानन्तरं दश प्राणायामान् कुर्यात् । ततो गायत्रीमावाह्य ध्यायेत् ।','After nyāsa perform ten prāṇāyāmas. Invite Gāyatrī and meditate on her. Repeat the Sāvitrī 108 times, or 28 if unable. Count in tens on the finger joints starting with the middle joint of the ring finger.',sr('प्रणवस्य ब्रह्मा ऋषिः । देवी गायत्री छन्दः । परमात्मा देवता ।<br>भूरादिसप्तव्याहृतीनाम् अत्रिभृगुकुत्सवसिष्ठगौतमकश्यपाङ्गिरस ऋषयः । गायत्र्युष्णिगनुष्टुब्बृहतीपङ्क्तित्रिष्टुब्जगत्यश्छन्दांसि । अग्निवाय्वर्कवागीशवरुणेन्द्रविश्वेदेवा देवताः ।')+sp+sr('आयात्वित्यनुवाकस्य वामदेव ऋषिः । अनुष्टुप् छन्दः । गायत्री देवता । आवाहने विनियोगः ।')+sc('आयातु वरदा देवी अक्षरं ब्रह्मसम्मितम् ।\nगायत्रीं छन्दसां मातेदं ब्रह्म जुषस्व नः ॥\nओजोऽसि सहोऽसि बलमसि भ्राजोऽसि देवानां नामनामासि । विश्वमसि विश्वायुः सर्वमसि सर्वायुरभिभूरोम् । गायत्रीमावाहयामि ॥','आवाहनम्')+sgny('जपे')+sc('मुक्ताविद्रुमहेमनीलधवलच्छायैर्मुखैस्त्रीक्षणैर्‌\nयुक्तामिन्दुकलानिबद्धमकुटां तत्त्वार्थवर्णात्मिकाम् ।\nगायत्रीं वरदाभयाङ्कुशकशाः शुभ्रं कपालं गुणं\nशङ्खं चक्रमथारविन्दयुगलं हस्तैर्वहन्तीं भजे ॥\nयो देवः सवितास्माकं धियो धर्मादिगोचराः ।\nप्रेरयेत्तस्य यद्भर्गस्तद्वरेण्यमुपास्महे ॥','ध्यानम्')+yn('अष्टोत्तरशतवारं जपेत् । अशक्तावष्टाविंशतिवारम् ।')+sc(sgfull,'जपः · १०८ / २८'))
solar=sc('यशोऽहं भवामि ब्राह्मणानां यशो राज्ञां यशो विशाम् ।\nयशः सत्यस्य भवामि भवामि यशसो यशः ॥','मन्त्रब्राह्मणम् २.५.९')+sc('पुनर्मा यन्तु देवता या मदपचक्रमुर्महस्वन्तो महान्तो भवाम्यस्मिन् पात्रे हरिते सोमपृष्ठे ॥','२.५.१०')+sc('रूप रूपं मे दिश प्रातरह्नस्य तेजसोऽन्नमुग्रस्य प्राशिषम् ।\nअस्तु वै मयि त्वयीदमस्तु त्वयि मयीदम् ॥','२.५.११')+sc('यदिदं पश्यामि चक्षुषा त्वया दत्तं प्रभासया ।\nतेन मा भुञ्ज तेन भुक्षिषीय तेन मा विश ॥','२.५.१२')+sc('अहर्नो अत्यपीपरद्रात्रिर्नो अतिपारयत् ।\nरात्रिर्नो अत्यपीपरदहर्नो अतिपारयत् ॥','२.५.१३ · उभौ पाठौ । कालभेदे गुरूपदेशोऽनुसर्तव्यः ।')+sc('आदित्य नावमारोक्षं पूर्णामपरिपादिनीम् ।\nअच्छिद्रां पारयिष्ण्वीं शतारित्रां स्वस्तये ॥','२.५.१४')+sc('ॐ नम आदित्याय । नम आदित्याय । नम आदित्याय ॥','नमस्कारः')+yn('अनन्तरम् “उद्यन्तं त्वादित्य” इत्यस्य शेषः परीक्ष्यः ।')+details('पाठविवेकः',yn(svmb+' । अत्र मन्त्रब्राह्मणस्य क्रमः । प्रयोगग्रन्थे प्रातः सायं च पाठोऽस्पष्टः ।')+en('Both lines of 2.5.13 are shown for comparison. The first speaks of passing through the day into night, the second of passing through the night into day. Confirm their use and the evening form of 2.5.11 before recitation. The closing Udyantaṃ line is unclear in both guides.'))
mid=sc('उदु त्यं जातवेदसं देवं वहन्ति केतवः ।\nदृशे विश्वाय सूर्यम् ॥','सूर्योपस्थानम्')+sc('चित्रं देवानामुदगादनीकं चक्षुर्मित्रस्य वरुणस्याग्नेः ।\nआप्रा द्यावापृथिवी अन्तरिक्षं सूर्य आत्मा जगतस्तस्थुषश्च ॥')+sc('तच्चक्षुर्देवहितं पुरस्ताच्छुक्रमुच्चरत् ।\nपश्येम शरदः शतं जीवेम शरदः शतम् ॥')
sv+=svstep(12,'उपस्थानम्','त्रीन् प्राणायामान् कृत्वा तिष्ठन् सङ्कल्पयेत् । गायत्रीं विसृज्य सूर्यमुपतिष्ठेत् ।','Perform three prāṇāyāmas. Stand for the resolve, bid Gāyatrī farewell and address the sun. The farewell uses the reading अभ्यनुज्ञाता where the online manual has अभ्यनुज्ञानम्.',sp+sresolve('गायत्र्युपस्थानं करिष्ये ।')+sc('उत्तमे शिखरे देवि भूम्यां पर्वतमूर्धनि ।\nब्राह्मणेभ्योऽभ्यनुज्ञाता गच्छ देवि यथासुखम् ॥','गायत्रीविसर्जनम् · अभ्यनुज्ञातेति पाठान्तरम्')+vary(solar,mid,solar))
def svdirs(d):
 dirs=['पूर्वस्याम्','दक्षिणस्याम्','पश्चिमायाम्','उत्तरस्याम्']
 return ''.join(sc(t,dirs[(d+i)%4]+' दिशि') for i,t in enumerate(['सन्ध्यायै नमः ।','सावित्र्यै नमः ।','गायत्र्यै नमः ।','सरस्वत्यै नमः ।','सर्वाभ्यो देवताभ्यो नमो नमः । कामोऽकार्षीन्मन्युरकार्षीन्नमो नमः ॥']))
sv+=svstep(13,'दिग्देवतावन्दनम्','बद्धाञ्जलिः प्रदक्षिणं परिवर्तेत ।','Turn clockwise with joined hands. Begin east at dawn, north at noon and west at dusk. Return to the starting direction. Give your own family salutation, including pravara, gotra, sūtra, śākhā and name. Then honour the directions.',vary(svdirs(0),svdirs(3),svdirs(2))+yn('स्वप्रवरगोत्रसूत्रशाखानामानि यथोपदेशमुक्त्वाभिवादयेत् ।')+sc('प्राच्यै दिशे नमः । दक्षिणायै दिशे नमः ।\nप्रतीच्यै दिशे नमः । उदीच्यै दिशे नमः ।\nऊर्ध्वाय नमः । अधराय नमः । अन्तरिक्षाय नमः । भूम्यै नमः ।\nब्रह्मणे नमः । विष्णवे नमः । रुद्राय नमः । यमाय नमः ॥','दिङ्नमस्कारः'))
sv+=svstep(14,'रुद्रवन्दनम्','रुद्रं नमस्कुर्यात् ।','Offer homage to Rudra.',sc('ऋतं सत्यं परं ब्रह्म पुरुषं कृष्णपिङ्गलम् ।\nऊर्ध्वरेतं विरूपाक्षं विश्वरूपाय वै नमः ॥\nविश्वरूपाय वै नम ॐ नम इति ॥','रुद्रः'))
sv+=svstep(15,'समर्पणम्','जलं गृहीत्वा समर्पणान्ते भूमौ विसृजेत् ।','Dedicate the rite to Brahman and release the water onto the ground. With the last two verses touch water from the place of japa to the forehead.',sc('ॐ तत्सत् । ब्रह्मार्पणमस्तु ॥')+yn('जपस्थानाज्जलमादाय ललाटे धारयेत् ।')+sc('अद्या नो देव सवितः प्रजावत्सावीः सौभगम् ।\nपरा दुष्ष्वप्न्यं सुव ॥\nविश्वानि देव सवितर्दुरितानि परा सुव ।\nयद्भद्रं तन्न आ सुव ॥','सवितृप्रार्थना · तुलनीयम् ऋग्वेदः ५.८२.४–५')+st('इति प्रातःसन्ध्या ।','इति माध्याह्निकम् ।','इति सायंसन्ध्या ।'))
# Keep supplementary closing verses outside the numbered and printed sequence.
sv+=details('परिशिष्टम् · स्तोत्रश्लोकाः',yn('मूलप्रयोगाद् बहिः पृथगत्र सङ्गृहीताः श्लोकाः ।')+en('These supplementary verses are preserved for reference. In the longer sequence the Yama verses precede the Rudra prayer, the Narmadā, Savitṛ and Nārāyaṇa prayers follow it, and Kāyena vācā precedes Oṃ tat sat. They are omitted from the practice printout.')+sc('यमाय धर्मराजाय मृत्यवे चान्तकाय च ।\nवैवस्वताय कालाय सर्वभूतक्षयाय च ॥\nऔदुम्बराय दध्नाय नीलाय परमेष्ठिने ।\nवृकोदराय चित्राय चित्रगुप्ताय वै नमः ॥\nचित्रगुप्ताय वै नम ॐ नम इति ॥','यमः')+details('नर्मदाप्रार्थना · अशुद्धपाठः परीक्ष्यः',yn('नमो नमाय नमः प्रातः नमोनमाय नमो निशि । नमोऽस्तु नर्मदे तुभ्यं त्राहि मां विषसर्पतः ॥ अपसर्प सर्प भद्रं ते दूरं गच्छ महायशाः । जनमेजयस्य यज्ञान्ते आस्तीकवचनं स्मरन् ॥ जरत्कारो जरत्कारवं समुद्रं गच्छ महायशाः । आस्तीकः सत्यसन्धो मां पन्नगेभ्यो बिभ्रक्षतु ॥ पन्नगेभ्यः अभिरक्षितोऽहं नम इति ।'))+sc('नमः सवित्रे जगदेकचक्षुषे जगत्प्रसूतिस्थितिनाशहेतवे ।\nत्रयीमयाय त्रिगुणात्मधारिणे विरिञ्चिनारायणशङ्करात्मने ॥','सविता')+sc('ध्येयः सदा सवितृमण्डलमध्यवर्ती नारायणः सरसिजासनसन्निविष्टः ।\nकेयूरवान् मकरकुण्डलवान् किरीटी हारी हिरण्मयवपुर्धृतशङ्खचक्रः ॥\nशङ्खचक्रगदापाणे द्वारकानिलयाच्युत ।\nगोविन्द पुण्डरीकाक्ष रक्ष मां शरणागतम् ॥\nआकाशात्पतितं तोयं यथा गच्छति सागरम् ।\nसर्वदेवनमस्कारः केशवं प्रति गच्छति ॥\nश्रीकेशवं प्रति गच्छत्योम् नम इति ॥','नारायणः')+sc('कायेन वाचा मनसेन्द्रियैर्वा बुद्ध्यात्मना वा प्रकृतेः स्वभावात् ।\nकरोमि यद्यत्सकलं परस्मै नारायणायेति समर्पयामि ॥','समर्पणश्लोकः'),'sv-appendix')
svpanel.append(el(sv+'</div>'))
s.select_one('#comparative').insert(1,el('<div class="card"><h3>शाखा च सूत्रपरम्परा च</h3>'+yn('सामवेदे कौथुमशाखायाः स्मार्तप्रयोगः । यजुर्वेदे वैखानसप्रयोगः पृथक् सङ्ग्रहीतव्यः ।')+en('Record the Vedic branch, ritual manual and living tradition separately. A Vaikhānasa Yajurveda procedure awaits a source of its own. The Kauthuma guide represents one Smārta practice.')+'</div>'))
s.head.append(el("""<style>
#svguide{overflow-wrap:anywhere}
#svguide .svtimes,#svguide .svjump,#svguide .schoolprint{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:1em 0}
.svtimes button,.svjump button{font:clamp(.88rem,3.6vw,1.28rem)/1.6 var(--text);color:#17454a;background:#fffaed;padding:10px 3px;border:1px solid #b49460;flex:1;min-width:0}
.svtimes button[aria-pressed=true]{background:#173f49;color:#fff4dc;box-shadow:inset 0 -4px #c79454}
.svjump button{flex:none;background:none;text-decoration:underline;border:none;padding:5px}
#svguide .step{scroll-margin-top:90px}
.svr{border-inline-start:3px solid #b58947;padding:4px 14px;margin:1em 0;color:#215353}
.svr p{margin:0}.svr small{color:#864520}
#svguide .step details{border-top:1px solid #dac6a2}
</style>"""))
s.body.append(el("""<script>
function svChoose(t){document.getElementById('stime').value=t;chooseTime('s');document.querySelectorAll('[data-svt]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.svt===t))}
document.getElementById('stime').parentElement.hidden=true;svChoose('m')
</script>"""))
for k,ident in [('r','rig'),('y','bhatta'),('a','avguide'),('s','svguide')]:
 sel=s.select_one('#'+k+'time')
 sel.parent.insert_after(el(f'''<div class="schoolprint"><button type="button" onclick="printSchool('{ident}','{k}')">मुद्रणम् · Print / PDF</button><label><input id="{k}en" type="checkbox"> English</label></div>'''))
s.head.append(el('''<style>
#bhatta .mantra p{white-space:pre-line;overflow-wrap:anywhere}
#bhatta .schoolprint{flex-wrap:wrap}
#bhatta .step{overflow-wrap:anywhere}
#bhatta .step details summary{line-height:1.65}
#bhatta:has([data-hour=m]:not([hidden]) details[open]>.yFirstPrayer) .ySecondPrayer{display:none}
.schoolprint{display:flex;align-items:center;gap:1em;margin:14px 0}
.schoolprint label{margin:0}
.schoolprint input{width:auto}
.schoolprint button{background:#173f49;color:white}
@media print{#printSheet .schoolcopy .step{page-break-inside:auto!important;break-inside:auto!important}
#printSheet .schoolcopy .badge,#printSheet .schoolcopy b{break-after:avoid-page}}
</style>'''))
s.body.append(el('''<script>
function printSchool(id,k){
 const panel=document.getElementById(id);
 const copy=document.createElement('div');copy.className='schoolcopy';
 const title=document.createElement('h1');
 title.textContent=panel.querySelector('h2,h3').textContent+' · '+document.getElementById(k+'time').selectedOptions[0].text+' · अध्ययनपाठः';
 copy.append(title);
 panel.querySelectorAll('.step').forEach(step=>copy.append(step.cloneNode(true)));
 copy.querySelectorAll('#rigDik').forEach(t=>t.parentElement.remove());
 copy.querySelectorAll('[id]').forEach(t=>t.removeAttribute('id'));
 copy.querySelectorAll('[hidden],button').forEach(t=>t.remove());
 if(id==='bhatta' && copy.querySelector('.yFirstPrayer')?.closest('details')?.open) copy.querySelector('.ySecondPrayer')?.remove();
 copy.querySelectorAll('details').forEach(d=>{
 if(d.classList.contains('en-translation')&&document.getElementById(k+'en').checked)d.open=true;
 else if(!d.open || d.classList.contains('en-translation'))d.remove();
 });
 document.getElementById('printSheet').replaceChildren(copy);
 window.print()
}
</script>'''))

# Filter recitation aids only. The source panels and their references remain intact.
from copy import deepcopy
def extra(node,group='va'):
 assert node is not None
 node['data-extra']=group
 node['hidden']=''
 return node
def side(parent,word):
 return next(a for a in parent.find_all(recursive=False) if word in a.get_text())
def group_range(parent,start,end):
 items=parent.find_all(recursive=False)
 for item in items[items.index(side(parent,start)):items.index(side(parent,end))]:extra(item)
rigsteps=s.select('#rig .step')
extra(next(a for a in rigsteps[6].select('.mantra') if 'ध्येयः सदा' in a.text))
group_range(rigsteps[7],'माधवध्यानम् · विस्तरः','गायत्रीं पादशो जपेत्')
group_range(rigsteps[9],'जनार्दनस्तुतिः','आशीर्वचनम्')
group_range(rigsteps[9],'यस्य स्मृत्या च नामोक्त्या','ग्रन्थपाठः 845')
# Distinguish the prescribed recollection from an optional text for it.
for panel in s.select('#prayoga .timepanel'):
 closing=panel.select('.step')[-1]
 closing.append(extra(el('<div>'+yn('विष्णुस्मरणे स्तोत्रविकल्पः · सन्ध्याभाष्यसमुच्चयात् ।')+en('Optional verses for remembering Viṣṇu, drawn from the Samuccaya (§§600, 602). Gopīnātha gives the instruction to remember Viṣṇu.')+'</div>')))
 for word in ['केशववन्दनम्','वासुदेववन्दनम्']:
  v=deepcopy(side(rigsteps[9],word))
  del v['hidden'],v['data-extra']
  for b in v.select('button'):b.decompose()
  v.select_one('.eyebrow').append(' · §'+('600' if word.startswith('केशव') else '602'))
  closing.find_all(recursive=False)[-1].append(v)
yend=s.select('#bhatta .step')[-1]
for word,note in [('वासुदेववन्दनम्','Homage to desire, anger and the five elements. May Sandhyā protect me.'),('केशववन्दनम्','Invoke Heaven and Earth for protection. Wish well to cows and Brāhmaṇas everywhere. Give your personal greeting as taught.')]:
 block=side(yend,word)
 v=next(a for a in block.select('.mantra') if word in a.text)
 assert word in v.text and v.name=='div'
 # Place optional recitations inline at their ritual location, retaining source context in the disclosure.
 label=block.summary.get_text().replace(' · वासुदेववन्दनम्','')
 block.summary.string=label
 block.select_one('.en-translation p').string=note
 block.insert_after(extra(v.extract()))
# Restore the closing verses in sequence when requested.
app=s.select_one('#svguide .sv-appendix')
for child in list(app.find_all(recursive=False))[3:]:
 child.extract()
 if 'यमाय धर्मराजाय' in child.text:s.select_one('#sv14 .mantra').insert_before(extra(child,'other'))
 elif 'कायेन वाचा' in child.text:s.select_one('#sv15 .mantra').insert_before(extra(child))
 elif 'ध्येयः सदा' in child.text:s.select_one('#sv14').append(extra(child))
 else:s.select_one('#sv14').append(extra(child,'other'))
app.decompose()
s.select_one('#sv14 b').string='नमस्काराः'
for a in s.select('#sv1 .mantra,#sv10 .mantra'):
 if 'शुक्लाम्बरधरं' in a.text:extra(a)
 if 'आब्रह्मलोकात्' in a.text or 'आब्रह्मलोकादाशेषा' in a.text:extra(a,'other')
extra(s.select_one('#sv9'),'tarp')
s.select_one('#sv8').append(extra(el(yn('ततः सकृदाचामेत् ।') ),'noTarp'))
s.select_one('#sv10 .en-translation p').string='Sit facing east at dawn, stand facing north at noon or sit facing west at dusk. Set down the water vessel, honour the earth, perform prāṇāyāma and make the resolve for japa.'
for key in ['prayoga','rig','bhatta','svguide']:
 panel=s.select_one('#'+key)
 controls='<fieldset class="pathPrefs"><legend>प्रयोगः · स्मृतिप्रधानः पाठः</legend>'
 controls+='<label><input type="checkbox" data-opt="va"> वैष्णवस्तोत्राणि</label>'
 if key=='svguide':controls+='<label><input type="checkbox" data-opt="other"> अन्यस्तुतयः</label><label><input type="checkbox" data-opt="tarp"> नवग्रहकेशवादितर्पणम्</label>'
 controls+=en('The default reading follows the selected manual with supplementary prayers set aside. Show Vaiṣṇava verses here and in print. The choice applies across guides in this browser when storage is available. Prescribed names, ācamana and Vedic verses remain visible. This is an editorial reading aid, not a reconstruction of a single early text.'+(' Other hymns include the Yama and Savitṛ verses. Tarpaṇa for the nine planets and twelve names can be selected independently. The uncertain Narmadā text stays folded.' if key=='svguide' else ''))+'</fieldset>'
 panel.select_one('.print-toolbar' if key=='prayoga' else '.schoolprint').insert_before(el(controls))
s.head.append(el("""<style>
.pathPrefs{min-width:0;clear:both;margin:1rem 0;padding:.55rem .9rem;border:1px solid #c6a370;border-radius:6px;color:#21454a;background:#fffaed}
.pathPrefs legend{font:1.12rem/1.55 var(--text);padding:0 .45em;color:#79442a}
.pathPrefs label{display:inline-flex;align-items:center;gap:.55rem;min-height:44px;margin:0 1em 0 0;cursor:pointer;font:1.15rem/1.6 var(--text)}
.pathPrefs input{accent-color:#17474a;width:1.15rem;height:1.15rem;margin:0}
.pathPrefs details{margin:.2em 0}
[data-extra][hidden]{display:none!important}
@media print{.pathPrefs{display:none!important}}
</style>"""))
s.body.append(el("""<script>
(()=>{
 const flags={va:false,other:false,tarp:false};
 for(const k in flags){try{flags[k]=localStorage.getItem('sandhya.extra.'+k)==='1'}catch{}}
 function refresh(){
 document.querySelectorAll('.pathPrefs input').forEach(x=>x.checked=flags[x.dataset.opt]);
 document.querySelectorAll('main [data-extra]').forEach(x=>x.hidden=x.dataset.extra==='noTarp'?flags.tarp:!flags[x.dataset.extra]);
 let i=0;document.querySelectorAll('#svguide .step').forEach(x=>{if(!x.hidden)x.querySelector('.badge').textContent=String(++i).padStart(2,'0')});
 }
 document.querySelectorAll('.pathPrefs input').forEach(x=>x.onchange=()=>{
 const k=x.dataset.opt;flags[k]=x.checked;try{localStorage.setItem('sandhya.extra.'+k,x.checked?'1':'0')}catch{}refresh()});
 refresh();
})();
</script>"""))

trikala=r'''<style>
#rig>p .readbase{float:none;display:inline-block;margin:4px 2px;padding:8px}#rig .schoolprint{clear:both;flex-wrap:wrap}#rig .schoolprint label{white-space:nowrap}
#rig .tri{clear:both;margin:1em auto 1.4em;border-block:3px double #bc955f;padding:12px 0}
#rig .tri-times,#rig .tri-jumps{display:flex;justify-content:center;gap:6px}
#rig .tri-times button{flex:1;min-width:0;min-height:54px;font:clamp(1rem,2.2vw,1.35rem)/1.5 var(--text);color:#183f48;border:1px solid #b8955e;background:#fffaed;padding:8px 2px}
#rig .tri-times button[aria-pressed=true]{background:#173f49;color:#fff0c3;box-shadow:inset 0 -4px #d89d48;border-color:#173f49}
#rig .tri h3{margin:14px auto 6px;text-align:center;color:#832f21;font:700 1.55rem/1.5 Eczar,serif}
#rig .tri-jumps button{background:none;border:none;text-decoration:underline;text-underline-offset:5px;color:#225353;font:1.07rem/1.6 var(--text);padding:6px}
#rig .tri-jumps{flex-wrap:wrap;gap:0 12px}
#rig .tri-note{text-align:center;font:1rem/1.7 var(--text);color:#675236;margin:6px 0}
#rig .step{scroll-margin-top:88px}
#rig .tri button:focus-visible{outline:3px solid #b9512e;outline-offset:2px}
@media(max-width:440px){#rig .tri-times button{font-size:clamp(.82rem,4vw,1rem)}#rig .tri-jumps button{font-size:.97rem;padding:5px 2px}#rig .tri h3{font-size:1.25rem}}
</style>
<script>
(()=>{
 const rig=document.getElementById('rig'),pick=document.getElementById('rtime');
 const steps=Array.from(rig.querySelectorAll('.step'));
 const groups=[
 ['m','प्रातःसन्ध्या','सूर्यश्च','अप्सु','मैत्रोपस्थानम्','मित्रस्य',718,839],
 ['n','माध्याह्निकम्','आपः पुनन्तु','अप्सु','सूर्योपस्थानम्','उदु त्यम्',871,875],
 ['e','सायंसन्ध्या','अग्निश्च','भूमौ','वरुणोपस्थानम्','इमं मे वरुण',720,203]];
 const box=document.createElement('div');box.className='tri';
 box.innerHTML='<div class="tri-times" role="group" aria-label="सन्ध्याकालः"></div><h3 aria-live="polite"></h3><div class="tri-jumps"></div><p class="tri-note"></p>';
 pick.parentElement.hidden=true;
 rig.querySelector('h2').after(box);
 const times=box.querySelector('.tri-times'),jumps=box.querySelector('.tri-jumps');
 const buttons=groups.map(([code,title])=>{
  const b=document.createElement('button'); b.type='button'; b.textContent=title;
  b.onclick=()=>{pick.value=code;pick.dispatchEvent(new Event('change',{bubbles:true}))};
  times.append(b);return b;
 });
 function apply(){
  const idx=pick.selectedIndex;
  const [code,title,water,offering,worship,opening,refWater,refUp]=groups[idx];
  buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(idx===i)));
  box.querySelector('h3').textContent=title+' · '+worship+' · '+opening;
  box.querySelector('.tri-note').textContent=code==='m'?'प्रातःसन्ध्यायाः क्रमः ।':code==='n'?'माध्याह्निकम् · सामान्याङ्गानि प्रातःसन्ध्यावत् ।':'सायंसन्ध्या · सामान्याङ्गानि प्रातःसन्ध्यावत् । वारुण्यावृचौ खण्डराजदीक्षितमतानुसारम् ।';
  jumps.replaceChildren();
  for(const [i,label] of [[3,'जलप्राशनम् · '+water],[6,'अर्घ्यम् · '+offering],[8,'उद्वासनम् · उपस्थानम्'],[9,'दिग्वन्दनम्']]){
   const b=document.createElement('button');b.type='button';b.textContent=label;
   b.onclick=()=>{steps[i].tabIndex=-1;steps[i].focus({preventScroll:true});steps[i].scrollIntoView({block:'start'})};
   jumps.append(b);
  }
  for (const [i,name,ref] of [[3,'जलप्राशनम् · '+water,refWater],[6,'अर्घ्यदानम् · '+offering,738],[8,'उद्वासनम् · '+worship,refUp]]){
   steps[i].querySelector('b').textContent=name;
   const b=steps[i].querySelector('.readbase');b.textContent='मूलम् §'+ref;b.onclick=()=>readBase(ref);
  }
  steps[9].querySelector('b').textContent=idx?'दिग्वन्दनम् · प्रातःसन्ध्यावत्':'दिग्वन्दनम्';
  steps[3].querySelectorAll('details').forEach(d=>{if(d.querySelector('summary').textContent.includes('721'))d.hidden=idx!==0});
  steps[3].querySelector('.en-translation p').textContent=['At dawn use Sūryaś ca.','At midday use Āpaḥ punantu.','At dusk use Agniś ca.'][idx]+' Sip water afterwards. The Taittirīya parallel is for comparison.';
  steps[8].querySelector('.en-translation p').textContent='Dismiss Gāyatrī with Uttame śikhare. '+['At dawn follow §§839–845, facing east for Mitra. The four Mitra verses follow §§188–197.','At noon recite the solar verses with arms raised. See §§875–877.','At dusk the two Varuṇa verses follow Khaṇḍarāja’s Dīpikā, §§201–204.'][idx];
 }
 pick.addEventListener('change',apply);apply();
})();
</script>
'''
page.write_text(str(s).replace('const copy=panel.cloneNode(true);',"const copy=panel.cloneNode(true);copy.querySelectorAll('[data-extra][hidden]').forEach(x=>x.remove());").replace('</body>',trikala+'</body>'),encoding='utf8')
