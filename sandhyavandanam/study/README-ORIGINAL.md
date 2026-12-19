# Saṃskāraratnamālā transcription correction

The earlier `01-Sandhya-Svarupam.md` is an **excerpted study**, not a full transcription.

This folder includes a standalone importer that retrieves **both complete Wikisource transcription leaves** (scan leaves 220 and 221, printed pages 216–217), preserving the source independently from the prior study chapter.

**How to use**: place `import_srm_pages.py` inside your existing `sandhyavandanam/study/` folder, and run `python import_srm_pages.py` while online. It writes `SRM-Vol1-pp216-217-Full-Source.md` alongside the script. Open that file in Obsidian and compare it to the printed page scans. Your original study notes will not be overwritten.

Wikisource is an unverified transcription source for this purpose. Specifically check `रक्षाꣳसि` and every quotation. The importer does **not** invent svaras or normalize words.

**Coverage matters**: printed p. 216 contains the full passage beginning with `रक्षा...` and the interpretive prose and Vyāsa quotation; p. 217 continues an earlier quotation, includes Parāśara, Yājñavalkya, Atri, Vyāsa and further verses on Gāyatrī, Sāvitrī and Sarasvatī, ending with their colors. Nothing should be replaced with a thematic summary. The importer retrieves pages in full rather than manually paraphrasing them.

The next editorial task is to translate the fully collated transcription in paragraph-sized units, preserving the exact source sequence. Do not call a version complete or proofread until the scan collation is finished.
