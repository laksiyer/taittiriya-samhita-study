# सन्ध्यावन्दनाध्ययनम् | Comparative Study Portal v5

## Open and inspect

Unzip, then open `sandhyavandanam/index.html` in a modern browser. In **प्रयोगः**, choose morning/noon/evening. Use **A− / A+** to adjust the Devanāgarī recitation size, especially on a phone. Sanskrit is always visible; English explanations are opt-in. The acknowledgment to Brahmaśrī Narendra Kapre is collapsed by default and remains a draft for teacher review.

## What's new in v5

- **Krishna Sanskrit** is the preferred font for Vedic chanting text and Sanskrit reading, reflecting the prior Vedic-svara website design. It is used when installed locally; Noto Serif Devanagari and Nirmala UI remain fallbacks. Font binaries are not included in this package. On phones without Krishna Sanskrit, the fallback font is used.

## Changes retained from v4

- Larger, responsive Vedic mantra cards, with room for accent marks and improved contrast.
- Different muted ochre styling for non-Vedic Sanskrit ślokas and prayers that are recited, not merely quoted.
- Five full non-Vedic verses shown as separate recitation cards within relevant steps and in the mantra library, including **ॐ पृथ्वि त्वया धृता लोका ...**.
- An expandable **मन्त्रसम्पूर्तिसूची** audit showing which mantra quotations are supplied and which still await textual collation. Also saved as `sandhyavandanam/research/Mantra-Collation-Audit-v4.md`.
- Rebuildable scripts in `tools/`.
- Entire comparative portal from v3 preserved (Taittirīya, Atharvaveda Śaunaka working material, Ṛgveda and Sāmaveda research sections, comparative register).

## Scholarly completeness

**Do not treat the 17 Vedic expansions as a complete recitation edition.** The mantras in the catalogue have links to their electronic textual witnesses, but some anuvāka groups are only partly displayed. Other frequently chanted mantras, such as the first Mitra verse, two midday solar verses and three additional evening Varuṇa verses, still need exact accented collation. The catalog does not normalize or overwrite the print-checked Sanskrit text. The सुलभपाठः remains a readability view, not true philological padaccheda.

## Rebuild

Run from the extracted project directory:

    python tools/build_portal.py

Python dependencies: `mistune` (Markdown rendering) and Python standard library. Editing `sandhyavandanam/index.html` by hand is not persistent across rebuilds. Update `tools/build_sandhya.py` / `tools/build_portal.py` and the source files instead.

## GitHub integration

Back up the existing repository `sandhyavandanam` folder first. Compare the generated files with the existing site instead of deleting existing folders. The external main project `build.py` might regenerate this page and overwrite it. This ZIP has **not been published** to GitHub Pages.

## Primary sources

- SRM chapter source and print-collated editor file (unchanged bytes): `sandhyavandanam/sources/SRM-Sandhya-Print-Checked.md`
- [Taittirīya textual collection](https://taittiriya.com)
- [Mahanarayana Upanishad with accents](https://sanskritdocuments.org/doc_upanishhat/mahAnArAyaNopaniShatsasvarA.html)
- Atharvavedapariśiṣṭa 41 and comparative research sources, retained under `sandhyavandanam/sources` and `sandhyavandanam/research`.


## Version 6: print and save a prayoga as PDF

In `sandhyavandanam/index.html`, choose the **प्रयोगः** tab and select **प्रातःसन्ध्या**, **माध्याह्निकम्**, or **सायंसन्ध्या**. Choose whether to **Include English translation and explanation**, then click **Print / Save as PDF**. In your browser's print dialog choose **Save as PDF**, or a physical printer. Only the selected procedure is printed; the site navigation and other tabs are omitted. The print layout is optimized for A4, and can also be scaled to US Letter. Vedic signs depend on an installed Devanāgarī font with good Vedic support; inspect the print preview before saving. The PDF is produced locally by your browser (the website has no external PDF service).

The print feature is maintained in `tools/add_print.py` and is called by `tools/build_portal.py` so it persists after rebuilds. This is a source-based *study printout*, not a fully collated authoritative ritual manual; incompletely expanded mantras remain as such.

## v7 bibliographic and midday addendum

Added four attributed Viśvāsa Vāsuki resources to the comparative portal and source register. Added a clearly labeled comparative note to the midday procedure about directional salutations in Brahmakarmasamuccaya. The print-verified SRM source is unchanged. The expanded directional chanting cards remain to be collated against an authoritative Taittirīya witness, including svaras.

## v8 correction: repeated Āpo hi ṣṭhā cards in midday mārjana

Corrected two alternative mārjana instructions (पादान्तमार्जनविकल्पः and मार्जनस्य स्थानभेदः) so they no longer repeat the full Āpo hi ṣṭhā mantra card. These are alternative ways to apply the same initial sprinkling, not additional recitations. The mantra remains visible in प्रथममार्जनम् and again in the distinct पुनर्मार्जनम् step. The standalone mantra library intentionally retains its own catalog copy. No original SRM text, Vedic marks, or printed-source transcription was modified. Rebuild source updated in `tools/build_sandhya.py`.
