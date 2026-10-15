# Elephant-Goldfish: agent workflow and evidence gates

For the complete owner-private package, follow the [private release guide](private-release/README.md) and its verified source/archive checks. A source checkout alone does not prove that a Release has been published; verify the Release, source commit and archive checks before installing. The v1.1.0 installation/build examples below are historical regression references, not complete private installers. Legacy raw-root builds refuse this corpus-bearing repository; do not use the old npm route for the private package.

**Development status: runtime independently reviewed and tested; substantive follow-on completed under the pinned gate.** The runtime passed 50 tests normally and with Python optimization at its recorded bootstrap snapshot. The separate public-export checker subsequently passed its nine managed tests, fresh code review, and completion gate after real design revisions and refusal checks. See the [verification record](examples/self-application/README.md) for exact chronology, hashes, and scope. The historical 27-file package subsequently passed 60 tests normally and under optimization; those observations describe that snapshot, not the new distribution tooling. Content/staging/history review and publication remain separate; no active host hook, successful installation, or publication clearance is claimed.

This project turns a substantial task into a self-contained design, challenges that design with genuinely fresh reviewers, and carries the authorized implementation through verification. The main agent maintains continuity (the elephant); independent reviewers expose what the artifacts fail to communicate (the goldfish).

The local gate is designed to check explicit review records, frozen file hashes, scoped decisions, and actual bounded Python unittest observations. It gives a cooperative agent a concrete point at which to stop. It cannot compel an arbitrary agent to use it or establish that a self-authored review is honest.

## What the agent does

1. Read the complete EGM sources itself on initial adoption and record actual coverage, including gaps. Full source text is **not bundled in public packages**; see the [source guide](elephant-goldfish/references/source-guide.md).
2. Establish the need, current behavior, constraints, pass/fail criteria, and authority. Preserve a concise concepts brief for continuity.
3. Write a design that another agent can implement without the original conversation.
4. Freeze the design inputs. Give separate cold reviewers only the frozen review packet, excluding the concepts brief, prior verdicts, and conversation. Reconcile evidence rather than counting votes.
5. Require current readiness before implementation; implement only within separately granted permission. Run real checks, obtain a fresh code review, and require current completion evidence.
6. If an input changes or a blocker appears, reopen the affected stage. Preserve the design and actual results with the work.

For a trivial understood change, use a proportionate fix and check. Do not manufacture a large ceremony or claim full EGM adoption from a summary.

## Distribution and installation

Distribution version 1.1.0 adds a portable Skill ZIP, a skills-only plugin ZIP, and an npm-installable tarball. The unchanged optional gate retains runtime protocol version 1.0.0. See [installation and explicit upgrades](docs/INSTALLATION.md) and [build, release verification, and maintenance](docs/DISTRIBUTION.md). Node 24 or newer is required for the installer; Python is separately required to run the optional gate. There are no npm lifecycle hooks. Installing the npm package does not install or activate a skill automatically.

These are separate outcomes: verified source publication on GitHub, npm registry publication, a local managed skill installation, and private ChatGPT plugin creation/activation. This source document does not attest that any of them occurred. npm registry authentication is pending (the recorded check returned ENEEDAUTH); no existing plugin ID has been established here. Automatic hourly release-to-plugin synchronization is pending approval of a supported mechanism and is not configured. Installer, materializer and builder operations in this release support Linux only. Windows CLI help/version are available; valid operations fail closed with E_PLATFORM before supplied-path access. The manual Skill ZIP can be imported where a host supports it, without a universal activation or enforcement guarantee. Windows CI verifies refusal only; writing the workflow is not evidence of a successful run.

## Entry points

- [Repository instructions](AGENTS.md): route substantial work to the skill within host permissions.
- [Operative skill](elephant-goldfish/SKILL.md): actions for the main agent.
- [Agent protocol](elephant-goldfish/references/agent-protocol.md): isolation, review roles, reconciliation, and stop conditions.
- [Evidence contract](elephant-goldfish/references/evidence-contract.md): normative schemas, file scope, CLI, and validation limits.
- [Self-application](elephant-goldfish/references/self-application.md): finite bootstrap and the separate follow-on task.
- [Optional hook boundary](elephant-goldfish/references/optional-hook.md): why a local gate is not universal host enforcement.

## CLI workflow

These commands describe the implemented CLI workflow, not evidence that a particular task passed it. Use an authorized Python environment and a separate task workspace. Check the pinned runtime verification record and obtain current task-specific evidence before relying on a result.

