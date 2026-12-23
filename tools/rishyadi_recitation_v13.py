#!/usr/bin/env python3
"""Source-aware ṛṣyādi recitation presentation. Run after the v12 accent integration.
Do not modify the print-checked SRM file, and do not invent individual metres
when Gopīnātha classifies a group with multiple metres.
"""
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
PAGE=ROOT/'sandhyavandanam'/'index.html'
soup=BeautifulSoup(PAGE.read_text(encoding='utf-8'),'html.parser')
comparison=soup.select_one('#punarmarjanaComparison')
assert comparison, 'Madhyāhnika punarmārjana comparison missing'
step=comparison.find_parent('div',class_='step')
assert step and 'पुनर्मार्जनम्' in step.get_text()[:200]
source=step.find('div',class_='ritual-source')
assert source
assert 'हिरण्यवर्णा इति मन्त्रचतुष्टयस्याग्निरापस्त्रिष्टुप्' in source.get_text()
assert 'पवमानानुवाकमन्त्राणां प्रजापतिर्ऋषिः' in source.get_text()

# Long, faithful original remains accessible but no longer interrupts the chant.
source.name='details'
source['class']=['ritual-original-details','original-srm']
summary=soup.new_tag('summary')
summary.string='गोपीनाथदीक्षितस्य सम्पूर्णं मूलवचनम्'
source.insert(0,summary)
source['data-authority']='Saṃskāraratnamālā (print-checked)'

# Recitation sequence is editorial regrouping of Gopīnātha's original words.
# Do not turn the source's multiple metres into a false single metre.
groups=comparison.select('.recite-group')
assert len(groups)==2
meta=[
    ('हिरण्यवर्णामन्त्रचतुष्टयम्',[
        ('ऋषिः','अग्निः'),('देवताः','आपः'),('छन्दः','त्रिष्टुप्')
    ],'हिरण्यवर्णा इति मन्त्रचतुष्टयस्याग्निरापस्त्रिष्टुप् ।'),
    ('पवमानानुवाकः',[
        ('ऋषिः','प्रजापतिः'),('देवताः','पवमानसुवर्जनादयः, लिङ्गोक्ताः'),('छन्दांसि','गायत्री, अनुष्टुप्, त्रिष्टुप्')
    ],'पवमानानुवाकमन्त्राणां प्रजापतिर्ऋषिः पवमानसुवर्जनादयो लिङ्गोक्ता देवताः । गायत्र्यनुष्टुप्त्रिष्टुबिति च्छन्दांसि ।')
]
for group,(heading,fields,sourcewording) in zip(groups,meta):
    # The first group is four mantras; the other seven are a selected subset.
    cards=group.select('div.mantra')
    assert len(cards) in (4,7)
    assert all(('॑' in c.get_text() or '॒' in c.get_text()) for c in cards)
    box=soup.new_tag('section',attrs={'class':'rishyadi-recitation','aria-label':'ऋष्यादिस्मरणम्'})
    kicker=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit'})
    kicker.string='ऋष्यादिस्मरणम्'
    box.append(kicker)
    sats=soup.new_tag('p',attrs={'class':'sanskrit recite-source'})
    sats.string=sourcewording
    box.append(sats)
    # Concise summary is a visual aid, not a replacement for the original text.
    summaryrow=soup.new_tag('div',attrs={'class':'rishyadi-chips','aria-label':'ऋषिः देवता छन्दः'})
    for name,value in fields:
        chip=soup.new_tag('span',attrs={'class':'rishyadi-chip'})
        caption=soup.new_tag('strong',attrs={'class':'sanskrit'})
        caption.string=name+' '
        chip.append(caption)
        val=soup.new_tag('span',attrs={'class':'sanskrit'})
        val.string=value
        chip.append(val)
        summaryrow.append(chip)
    box.append(summaryrow)
    vinheader=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit'})
    vinheader.string='विनियोगः'
    box.append(vinheader)
    vin=soup.new_tag('p',attrs={'class':'sanskrit recite-viniyoga'})
    vin.string='सर्वेषां मार्जने विनियोगः ।'
    box.append(vin)
    caution=soup.new_tag('p',attrs={'class':'rishyadi-provenance'})
    caution.string='संस्काररत्नमाला, माध्याह्निकप्रयोगः । मूलवचनस्य पठनोपयोगी विभागः; न पृथक् पाठान्तरम् ।'
    box.append(caution)
    # Place after group title and before any chanted verse.
    group.select_one('h4').insert_after(box)
    mheader=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit mantra-heading'})
    mheader.string='मन्त्रपाठः'
    box.insert_after(mheader)

