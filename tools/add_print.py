# Print extension for Sandhyavandanam site
from pathlib import Path

def apply_print(page):
    page=Path(page)
    s=page.read_text(encoding='utf-8')
    if 'id="printPrayoga"' in s:
        return
    marker='<div class="timepanel" data-time="noon">'
    assert marker in s, 'Missing prayoga panels'
    tools='''<div class="card print-toolbar" role="group" aria-label="Print the selected Sandhyavandanam procedure"><div><strong class="sanskrit">प्रयोगमुद्रणम्</strong><p class="quiet">Print the selected प्रातः / मध्याह्न / सायं procedure or save it as a PDF. The Sanskrit is always included.</p></div><label class="print-option"><input id="printEnglish" type="checkbox"> Include English translation and explanation</label><button type="button" id="printPrayoga">🖨 Print / Save as PDF</button><p class="quiet">In the browser print dialog, choose “Save as PDF” as the destination. Only the selected prayoga is printed.</p></div>'''
    s=s.replace(marker,tools+marker,1)
    s=s.replace('</main><script>', '</main><article id="printSheet" aria-hidden="true"></article><script>',1)
    css=r'''
/* v6: readable A4/Letter print layouts for Sanskrit-first prayoga handouts */
.print-toolbar{display:flex;flex-wrap:wrap;align-items:center;gap:14px;justify-content:space-between;background:#fbf7ec;border-color:#dfcfb0}
.print-toolbar>div{flex:1 1 260px}.print-toolbar .quiet{margin:3px 0}
.print-toolbar button{background:#274f43;color:#fff;border-color:#274f43;min-height:46px}
.print-option{display:flex;align-items:center;gap:9px;cursor:pointer;flex:1 1 220px;font-size:.91rem}
.print-option input{width:21px;height:21px;accent-color:#274f43;margin:0}
#printSheet{display:none}
@page{size:A4;margin:16mm 14mm 17mm}
@media print{
  html,body{background:#fff!important;color:#111!important;margin:0!important;padding:0!important}
  body>header,body>main{display:none!important}
  body>#printSheet{display:block!important;position:static!important;padding:0!important;margin:0!important;max-width:none!important}
  #printSheet .print-head{border-bottom:1px solid #7b7b7b;padding-bottom:10px;margin-bottom:14px}
  #printSheet h1{font:700 21pt/1.5 "Krishna Sanskrit","Noto Serif Devanagari","Nirmala UI",serif;margin:0;color:#222}
  #printSheet .print-subtitle{font:10pt/1.5 system-ui,sans-serif;color:#444;margin:4px 0}
  #printSheet .step{border:0!important;border-bottom:1px solid #ddd!important;box-shadow:none!important;background:#fff!important;border-radius:0!important;padding:11px 0 13px!important;margin:0!important;break-inside:avoid-page;page-break-inside:avoid}
  #printSheet .step .badge{background:none!important;color:#444!important;padding:0!important;margin-right:7px}
  #printSheet .step>b{font-size:13pt!important;line-height:1.8!important}
  #printSheet .sanskrit{font-family:"Krishna Sanskrit","Noto Serif Devanagari","Nirmala UI",serif!important}
  #printSheet .ritual-source{font-size:11.5pt!important;line-height:1.95!important;color:#111!important;white-space:normal!important}
  #printSheet .mantra,#printSheet .ritual-mantra{max-width:none!important;break-inside:avoid-page;page-break-inside:avoid;border:1px solid #ddd!important;background:#fff!important;box-shadow:none!important;margin:12px 0!important;padding:11px 13px!important}
  #printSheet .mantra .sanskrit,#printSheet .ritual-mantra .sanskrit{font-size:15pt!important;line-height:2.15!important;color:#44272d!important;letter-spacing:0!important}
  #printSheet .mantra.shloka .sanskrit,#printSheet .ritual-mantra.shloka .sanskrit{color:#5e462b!important}
  #printSheet .en-translation{border:0!important;margin:10px 0!important;padding:0!important;background:#fff!important;break-inside:avoid-page}
  #printSheet .en-translation summary{display:none!important}
  #printSheet .en-translation[open]>*:not(summary){display:block!important;color:#333!important;font-size:10pt!important;line-height:1.5!important}
  #printSheet .badge,.print-note{font-size:9pt!important}
  #printSheet a{color:#111!important;text-decoration:none!important}
  #printSheet button,#printSheet .recite-toolbar,#printSheet .print-toolbar{display:none!important}
  #printSheet .print-footer{font:9pt/1.4 system-ui,sans-serif;color:#555;border-top:1px solid #aaa;margin-top:15px;padding-top:7px}
  #printSheet .quiet{font-size:9pt!important;color:#555!important}
}
'''
    s=s.replace('</style>',css+'</style>',1)
    js=r'''
// Print only the selected procedure; the visible study website remains unchanged.
function printCurrentPrayoga(){
  const t=document.getElementById('time').value;
  const names={morning:'प्रातःसन्ध्या',noon:'माध्याह्निकसन्ध्या',evening:'सायंसन्ध्या'};
  const panel=document.querySelector('.timepanel[data-time="'+t+'"]');
  if(!panel){window.alert('No procedure selected.');return;}
  const bilingual=document.getElementById('printEnglish').checked;
  const sheet=document.getElementById('printSheet');
  sheet.replaceChildren();
  const head=document.createElement('div');head.className='print-head';
  const title=document.createElement('h1');title.textContent='सन्ध्यावन्दनप्रयोगः · '+names[t];
  const sub=document.createElement('p');sub.className='print-subtitle';sub.textContent='तैत्तिरीयशाखा · संस्काररत्नमाला (श्रीगोपीनाथदीक्षितः) · '+(bilingual?'Sanskrit with optional English explanations':'Sanskrit chanting/study copy');
  head.append(title,sub);sheet.append(head);
  // Select actual procedure only: unlike display, never include other times, menus, or site navigation.
  const copy=panel.cloneNode(true);
  copy.classList.remove('hidden');copy.removeAttribute('data-time');
  copy.querySelectorAll('details.en-translation').forEach(d=>{
    if(bilingual){d.setAttribute('open','');}else{d.remove();}
  });
  copy.querySelectorAll('button,select,input').forEach(el=>el.remove());
  sheet.append(copy);
  const foot=document.createElement('p');foot.className='print-footer';foot.textContent='अध्ययनप्रति: Saṃskāraratnamālā (print-checked source). Editorial expanded mantras are identified in the study edition. Verify ritual tradition and recitation details with your teacher.';sheet.append(foot);
  window.print();
}
document.getElementById('printPrayoga').addEventListener('click',printCurrentPrayoga);
'''
    s=s.replace('</script></body></html>',js+'</script></body></html>',1)
    assert s.count('id="printPrayoga"')==1
    assert s.count('id="printSheet"')==1
    page.write_text(s,encoding='utf-8')

if __name__=='__main__':
    apply_print(Path(__file__).resolve().parent.parent/'sandhyavandanam'/'index.html')
