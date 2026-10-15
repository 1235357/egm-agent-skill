# Runtime verification and self-application record

**Runtime bootstrap: independently reviewed and tested. Separate public-export checker follow-on: completed under the unchanged pinned runtime.** This record summarizes observed checks and the actual completion result. It is not a portable authenticated gate receipt or publication clearance. See [the procedure and its limits](self-application.md).

## Verified runtime snapshot

Observed on 2026-10-15 using Python 3.12.14 on a POSIX host:

- [Gate](../scripts/egm_gate.py), SHA-256: `80a76da218ef09a27a436fbf93e775d2b43895f357ef46eaa78fc7f0d894be62`.
- [Runner](../scripts/egm_runner.py), SHA-256: `a39388bdf55730cce5d4649281929099362adaad85302a54db71f7cf5aead0e4`.
- [Source catalog](source-catalog.json), file-byte SHA-256: `42f0a6c44dd8f1b83edacc20d778293cd602e13f367db71f80ecdfa148f35509`. Its canonical JSON digest is separately specified in the evidence contract.
- [Gate tests](../tests/test_gate.py), SHA-256: `06e1e2e7a06af18b499dda4d337d29ef964f851ad6468f58208fe9301c0d4536`.
- [Runner tests](../tests/test_runner.py), SHA-256: `80a0db3f3987a74c41e779c3860218211ebd6c16869585e3aa6fa1690af830f2`.
- [Package tests](https://github.com/1235357/egm-agent-skill/blob/c186b5c941b9ed40d97d9b98f9b751ea31014526/elephant-goldfish/tests/test_public_package.py), SHA-256: `706b004f1ae91587c8d3601e6c55b5e92b5f54e0d2ff078b1b56d97aee67e289`.

The following repository-root commands were observed, with no skips:

```sh
python -B -m unittest discover -s elephant-goldfish/tests -v
python -B -O -m unittest discover -s elephant-goldfish/tests -v
```

Results: 50/50 passed normally in 7.890 seconds; 50/50 passed under optimization in 8.101 seconds. Before/after inventories of the listed runtime, catalog, and test files were identical. An independent runtime reviewer also observed 50 passing tests after the repair. These are historical observations of the specified snapshot, not a claim that later documentation, package layout, or test changes have already passed. Revalidate the final assembled package before release.

Raw logs and the detailed review are retained separately and are not bundled here. The executable test sources above support reproduction; this public summary does not provide independently authenticated provenance.

## Review changed the implementation

The initial green suite did not detect that Python 3.12 `Path.iterdir()` materializes directory names via `os.listdir` before an in-loop count check. The reviewer reproduced this: the advertised subtree entry cap did not bound that allocation.

The repair uses a context-managed `os.scandir` stream. The regression `GateTests.test_test_tree_scans_incrementally_with_entry_cap` forbids eager `os.listdir`, counts real yielded entries, and requires rejection after exactly 1025 entries with iterator closure. The independent reviewer verified the repair and reran five adversarial probes covering skipped subtests, output flooding, stale receipts after abrupt exit, replaced lock identity, and failed log persistence. No remaining confirmed runtime blocker was reported for the pinned gate and runner.

Tests use original synthetic fixtures. Synthetic review/adoption records exercise consistency checks; they do not establish actual source reading, authentic review isolation, semantic sufficiency of tests, or operator authority. Windows behavior was not verified. Bounds are not a security sandbox; mutable evidence is unauthenticated.

## Bootstrap and later work are distinct

The runtime was bootstrapped under a prose protocol with reviews and tests. A gate that did not yet exist could not have enforced that earlier implementation. Any later gate check of bootstrap artifacts is post-hoc validation, not proof of prior prevention.

## Completed substantive follow-on

The separate read-only, no-network public-export checker used the gate, runner, and catalog hashes listed above without changing them. Three independent parallel cold reviews were used as an explicitly labeled adaptation; the main agent reconciled comprehension before relying on readiness. Source adoption remained an operator attestation within the same main-agent continuity.

Observed chronology on 2026-10-15:

1. The initial readiness invocation refused missing comprehension-review evidence (`missing_file`). The first frozen design digest was `bada90d74b666c7449de0c51325864880effe67b97b14fee54ee825b60b557ad`.
2. Three cold reviewers inspected that design. Criticism found a high-severity blocking gap: checking only previously observed files could miss a newly added unallowlisted file after directory enumeration. Comprehension independently noted the ambiguity. The saved subsequent failed readiness invocation reported an unsafe absolute review-input path; it is not evidence that the machine reached or diagnosed the substantive blocker. The blocker itself was retained in the actual review record.
3. The design was revised to require a full bounded final directory traversal, including directory identity and membership checks. Fresh comprehension, criticism, and readiness reviews assessed frozen design digest `0fb975ca93a4a0085ebde44e7d0ed91bbd3f2ef30669398dabfba9f6b31f8681`. A nonblocking depth ambiguity was recorded in the decision ledger: root depth zero, counting directory edges rather than filenames. Current readiness passed before implementation.
4. Separate implementation and test owners produced the checker and original synthetic tests. A real closed-pipe probe found that Python shutdown could replace intended exit 1 with exit 120; output-failure handling was repaired before the final snapshot. Nine managed tests then passed under the pinned runner.
5. A deliberate comment-only change to a declared test file caused completion to refuse with `stale_manifest`. The exact original test bytes were restored, implementation was re-frozen, and the managed nine-test suite passed again. Final implementation digest: `67654598577675e815fcff778aead53f2cd7613ee9d8e6acf8aff59357f48068`.
6. A separate fourth cold reviewer inspected the final design and implementation, ran all nine tests independently, and passed five additional probes: a valid baseline, deeply nested JSON rejection, lexical symlink/parent-root rejection, nested Git metadata rejection, and mutation between rehash and final traversal. The review reported no findings.
7. Final completion passed at 02:53:46 UTC. Its readiness, observed-tests, and code-review checks all passed. Completion evidence digest: `3325c598cb3b3c912c8e8ea78d3cd4ac4cfcd85e8c89e15c79e8c627a5234095`.

Public integration preserves the tested checker and test bytes:

- [Checker](../scripts/check_public_export.py), SHA-256: `d5d143846f3f1fbb852b506bc7d3830dff82fc5b34823a4f74d7b079cfb9f177`.
- [Checker tests](../tests/test_export.py), SHA-256: `941628c8337622533c3483e122e94ebed3616f87ac115790a12b4d01df6669b0`.

See the [runnable export command](https://github.com/1235357/egm-agent-skill/blob/c186b5c941b9ed40d97d9b98f9b751ea31014526/README.md#check-a-public-export) and [public file allowlist](https://github.com/1235357/egm-agent-skill/blob/c186b5c941b9ed40d97d9b98f9b751ea31014526/public-files.json). The historical 50-test bootstrap result and the separate nine-test follow-on result are distinct observations. A subsequent assembled-package run passed 60/60 tests normally in 8.084 seconds and 60/60 under optimization in 8.372 seconds. The actual export checker also passed for exactly the 27 allowlisted files. Runtime, test, catalog, and allowlist hashes remained unchanged across those checks. Later documentation changes still require final content and staging review; none of these checks establishes publication clearance.

## Provenance and publication limits

Detailed reviews, local receipts, and private adoption inputs are retained separately. This public record reports their outcomes without redistributing private inputs or complete source materials. A digest identifies an evidence snapshot; it neither authenticates its author nor lets a reader reconstruct unavailable private evidence. The complete EGM sources must be obtained separately and lawfully.

These observations were made on Linux/Python 3.12.14. Windows execution and descendant-process behavior were not verified. Filesystem checks detect changes only at their observation points and do not promise an atomic snapshot or adversarial-filesystem security. The checker does not inspect the true Git index, committed history, or copyright ownership. No host hook, guaranteed agent obedience, license grant, or publication authorization is implied.
