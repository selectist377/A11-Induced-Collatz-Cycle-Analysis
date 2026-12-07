# Sample-page review of the delivered PDFs

The final [English PDF](../paper/main_en.pdf) has 26 pages, SHA-256 `ca02ebd225ee3c1f8974f229d413748add33ec66874666e01c09b2f9e4b03027`. The final [Chinese PDF](../paper/main_zh.pdf) has 23 pages, SHA-256 `12e850d07fc46807a78c2b207b19cb6c4280fcc4f16f19ca32ff47b2c7dd7bf3`. Both were actually compiled with Tectonic 0.17.0 on 2026-12-07. The [build record](pdf_build.json) binds these PDFs to their source and bibliography hashes and the compiler logs.

Poppler 26.11.0 successfully extracted text, reported fonts and page metadata, and rendered previews. The [English inspection](pdf_en_inspection.json), [Chinese inspection](pdf_zh_inspection.json) and [additional rendering record](pdf_extra_previews.json) preserve the commands and hashes. Preview paths refer to the local build environment; the PDFs, extracted text and logs are included in the repository. Rendered PNGs are not required for reproduction and are not included.

The following current PDF pages were opened and visually read:

| PDF | Pages | Coverage |
|---|---|---|
| English | 1, 12, 17, 18, 26 | Title/author/date and abstract, explicit rho thresholds, full concentrated-span proof and two-defect corollary, final bibliography page |
| Chinese | 1, 10, 11, 15, 16, 23 | Title/author/date and abstract, bridge/rho bounds and explicit threshold table, concentrated-span theorem and principal proof equations, bibliography |

The inspected pages have legible mathematical notation, intact fractions and tables, readable Chinese glyphs, and no observed clipping or overlapping text. This is a sample-page rendering review, not an assertion that every page was visually inspected. Compilation produced nonfatal line-box warnings; the inspected pages remain readable. Neither rendering nor successful compilation verifies the mathematical proofs.

The independent mathematical and arithmetic reviews are linked in the [sixth-extension guide](../research/extension6/README.md), and the overall [verification scope](../docs/VERIFICATION_SCOPE.md) distinguishes formalized algebra, exact finite computations, analytic proofs and remaining open cases.
