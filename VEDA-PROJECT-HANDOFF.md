# Taittirīya Veda study: project handoff

Checkpoint: 2026-12-10. Update this file at the end of each completed batch. This is a working record, not an independent certification of earlier editions.

## Resume instructions
Start a new chat in the Veda translation project. Upload this file and the current source files for the next batch, or a ZIP of the relevant repository folder. Ask the assistant to read this checkpoint, verify the actual files and continue the first pending task. Do not assume files from an old chat are available for editing. Do not claim a ZIP is complete until it actually exists and has been checked.

## Current priorities
1. TS 3.4.1 and 3.4.2: audit existing translations, full commentary, traditional Padapāṭha integration and grammar records; fix missing material.
2. TS 3.5.1–11: complete scholarly edition, as the user's class has begun this prapāṭhaka. All three source files supplied (05(1).txt, 05.txt, Pasted markdown(20261211-030749).md); drafts for 3.5.1–5 delivered.
3. TS 3.3.5–11: upgrade older editions.
4. TS 3.2 and 3.1: audit and upgrade.
5. Search, navigation and other infrastructure improvements are deferred until content priorities are addressed.

## Last reported status
| Section | Status | Verification still needed |
|---|---|---|
| 3.4.1–2 | Earlier detailed drafts | Full collation and Pada integration |
| 3.4.3–4, 7–11 | Detailed review drafts previously reported | Independent collation and final proofreading |
| 3.4.5–6 | Targeted corrective ZIP previously delivered | Confirm installation, live pages and contents |
| 3.3.1–4 | Revised ZIPs previously delivered | Confirm current published files and detailed collation |
| 3.3.5–11 | Earlier editions | Upgrade |
| 3.5 | New priority | Obtain sources and begin |

Website recovered from a 404 following a successful local rebuild and push. The old publish.bat can commit incomplete output after a build failure; avoid it. The builder currently deletes docs before rebuilding. No new infrastructure changes requested now.

## Editorial standard
- Accented Saṃhitā and traditional Padapāṭha, preserving source orthography and Unicode accents; normalize separately for lookup only.
- Complete mūla English translation, unabridged Sāyaṇa Sanskrit, and detailed sentence-by-sentence English translation, interleaved by passage. English collapsible by default.
- Preserve Kalpa quotations, Mīmāṃsā arguments (पूर्वपक्षः and सिद्धान्तः), ritual details, विनियोगसंग्रहाः and colophons. Distinguish source quotation from editorial inference. Flag OCR issues with original reading and proposed correction; do not silently change source.
- व्याकरणदीपिका off by default; traditional Pada alignment, Sanskrit grammatical labels, permanent occurrence IDs, curated roots/stems, distinguish provisional analyses and unresolved forms. Do not claim full Pāṇinian derivations based on simple tags.
- Preserve Krishna Sanskrit typography and Aksharamukha scripts (Devanagari, IAST, ITRANS, Grantha, Telugu, Kannada, Malayalam). No Hindi or em dashes in authored prose. Preserve source punctuation where relevant.
- Keep the teacher's original Sākamedha PDF entirely outside the public repo. Do not publish private source scans. Confirm redistribution permissions for downloaded corpus before broad publication.

## Repository and delivery
Public site: https://laksiyer.github.io/taittiriya-samhita-study/
Local repo: F:\github\taittiriya-samhita-vault\taittiriya-samhita-study
TS 3.3 folder: TS/03/03/; TS 3.4 folder: TS/04/. Check actual layout and metadata for 3.5 before creating files. Builder scans TS recursively and derives URLs from frontmatter. Grammar files: vyakarana/3.4.1.json etc. Inspect existing schema before editing. Avoid duplicate source metadata. Use minimal repo-relative ZIPs with README; avoid replacing builder or assets unless specifically requested.
Local corpus: F:\vedic-source-library\taittiriya\ (all 44 praśnas, Saṃhitā and Pada). Source: https://taittiriya.com/.
Workflow: extract ZIP into repo root, run build-site.bat to completion, open docs/index.html locally, verify changed pages and GitHub Desktop Changes, commit and push. Never use publish.bat. Do not commit unexpected deletions or partial builds.

