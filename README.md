# Medical study vault template (Portuguese)
A reusable, blank Obsidian vault for primary-care physicians studying for examinations. This is a study organizer, not a course, EHR, clinical decision system, official examination syllabus, or validated clinical resource. No exam questions, patient cases, guideline extracts, or personal notes are supplied.

## Use
1. Download Obsidian from the [official site](https://obsidian.md/download) and install it yourself, if desired.
2. Extract this package into a new local study directory. Open the included cofre-modelo folder as a vault. Do not merge it with existing personal or clinical vaults.
3. Open "Comece aqui" and optionally use the graph view (Ctrl+G).
4. Fill in the exam plan using the official announcement, not the example topics as an authoritative syllabus. Official MFC information: [SBMFC](https://sbmfc.org.br/concurso-atual/).

Contents: thirteen blank subject indexes, six note templates, mistake notebook, flashcard/question formats, reverse calendar, empty rapid-protocol index, link graph settings, and local privacy guidance. No community plugins are included. Sync and Publish are configured off. This does not prevent the user from enabling syncing, exporting, or entering personal data.

## Verification (offline, Python 3.10+, standard library)
```sh
python validate_vault.py
python -m unittest discover -s tests -v
```
The new validator checks the template's expected structure, Markdown links, JSON syntax and selected config settings. It does not open Obsidian or establish runtime compatibility, clinical correctness, privacy compliance or content ownership. Never apply it to a real vault. An original PowerShell installer and AI installation prompt were deliberately excluded; this release neither installs software nor changes security policy.

The project owner has approved MIT for original validator/test code and CC BY 4.0 for original educational Markdown templates. See LICENSE-SCOPE.md and LICENSE-TEMPLATES.md. Neither license extends to Obsidian, official examination materials, or other third-party content. Not affiliated with Obsidian or SBMFC.
