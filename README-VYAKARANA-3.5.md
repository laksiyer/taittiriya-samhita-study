# व्याकरणदीपिका update: TS 3.5.1–3.5.5

Install only after the translation update ZIPs for 3.5.1–5. Extract into the repository root, allowing replacement of the five grammar JSON files and vyakarana/vyakarana.js. The Sanskrit and English Markdown, build.py and CSS are not changed. Back up your existing vyakarana folder outside the public repository before overwriting, especially if you edited the JavaScript yourself.

Run build-site.bat and wait for successful completion. Open docs/index.html, then 3.5.3. Enable व्याकरणदीपिका, click पदपाठः · Word index, search for द्वेष्टि or click पादया॒म्यवै॑नान् in the Saṃhitā. Verify the other four pages. Commit and push using GitHub Desktop only after a successful build. Avoid publish.bat.

## Coverage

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
