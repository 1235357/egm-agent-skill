# Distribution, verification, and maintenance

## Source and artifact contract

Canonical repository: https://github.com/1235357/egm-agent-skill . Distribution version is 1.1.0; the unchanged optional runtime protocol remains 1.0.0. `public-files.json` and `distribution/layout.json` enumerate the exact 41 public source files. No globs authorize additional files. The source catalog contains metadata, not the copyrighted source texts. Private reading/adoption records, corpora, credentials, Git objects and generated artifacts must remain outside public source. `UNLICENSED` grants no open-source license; public visibility does not grant rights in referenced third-party works.

The portable Skill ZIP has exactly one `elephant-goldfish/` tree. The plugin ZIP has only the minimal `plugin.json` and `skills/elephant-goldfish/` payload, with no MCP, hooks, app, marketplace component or hidden host instructions. npm ships canonical sources once, the offline installer/build tooling and generated release provenance. There are no dependencies or lifecycle scripts. `test_public_package.py` checks repository layout and is intentionally absent from the standalone skill; the immutable historical link remains available. Other historical runtime tests are shipped for reproduction, not a claim that arbitrary relocated layouts pass every repository test.

## Build from reviewed source

Prerequisites are separately available Python 3.12, Node 24 and npm. The local reviewed baseline was Node 24.19.0 with npm 11.9.0; actual build results must record their own versions. Installer, materializer and builder operations are Linux-only. The pinned CI matrix uses Node 24.22.0, Python 3.12.15 on ubuntu-24.04 for operational validation/builds and Python 3.12.10 on windows-2025 for unsupported-operation refusal checks only. Record the npm version actually bundled with that Node toolchain. Reproducibility is required within the same Node/npm/Python toolchain; cross-npm-version or cross-OS tarball-byte equality is not promised.

From a clean complete repository root:

```sh
python -B elephant-goldfish/scripts/check_public_export.py --root . --allowlist public-files.json
python -B distribution/build.py --root /absolute/source --out /absolute/new-output --source-commit <verified-40-lowercase-hex-commit>
```

The builder accepts only those flags. Output must be a new nonexistent directory outside and not above source. Exclusively control the output parent during finalization. No overwrite mode exists; observed collisions refuse, while ordinary filesystem rename cannot guarantee atomic no-replace against nonparticipating concurrent writers. Failure removes only the builder's own private staging, not user output.

The commit argument is a label until independently matched to complete GitHub source read-back; the builder cannot authenticate it. Successful output contains exactly:

- elephant-goldfish-1.1.0.skill.zip
- egm-agent-skill-1.1.0.plugin.zip
- egm-agent-skill-1.1.0.tgz
- release-manifest.json
- SHA256SUMS

Build twice to distinct fresh output directories with the same source commit and toolchain, and compare all five files byte-for-byte. ZIP entries are sorted regular files with fixed timestamps, permissions, no directory records and no compression. npm dry-run inventory must match the literal expected tree before real pack; both use `--ignore-scripts`, isolated config/cache and no shell. Linux uses Node plus the validated official npm JavaScript CLI without a shell. The builder refuses unsupported platforms with E_PLATFORM before source/output traversal, npm discovery, subprocesses or staging. Unknown npm layouts refuse. No registry publication is part of building.

The manifest records repository, version/tag, source commit/digest, exact source inventory, pinned runtime hashes, generated skill-manifest hash, and every archive member's bytes/hash. SHA256SUMS covers the three archives and manifest, not itself. Validate both exact inventories and bytes; reject unexpected members, symlinks/hardlinks, traversal, duplicates/case collisions, device names, special files, sparse archive members and bounds violations before extraction. Limits are 256 files, 1024 traversed entries, depth 24, 4 MiB per file, 16 MiB file total, 1 MiB JSON, and 20 MiB compressed archive. Never extract unvalidated archives with an unbounded extract-all operation. Digests establish consistency against trusted expected values, not a publisher signature.

Filesystem inputs have a different guarantee from archive members: all inputs must be bounded, stable, singly-linked regular files with usable allocation metadata. Observed allocated blocks times 512 below logical size refuses; missing or invalid metadata also refuses. This does not prove absence of every filesystem hole. Preallocation can mask a hole, and such a file can be accepted within the unchanged 4 MiB per-file and 16 MiB total logical-byte limits and exact hash/inventory checks. Conversely, compressed or inline-stored files can be refused conservatively. No all-sparse-files filesystem exclusion is claimed. Sparse archive-member rejection remains categorical.

