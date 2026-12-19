#!/usr/bin/env python3
"""Patch the existing Sandhyāvandanam builder to publish through अथ प्रयोगः.
Run from the directory containing build.py. Keeps an automatic backup.
Never alters the hand-corrected Sanskrit source.
"""
from pathlib import Path
import shutil, sys, datetime
root=Path(__file__).resolve().parent
p=root/'build.py'
if not p.exists():
    sys.exit('Cannot find build.py. Place this script beside build.py in your project root.')
s=p.read_text(encoding='utf-8')
old="endings = list(re.finditer(r'स(?:न्ध्या|ंध्या)कालनिर्णयः', body))"
new="endings = list(re.finditer(r'(?m)^[ \\t]*अथ प्रयोगः[ \\t]*।[ \\t]*$', body))"
if old in s:
    s=s.replace(old,new,1)
elif new not in s:
    sys.exit('Unknown build.py version. Not changed. Please share your current build.py.')
replacements={
    'extracted page ends immediately before the Sandhyakalanirnaya heading.':
        'extracted page ends immediately before the heading अथ प्रयोगः.',
    'cannot locate यावद्ब्रह्मोपदेशस्तु... or काल-निर्णय boundary.':
        'cannot locate यावद्ब्रह्मोपदेशस्तु... or अथ प्रयोगः boundary.',
    'This excerpt ends before संध्याकालनिर्णयः. No translation has been supplied here.':
        'This user-corrected excerpt covers संध्याकालनिर्णयः and अथ देशः, and ends before अथ प्रयोगः. No translation has been supplied here.',
    'Gopīnātha working transcription: review through संध्याकालनिर्णयः.':
        'Gopīnātha working transcription: corrected through अथ देशः.',
    'Compare the opening Śruti quotation and its following explanation against the printed scan. '
    'Check रक्षाꣳसि, Vedic marks, omitted words, punctuation, and the English rendering. '
    'The remaining complete imported Sanskrit stays in Obsidian and is not published.':
        'Sanskrit checked by the editor through the section on the place of Sandhyā. '
        'The next section, अथ प्रयोगः, remains unpublished pending review. '
        'Full scan collation and English translation remain outstanding.',
}
for a,b in replacements.items():
    s=s.replace(a,b)
# Change existing metadata status only for this generated excerpt.
s=s.replace("'status: working-partially-proofread\\n'", "'status: user-proofread-working-transcription\\n'")
compile(s,str(p),'exec')
if s==p.read_text(encoding='utf-8'):
    print('Already updated. No changes made.');sys.exit(0)
backup=root / ('build.py.backup-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
shutil.copy2(p,backup)
p.write_text(s,encoding='utf-8')
print('Updated build.py; backup:',backup.name)
print('Now run build-site.bat. The corrected source Markdown stays unchanged.')
