# TB 1.1.4–1.1.7 | Complete working scholarly handoff

This package contains four updated study pages, four original Sāyaṇa source transcriptions, a Mattūru procedural cross-reference, and an editorial checklist.

### Windows installation

1. Make a safe backup or commit your current repository first.
2. Extract the ZIP **inside** the `taittiriya-samhita-study` repository, preserving the relative directory tree. Merge folders, do not delete existing `tb/` or `sources/` folders.
3. Review the four replacement files in `tb/01/01/04.md` through `07.md`. If you have edited them locally, merge changes instead of overwriting.
4. Run your existing `build-site.bat` to regenerate the website. The builder should create `docs/tb/01/01/04.html` through `07.html`.
5. Verify translations and Vedic accent rendering before committing and pushing the generated site.

The package **does not** change `build.py`, `build-site.bat`, `docs/`, or earlier TB files. It also does not contain anyone's private teacher manuscripts.

### Scope / limitations

Original Sanskrit transcripts are archived without alteration. The working pages contain translated commentary throughout but are not yet source-critically proofread. The Mattūru parallel is based on verified sections of the public paddhati and currently provides an English crosswalk, not a full independent translation of the lengthy ritual manual. See the editorial checklist.
