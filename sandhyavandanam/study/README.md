# संस्काररत्नमाला: complete Sandhyā-source importer

This package imports the continuous Sanskrit Wikisource **fourth prakaraṇa**. It creates TWO Obsidian Markdown files:

1. `SRM-Sandhya-Complete-Unproofread.md`, from the sentence beginning `जाते ब्रह्मोपदेशे तु` through `इति प्रातःसंध्या ।`, just before the separate section on food.
2. `SRM-Fourth-Prakarana-Complete-Unproofread.md`, an archival copy of the entire fourth prakaraṇa to ensure nothing contextual is lost.

Neither file is a scan-proofread edition or a translation. The script preserves rendered paragraphs and does not deliberately emend Sanskrit. Page boundaries are not inferred from the continuous Wikisource chapter.

## Install

Copy `import_srm_sandhya.py` to your existing
`F:\github\taittiriya-samhita-vault\taittiriya-samhita-study\sandhyavandanam\study\` folder.

Open `cmd` in that folder and execute:

```bat
python import_srm_sandhya.py
```

The computer must be online. No extra Python packages are required. The importer will NOT overwrite existing files. It will report an error instead of saving an incomplete extraction if either section boundary cannot be located.

## Editorial policy

Keep the archived chapter separate from the website's public articles. Do not publish either unproofread import directly. Proofread against the scanned printed edition, including `रक्षाꣳसि`, notes, accents, quotations, and page breaks. Maintain the existing `01-Sandhya-Svarupam.md` as a study note, not a source edition.

Source: https://sa.wikisource.org/wiki/संस्काररत्नमाला_(भागः_१)/चतुर्थं_प्रकरणम्
