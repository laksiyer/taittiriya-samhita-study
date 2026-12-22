# Sandhyāvandanam comparative study portal · 2026-12-22

## Start here

Open `sandhyavandanam/index.html` in a browser. It works offline (external reference links require the internet). The site has a print-checked Taittirīya SRM original, Sanskrit-first bilingual Taittirīya prayoga, restored Atharvaveda Śaunaka working study edition and Pariśiṣṭa 41 source, Ṛgveda and Sāmaveda source-roadmap sections, and a comparative source register.

## Deployment safety

**Do not overwrite an existing folder without backing it up.** Make a copy of the existing `sandhyavandanam/` folder in your GitHub repository. Merge new files carefully. The existing repository `build.py` may regenerate `sandhyavandanam/index.html` and undo these changes. This ZIP does **not** modify your main `build.py` automatically. To regenerate this exact standalone integrated page, run `python tools/build_portal.py` from the extracted directory; it invokes `tools/build_sandhya.py` first, then adds the comparative panels and collapses acknowledgments. Install Python and the `mistune` module for the rebuild script (`pip install mistune`). The generated HTML itself requires no Python.

## Editorial status

1. `sources/SRM-Sandhya-Print-Checked.md`: user print-checked original, unchanged; expansions separate.
2. Taittirīya: 44 annotated prayoga units and 17 catalogued mantra expansions from the earlier build, with optional English. Not yet all abbreviated mantras resolved; some wording still requires checking against school recitation.
3. Atharvaveda: fully restored supplied Pariśiṣṭa 41 working text, English working translation, and Śaunaka procedural study edition. These are **not yet fully print-collated or accented in Devanāgarī**. All qualified caveats in original files retained.
4. Ṛgveda / Sāmaveda: research/source panels only. No false claims of finished prayogas.
5. `कृतज्ञतानिवेदनम्` to Brahmaśrī Narendra Kapre: entirely collapsed by default, awaiting teacher approval.
6. `सुलभपाठः`: punctuation lineation only, not yet thorough padaccheda.

### Source references
- [Saṃskāraratnamālā on Wikisource](https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्)
- [Mahānārāyaṇa Upaniṣad accented](https://sanskritdocuments.org/doc_upanishhat/mahAnArAyaNopaniShatsasvarA.html)
- [Ānandāśrama Sanskrit Series / Sandhyābhāṣyasamuccaya catalogue](https://www.sanskritebooks.org/)
- [Atharvavedapariśiṣṭa 41 research](https://www.wisdomlib.org/hinduism/essay/atharvaveda-ancillary-literature-study/d/doc1527458.html)

## What's not included

No publish action, no replacement of other old pages, no invented Sanskrit reading for the unmatched mantras, and no claimed finished Ṛgveda or Sāmaveda rites. Existing notes are retained in `sandhyavandanam/research/`.
