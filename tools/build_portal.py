#!/usr/bin/env python3
'Rebuild bilingual Taittirīya page, then integrate comparative Vedic traditions.'
from pathlib import Path
import subprocess,html,re,mistune
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['python',str(ROOT/'tools'/'build_sandhya.py')],check=True)
page=ROOT/'sandhyavandanam'/'index.html'
s=page.read_text(encoding='utf-8')
# Collapsed by default, both Sanskrit acknowledgment and English within the same section.
start=s.index('<section class="ack" id="gratitude">');end=s.index('</section>',start)+len('</section>')
old=s[start:end]
opening='<details class="ack" id="gratitude"><summary class="sanskrit" style="font-size:1.3rem">कृतज्ञतानिवेदनम् · ब्रह्मश्री नरेन्द्रकाप्रेवर्याः</summary><div class="ack-body">'
# All original Sanskrit and English preserved; move them inside the outer details.
content=old.split('<h2>कृतज्ञतानिवेदनम्</h2>',1)[1].rsplit('</section>',1)[0]
s=s[:start]+opening+content+'</div></details>'+s[end:]
# Preserve entire original source and editorial matter.
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough'])
def body(src):
 t=src.read_text(encoding='utf-8')
 t=re.sub(r'\A---\n.*?\n---\n','',t,flags=re.S)
 # Source markdown uses Obsidian wikilinks; render label readably, not as broken links.
 t=re.sub(r'\[\[([^]|]+)\|([^]]+)\]\]',r'\2',t)
 t=re.sub(r'\[\[([^]]+)\]\]',lambda m:m.group(1).split('/')[-1],t)
 return md(t)
ath=body(ROOT/'sandhyavandanam'/'sources'/'atharvaveda'/'Shaunaka-Prayoga-Working-Edition.md')
av=body(ROOT/'sandhyavandanam'/'sources'/'atharvaveda'/'Atharvaveda-Parisista-41-Sandhyopasana.md')
trad=body(ROOT/'sandhyavandanam'/'research'/'03-Tradition-Map.md')
reg=body(ROOT/'sandhyavandanam'/'research'/'02-Source-Register.md')
comments=body(ROOT/'sandhyavandanam'/'research'/'study'/'Sandhyabhashyasamuccaya.md')
def panel(id,title,status,contents):
 return '<section class="panel" id="'+id+'"><h2>'+title+'</h2><div class="notice">'+status+'</div><article class="card research-text">'+contents+'</article></section>'
# The Atharvaveda work is genuinely restored, not a generic placeholder.
ath_panel=panel('atharva','अथर्ववेदः · शौनकशाखा','<b>Restored from the previous project material.</b> Based on Atharvavedapariśiṣṭa 41 and the earlier Śaunaka working edition. This is a substantial study draft, <b>not</b> a fully accented, print-collated recitation-ready text. Its procedural distinctions are not silently replaced by Taittirīya practice.',
 '<div class="source-note"><a href="#" onclick="document.getElementById(\'av-primary\').scrollIntoView();return false">Go to Atharvavedapariśiṣṭa 41 Sanskrit text and working translation</a></div>'+ath+'<details id="av-primary"><summary class="sanskrit">अथर्ववेदपरिशिष्टम् ४१ · मूलपाठः तथा आङ्ग्लानुवादः (full restored working source)</summary>'+av+'</details>')
rig_panel=panel('rig','ऋग्वेदः · बह्वृचपरम्परा','<b>Research section restored, not a completed independent Ṛgvedic prayoga.</b> The earlier archive contained source plans but no verified full Ṛgvedic step-by-step primary transcription. We have preserved those plans, rather than constructing a Taittirīya prayoga under a new heading.',
 '<h3>प्रमुखप्रमाणानि</h3><p>आश्वलायनगृह्यसूत्रम्, शाङ्खायनगृह्यसूत्रम् and the Bahvṛca commentaries in the <i>Sandhyābhāṣyasamuccaya</i> are candidates for independent collation. The exact passages and school-specific mantra readings remain to be entered.</p><details><summary>English · editorial priorities</summary><p>Collate the original procedure and its commentary, establish the Ṛgvedic mantra source and accent tradition, then translate each ritual action. Avoid imposing Taittirīya school readings.</p></details>')
sama_panel=panel('sama','सामवेदः · सामगपरम्परा','<b>Bibliographic and source-planning section.</b> No independently checked full Sāmavedic procedure was present in the accessible earlier files. This panel preserves the roadmap without suggesting the ritual text is already complete.',
 '<h3>प्रमुखप्रमाणानि</h3><p>गोभिलगृह्यसूत्रम्, खादिरगृह्यसूत्रम्, and the cross-Veda procedural account of B. V. Kamesvara Aiyar require examination and exact source references before a full sāma prayoga can be published.</p><p><a href="https://archive.org/details/sandhyavandanam00aiyagoog" target="_blank" rel="noopener">B. V. Kamesvara Aiyar, <i>The Sandhyavandanam of Rig, Yajus, and Sâma Vedins</i></a></p>')
