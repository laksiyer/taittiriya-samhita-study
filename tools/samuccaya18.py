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
y='<div id="bhatta" class="school"><h3>तैत्तिरीयसन्ध्याप्रयोगः · भट्टोजिदीक्षितः</h3>'+choice('y')+en('This separate guide follows the short Taittirīya commentary. Open the linked paragraphs for its exact wording. Expanded chants come from the existing Taittirīya collection and the Śrīkṛṣṇa commentary where marked. A textual reference is not a verified oral reading. Neither the other commentaries nor Gopīnātha are merged into the procedural order.')
y+=step(1,'सङ्कल्पः · मार्जनम्',1573,'आचम्य प्राणानायम्य कालानुसारं सङ्कल्प्य तिसृभिर्ऋग्भिर्मार्जनं कुर्यात् ।','Sip water, perform prāṇāyāma, resolve to perform the appropriate Sandhyā and sprinkle with the three verses.',noon(2))
y+=step(2,'मन्त्राचमनम्',1577,'काले निर्दिष्टेन मन्त्रेण जलं पीत्वा द्विराचामेत् ।','Drink with the mantra for this time and perform ācamana twice. See also §§1578–79.',water)
y+=step(3,'पुनर्मार्जनम्',1580,'दधिक्राव्ण इति । पुनरापो हि ष्ठेति तिस्रः । ततो हिरण्यवर्णा इति चतस्रः ।','Sprinkle with Dadhikrāvan, repeat the three water verses and continue with the four Hiraṇyavarṇā verses. See §§1582–86.',raw(1210)+''.join(noon(i) for i in [2,6,7,8,9]))
y+=step(4,'अघमर्षणम् · अर्घ्यम्',1587,'द्रुपदादिवेत्यघमर्षणम् । '+'प्रातः सायं च गायत्र्यार्घ्यं दद्यात् । मध्याह्ने तु हंसः शुचिषदिति ।','Use Drupadād iva for purification. For the offering use Gāyatrī morning and evening, Haṃsaḥ śuciṣat at noon.',noon(17)+vary(gay,noon(26),gay))
y+=step(5,'प्रदक्षिणा · आवाहनम् · जपः',1592,'असावादित्यो ब्रह्मेति प्रदक्षिणा । आयातु वरदा । ओजोऽसि । ततः प्राणायामः ।','Circumambulate with Asāv ādityo brahma. Invoke Gāyatrī and perform prāṇāyāma. Read the discussion of the seven utterances, Gāyatrī and its head in §§1595–98.',noon(20)+noon(21)+noon(0)+gay+refpass(1597))
y+=step(6,'सूर्योपस्थानम्',1599,'प्रातर्मैत्रैर्मन्त्रैः । मध्याह्ने ऊर्ध्वबाहुः । सायं वारुणैः ।','Address Mitra in the morning, raise the arms for the midday solar verses, and address Varuṇa in the evening. See §§1599–1617.',vary(raw(1456)+en('The Taittirīya reading with śravas and satyam differs from the Bahvṛca reading in ṚV 3.59.6. See also Bhattoji §1600.')+''.join(take('morning',i) for i in [19,20]),raw(1466)+noon(23)+noon(24)+noon(25)+raw(1482),take('evening',18)+take('evening',19)+raw(1444)+raw(1446,1448)+raw(1451)))
y+=step(7,'दिग्वन्दनम् · विसर्जनम्',1603,'नमः प्राच्यै दिश इत्यादि । उत्तमे शिखरे इति ।','The directional and dismissal passages occur after the morning verses in this commentary. Their use at all three times here follows the comparative arrangement. Śrīkṛṣṇa explicitly specifies directional worship at all three times.', cite(1488,'सन्ध्यात्रये')+''.join(noon(i) for i in range(31,39))+noon(27))+'</div>'
s.select_one('#sbs h2').insert_after(el(details('तैत्तिरीयप्रयोगः · भट्टोजिदीक्षितः',y,'yguide')))
r='<section class="panel school" id="rig"><h2>बह्वृचसन्ध्याप्रयोगः</h2><p>सन्ध्यामन्त्रवृत्तिः · अध्ययनपाठः　'+cite(620)+'　'+cite(14,'मन्त्रार्थदीपिका')+'　'+cite(355,'पद्धतिभाष्यम्')+'</p>'+choice('r')
r+=en('Working sequence based on the third Bahvṛca text, attributed to Madhvācārya in the collection. It gives a detailed morning account and a shorter midday account. Shared steps at other times are editorial cross-references. The evening Varuṇa pair and second morning Mitra verse come from Khaṇḍarāja. For the non-Ṛgvedic formulas, follow your own tradition. Any Taittirīya parallels below are for comparison only.')
r+=details('पाठप्रमाणम् · VedaWeb',f'<p>Each numbered Ṛc includes the accented Roman reading from <a href="{veda}">Cologne VedaWeb, Aufrecht version</a>, modified by Dieter Gunkel and Kevin M. Ryan, CCeH. Line breaks and punctuation added. <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> applies to these excerpts. The linked Sanskrit Wikisource readings supply the Devanāgarī. The two witnesses may differ in accent, sandhi and spelling.</p>')
# The three Bahvrca witnesses differ in placement and extent.
def chant(i,title):
 t=re.sub(r'-\s*','',src[i]).replace('\n\n',' ').replace('श्चमा ','श्च मा ').replace('यदह्नापाप','यदह्ना पाप').replace('योनौसूर्ये','योनौ सूर्ये').replace('।',' । ').replace('॥',' ॥')
 t=re.sub(r' +',' ',t).replace(' । ',' ।\n')
 return card(title+' '+cite(i),t)
