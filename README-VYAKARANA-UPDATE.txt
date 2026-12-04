TS 3.4 detailed study edition - integrated update (review draft)

1. In GitHub Desktop, check that your existing work is committed or backed up.
2. Extract this ZIP directly into F:\github\taittiriya-samhita-vault\taittiriya-samhita-study (the folder containing build.py and build-site.bat). Allow replacement of build.py and TS\04\01.md and 02.md. Do not create an extra nested folder.
3. Double-click your EXISTING build-site.bat. No change to it or requirements.txt is needed.
4. Open the 3.4.1 and 3.4.2 pages from the index. Grammar is off by default. Enable it, click Sanskrit text, or highlight a passage and click Analyse selected text. Analyse section works from the Devanagari source even in other scripts. Word-level analysis in other scripts is enabled only where token alignment is confirmed; otherwise use Devanagari. Grammar answers are displayed in Devanagari.
5. Inspect changes in GitHub Desktop before committing and pushing. Existing pages with no grammar JSON do not gain a grammar toolbar.

Existing folder layout TS\04 is intentionally preserved. Duplicate TS metadata now stops the build before deleting docs. Existing 3.4.1 mūla, related 3.3.10 mantras, translations of the mūla, and prior notes are retained; the Bhāṣya translation is expanded. 3.4.2 is taken from the approved pilot; the prior local 02.md was not supplied for comparison. Preserve a backup. 76 and 61 draft lexical entries respectively, not exhaustive or verified. Dhātupāṭha links and mappings remain provisional. Vidyut is not installed or invoked.

Validation: Python and JavaScript syntax checks, isolated two-page build using an identity stand-in for the unavailable Aksharamukha dependency, source preservation assertions, JSON and generated markup checks, and duplicate-preflight test passed. Real transliteration and browser interactions on the integrated build have not been tested here. Your existing build-site.bat uses the real Aksharamukha installation. Full corpus and independent textual collation remain outstanding.