comp_panel=panel('comparative','प्रमाणग्रन्थाः · तुलनात्मकाध्ययनम्','The earlier comparative research register has been preserved. The 1899 <i>Sandhyābhāṣyasamuccaya</i> is a source for commentary comparison, not an automatically established ritual manual for every Veda. Verify individual commentary attributions and page numbers from the scan.',
 '<h3>शाखासूत्रविभागः</h3>'+trad+'<h3>ग्रन्थसूची</h3>'+reg+'<h3>सन्ध्याभाष्यसमुच्चयः · Research checkpoint</h3>'+comments+'<p><a href="https://www.sanskritebooks.org/" target="_blank" rel="noopener">Ānandāśrama catalogue</a></p>')
nav_buttons='<button data-tab="atharva">अथर्ववेदः</button><button data-tab="rig">ऋग्वेदः</button><button data-tab="sama">सामवेदः</button><button data-tab="comparative">तुलनात्मकाध्ययनम्</button>'
s=s.replace('<button data-tab="about">प्रमाणानि · परिचयः</button></nav>','<button data-tab="about">प्रमाणानि · परिचयः</button>'+nav_buttons+'</nav>',1)
s=s.replace('</section><footer>', '</section>'+ath_panel+rig_panel+sama_panel+comp_panel+'<footer>',1)
s=s.replace("['source','prayoga','mantras','about'].includes(location.hash.slice(1))", "['source','prayoga','mantras','about','atharva','rig','sama','comparative'].includes(location.hash.slice(1))")
s=s.replace('</style>','''\n/* Comparative portal styles, Sanskrit remains visible, English only on demand. */
.research-text{max-width:100%;overflow-wrap:anywhere}.research-text h1,.research-text h2,.research-text h3{font-family:'Krishna Sanskrit','Noto Serif Devanagari','Nirmala UI',Georgia,serif}.research-text h1{font-size:1.6rem;color:#274f43}.research-text h2{font-size:1.35rem}.research-text h3{font-size:1.2rem}.research-text pre{white-space:pre-wrap;overflow-wrap:anywhere;font:1.1rem/2 'Noto Serif Devanagari','Nirmala UI',monospace;color:#803740}.research-text table{width:100%;border-collapse:collapse;display:block;overflow-x:auto}.research-text td,.research-text th{border:1px solid #dcd8c8;padding:8px}.research-text blockquote{border-left:3px solid #9d8b5d;margin-left:0;padding-left:15px;color:#4b514d}.research-text details{margin:16px 0}.research-text p{line-height:1.9}.research-text strong{font-weight:700}.ack{padding:14px 20px}.ack summary{cursor:pointer}.ack-body{padding:14px 4px}.research-text p:has(>code){overflow-wrap:anywhere}
</style>''',1)
# Display an auditable pending-work list inside the mantra library.
audit=body(ROOT/'sandhyavandanam'/'research'/'Mantra-Collation-Audit-v4.md')
s=s.replace('<section id="mantras" class="panel">','<section id="mantras" class="panel"><details class="card"><summary class="sanskrit">मन्त्रसम्पूर्तिसूची · Completed and pending readings</summary><div class="research-text">'+audit+'</div></details>',1)
page.write_text(s,encoding='utf-8')
assert s.count('id="gratitude"')==1
for key in ('id="atharva"','id="rig"','id="sama"','id="comparative"','id="av-primary"'):
 assert key in s,key
assert 'class="ack" id="gratitude"' in s and '<details class="ack"' in s
print('Integrated site:',page,'bytes:',page.stat().st_size)

# Preserve the print-ready prayoga feature when regenerating the portal.
from add_print import apply_print
apply_print(page)

# v11 source-aware samuccaya integration, applied last, including printable page.
import subprocess
subprocess.run(['python',str(ROOT/'tools'/'integrate_samuccaya_v11.py')],check=True)

# v12: reapply accented witnesses to the v11 recitation cards after rebuild.
subprocess.run(['python',str(ROOT/'tools'/'accent_pavamana_v12.py')],check=True)

# v13: recitation-first ṛṣyādi / viniyoga before related mantra groups.
subprocess.run(['python',str(ROOT/'tools'/'rishyadi_recitation_v13.py')],check=True)

# v14: display inherited purification mantras in all three times; simple chanting title.
subprocess.run(['python',str(ROOT/'tools'/'punarmarjana_all_times_v14.py')],check=True)
subprocess.run(['python',str(ROOT/'tools'/'closing_v15.py')],check=True)
subprocess.run(['python',str(ROOT/'tools'/'folio.py')],check=True)
subprocess.run(['python',str(ROOT/'tools'/'atharva.py')],check=True)
subprocess.run(['python',str(ROOT/'tools'/'samuccaya18.py')],check=True)