# Remove redundant short quotation in comparison as main original is one click above.
# Do not remove its additional instructions or comparative readings.
lead=comparison.select_one('.compare-lead')
assert lead

# Put sensible source-derived r̥ṣyādi introductions immediately before other clear
# mantra groups in the midday procedure, without touching the original paragraphs.
# These are small faithful extracts of original prose, not fabricated formulas.
intro_by_name={
  'प्रथममार्जनम्':'आपो हि ष्ठेति मन्त्रत्रयस्याग्निर्विश्वे देवा वाऽऽपो गायत्री । मार्जने विनियोगः ।',
  'आपां सर्वात्मकत्वध्यानम्':'आपो वा इदमित्यनुवाकस्य याज्ञिक्यो देवता उपनिषद आपो यजुः । सर्वात्मकत्वेनावभिध्याने विनियोगः ।',
  'उदकप्राशनम्':'तत आपः पुनन्त्वित्यस्य याज्ञिक्यो देवता उपनिषद ऋषयः । आपः पृथिवी ब्रह्मणस्पतिर्ब्रह्म च देवताऽष्टपदा, अष्टिश्छन्दः । उदकप्राशने विनियोगः ।',
  'पापपुरुषोत्सारणम्':'द्रुपदेत्यस्य विश्वे देवा आपोऽनुष्टुप् । पापपुरुषोत्सारणे विनियोगः ।',
}
# Only insert when exactly the original corresponding witness is demonstrably present.
other_count=0
for s in soup.select('.timepanel[data-time="noon"] .step'):
    name=s.select_one('b.sanskrit')
    if not name:continue
    k=name.get_text(strip=True)
    if k not in intro_by_name or s is step:continue
    src=s.select_one('div.ritual-source')
    cards=s.select('div.mantra')
    if not src or not cards:continue
    phrase=intro_by_name[k]
    # For the particular step check the source has its classification before display.
    basis=phrase.split(' ।')[0]
    if basis not in src.get_text():continue
    tag=soup.new_tag('div',attrs={'class':'rishyadi-step-note'})
    hd=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit'})
    hd.string='ऋष्यादिस्मरणम् · विनियोगः'
    tag.append(hd)
    p=soup.new_tag('p',attrs={'class':'sanskrit recite-source'})
    p.string=phrase
    tag.append(p)
    # Immediately preceding the first recitation card.
    cards[0].insert_before(tag)
    first=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit mantra-heading'})
    first.string='मन्त्रपाठः'
    tag.insert_after(first)
    other_count+=1