def recall(t,i):
 return '<div class="rishyadi-step-note"><h5 class="recite-kicker sanskrit">ऋष्यादिस्मरणम् · विनियोगः</h5><p class="sanskrit recite-source">'+t+' '+cite(i)+'</p></div><h5 class="recite-kicker sanskrit mantra-heading">मन्त्रपाठः</h5>'
drink=vary(*(chant(i,'बह्वृचसन्ध्यापद्धतिभाष्यम्') for i in (486,607,613)))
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
closing=card('देवतावन्दनम् · पदविस्तारः '+cite(845),'सर्वाभ्यो देवताभ्यो नमः ।')+card('पद्धतिभाष्यम् '+cite(580),'कामोऽकार्षीत् । मन्युरकार्षीत् ।')+details('पद्धतिभाष्यम् · उत्तरपाठः',refpass(580))
closing+='<label class="sanskrit">दिग्वन्दनम् · अन्यतरः पाठः<select id="rigDik" onchange="document.getElementById(\'dikLong\').hidden=this.value!==\'long\';document.getElementById(\'dikShort\').hidden=this.value!==\'short\'"><option value="long">दीपिका · सप्त दिशः</option><option value="short">मन्त्रवृत्तिः · चतस्रो दिशः</option></select></label><div id="dikLong">'+longform+'</div><div id="dikShort" hidden>'+shortform+'</div>'
closing+='<p class="sanskrit">अन्तरिक्षं च भूमिं च दण्डवत्प्रणमेत् ।</p>'+cite(847)+details('पाठान्तरम् · पद्धतिभाष्यम्', ''.join(refpass(i) for i in range(575,580)))+details('अन्ये मन्त्राः · तच्छं योः · नमो ब्रह्मणे',extra+cite(855)+cite(856))

