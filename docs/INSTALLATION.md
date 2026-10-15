# Install and upgrade EGM explicitly

For the complete owner-private package, follow the [private release guide](../private-release/README.md) and its verified source/archive checks. A source checkout alone does not prove that a Release has been published; verify the Release, source commit and archive checks before installing. The v1.1.0 installation/build examples below are historical regression references, not complete private installers. Legacy raw-root builds refuse this corpus-bearing repository; do not use the old npm route for the private package.

Distribution version 1.1.0 packages the `elephant-goldfish` skill. The optional Python gate still uses protocol version 1.0.0. Packaging does not establish source adoption, host activation, universal enforcement, or a successful task.

## Prerequisites and delivery states

Use Node 24 or newer for the installer. Python and npm are build/test tools; Python is also needed if you choose to execute the optional gate. The installer itself is offline, dependency-free, and does not run Python, a subprocess, a shell, or npm. It does not edit agent instructions or global host defaults. Installer, materializer and builder operations support Linux only. On Windows and other unsupported platforms, CLI help/version remain available, while valid operational commands refuse E_PLATFORM before supplied-path access. Installing the npm package on Windows does not enable skill installation or upgrade. Windows CI tests refusal only; it does not establish Windows operational support. A missing safe filesystem capability is a blocker, never an override.

Filesystem inputs must be bounded, stable, singly-linked regular files with usable allocation metadata. Observed allocated blocks times 512 below logical size refuses, as does missing or invalid allocation metadata. This is an allocation observation, not complete hole detection: holes masked by preallocation may be accepted within the unchanged logical byte limits and exact content hashes. Compressed or inline-stored files may be refused conservatively. No all-sparse-files exclusion is claimed for filesystem inputs, and there is no bypass. Sparse archive members are separately rejected by the builder.

A published GitHub source commit, an npm registry release, a local copy, and a private ChatGPT plugin are separate states. No publication, installation, plugin activation, or successful CI execution is asserted by these instructions. Registry publication is pending authentication: the recorded `npm whoami` check returned `ENEEDAUTH`. A name availability response does not establish ownership. No plugin ID is currently recorded in this source.

## Obtain a verified package

The first-class npm route is an independently verified immutable source commit from the canonical repository. Replace the placeholder only with the reviewed distribution commit, whose complete public inventory has been read back. The historical baseline commit predates this installer and is not an installation target.

```sh
npm install --ignore-scripts github:1235357/egm-agent-skill#<verified-40-hex-distribution-commit>
node node_modules/egm-agent-skill/distribution/cli.mjs --help
node node_modules/egm-agent-skill/distribution/cli.mjs --version
```

Alternatively, after independently verifying the release manifest and expected archive digest, install a locally downloaded tarball:

```sh
npm install --ignore-scripts --no-audit --no-fund /absolute/downloads/egm-agent-skill-1.1.0.tgz
```

Use a directory you control for npm's package files. npm may write its own package metadata; the EGM package has no dependencies or lifecycle scripts. These commands are examples to run after source/artifact verification, not evidence that the network route has already been tested. The package bin is named `egm-skill`; direct Node invocation above avoids a network-enabled command resolver. The operational examples below are for Linux; quote paths with spaces.

For a source-package install without generated release provenance, the receipt honestly records `provenance_kind="source-package"`, `source_commit=null`, and a digest of the shipped canonical inputs. npm does not give the CLI authenticated Git commit metadata. A verified release tarball carries release provenance with its supplied source commit. Neither hashes nor receipts are publisher signatures.

## Select an explicit target

Choose an existing, real skills parent directory supported by your host, with no symlink in its lexical ancestry. The target is the parent, not its `elephant-goldfish` child. There is no default, tilde expansion, upward search, automatic parent creation, or host inference. Keep unrelated files outside the managed child. Stop host discovery/execution, other installers, editors, and same-user writers touching this destination during mutation. You must exclusively control the target parent for the operation.

```sh
node node_modules/egm-agent-skill/distribution/cli.mjs install --target /absolute/skills --dry-run
node node_modules/egm-agent-skill/distribution/cli.mjs install --target /absolute/skills
node node_modules/egm-agent-skill/distribution/cli.mjs verify --target /absolute/skills
```

Dry-run validates the package, target, existing installation and transaction state without creating files or temporary state. It reports planned, not installed. Verify is read-only and validates the installed version independently of the CLI version. Repeat install of identical valid content is unchanged; unmanaged, modified, extra, or missing managed files cause refusal. The live tree includes `.egm-install.json`, an unauthenticated ownership/integrity receipt. Never edit it to bypass a refusal.