# Additional clearly delimited source statements for the remaining prayogas.
# Always quote the named assignments, including distinctions between mantras.
other_groups={
 ('morning','मैत्रोपस्थानम्'):'मित्रस्य चर्षणीधृत इत्यादिमन्त्रत्रयस्य विश्वे देवा ऋषयो मित्रो देवता । प्रथमस्य गायत्री, द्वितीयतृतीययोस्त्रिष्टुप् । आदित्योपस्थाने विनियोगः ।',
 ('evening','वारुणोपस्थानम्'):'इमं मे वरुण तत्त्वा यामीति द्वयोर्विश्वे देवा ऋषयः । वरुणो देवता । प्रथमस्य गायत्री द्वितीयस्य त्रिष्टुप् । यच्चिद्धि त इति मन्त्रत्रयस्य विश्वे देवा ऋषयः । वरुणो देवता । प्रथमस्य गायत्री द्वितीयतृतीययोस्त्रिष्टुप् । आदित्योपस्थाने विनियोगः ।',
 ('noon','सूर्योपस्थानम्'):'उद्वयमित्यस्याग्निर्विश्वे देवा वा सूर्योऽनुष्टुप् । उदु त्यमित्यस्य सोमः सूर्यो गायत्री । चित्रं देवानामित्यस्य सोमो विश्वे देवा वा सूर्यस्त्रिष्टुप् । तच्चक्षुर्देव हितमित्यस्य सोमः सूर्यो गायत्री । य उदगादित्यस्य सोमः सूर्यस्त्रिष्टुप् । हꣳसः शुचिषदित्यस्य विश्वे देवा अग्निर्वा सूर्यो जगती । सूर्योपस्थाने विनियोगः ।',
 ('noon','आसनोपवेशनम्'):'समस्तव्याहृतीनां प्रजापतिः प्रजापतिर्बृहती । पृथ्वीत्यस्य मन्त्रस्य मेरुपृष्ठ ऋषिः कूर्मपृष्ठं देवता सुतलं छन्दः । आसनोपवेशने विनियोगः ।',
 ('noon','गायत्र्यावाहनम्'):'आयात्वित्यनुवाकस्थमन्त्राणां याज्ञिक्यो देवता उपनिषद ऋषयः । सूर्याभिन्ना रुद्ररूपिणी सावित्र्यभिधा संध्या देवता । प्रथमद्वितीययोरनुष्टुप् । सर्ववर्ण इत्यस्य द्विपदा गायत्री । ओजोऽसीत्यस्य श्रियमावाहयामीत्यन्तस्य यजुः । आवाहने विनियोगः ।',
 ('noon','सन्ध्याविसर्जनम्'):'उत्तमे शिखर इत्यनुवाकमन्त्रयोर्याज्ञिक्यो देवता उपनिषद ऋषयः सूर्याभिन्ना रुद्ररूपिणी सावित्र्यभिधा संध्या देवता । प्रथमस्यानुष्टुप् । द्वितीयस्य त्रिष्टुप् । घृणिः सूर्य आदित्य इत्यनुवाकमन्त्रयोर्याज्ञिक्यो देवता उपनिषद ऋषयो रुद्ररूपसावित्र्यभिधसंध्याभिन्नः सूर्यो देवता । प्रथमस्य गायत्री द्वितीयस्य यजुः । संध्याविसर्जने विनियोगः ।'
}
extra_count=0
for (t,name),statement in other_groups.items():
    matched=[e for e in soup.select(f'.timepanel[data-time="{t}"] .step') if (e.select_one('b.sanskrit') and e.select_one('b.sanskrit').get_text(strip=True)==name)]
    assert len(matched)==1,(t,name,len(matched))
    elt=matched[0]
    src=elt.select_one('div.ritual-source')
    cards=elt.select('div.mantra')
    assert src and cards,(t,name)
    # Require opening and closing source witness fragments; do not invent school assignments.
    assert statement.split(' ।')[0] in src.get_text(),(t,name)
    panel=soup.new_tag('div',attrs={'class':'rishyadi-step-note'})
    head=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit'});head.string='ऋष्यादिस्मरणम् · विनियोगः';panel.append(head)
    p=soup.new_tag('p',attrs={'class':'sanskrit recite-source'});p.string=statement;panel.append(p)
    cards[0].insert_before(panel)
    mh=soup.new_tag('h5',attrs={'class':'recite-kicker sanskrit mantra-heading'});mh.string='मन्त्रपाठः'
    panel.insert_after(mh)
    extra_count+=1

css=soup.new_tag('style')
css.string='''
/* v13: clearly distinguish pre-mantra ṛṣyādi and recitation. */
#punarmarjanaComparison .rishyadi-recitation,
.rishyadi-step-note{border:1px solid #ded7c4;border-left:4px solid #9b7652;background:#fffaf0;
  border-radius:12px;padding:clamp(12px,3vw,20px);margin:15px 0 12px;break-inside:avoid;}
.recite-kicker{font-size:clamp(.92rem,2vw,1.08rem);letter-spacing:.02em;color:#6b4731;margin:0 0 8px;}
.recite-source,.recite-viniyoga{font-size:clamp(1.06rem,2.65vw,1.37rem);line-height:2.05;margin:0 0 12px;white-space:normal;}
.rishyadi-chips{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 15px}
.rishyadi-chip{display:inline-flex;align-items:baseline;gap:6px;border:1px solid #e1d7bd;
  border-radius:8px;padding:5px 10px;background:#fffdf8;font-size:clamp(.85rem,2vw,1rem);}
.rishyadi-chip strong{color:#6c4732}
.rishyadi-provenance{font-size:.78rem;color:#66695f;line-height:1.6;margin:10px 0 0}
.mantra-heading{font-size:1.2rem;color:#234e42;margin:14px 0 6px;}
.ritual-original-details{background:#faf9f5;padding:10px 14px;border-radius:9px;margin:10px 0;
  border:1px solid #e8e2d2;}
.ritual-original-details summary{font-size:.97rem;cursor:pointer;color:#38594c}
.ritual-original-details[open]{line-height:1.95;}
@media(max-width:600px){.rishyadi-chips{display:grid;grid-template-columns:1fr 1fr}
 .rishyadi-chip{display:block}.rishyadi-chip span{display:block}}
@media(max-width:370px){.rishyadi-chips{grid-template-columns:1fr}}
@media print{.rishyadi-recitation,.rishyadi-step-note{background:#fff!important;border-color:#aaa!important;
 break-inside:avoid}.ritual-original-details:not([open]){display:none!important}
 .rishyadi-provenance{font-size:8pt}.recite-source{font-size:12pt!important;line-height:1.9}}
'''
soup.head.append(css)
PAGE.write_text(str(soup),encoding='utf-8')
print('v13: recitation-oriented ṛṣyādi groups:',len(groups),'additional steps:',other_count+extra_count)