r+=step(1,'आचमनम्',691,'प्रक्षालितपाणिपादः प्राङ्मुख आसीन आचामेत् । आचमनक्रमौ ग्रन्थे द्रष्टव्यौ ।','Wash hands and feet and sit facing east. The commentary describes the Keśava names and the Vedic form. See the complete instructions below, including the repetition rule.',refpass(691)+refpass(699)+refpass(701))
r+=step(2,'प्राणायामः',702,'व्याहृतिपूर्विकां गायत्रीं शिरसा सह जपेत् ।','Recite the Gāyatrī preceded by the vyāhṛtis and followed by the head formula. See the source for the threefold repetition.',card('ऋष्यादिस्मरणम्',src[702].split('—',1)[1].split('प्राणायामलक्षण')[0])+refpass(703)+card('व्याहृतयः · पदविस्तारः','ॐ भूः । ॐ भुवः । ॐ स्वः । ॐ महः । ॐ जनः । ॐ तपः । ॐ सत्यम् ।')+ch('3.62.10')+card('शिरः · समुच्चयः §७४७','ओमापो ज्योती रसोऽमृतं ब्रह्म भूर्भुवः स्वरोम् ।')+refpass(711))
r+=step(3,'मार्जनम्',713,'आपो हि ष्ठेति तिसृभिर्ऋग्भिर्मार्जनम् ।','Sprinkle with the opening three verses of the water hymn.', ''.join(ch('10.9.'+str(i)) for i in range(1,4)))
r+=step(4,'जलप्राशनम्',718,vary('सूर्यश्चेति ।','आपः पुनन्त्विति ।','अग्निश्चेति ।')+'तत आचमनम् ।','Drink water with the formula for the time of day, then sip as prescribed. The expanded Yajurvedic parallel is supplied separately for comparison.',drink+refpass(720)+refpass(721)+details('तुलनार्थम् · तैत्तिरीयपाठः',water))
r+=step(5,'आपः · उत्तराः षडृचः',723,'शं नो देवीरित्याद्याः षडृचः । ततः सस्रुषीरिति परिशिष्टमन्त्रः ।','Continue with verses 4–9. The supplementary Sasruṣīḥ is discussed separately. Its transcription needs checking.', ''.join(ch('10.9.'+str(i)) for i in range(4,10))+refpass(511)+refpass(732))
r+=step(6,'अघमर्षणम्',733,'जलपूर्णं हस्तं नासिकाग्रे समर्प्य ऋतं चेति तिस्र ऋचः पठित्वा जलं वामे क्षितौ क्षिपेत् ।','Bring the hand holding water near the nose. After the three verses, cast the water on the ground to the left.',refpass(733)+''.join(ch('10.190.'+str(i)) for i in range(1,4)))
r+=step(7,'अर्घ्यदानम्',738,'आचम्य प्राणानायम्य तिष्ठन्नर्घ्यत्रयं दद्यात् । '+vary('अप्सु ।','अप्सु ।','भूमौ ।')+'प्रत्यर्घ्यं प्रति चक्ष्वेति ।','After ācamana and prāṇāyāma, stand and give three offerings. Direct them into water at dawn and noon, onto the ground at dusk. The commentary cites Prati cakṣva for each. A fourth is discussed separately for a missed time.',refpass(751)+ch('3.62.10')+ch('7.104.25')+refpass(746)+refpass(765))
r+=step(8,'आवाहनम् · गायत्रीजपः',766,'असावादित्यो ब्रह्मेति प्रदक्षिणम् । आयात्विति गायत्रीमावाह्य न्यासं ध्यानं च कृत्वा गायत्रीं जपेत् ।','Circumambulate, invoke Gāyatrī and follow the nyāsa and meditation of your lineage. The extended treatment occupies §§766–839. The commentary distinguishes the three pādas.',invite+refpass(768)+cite(769,'न्यासध्यानक्रमः')+refpass(835)+refpass(836)+ch('3.62.10')+details('तुलनार्थम् · तैत्तिरीयपाठः',noon(20)))
r+=step(9,'उद्वासनम् · उपस्थानम्',839,'उत्तमे शिखर इति गायत्रीमुपसंहरेत् । '+vary('जातवेदसे इति । ततः सन्ध्यादिदेवताः प्रणम्य मित्रस्येति प्राङ्मुखः सूर्यमुपतिष्ठेत ।','ऊर्ध्वबाहुः समाहितः सौरमन्त्रान् जपेत् ।','वारुण्यावृचौ · खण्डराजदीक्षितमतम् ।'),'Dismiss Gāyatrī with Uttame śikhare. Morning follows §§839–845 with the second Mitra verse from §190. At noon see §§875–877. For evening see §§201–204 of the Dīpikā.',dismiss+details('तुलनार्थम् · तैत्तिरीयपाठः',noon(27))+vary(ch('1.99.1')+refpass(842)+card('सन्ध्यादिवन्दनम् · पदविस्तारः','ॐ सन्ध्यायै नमः । ॐ गायत्र्यै नमः । ॐ सावित्र्यै नमः । ॐ सरस्वत्यै नमः ।')+ch('3.59.6')+ch('3.59.7'),cite(875)+''.join(ch(k) for k in ['1.50.1','1.115.1','7.66.16','4.40.5'])+refpass(877),cite(203)+ch('1.25.19')+ch('1.24.11')))
r+=step(10,'नमस्कारः',845,'देवताः प्रणम्य प्राच्यादिदिशो नमस्कुर्यात् ।','The morning conclusion is shown here as a reference at all times. Salute the deities and directions, then prostrate. See the commentary for the further salutations.',closing+refpass(845)+refpass(846)+refpass(847)+cite(849,'उत्तरग्रन्थः'))+'</section>'
s.select_one('#rig').replace_with(el(r))
js=s.body.find('script').string
js.replace_with(js.replace("'atharva','rig'","'sbs','atharva','rig'").replace("const av=id==='atharva';","const av=id==='atharva';").replace("document.querySelector('header p').textContent=av?", "document.querySelector('header p').textContent=id==='rig'?'सन्ध्याभाष्यसमुच्चयः · सन्ध्यामन्त्रवृत्तिः':id==='sbs'?'सन्ध्याभाष्यसमुच्चयः':av?").replace("document.querySelector('header div').textContent=av?", "document.querySelector('header div').textContent=id==='rig'?'बह्वृचपरम्परा':id==='sbs'?'बह्वृचाः · तैत्तिरीयाः':av?")+'''
function chooseTime(k){
 const t=document.getElementById(k+'time').value;
 document.querySelectorAll((k==='r'?'#rig':'#bhatta')+' [data-hour]').forEach(a=>a.hidden=a.dataset.hour!==t)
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
for k,ident in [('r','rig'),('y','bhatta')]:
 sel=s.select_one('#'+k+'time')
 sel.parent.insert_after(el(f'''<div class="schoolprint"><button type="button" onclick="printSchool('{ident}','{k}')">मुद्रणम् · Print / PDF</button><label><input id="{k}en" type="checkbox"> English</label></div>'''))
s.head.append(el('''<style>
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
 copy.querySelectorAll('details').forEach(d=>{
 if(d.classList.contains('en-translation')&&document.getElementById(k+'en').checked)d.open=true;
 else if(!d.open || d.classList.contains('en-translation'))d.remove();
 });
 document.getElementById('printSheet').replaceChildren(copy);
 window.print()
}
</script>'''))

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
  steps[8].querySelector('.en-translation p').textContent='Dismiss Gāyatrī with Uttame śikhare. '+['At dawn follow §§839–845, facing east for Mitra. The second Mitra verse follows §190.','At noon recite the solar verses with arms raised. See §§875–877.','At dusk the two Varuṇa verses follow Khaṇḍarāja’s Dīpikā, §§201–204.'][idx];
 }
 pick.addEventListener('change',apply);apply();
})();
</script>
'''
page.write_text(str(s).replace('</body>',trikala+'</body>'),encoding='utf8')