## At each batch boundary
Record actual source filenames, changed paths, generated ZIP name, completeness of each textual layer, unresolved forms/OCR, checks actually performed, and whether user confirmed installation/publication. Update this checkpoint. Keep source and output files locally; memory is not a backup or a guarantee of attachment access. If a full build is not tested, say so. Do not mark merely planned or generated work as published.

## Next action
For 3.4.1–2 use current 04.zip and actual complete sources if retrievable; for 3.5 obtain the three source files. Do not redo good translations unnecessarily. Deliver actual revised content rather than repeated promises or progress-only responses.


## New checkpoint: TS 3.5.2–5

Prepared four review drafts and partial grammar JSON from the three supplied TS 3.5 files. Not yet installed or published; full multilingual build and independent collation pending. 3.5.1 separate update previously prepared. Next 3.5.6–11, with separate Anvarambhaniya Mattur study pending; audit 3.4.1–2 also pending.


## Grammar checkpoint: TS 3.5.1–5

| TS | Pada occurrences | Draft annotations | Exact surface matches | Candidate surface alignments | Eligible surface groups |
|---|---:|---:|---:|---:|---:|
| 3.5.1 | 225 | 225 | 69 | 57 | 140 |
| 3.5.2 | 230 | 230 | 40 | 63 | 122 |
| 3.5.3 | 96 | 96 | 42 | 22 | 66 |
| 3.5.4 | 193 | 193 | 58 | 65 | 136 |
| 3.5.5 | 151 | 151 | 52 | 44 | 102 |

All 895 pada occurrences are retained, including words at count boundaries. Analyses are manually drafted by normalized form, not independently collated for each occurrence; ambiguous forms and rare Vedic formations require review. Exact matches refer to normalized spelling, not certification of contextual morphology. Candidate alignments are generated heuristically and can omit or misassign parts of a sandhi group. The direct Pada index is available for every occurrence. If source token order differs from the packaged Markdown, the positional mapping is disabled rather than guessed. Sāyaṇa words use only direct lexical matches, not Saṃhitā Pada alignment. The Pada index currently displays normalized Devanagari forms and original accented source when clicked. Full derivations and Vidyut integration remain pending. Some Dhātupāṭha numbers and links are reused from previous draft records and are not independently verified.

Tested: JSON structure, occurrence counts, JavaScript syntax, browser clicks and search on five pages using the actual supplied build.py page template with identity transliteration stub; default-off state, example sandhi split, legacy branch on 3.4.1. Actual Aksharamukha not available in test environment; full multilingual website build and local/public deployment not tested. The legacy JavaScript branch from the earlier integrated package remains in place for old JSON formats.

Source: user supplied TS 3.5 Padapāṭha 05.txt and Saṃhitā 05(1).txt; earlier 3.5.1 and 3.5.2–5 review packages. Original source rows remain inside the JSON padas arrays; normalized reader records are additional.

Next: verify installation with user; continue 3.5.6–11 with the same Pada-based approach, then the pending 3.4.1–2 audit and 3.3 revisions. Anvārambhaṇīyā Mattūr study remains a separate pending task.

## Grammatical study pilot
TS 3.5.1–5: optional पदवर्गाः, धातवः, प्रातिपदिकानि and मम शब्दसङ्ग्रहः implemented on top of the Pada repair. Filters derive from draft morphology strings, not independent verification. Participles may also be classified as nominals. Root labels are provisional and may conflate homonymous roots; independently validate roots, stems and prefix associations before scholarly release. Personal collection uses browser localStorage with session fallback and JSON export; import and cross-device sync not implemented. Tested UI with five actual JSON datasets in Chromium via set_content; real-origin persistence and full multilingual build not tested. No changes to Sanskrit text or translations. Next: validate classifications and root IDs, add contextual prefix associations and extend coverage, then TS 3.5.6–11. Publication not verified.