Canonical sources remain unchanged during materialization. Only reviewed link destinations are rewritten, including the generated verification record. Historical public-package-test/export links point to baseline commit c186b5c941b9ed40d97d9b98f9b751ea31014526 and are not presented as current-release test evidence. Local Markdown targets/fragments must resolve within the generated payload; unsupported local syntax fails closed.

## Tests and read-only CI

From repository root, the portable wrapper suite is:

```sh
python -B -m unittest discover -s distribution/tests -t . -v
python -B -O -m unittest discover -s distribution/tests -t . -v
```

On Linux, also run the unchanged original suites:

```sh
python -B -m unittest discover -s elephant-goldfish/tests -v
python -B -O -m unittest discover -s elephant-goldfish/tests -v
```

The managed task uses `candidate/distribution/tests` with top level `.`; its method IDs start `candidate.distribution.tests.test_distribution.DistributionTests`. Repository CI method IDs omit `candidate.`. Tests use isolated temporary directories and actual CLI subprocesses. The optional EGM runner observes bounded Python unittest wrappers, not a native Node adapter or a security sandbox. Its POSIX process assumptions and Windows descendant-termination limitations remain unchanged. A standalone relocated gate may be exercised with `python -B elephant-goldfish/scripts/egm_gate.py --help`; repository-layout tests require the full source checkout. A runtime freeze does not certify readiness: incomplete adoption/reviews must still refuse.

The workflow is JSON syntax, which is valid YAML and allows strict standard-library structural checks. It triggers on push, pull_request and published Release, with permissions exactly `contents: read`. Official Actions are pinned to reviewed full commit hashes; checkout does not persist credentials. Node package-manager auto-cache is disabled because no lockfile is shipped. Only Linux builds artifacts outside source and uploads them under a Linux-specific name using the existing CI artifact facility. Windows neither builds nor uploads release artifacts. No registry/release publication, deployment, credentials, trust setup or scheduler occurs in this workflow.

Linux requires all 12 mapped distribution methods normally and under optimization, without skips. DIST12 invokes all original runtime/export/public-package tests normally and under optimization, so CI does not need duplicate standalone steps. The managed method IDs remain unchanged.

Windows CI explicitly invokes only the dedicated refusal class, never DistributionTests or its build-performing setUpClass:

```sh
python -B -m unittest -v distribution.tests.test_distribution.WindowsPlatformRefusalTests
```

That class checks real CLI help/version success and E_PLATFORM refusal for install, verify, upgrade and applicable dry-run forms. It also checks materializer, managed-tree validation and builder refusal before supplied-path access, complementing actual subprocess sentinel inventories with instrumented no-access guards. Temporary targets and sentinels must remain unchanged, and build output must remain absent. Windows evidence establishes refusal only. It is not an operational installation pass, a skipped capability probe, or a full original-runtime pass. The original runtime's Windows process limitations remain unchanged. Both Linux validation/build and Windows refusal jobs must actually pass for the stated release contract; an authored workflow or artifact upload alone is insufficient.

The release verifier reads exact-commit Linux CI artifacts and independently verifies manifest repository/version/source_commit/source_digest, source_files, extracted skill/plugin inventories, every payload hash and skill_manifest_sha256 against independently verified source and locally rebuilt Linux outputs. Missing or different evidence blocks the corresponding release claim. No Windows release artifacts or cross-platform payload-equivalence claim exist. Keep actual job links and comparison results in the delivery record; this document does not assert a successful run.

### Platform and allocation corrections, 2026-10-15

Earlier Windows operational plans were blocked by separator and sparse/reparse findings. Native Node APIs do not establish complete Windows sparse-attribute or arbitrary reparse-point detection, so this release explicitly withdraws Windows operations. The manually importable ZIP remains available for a host-supported import flow, without universal execution or enforcement claims. Earlier blockers and unperformed native capability probes remain unresolved prerequisites for any future Windows support; a refusal-only pass does not recast them as successful support.