A standalone Skill ZIP contains `elephant-goldfish/`. A plugin ZIP contains `plugin.json` and `skills/elephant-goldfish/`. Use the host's supported import flow after verification. Plain archive imports have no managed installation receipt and must not be adopted or overwritten by the CLI. Import or discovery alone does not prove a host has activated or follows the skill. Full referenced EGM sources must be obtained lawfully and read separately; they are not bundled.

## Explicit upgrades

First select and verify a newer package, then update the npm package using the same explicit source-commit or tarball method. That step does not upgrade the skill. Run:

```sh
node node_modules/egm-agent-skill/distribution/cli.mjs upgrade --target /absolute/skills --dry-run
node node_modules/egm-agent-skill/distribution/cli.mjs upgrade --target /absolute/skills
node node_modules/egm-agent-skill/distribution/cli.mjs verify --target /absolute/skills
```

Upgrade requires an unchanged managed installation and a strictly higher valid SemVer. Equal version with identical content is unchanged; equal version with different content, downgrade, stable-to-prerelease, or modified installation is refused. There is no force, uninstall, stale-lock override, downloader, background updater, or recovery command. The chosen package supplies the candidate; no release is fetched automatically.

Old bytes remain in the reported backup under a sibling `.egm-elephant-goldfish-txn-UUID` directory, outside host discovery. Backups are never automatically deleted. Existing task evidence can bind absolute runner paths, environment identity and runtime byte pins: upgrade or relocation can invalidate it. Keep ongoing tasks pinned to a separately retained versioned runtime when appropriate. A backup alone does not restore the old absolute path while the new installation is active, and old completion evidence must not be rewritten to appear current.

## Failures and manual recovery

Operational output is one bounded JSON object. Exit codes: 0 success/unchanged/planned, 2 usage, 3 unsafe/modified/unmanaged/provenance/version/platform refusal, 4 busy/recovery-required, 5 I/O or rollback failure. Details are bounded; no secret or file-content dump is intended.

An exclusive `.egm-elephant-goldfish.lock` identifies the transaction. Verify and dry-run also refuse an existing lock. Never infer staleness from age or PID. A nonterminal transaction with no lock also blocks writes. Committed, aborted, and rolled-back history is retained. Directory renames create a brief no-live gap; this is neither universal atomic replacement nor a power-loss durability guarantee. Immediate checks detect observed destination collisions, but ordinary rename is replace-capable in a race with a nonparticipating writer. Exclusive parent control is required.

Before recovery, stop the owning process and all writers. Preserve the lock and every transaction/live tree. Inspect lock identity and UUID, journal, actual physical paths, receipts, complete file inventories and hashes; journal phase can lag a rename. Determine exactly which tree is old and which is new. Unknown files, modified content, ambiguous identities or unexpected paths require investigation, not deletion.

If live is absent and a verified old backup remains, a separately authorized manual rename may restore it only into an absent destination. If live is already the verified new tree, separately authorized cleanup may retire only the matching stale lock after checking all physical state. A stopped first install has no old backup: retain stage/failed-new and journal until reviewed. These instructions do not authorize operations on anyone's real directories.

Before commitment, an ordinary caught exception attempts safe rollback only when identities and complete hashes still match; rollback failure preserves available evidence and requires recovery. The commit point is persistence of journal phase committed after full new-live verification. Cleanup failure after that point preserves the committed live and backup and returns recovery-required (exit 4). Output delivery can fail after filesystem commit or unlock and return exit 5 without a success message. A failed command response therefore does not prove the filesystem stayed unchanged. Inspect actual state before retrying; never assume a second command can reclaim a lock.

## Complete sources after installation

Public installation supplies a metadata-only source catalog, not completed source adoption. Follow the [source-delivery contract](../elephant-goldfish/references/source-guide.md). The main agent must directly read the entire supplied cleaned lecture including Q&A and the complete article. Video login, downloading video, slides, and audio verification are unnecessary when the supplied complete payload is available.

An owner-private plugin may contain the exact nine-file private-sources overlay. Public installs may use an explicitly selected absolute companion C with C/private-sources containing the same nine files. Inspect the skill’s bundle first; never scan arbitrary directories, guess environment variables, auto-download, or mix roots. A defective bundle or conflicting dual roots keeps adoption incomplete. Verify bytes and mapping, then record actual current-session reading outside public and shipped plugin trees. Catalog/adoption schemas, gate, runner, templates, distribution configuration and executable behavior remain unchanged. No new automatic discovery/import command or enforcement is provided.

Private corpus delivery does not authorize public redistribution. Keep payloads, private source roots, read records, and derived corpus outside the public tree and all publication staging/history. Inspect positive export allowlists, contents and retained history before publication; ignore rules alone are insufficient. Report source integrity, actual reading, learning, static review, executed tests, live plugin update and publication as distinct outcomes. The private overlay is not produced by the unchanged public distribution builder.
