# Immutable research evidence

[`A11_extension4_bundle_v2.zip`](A11_extension4_bundle_v2.zip) contains all 16,057 archived research members, including the large A3 cylinder certificate, source-pinned Python programs, exact outputs, two completed local `2^32` descent runs, independent audit records, source literature, and internal SHA-256 manifests.

Archive SHA-256: `bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec`.

Archive size: 72,476,451 bytes. Uncompressed contents: 509,570,300 bytes.

The compression keeps every original evidence member available while respecting GitHub's ordinary per-file size limit. No original certificate is replaced with a summary.

From the repository root:

```sh
python3 tools/unpack_evidence.py
```

The verified extraction is written to `.work/evidence/a11-cycle-study-20261205/`. The script refuses a pre-existing destination. Use a different `--destination` to repeat extraction. It checks the pinned archive SHA-256 before writing and rejects unsafe paths, symbolic links, duplicate members, unexpected member counts, and unexpected extracted sizes.

The archived entry point is `EXTENSION4_README.md`. The paper's exact file citations are relative to the extracted research root unless stated otherwise.

[`EXTENSION4_PACKAGE_RECORD_v2.json`](EXTENSION4_PACKAGE_RECORD_v2.json) records generation and archive provenance; [`EXTENSION4_PACKAGE_VALIDATION_v2.json`](EXTENSION4_PACKAGE_VALIDATION_v2.json) records the already-completed clean extraction, nine reproductions, and member rehashing. These are saved execution records, not claims that every large calculation is rerun by the extraction command.

Reviewed later results are supplied separately under [the fifth-extension directory](../research/extension5/) and [the sixth-extension directory](../research/extension6/). Historical archive files are not edited when a newer statement or method is developed.

The [fifth-extension addendum](A11_extension5_addendum.zip) preserves 19 original finalized files and one internal manifest, with 20 members in total. It is 708,555 bytes and has SHA-256 `f178a38fa8dc1f4f0d643b3236378808b7955e22789dcca88af2fe45c734a92d`. The [fifth-extension package record](EXTENSION5_PACKAGE_RECORD.json) binds the original files, publication copies, recorded execution results and actual optimized-mode checks. Only the publication Markdown copies adjust historical source links; Python and JSON files retain their original bytes.

For a fresh run of all six short fifth-extension checks after extracting the historical bundle:

```sh
python3 -B tools/reproduce_extension5.py --report .work/fresh_extension5_report.json
```

This writes into a new `.work/extension5-reproduction` directory and compares regenerated results with the saved certificates. For another run, supply a new `--destination` and `--report`. The suite checks all 6,136 endpoints, independently replays the stated rational words and integer return domain, and compares the improved height shift with saved Farey certificates. It does not rerun the large historical height or A3 computations.

The [sixth-extension addendum](A11_extension6_addendum.zip) preserves 13 original files plus its manifest, including the original normalized-gap audit, multi-defect proofs and checkers, and scoped manuscript reviews. The archive has 14 members, is 156,040 bytes, and has SHA-256 `9a0d0f2ccd3305278e83723aaf8459cb267c46fa094596ce73a8f1422316e026`. The [package record](EXTENSION6_PACKAGE_RECORD.json) hashes every original member and records the publication copies. Multi-defect Python and JSON copies retain the original bytes. The rho publication copies adapt source bindings and commands explicitly; their mathematical checks are unchanged. The byte-identical [original author note](../research/extension6/multi_defect_note_original.txt) supports the independent checker's historical hash binding.

From the repository root, the sixth-extension reproduction is:

```sh
python3 -B tools/reproduce_extension6.py --report .work/fresh_extension6_report.json
```

It stages the unmodified author and independent checkers in their required directory layout, compares every stable output and all 24,568 endpoint streams, and reruns the rho certificate byte comparison in normal and optimized modes. Choose fresh destination/report paths for repeated runs. The finite endpoints cover 46,475,110 parameter pairs by the proved monotonicity; they are not an enumeration of that many cycle words. The independent analytic proof supplies the unbounded tail.
