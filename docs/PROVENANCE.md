# Provenance and preservation

This repository continues the A11 full-return research begun in [A11-Induced-Collatz-Dynamics](https://github.com/selectist377/A11-Induced-Collatz-Dynamics), with the inherited source pinned at commit `8171a4c8460ecf70727de6875ec72a224e09d029`.

Author: Steven Selectist Albert. Publication preparation date: 2026-12-06.

The authoritative fourth-extension archive is [A11_extension4_bundle_v2.zip](../artifacts/A11_extension4_bundle_v2.zip):

- Bytes: `72476451`.
- SHA-256: `bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec`.
- Members: `16057`; uncompressed bytes: `509570300`.
- It preserves all 15,996 members of the third-extension archive byte for byte and adds the fourth-extension material and its new manifest.
- The completed clean extraction and reproduction report is [EXTENSION4_PACKAGE_VALIDATION_v2.json](../artifacts/EXTENSION4_PACKAGE_VALIDATION_v2.json) (PASS): nine reproductions, 495 local Markdown links, and rehashing of every archive member. This quick reproduction does not re-execute the two completed full `2^32` descent computations, the inherited A3 domain enumeration, or the externally published `2^71` computation.

The compressed evidence archive is stored intact because one inherited JSON certificate is 362,099,932 bytes, larger than GitHub's ordinary per-file limit. Its inclusion in the archive is not a claim that the large computation was repeated during publication preparation. The archive, its member manifests, the generation logs, and the distinct independent audits document the actual verification levels.

Historical source texts and results are preserved as historical evidence. Current statements in the new papers and proof-status documentation take precedence over older exploratory or conditional claims. In particular, a conditionally formalized statement in the earlier repository is not silently promoted to an unconditional theorem here.

The [fifth extension](../research/extension5/README.md) and [sixth extension](../research/extension6/README.md) are maintained separately so that the hashes bound into earlier certificates remain unchanged. Their [fifth](../artifacts/A11_extension5_addendum.zip) and [sixth](../artifacts/A11_extension6_addendum.zip) original-file archives preserve historical inputs and reviews. Publication copies explicitly identify path and source-binding adaptations. The byte-identical [sixth-extension original author note](../research/extension6/multi_defect_note_original.txt) remains available for the independent checker's input binding.

The current manuscript date remains 2026-12-06. Both delivered PDFs were actually compiled on 2026-12-07, as recorded in the [PDF build record](../verification/pdf_build.json); direct Lean compilation is separately recorded in the [Lean build record](../verification/lean_build.json). Fresh [fifth-extension](../verification/publication_extension5.json) and [sixth-extension](../verification/publication_extension6.json) publication reproductions are distinct from the historical archived runs.

All-cycle exclusion, including unrestricted complete-return count and arbitrarily small positive logarithmic gap, remains unresolved. The new concentrated-span theorem applies only to the stated three fixed templates and placement restriction. It does not establish the general result for every cycle with minimum boundary valuation 0, 1 or 2.