The inspected baseline is [Node 24.19.0 libuv on Windows](https://raw.githubusercontent.com/nodejs/node/v24.19.0/deps/uv/src/win/fs.c), its [native stat conversion](https://raw.githubusercontent.com/nodejs/node/v24.19.0/src/node_file-inl.h), and [JavaScript Stats fields](https://raw.githubusercontent.com/nodejs/node/v24.19.0/lib/internal/fs/utils.js). Microsoft documents [file attributes](https://learn.microsoft.com/en-us/windows/win32/fileio/file-attribute-constants) and [retrieval interfaces](https://learn.microsoft.com/en-us/windows/win32/fileio/retrieving-and-changing-file-attributes). This source inspection is not actual Windows execution or proof about future Node versions. No new native extension, subprocess helper or dependency restores Windows operations.

A later Linux counterexample showed that preallocation can conceal a hole from allocation counts. The filesystem guarantee was explicitly corrected to the observable allocation predicate above; the counterexample was not claimed eliminated. Logical bounds, hashes, links, identity, provenance, transaction safeguards and categorical sparse archive-member refusal remain in place.

## Publish and record each outcome separately

After current local evidence and actual content/index/history privacy audit, publish the reviewed source only with the user's authority. Independently read back every file and the immutable commit. Rebuild artifacts labeled with that exact commit. Verify the tag resolves to it and version/tag agree. A plain GitHub Release and binary asset availability are separate: if binary upload is unavailable, deliver verified archives through supported attachments or CI artifacts and clearly mark Release assets unavailable.

Verify one real npm install from the exact published GitHub commit using `--ignore-scripts` and isolated temporary configs/cache/prefix before recommending it as an observed working route. This network check is separate from offline tests. A local release tarball provides an additional install route. Neither route requires npm registry publication. Registry authentication remains pending (`npm whoami` returned ENEEDAUTH); name ownership, integrity and dist-tag read-back would all be required for any separately authorized registry publication. Never configure new publishing credentials or persistent permissions implicitly.

Create a private ChatGPT skills-only plugin only from the verified plugin archive using an authorized service. No existing plugin ID is assumed. Retain returned plugin and release identifiers outside public source. Read back saved files, version, diagnostics, exactly one expected skill, sharing scope, and installation/activation state if exposed. An accepted upload alone is insufficient; do not add an MCP component to repair missing skill ingestion.

Report these independent outcomes: GitHub source/tag/Release; available and verified archives; npm registry publication or authentication blocker; explicit local install/verify; plugin identity/version/component/activation; observed Linux operational evidence and Windows refusal-only evidence. Do not combine pending states into a blanket published/installed claim.

## Future release-to-plugin maintenance

Automatic hourly release-to-plugin polling is pending approval of a supported mechanism and is not configured. No Release webhook is assumed from a PR-event capability. Scheduler settings are not granted by these instructions. This procedure is a future maintenance contract, not an active updater.

For a later authorized update, select only a newer stable Release from the exact canonical repository; ignore drafts/prereleases. Verify tag, version, commit and full manifest consistency. If verified assets exist, validate their digests and inventory. Otherwise read exact released source and build with the separately pinned, previously reviewed builder. Do not execute a changed release-provided helper merely because it was published. Changed builder/layout contracts, runtime pins or unreviewed source scope require new review.

Re-read the existing SAME plugin ID and current release ID. Update with expected_release_id to protect against concurrent changes. Compare old/new inventories; explicit deletions may remove only previously managed obsolete paths, while unrelated user files and sharing settings remain untouched. Overlay omission is not deletion. Stop on collisions or concurrent changes requiring reconciliation. Read back the version and one expected skill; report activation separately. Deduplicate by repository, release ID, tag, commit, plugin ID and resulting plugin release ID; failed updates must not be marked complete. This source stores no account IDs, secrets, private records or scheduler configuration.

## Complete sources after installation

Public installation supplies a metadata-only source catalog, not completed source adoption. Follow the [source-delivery contract](../elephant-goldfish/references/source-guide.md). The main agent must directly read the entire supplied cleaned lecture including Q&A and the complete article. Video login, downloading video, slides, and audio verification are unnecessary when the supplied complete payload is available.

An owner-private plugin may contain the exact nine-file private-sources overlay. Public installs may use an explicitly selected absolute companion C with C/private-sources containing the same nine files. Inspect the skill’s bundle first; never scan arbitrary directories, guess environment variables, auto-download, or mix roots. A defective bundle or conflicting dual roots keeps adoption incomplete. Verify bytes and mapping, then record actual current-session reading outside public and shipped plugin trees. Catalog/adoption schemas, gate, runner, templates, distribution configuration and executable behavior remain unchanged. No new automatic discovery/import command or enforcement is provided.

Private corpus delivery does not authorize public redistribution. Keep payloads, private source roots, read records, and derived corpus outside the public tree and all publication staging/history. Inspect positive export allowlists, contents and retained history before publication; ignore rules alone are insufficient. Report source integrity, actual reading, learning, static review, executed tests, live plugin update and publication as distinct outcomes. The private overlay is not produced by the unchanged public distribution builder.
