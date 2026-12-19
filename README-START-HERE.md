# TB 1.1.1–1.1.7: Scholarly editorial revision handoff

This ZIP contains **REPLACEMENT study pages for 1.1.1 and 1.1.4–1.1.7**; the original Sāyaṇa source files for 1.1.1–1.1.7; and an editorial audit and Mattūru crosswalk. It does **not** replace 1.1.2 or 1.1.3 study pages, nor any build script.

## Install safely

1. Make a backup of the existing files `tb/01/01/01.md`, `04.md`, `05.md`, `06.md`, and `07.md` if you have made local changes to them.
2. Open the ZIP and **merge**, not replace, the `tb/`, `sources/` and `editorial/` folders into the **existing** `taittiriya-samhita-study` repository.
3. Keep the original source files in `sources/tb/sayana/` unchanged. `TB-1.1.7-sayana-chat-transcription-VERIFY.md` is not a direct uploaded file and remains marked for verification.
4. Run the existing `build-site.bat` from the repository root.
5. Inspect `docs/tb/01/01/01.html`, `04.html`, `05.html`, `06.html`, and `07.html` locally before committing. Verify that the auspicious concluding line appears under TB 1.1.7.
6. Use GitHub Desktop to review, commit and push when satisfied. Do not upload or commit privately held teachers' scans.

## Textual caution

This is a **complete-coverage editorial WORKING draft**, not a critically collated edition. Original OCR has been kept untouched. The revised study pages present supplied Sanskrit bhāṣya with English explanatory translations; they still require verification against a printed Sāyaṇa witness. The 1.1.1 Sanskrit mūla accents especially remain to be collated against an independent full source.

For details see `editorial/tb/01-01-01-to-07-review-report.md`.
