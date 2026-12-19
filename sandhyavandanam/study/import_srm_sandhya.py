#!/usr/bin/env python3
"""Import SRM IV Sandhya discussion from consolidated Sanskrit Wikisource chapter.
Uses only Python standard library, does not modify existing Obsidian notes.
"""
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime, timezone
import json, re, sys, time, html

TITLE = 'संस्काररत्नमाला (भागः १)/चतुर्थं प्रकरणम्'
BASE = 'https://sa.wikisource.org/w/api.php'
ARTICLE = 'https://sa.wikisource.org/wiki/' + TITLE.replace(' ', '_')
START = 'जाते ब्रह्मोपदेशे तु कर्म संध्यादिकं चरेत्'
END = 'इति प्रातःसंध्या ।'

class Extract(HTMLParser):
    """Collect rendered paragraphs and headings in textual order, without footnote links."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.blocks=[]; self.current=[]; self.capture=0; self.skip=0
    def handle_starttag(self, tag, attrs):
        d=dict(attrs); self.stack.append(tag)
        if tag in ('script','style','sup'):
            self.skip+=1
        if not self.skip and tag in ('p','h2','h3','h4','li'):
            if self.capture==0:
                self.current=[]
            self.capture+=1
        if not self.skip and tag=='br' and self.capture:
            self.current.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style','sup') and self.skip:
            self.skip-=1
        elif not self.skip and tag in ('p','h2','h3','h4','li') and self.capture:
            self.capture-=1
            if not self.capture:
                text=''.join(self.current).replace('\xa0',' ').strip()
                if text: self.blocks.append(re.sub(r'[ \t]+',' ',text))
                self.current=[]
        if self.stack: self.stack.pop()
    def handle_data(self, data):
        if self.capture and not self.skip: self.current.append(data)


def fetch():
    args=urlencode({'action':'parse','page':TITLE,'prop':'text','format':'json','formatversion':'2'})
    errors=[]
    for attempt in range(3):
        try:
            req=Request(BASE+'?'+args,headers={'User-Agent':'SRM-Sandhya-Scholarly-Import/1.0 (personal textual research)','Accept':'application/json'})
            with urlopen(req,timeout=50) as resp: payload=json.loads(resp.read().decode('utf-8'))
            if 'error' in payload: raise RuntimeError(str(payload['error']))
            result=payload['parse']['text']
            if isinstance(result,dict): result=result.get('*','')
            if not result: raise RuntimeError('MediaWiki returned no rendered chapter content')
            return result
        except Exception as e:
            errors.append(str(e)); time.sleep(attempt+1)
    raise RuntimeError('Wikisource request failed: '+'; '.join(errors))


def main():
    parser=Extract(); parser.feed(fetch()); blocks=parser.blocks
    full='\n\n'.join(blocks)
    # normalize spacing ONLY for finding anchors, without changing the text extracted
    def loc(pattern, start=0):
        match=re.search(re.escape(pattern).replace('\\ ','\\s+'),full[start:])
        return None if not match else start+match.start()
    a=loc(START); b=loc(END, a if a is not None else 0)
    if a is None or b is None:
        print('Extraction could not verify BOTH beginning and ending boundaries.',file=sys.stderr)
        print('Start found:',a is not None,'End found:',b is not None,'Paragraphs:',len(blocks),file=sys.stderr)
        print('No files were written. This avoids an incomplete or misleading transcription.',file=sys.stderr)
        sys.exit(2)
    b += len(END)
    if b-a < 5000: raise RuntimeError('Unexpectedly short extraction, refusing to write.')
    sandhya=full[a:b]
    stamp=datetime.now(timezone.utc).strftime('%Y-%m-%d UTC')
    header=('---\n'
            'title: संस्काररत्नमाला - सन्ध्योपासनप्रकरणम् - पूर्णः स्रोतपाठः\n'
            'type: source-transcription\n'
            'status: requires-scan-collation\n'
            'source: Sanskrit Wikisource, चतुर्थं प्रकरणम्\n'
            '---\n\n'
            '# संस्काररत्नमाला: सन्ध्योपासनप्रकरणम्\n\n'
            '> **परीक्षणीयम्:** Continuous chapter transcription imported from Sanskrit Wikisource. '
            'Not a scan-verified critical edition. Do not silently normalize Vedic signs, spellings, or readings. '
            'The chapter transcription does not guarantee precise printed-page boundaries.\n\n'
            f'**Source:** [{TITLE}]({ARTICLE})  \n'
            f'**Retrieved:** {stamp}  \n'
            '**Beginning:** जाते ब्रह्मोपदेशे तु ...  \n'
            '**Ending:** इति प्रातःसंध्या । (before अथ प्रसङ्गाद्भोजनविधिः)  \n'
            '**Known correction to check:** रक्षाꣳसि and its Vedic sign against the printed scan.\n\n'
            '## मूलपाठः\n\n')
    out=Path(__file__).resolve().parent
    dst=out/'SRM-Sandhya-Complete-Unproofread.md'
    archive=out/'SRM-Fourth-Prakarana-Complete-Unproofread.md'
    # avoid overwriting work on subsequent runs
    for path in (dst,archive):
        if path.exists(): raise RuntimeError('Existing file '+str(path)+'; move or back it up before rerunning.')
    dst.write_text(header+sandhya+'\n',encoding='utf-8')
    archive.write_text('---\ntitle: संस्काररत्नमाला - चतुर्थं प्रकरणम् - सम्पूर्णः स्रोतपाठः\ntype: archival-source\nstatus: requires-scan-collation\n---\n\n# चतुर्थं प्रकरणम्\n\n> Complete chapter reference only. Not proofread.\n\n'+f'[{TITLE}]({ARTICLE})\n\n'+full+'\n',encoding='utf-8')
    print('Saved:',dst,'(',len(sandhya),'characters )')
    print('Saved:',archive,'(',len(full),'characters )')
    print('NOTE: Check the source against the page scans before publication.')

if __name__=='__main__': main()
