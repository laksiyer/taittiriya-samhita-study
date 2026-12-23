# Sandhyāvandanam v18

Select अथर्ववेदः for the accented Śaunaka readings, ऋग्वेदः for the Bahvṛca study guide, and भाष्यसमुच्चयः for the searchable Sanskrit texts and separate Bhaṭṭoji guide. The guides are study drafts. See sandhyavandanam/research/study/Sandhyabhashyasamuccaya.md for source notes.
For the new guides, select a time before printing. English is optional. Open any source extracts you want included before printing. The § buttons open the corresponding digital paragraph. Use पूर्वस्थानम् to return.
Keep the art folder alongside index.html. It supplies the original haṃsa and lotus drawings, textile border and offline fonts. The design is screen-only. On phones, swipe the navigation bar sideways to see the other Vedas.

Extract the archive and open sandhyavandanam/index.html. Select प्रयोगः and choose the time. For print or PDF use विस्तृतप्रयोगः. English is optional.

Each closing sequence includes seven directions, the sages, expanded salutations, Kāma and Manyu, teachers, parents and remembrance of Viṣṇu. The four named salutations follow the separate Yajurveda manual linked there. Gopīnātha gives the shorter form. The Samuccaya prescribes the directions at all three times. The placement after the midday worship of the Self is editorial. At dawn and dusk the midday Self passage is optional. The checked transcription is unchanged.

Review the accents with your teacher, particularly the combined readings for the sages. Earlier editorial notes below describe prior releases.

# Sandhyāvandanam Comparative Study Portal v11

## Open the site

Extract the ZIP and open `sandhyavandanam/index.html` in a browser. Select **प्रयोगः → माध्याह्निकम् → पुनर्मार्जनम्** to see the newly integrated Gopīnātha / *Sandhyābhāṣyasamuccaya* comparison. Change **प्रयोगपाठस्य विस्तारः** between:

- **विस्तृतप्रयोगः**: source-based working mantra text (default).
- **मूलग्रन्थानुसारः**: original Gopīnātha instructions without the expanded recitation group.
- **तुलनात्मकाध्ययनम्**: Gopīnātha plus Samuccaya interpretive and source notes.

The four **हिरण्यवर्णाः** verses and seven **selected** Pāvamānī passages in the new panel are unaccented working transcriptions, **not approved svara recitation texts**. The Pāvamānī selection is not yet shown to be the full anuvāka. Earlier accented mantra cards are retained and identified separately.

The source file `sandhyavandanam/sources/SRM-Sandhya-Print-Checked.md` is unchanged. The Sanskrit acknowledgment is collapsed by default pending Kapreji's review.

## For review with Brahmaśrī Narendra Kapre

Start with `sandhyavandanam/research/Kapreji-Review-v11.md`. This explains exactly what was changed and highlights specific textual and procedural questions requiring his judgment. The site is **a working scholarly study edition**, not a fully certified recitation manual.

## Printing

Select the intended Sandhyā, then use **Print / Save as PDF** to print only that procedure. Check browser print preview for Vedic typography. Toggle optional English using the checkbox. A browser's Save as PDF option creates the PDF locally; this ZIP does not contain finished PDF booklets.

## Version 11 changes

- Source-aware Gopīnātha / Samuccaya integration of the Hiraṇyavarṇā and Pāvamānī materials at the detailed midday punarmārjana step.
- Working text of four Hiraṇyavarṇā verses and seven selected Pāvamānī passages, with textual witness links and visible accent-verification caution.
- Three functioning presentation modes, with Sanskrit-first layout and optional English.
- Dedicated review checklist for Kapreji.
- Existing other Veda sections, mobile mantra styling, source register, collapsed acknowledgment and printable procedure feature retained.

## Rebuild

Run `python tools/build_portal.py` from the extracted directory. Python dependencies: `mistune` (used by portal renderer); the v11 integration itself uses Python standard library. Do not edit the generated HTML only, since it will be replaced when rebuilding.

## Main sources

