"""Format both Śaunaka witnesses after the base portal rebuild."""
from pathlib import Path
from bs4 import BeautifulSoup as BS
import re
page=Path(__file__).resolve().parents[1]/'sandhyavandanam/index.html'
s=BS(page.read_text(encoding='utf8'),'html.parser')
a=s.select_one('#atharva')
src=a.select_one('#av-primary')
art=a.article
def el(name,cls='',text=''):
 t=s.new_tag(name)
 if cls:t['class']=cls.split()
 if text:t.string=text
 return t
def fold(title,cls=''):
 d=el('details',cls);d.append(el('summary','',title));return d
def wrap(t,title,cls=''):
 d=fold(title,cls);t.insert_before(d);d.append(t.extract());return d
def verse(t):
 t.name='p';t['class']=['sanskrit','av-verse']
 if t.code:t.code.unwrap()
def group(parent,i,j,title):
 d=fold(title,'av-info')
 for t in parent[i:j]:d.append(t.extract())
 return d
for x in a.select('blockquote p'):
 if x.text.startswith('[!'):x.contents[0].replace_with(x.contents[0].split('\n',1)[-1])
for t in a.select('p'):
 m=re.fullmatch(r'<details><summary>(.*?)</summary>',t.text)
 if not m:continue
 v=t.find_next_sibling();end=v.find_next_sibling()
 assert end.text=='</details>'
 if v.name=='pre':v.name='p';v.code.unwrap()
 d=wrap(v,m[1].split(' (retain')[0],'av-iast')
 t.decompose();end.decompose()
for t in src.select('p'):
 if t.text.startswith('English translation:'):
  sans=t.find_previous_sibling()
  sans['class']=['sanskrit','av-prose']
  t.strong.decompose();wrap(t,'English translation','en-translation')
 if t.strong and t.text.startswith('प्रयोगे निर्दिष्टाः'):t['class']=['av-heading']
for d in src.select('.av-iast'):
 if not d.summary.text.startswith('Accented'):continue
 v=d.find_previous_sibling();h=v.find_previous_sibling();assert h.strong
 h['class']=['av-caption'];verse(v)
 box=el('div','av-block mantra');h.insert_before(box)
 for item in (h,v,d):box.append(item.extract())
for p in a.select('p'):
 if p.text.startswith('Textual note:'):
  if p.strong or p.em:(p.strong or p.em).decompose()
  wrap(p,'पाठटिप्पणी · Textual note','av-notes')
src.summary.string='अथर्ववेदपरिशिष्टम् ४१ · मूलपाठः'
intro=src.find_all(recursive=False)
idx=next(i for i,x in enumerate(intro) if x.name=='h2')
src.summary.insert_after(group(intro,1,idx,'पाठपरिचयः · Source and editorial notes'))
for t in src.select('h2,h3'):
 if t.text.startswith('४१.'):t.string=t.text.translate(str.maketrans('0123456789','०१२३४५६७८९'))
a.select_one('.notice').decompose()
art.select_one('.source-note').decompose()
alltags=art.find_all(recursive=False)
ix=lambda prefix:next(i for i,t in enumerate(alltags) if t.name=='h2' and t.text.startswith(prefix))
k=ix('प्रयोगक्रमः');j=ix('मन्त्रसङ्ग्रहः');l=ix('Other cited')
guide=group(alltags,k,j,'प्रयोगक्रमः · प्रातः, मध्याह्ने, सायम्')
notes=group(alltags,0,k,'सम्पादकीयम् · Sources and textual status')
more=group(alltags,l,-1,'अनुसन्धेयाः प्रश्नाः · Further study')
notes.append(alltags[j+1].extract());alltags[j].decompose()
art.insert(0,guide);art.insert(1,src.extract());art.append(notes);art.append(more)
sel=el('select');sel['id']='av-jump'
sel.append(el('option','','मन्त्रसङ्ग्रहः · मन्त्रं चिनुत'))
sel.option['value']=''
bar=el('div','av-bar')
bar.append(el('span','', 'अध्ययनार्थं पाठः । देवनागरीपाठे स्वरचिह्नानि न सन्ति । स्वरयुक्तः पाठः IAST इति चिह्निते विभागे द्रष्टव्यः ।'))
bar.append(sel);src.insert_after(bar)
sel['aria-label']='मन्त्रसङ्ग्रहः'
sel['onchange']="if(this.value){document.getElementById(this.value).focus();this.selectedIndex=0}"
for i,h in enumerate(art.find_all('h3',recursive=False)):
 h['id']='av-chant-'+str(i);h['tabindex']='-1'
 title,ref=h.text.split(' · ',1)
 opt=el('option','',title);opt['value']=h['id'];sel.append(opt)
 h.string=title;h.append(el('span','',ref))
 block=el('section','av-block mantra')
 h.insert_before(block)
 for x in [h]+h.find_next_siblings():
  if x is not h and x.name=='h3' or x is notes:break
  if x.name=='pre':
   if x.text.startswith('['):
    x.name='p';x.code.unwrap();x['class']=['av-pending']
   else:verse(x)
  if x.text.startswith('देवनागरी ('):x.decompose();continue
  if x.text.startswith('Pratīka:'):
   x.strong.string='प्रतीकम् · ';x['class']=['av-ref']
  block.append(x.extract())
assert len(a.select('.av-verse'))==24 and len(a.select('.av-iast'))==77
assert len(a.select('.en-translation'))==53
s.head.append(BS('<link rel="stylesheet" href="art/atharva.css"/>','html.parser').link)
js=s.body.find('script').string
js.replace_with(js.replace('function show(id){',"""function show(id){
 const av=id==='atharva';
 document.querySelector('header p').textContent=av?'अथर्ववेदपरिशिष्टम् ४१ · सन्ध्योपासनविधिः':'श्रीगोपीनाथदीक्षितविरचिता संस्काररत्नमाला';
 document.querySelector('header div').textContent=av?'शौनकशाखा':'तैत्तिरीयशाखा';
 """))
page.write_text(str(s),encoding='utf8')