```sh
python -B elephant-goldfish/scripts/egm_gate.py freeze-design --root /absolute/task-workspace
python -B elephant-goldfish/scripts/egm_gate.py gate --root /absolute/task-workspace --stage readiness
python -B elephant-goldfish/scripts/egm_gate.py freeze-implementation --root /absolute/task-workspace
python -B elephant-goldfish/scripts/egm_gate.py run-tests --root /absolute/task-workspace --start-dir tests
python -B elephant-goldfish/scripts/egm_gate.py gate --root /absolute/task-workspace --stage completion
```

The agent creates and fills the working artifacts; the user need not complete a workbook. Freeze records a snapshot, not approval. Reviews and ledgers must be real and current. After implementation freeze, a real run and current code review are both needed for completion. The exact contract governs ordering and accepted paths; the command sequence alone is insufficient.

## Check a public export

The [public-export checker](elephant-goldfish/scripts/check_public_export.py) is a standalone, read-only, no-network utility. From the repository root, check a clean export against the reviewed [41-file allowlist](public-files.json):

```sh
python -B elephant-goldfish/scripts/check_public_export.py --root . --allowlist public-files.json
```

The export must contain exactly the allowed regular files; caches, private files, extra files, unsafe links, and forbidden paths cause refusal. Root Git metadata is excluded after its type is checked. Do not copy private material into an export to test its exclusion; use synthetic fixtures.

An optional `--staged-list PATH` accepts a separately supplied JSON array of root-relative paths. That list is an operator assertion, not an authenticated Git index or comparison of staged bytes. Success reports deterministic file hashes, not copyright clearance, content suitability, or Git-history safety. Inspect the actual index, contents, and retained history separately before publication. See the [observed follow-on](examples/self-application/README.md#completed-substantive-follow-on).

## Assurance and limits

- **Operator-attested:** source reading, review isolation, semantic judgments, authority, and acceptance-to-test mappings. Checked for consistency, not authenticated or proved true.
- **Tool-observed:** local runner outcomes under the documented trusted-interpreter/tool and honest-local-evidence assumptions. Mutable local files are not signed attestations.
- **Host-verified:** unsupported by this adapter. Changing a label cannot create it.

The first completion adapter is limited to Python unittest. Other tasks may use the prose method and applicable readiness artifacts; they cannot claim this runner verified their execution. Python tests execute arbitrary code. Time and output bounds are not a security sandbox; Windows descendant processes may survive child termination. Declared-input hashing cannot discover every omitted dependency or prove a test implements its criterion. A saved passing report never overrides changed files. There is no percentage-obedience guarantee.

## Origins and publication boundary

This repository operationalizes the owner's personal use of 学习观 together with EGM. 《学习观》 is by 于建国. The EGM sources used here are Dave Rensin's article and Brian Suchy's lecture. Their authorship is not claimed by this project. Evidence schemas, local checks, and the finite self-application procedure are this package's operational additions, not assertions that the source authors specified those mechanisms.

See [source links and attribution](elephant-goldfish/references/source-guide.md). Public metadata identifies versions; it does not grant redistribution rights. Keep complete copyrighted sources, transcripts, scans, derived corpora, and private reading records outside the public export.

No license has been selected for the original repository material in this draft. Public visibility is not an open-source license or permission to redistribute third-party sources. No LICENSE or open-source claim should be added until the owner chooses the applicable terms.

## Complete sources after installation

Public installation supplies a metadata-only source catalog, not completed source adoption. Follow the [source-delivery contract](elephant-goldfish/references/source-guide.md). The main agent must directly read the entire supplied cleaned lecture including Q&A and the complete article. Video login, downloading video, slides, and audio verification are unnecessary when the supplied complete payload is available.

An owner-private plugin may contain the exact nine-file private-sources overlay. Public installs may use an explicitly selected absolute companion C with C/private-sources containing the same nine files. Inspect the skill’s bundle first; never scan arbitrary directories, guess environment variables, auto-download, or mix roots. A defective bundle or conflicting dual roots keeps adoption incomplete. Verify bytes and mapping, then record actual current-session reading outside public and shipped plugin trees. Catalog/adoption schemas, gate, runner, templates, distribution configuration and executable behavior remain unchanged. No new automatic discovery/import command or enforcement is provided.

Private corpus delivery does not authorize public redistribution. Keep payloads, private source roots, read records, and derived corpus outside the public tree and all publication staging/history. Inspect positive export allowlists, contents and retained history before publication; ignore rules alone are insufficient. Report source integrity, actual reading, learning, static review, executed tests, live plugin update and publication as distinct outcomes. The private overlay is not produced by the unchanged public distribution builder.