- Gopīnātha Dīkṣita, *Saṃskāraratnamālā*, part 1, fourth prakaraṇa, supplied print-checked transcription.
- *Sandhyābhāṣyasamuccaya*, Ānandāśrama Sanskrit Series 40 (1899); [digital rendering by Viśvāsa Vāsuki](https://vishvasa.github.io/purANam/prakIrNam_kAvyam/padyam/stotrANi/sandhyAbhAShyasamuchchayaH/).
- [Taittirīya Saṃhitā 5.6.1](https://yajurveda.sanatana.in/ts/anuvaka/5/6/1/).
- [Taittirīya Brāhmaṇa 1.4](https://taittiriya.com/brahmana/ashtaka_1_prapathaka_4).

## GitHub integration

This package is not deployed. Back up or compare with the repository's current `sandhyavandanam` before merging. The larger repository `build.py` may overwrite this page; adapt integration rather than blindly replacing the older site.

## Version 12 (accented Hiraṇyavarṇā and selected Pāvamānī verses)

The four Hiraṇyavarṇā cards and seven selected Pāvamānī cards within the Taittirīya Madhyāhnika → Punarmārjana source-comparison section now carry Vedic accents transcribed from https://taittiriya.com/suktani/pavamana_suktam.html (TS 5.6.1; TB 1.4.8). The site's original print-checked Saṃskāraratnamālā source is unchanged. This is **not** a replacement for the entire Pāvamānī anuvāka. The source's distinctive phonetic/Unicode glyphs have intentionally not been normalized. Sanskrit-first mobile and print styling are preserved.

For reproducible regeneration run `python tools/build_portal.py`. It calls `tools/accent_pavamana_v12.py` after the v11 integration. The original v11 comparison generator still contains the unaccented staging text, but the v12 post-build step automatically replaces those specific cards with the cited accented witness.

## Version 13: ऋष्यादिस्मरणम् → विनियोगः → मन्त्रपाठः

The recitation view presents **Gopīnātha Dīkṣita's classifications before the corresponding mantra group**. In माध्याह्निकम् → पुनर्मार्जनम्, the Hiraṇyavarṇā and selected Pāvamānī groups have separate readable Sanskrit classifications and compact ṛṣi/devatā/chandas summaries. They are followed by **सर्वेषां मार्जने विनियोगः ।** and then the large accented mantra cards. The form is an editorial reordering of the same source classifications, not a separately attested recitation formula.

The long print-checked Gopīnātha paragraph remains intact and is available in **गोपीनाथदीक्षितस्य सम्पूर्णं मूलवचनम्**. Other selected mantra steps in all three Sandhyās now likewise put attested ṛṣyādi-viniyoga excerpts before the mantra cards. Group assignments are not falsely represented as one metre per verse; the Pāvamānī list remains a selected subset.

The original source markdown has not been changed. Existing print/PDF, mobile typography, optional English, collapsed acknowledgments and cross-Veda study panels are retained. Full, verse-by-verse vinayoga coverage is not yet complete for every abbreviated mantra, and Kapreji's ritual review is still recommended.

**Rebuild:** `python tools/build_portal.py` runs the new `rishyadi_recitation_v13.py` after accent collation. Do not modify only the generated HTML or a rebuild will erase the modifications.

## Version 14: पावमानीमन्त्राः and three-time पुनर्मार्जनम्

The chanting heading is now simply **पावमानीमन्त्राः**, without the editorial expression चयनितः कार्यपाठः. The **four accented Hiraṇyavarṇā** and **seven currently collated accented Pāvamānī** passages are now displayed in the morning, midday and evening prayoga views, each with Gopīnātha's ṛṣyādi and viniyoga introductions. Morning and evening show the recitation as **पूर्ववद्विस्तारः**, anchored to Gopīnātha's wording **पुनः प्रणवव्याहृतिगायत्र्याद्यैर्मार्जयित्वा**. It is not presented as an additional mārjana rite.

**Caution:** The seven displayed Pāvamānī verses have not been proved to comprise the complete anuvāka. The scholarly note retains this qualification. Alternative sprinkling distributions are not cumulative requirements. Teachers should confirm the full school-specific recitation sequence. Source Sanskrit is unchanged.

**Build:** `python tools/build_portal.py` now runs `tools/punarmarjana_all_times_v14.py` last. Do not modify generated HTML alone. The printable prayogas use these same study cards. No site has been published.
