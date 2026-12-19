# तैत्तिरीयब्राह्मणम् १.१.१–१.१.७ | Editorial review checkpoint

**Date:** 2026-12-18  
**Scope:** Seven completed-content study pages from the user's uploaded Sāyaṇa sources, focused editorial correction of TB 1.1.1 and 1.1.4–1.1.7. This is **source collation and English editorial review**, not a critical edition of the printed bhāṣya.

## Completion and remaining verification

| Anuvāka | Source witness | Study-page status | Needed before scholarly sign-off |
| --- | --- | --- | --- |
| 1.1.1 | User's full supplied original transcription | **Expanded to 14 editorial units**. All substantive Sāyaṇa paragraphs, preliminary verses, Kalpa applications, and concluding viniyoga-saṅgraha receive an English interpretation. | Full accented mūla independent collation; Sanskrit OCR (especially third invocation verse and Śukra/Manthin Kalpa quotes); exact division into the commentator's 13 mantras. |
| 1.1.2 | User's supplied transcription | Existing **16-section complete-coverage working edition** left unchanged. | Printed bhāṣya and Mīmāṃsā verse collation. |
| 1.1.3 | User's supplied transcription | Existing **20-section complete-coverage working edition** left unchanged. | Printed bhāṣya and Vedic accent collation; verify enumerated vegetal saṃbhāras and the seventh in other procedural witnesses without inserting it into the mūla. |
| 1.1.4 | User's supplied transcription | Nine study sections, with enlarged Rathakāra Mīmāṃsā translation. | Printed text of Mīmāṃsā verse and cited Yājñavalkya statement. |
| 1.1.5 | User's supplied transcription | Ten sections, extraneous repeated Vedic mūla and colophon removed from the **Sāyaṇa display** only. | Printed collation of three OCR-damaged Mīmāṃsā kārikās. |
| 1.1.6 | User's supplied transcription | Eleven sections, duplicated full commentary paragraphs redistributed across their corresponding recitation units; one Mīmāṃsā group preserved. | Detailed printed collation of dakṣiṇā lists and Mīmāṃsā citations; confirm fine-grained division at recitation boundaries. |
| 1.1.7 | Chat-pasted text, **chat transcription, VERIFY** | Seven thematic sections; **missing final auspicious establishment formula restored to accented mūla** from independent text. | Print proofread source witness and exact Kalpa attribution. |

### Corrected material in this handoff

1. **TB 1.1.1:** The previous website source contained only the introduction and the opening set of prayers. The revised page now covers the full subsequent narrative and Sāyaṇa commentary: graha uptake, south/north routes, second conjunction in front of the Vedi, bodily faculty invocation, Śaṇḍa–Marka disposal, splinters, Soma offering to Indra, and the closing thirteen-mantra mnemonic. The OCR source is **not** silently replaced. No page-numbered printed bhāṣya was available for definitive collation.
2. **TB 1.1.6.1–3:** A full Sāyaṇa explanation of the gods' treasure occurred three times in the previous study pages. It is now aligned sequentially: deposit in fire (.1), recovery in the Pavamāna/Pāvaka offerings (.2), and recovery through Śuci (.3).
3. **TB 1.1.6.4:** The explanation of the *ātman* and *aṅga* analogy is retained together as one passage, without fragmentary *pav-* at the end of the previous unit.
4. **TB 1.1.6.10–11:** The introductory Śrautasūtra quotation and the first part of the dakṣiṇā explanation appear only once, under .10. Its continuation and the concluding two Mīmāṃsā discussions appear under .11.
5. **TB 1.1.5.10:** The same Vedic mantra and colophon previously appeared twice, once as mūla and again as Sāyaṇa. The redundant copy was removed **from the page**, but remains in the original supplied Markdown source file for auditability.
6. **TB 1.1.7:** The final line **यास्ते अग्ने शिवास्तनुवः । ताभिस्त्वाऽऽदधे** appears in the independently accented mūla at TB 1.1.7.3 and in the user's quotation of the Kalpa; the previous study-page mūla omitted it. The revised page restores the full accented line.
7. **TB 1.1.4:** Sāyaṇa's Rathakāra argument is now translated in sufficient detail to preserve the terms *yoga* versus *rūḍhi*, the cited genealogy, and the rainy-season prescription, without representing the historical classification as a modern social norm.

## Original source integrity

Original Markdown transcriptions 1.1.1–1.1.6 are byte-for-byte copies of the user-provided files, and **not** silently emended. The file for 1.1.7 was reconstructed from the chat text; preserve its `VERIFY` suffix. TB 1.1.4's raw upload contains an overlap into TB 1.1.5 after its 1.1.4 colophon. Retain the overlap only in the original source archive.

## Textual witnesses and specific locations

- Accented mūla, Taittirīya Brāhmaṇa 1.1.4–7: https://sanskritdocuments.org/doc_veda/taittirIyabrAhmaNam.html . Note the exact page-markers 1.1.4.1–9, 1.1.5.1–10, 1.1.6.1–11, 1.1.7.1–3.
- Mattūru Āpastamba Agnyādhāna: https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/ApastambaH/shrautam/paddhatiH/mattUrutaH/1/prayogaH/agnyAdhAnaprayogaH/ . Exact headings recorded in `editorial/tb/01-01-04-to-07-matturu-crosswalk.md`.
- Supplied Sāyaṇa source in `sources/tb/sayana/` is the primary evidence for the **commentator's actual explanation**. The Brāhmaṇa mūla and procedural paddhati are separate witnesses.

## What the audit does *not* establish

- Neither the four later bhāṣyas nor the new 1.1.1 draft has been collated word by word against a page-numbered original printed Sāyaṇa edition. OCR corruption remains, especially in the Mīmāṃsā verses and names. Statements such as “textually verified critical edition” would be unwarranted.
- I did **not** translate the entire Mattūru Agnyādhāna Prayoga. Only a carefully selected stage-level parallel has been supplied. Many additional ritual procedures lie between and after these stages.
- The alternate scripts need individual Vedic-svara review. The existence of Aksharamukha script transliteration in the builder does not prove accurate placement of Vedic accents in Grantha, Telugu, Kannada or Malayalam.
- The `TB 1.1.2` and `1.1.3` files are **not** in this replacement ZIP because the user may have edited their installed copies. Their original Sāyaṇa sources are supplied for archiving.

## Next editorial checkpoint

1. Commit this as a **working edition** after review of the HTML generated by `build-site.bat`.
2. Collate the original Sāyaṇa bhāṣya page-by-page with a printed source, focusing on 1.1.1 third invocation verse, 1.1.4 Rathakāra, 1.1.5 three Mīmāṃsā verses, and 1.1.6 dakṣiṇā counts.
3. Translate the Mattūru Agnyādhāna procedure in full with line-by-line numbering and map it to TB 1.1.3–1.1.7 after verifying the underlying printed witness.
4. Only then advance to TB 1.1.8.
