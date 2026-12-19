"""Download complete Wikisource page transcriptions of SRM I, scan leaves 220-221.
Creates a separate Obsidian Markdown source note; does not overwrite any study notes.
Requires an internet connection. Source remains provisional until checked against scan.
"""
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import json, re, html

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / 'SRM-Vol1-pp216-217-Full-Source.md'
BASE = 'https://sa.wikisource.org/w/api.php'
PREFIX = 'पृष्ठम्:संस्काररत्नमाला (भागः १).djvu/'
DEVANAGARI_DIGITS = str.maketrans('0123456789', '०१२३४५६७८९')

def get_page(leaf):
    params = {'action':'query','prop':'revisions','rvprop':'content', 'rvslots':'main',
              'titles':PREFIX+str(leaf).translate(DEVANAGARI_DIGITS),'format':'json','formatversion':'2'}
    req = Request(BASE+'?'+urlencode(params),headers={'User-Agent':'SandhyavandanamSourceStudy/1.0 (personal educational textual collation)'})
    with urlopen(req,timeout=35) as response:
        obj=json.load(response)
    page=obj['query']['pages'][0]
    if page.get('missing'): raise RuntimeError('Wikisource page not found: '+PREFIX+str(leaf).translate(DEVANAGARI_DIGITS))
    return page['revisions'][0]['slots']['main']['content']

def clean_wikitext(wt):
    # Preserve actual original text, without accidentally replacing uncertain Vedic glyphs.
    wt = re.sub(r'<noinclude>.*?</noinclude>', '', wt, flags=re.S|re.I)
    wt = re.sub(r'<includeonly>.*?</includeonly>', '', wt, flags=re.S|re.I)
    wt = re.sub(r'<(pagequality|references)\b[^>]*/>', '', wt, flags=re.I)
    wt = re.sub(r'<ref\b[^>]*>.*?</ref>', '', wt, flags=re.S|re.I)
    wt = re.sub(r'<ref\b[^>]*/>', '', wt, flags=re.I)
    wt = re.sub(r'\{\{[^{}]*\}\}', '', wt)
    wt = re.sub(r'\[\[(?:[^]|]*\|)?([^]]+)\]\]', r'\1', wt)
    wt = re.sub(r"'{2,5}", '', wt)
    wt = re.sub(r'<[^>]+>', '', wt)
    return html.unescape(wt).strip()

out=['---','title: संस्काररत्नमाला, सन्ध्याप्रकरणम्, पूर्णपृष्ठपाठः','type: source-transcription',
     'printed_pages: "216–217"','status: requires-scan-collation','---','',
     '# संस्काररत्नमाला: मुद्रितपृष्ठे २१६–२१७', '',
     '> [!warning] Textual status',
     '> This is a complete **digital transcription imported from Wikisource**, not a proofread scan transcription. Check all Sanskrit, Vedic signs, line joins, editorial footnotes, and page boundaries against the original printed images. The source may have errors. Do not silently modernize text.', '',
     '## Source and attribution',
     'Bhaṭṭa Gopīnātha Dīkṣita, *Saṃskāraratnamālā*, Vol. I. Source transcription: Sanskrit Wikisource (CC BY-SA attribution to its contributors); verify licence requirements for redistribution.', '']
for leaf, printed in [(220,216),(221,217)]:
    out += [f'## मुद्रितपृष्ठम् {printed} (चित्रपृष्ठम् {leaf})', '',
            f'Source: https://sa.wikisource.org/wiki/पृष्ठम्:संस्काररत्नमाला_(भागः_१).djvu/{str(leaf).translate(DEVANAGARI_DIGITS)}', '',
            clean_wikitext(get_page(leaf)), '']
OUTPUT.write_text('\n'.join(out),encoding='utf-8')
print('Wrote',OUTPUT)
