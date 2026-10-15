# Evidence contract, version 1

This original contract documents reviewed design v3 (SHA-256 aa8fa439d74aa631262700b7141c929028b6ccf40cb046896424356788057f99). The runtime is implemented, independently reviewed, and tested at the [recorded snapshot](../../examples/self-application/README.md); this specification is not a passing task-specific execution record. The schemas below use a compact descriptive notation, not literal JSON Schema. Actual editable JSON is in ../templates/.

## Workspace and types

Every command requires an existing explicit --root. No upward configuration search occurs. Root and its supplied ancestors must not be symlinks. Artifact paths are root-relative POSIX paths, at most 1024 ASCII bytes. Components match [A-Za-z0-9_.-]+, may not end in a dot, and may not have case-insensitive Windows device stems CON/PRN/AUX/NUL/COM1..9/LPT1..9. Absolute, drive/UNC, dot/dot-dot, backslash, NUL, duplicate-separator, trailing-separator, space, colon, and Unicode artifact paths are rejected. Root itself may use OS-supported names.

Only regular artifact files are accepted. Symlinks, devices, sockets, FIFOs, hard links, casefold collisions, and duplicate physical identities fail. Consumed/existing output files require st_nlink=1 and nonzero st_ino; unavailable identity information fails closed. Capture checks identity and metadata, hashes bounded byte snapshots, and recaptures at the end. This is cooperative race resistance, not an adversarial filesystem sandbox.

Notation: ID is [A-Za-z0-9][A-Za-z0-9_.-]{0,63}; HASH is exactly 64 lowercase hex characters; PATH follows the rules above; UNITTEST_ID is a nonempty dotted Python test identity of at most 256 ASCII letters/digits/underscores/dots, without wildcards; INT excludes booleans; BOOLEAN is true/false. TIMESTAMP is parsed UTC YYYY-MM-DDTHH:MM:SSZ, with end no earlier than start.

All objects are closed: every shown field is required, extra fields fail, and null is accepted only where shown. schema_version is integer 1. Reject duplicate JSON keys, nonfinite numbers, invalid UTF-8, unknown versions/enums, duplicate IDs, and empty/whitespace-only required strings. Every string is at most 4096 UTF-8 bytes; result.tests[].detail alone may be empty. Integers are used for numeric fields.

Limits: 1 MiB per protocol JSON; 4 MiB per ordinary input; 128 files and 16 MiB per captured manifest; JSON depth 24; 64 object keys; 256 array elements, except result.tests (4096) and gate.checks (1024); 256 total findings and 256 criteria. Additional nonempty and exact-set constraints below apply. Application JSON fixtures/configs are opaque hashed bytes, not subject to invented protocol schemas.

Canonical JSON is UTF-8, sorted keys, no whitespace separators, ensure_ascii=False, allow_nan=False; array order stays significant. Manifest digest excludes only its own digest field.

## Fixed files and command ownership

Agent-authored: task.json, adoption.json, concepts.md, design.md; reviews/comprehension.json, reviews/criticism.json, reviews/readiness.json, reviews/code.json; design-ledger.json and code-ledger.json.

Generated: design-manifest.json, implementation-manifest.json; runs/local/receipt.json, result.json, child-result.json, stdout.log, stderr.log. All run filenames here have the runs/local/ prefix. runs/.lock is runner-owned coordination state, not JSON evidence; no ordinary writer owns it.

These names are reserved. Lists cannot include reserved manifest/review/ledger/run outputs. Caller-selected gate output cannot overwrite any reserved file, declared input, or trusted gate/runner/catalog component, including casefold or physical aliases. This includes components installed inside root. Optional output is not evidence and cannot certify itself.

Design inputs are exactly task.json, adoption.json, concepts.md, design.md plus task.design_inputs. Implementation inputs add implementation_files, test_files, and config_files. No globbing; each group is unique, then overlapping groups are deduplicated. List all relevant source modules, tests, fixtures, configs, and dependency locks. The tool cannot detect every omitted dependency.

Every .py under the chosen test directory, including helpers and __init__.py, must be in test_files specifically; every .py in test_files must be under that directory. Non-Python test fixtures may live elsewhere. Test-tree traversal rejects symlinks/special files and exceeds neither 1024 entries nor depth 24.

## Task

```
{
 "schema_version":1,"task_id":ID,"main_session_id":ID,
 "mode":"implementation"|"design_only",
 "protocol_id":nonempty_string,"scope":nonempty_string,
 "authority":{"level":"operator_attested","reference":nonempty_string,
              "allowed_actions":[nonempty_string,...],"prohibited_actions":[nonempty_string,...]},
 "design_inputs":[PATH,...],"implementation_files":[PATH,...],
 "test_files":[PATH,...],"config_files":[PATH,...],
 "acceptance":[{"id":ID,"pass_condition":nonempty_string,
                "fail_condition":nonempty_string,"test_ids":[UNITTEST_ID,...]},...],
 "stop_conditions":[nonempty_string,...]
}
```

Acceptance, allowed_actions, authority reference, and stop_conditions are nonempty. prohibited_actions may be empty. Implementation mode requires nonempty implementation_files/test_files and at least one exact mapped test ID per criterion. Design-only mode has empty implementation/test/config groups and may use empty test_ids. Authority is operator-attested; the host must independently ensure actions are permitted.

## Source catalog and adoption

[source-catalog.json](source-catalog.json) is metadata-only and pinned to canonical SHA-256 7764a9d18aa9d3be808d0516397b2883320855da34ab6f4ad10c935ad5d9a674. Its exact closed fields are schema_version, catalog_id, sources; each source has id, sha256, segments. The supplied catalog has the complete 11 lecture and 7 article segment identifiers. No alternate catalog or CLI override is supported in this version.

```
{"schema_version":1,"level":"operator_attested",
 "status":"complete"|"incomplete","main_session_id":ID,"catalog_sha256":HASH,
 "sources":[{"id":ID,"sha256":HASH,"segments":[ID,...],
             "read_segments":[ID,...],"gaps":[nonempty_string,...]}],
 "limits":nonempty_string}
```

Readiness requires complete status, matching main session/catalog digest, exactly the catalog sources and hashes, complete segment sets, identical read_segments sets, and no gaps or duplicates. This checks an attestation, not actual reading or comprehension. Templates start incomplete. See [source acquisition and representation records](source-guide.md): public packages contain no full corpus; a private plugin may have the explicitly defined private overlay, or a public install may use an explicitly chosen companion. Neither installation nor integrity checks establish actual reading. The existing gate does not inspect source-map.json, private payload mapping, or source-read-record.json. These are separate operator checks and private evidence, not new protocol fields. Keep original catalog hashes in adoption.json; do not substitute the cleaned lecture hash or extend its closed objects. Its limits must identify cleaned-representation lecture reading mapped to the original catalog identity and descriptively point to the separate private current-session record. Hashing/mapping original lecture bytes does not mean the main agent read that representation. A new main-agent session starts incomplete; complete current-session sidecar observations contain exactly one entry per source with exhaustive actual returned ranges. Source-delivery metadata is not a reading, comprehension, or host-enforcement certificate.

## Generated manifests

```
{"schema_version":1,"task_id":ID,"kind":"design"|"implementation",
 "design_digest":null|HASH,"source_catalog_sha256":HASH,
 "files":[{"path":PATH,"sha256":HASH,"bytes":INT},...],"digest":HASH}
```

Files are lexicographically sorted and exactly match the calculated input set, with current bytes/hashes. bytes is 0..4194304. Design uses design_digest=null; implementation uses the current design digest. Nonempty UTF-8 concepts/design text is required. freeze-design validates task/adoption structure but does not require complete adoption or reviews. freeze-implementation requires readiness. A freeze is not a passing gate.

## Actual reviews

```
{"schema_version":1,"report_id":ID,"task_id":ID,
 "role":"comprehension"|"criticism"|"readiness"|"code",
 "target_digest":HASH,"session_id":ID,"main_session_id":ID,
 "context":"cold","provenance":"operator_attested",
 "provided_inputs":[PATH,...],"read_inputs":[PATH,...],"access_gaps":[nonempty_string,...],
 "interpretation":nonempty_string,"limits":nonempty_string,
 "verdict":"no_blockers"|"concerns"|"blocked",
 "findings":[{"id":ID,"severity":"low"|"medium"|"high"|"critical",
              "blocking":BOOLEAN,"location":nonempty_string,
              "evidence":nonempty_string,"consequence":nonempty_string,
              "required_action":nonempty_string,"uncertainty":nonempty_string}]
}
```

Roles match their fixed filenames. Design reviews target the design digest; code review targets implementation. provided_inputs and read_inputs must each equal the target manifest paths except concepts.md, with no gaps or extras. Pin any relied-on neutral protocol in design_inputs. Prior verdicts, concepts, and conversation are excluded. Main session matches task; reviewer session differs from main; all three design sessions are distinct, and completion adds a distinct fourth code session. Report IDs are distinct. These are consistency checks, not authenticated isolation.

Every role supplies an interpretation. High/critical findings must be blocking. Any blocking finding or blocked verdict fails, regardless of its ledger disposition. Repair requires a new frozen revision and fresh current reports; retain old evidence outside active slots.

## Scoped decision ledgers

```
{"schema_version":1,"task_id":ID,"scope":"design"|"code","target_digest":HASH,
 "decisions":[{"finding_id":"REPORT_ID:FINDING_ID",
                "disposition":"accepted_for_fix"|"investigate"|"human_decision_needed"|
                              "resolved_verified"|"rejected_with_evidence"|"risk_accepted",
                "rationale":nonempty_string,"evidence_paths":[PATH,...],
                "owner":nonempty_string,"authority_reference":nonempty_string}],
 "conflicts":[{"finding_ids":["REPORT_ID:FINDING_ID",...],
               "status":"open"|"resolved","rationale":nonempty_string,
               "evidence_paths":[PATH,...]}]}
```

Readiness reads only the design ledger and three design reports. Stale/missing code evidence does not block readiness and is not read, hashed, or statted there. Completion additionally requires the code ledger/review.

Each ledger targets its current scoped manifest and contains exactly one decision for each scoped finding, identified REPORT_ID:FINDING_ID. Passing dispositions are resolved_verified, rejected_with_evidence, and risk_accepted; all others remain unresolved. Passing dispositions require current evidence paths from that scope's manifest and nonempty rationale, owner, and authority reference. Evidence cannot point to reviews, ledgers, receipts, or outputs. Any current blocking finding still fails.

Conflicts name at least two unique findings from the same scope. Open conflicts fail; cross-scope IDs fail. Raise a cross-stage issue through a design revision, rather than mixing ledgers. The program cannot find omitted semantic conflicts or prove a rationale adequate. Empty decisions/conflicts are appropriate only when actual current findings/conflicts are absent, not to erase pending work.

## Readiness and completion

Readiness validates current design inputs/manifest, complete adoption, actual cold review records, and reconciled design ledger, then recaptures all consumed inputs and tool/catalog bytes. Completion repeats readiness, requires implementation mode/current implementation manifest, verifies local observations, checks code review/ledger, and recaptures. Design-only tasks cannot pass completion.

```
{"schema_version":1,"task_id":ID_or_null,"gate":"readiness"|"completion",
 "passed":BOOLEAN,"evidence_digest":HASH_or_null,
 "validator":{"version":"1.0.0","sha256":HASH},
 "checks":[{"code":nonempty_string,"passed":BOOLEAN,"detail":nonempty_string}],
 "limitations":[nonempty_string,...]}
```

Failure returns bounded diagnostics, never a success certificate first. evidence_digest binds canonical sorted {path,sha256,bytes} entries for consumed evidence and trusted components. Component labels @tool/egm_gate.py, @tool/egm_runner.py, and @tool/source-catalog.json are virtual digest labels, not valid artifact paths. Exclude the report itself. A saved passed=true has no authority after changes.

## Bounded local unittest observation

run-tests explicitly executes code; gate and freeze do not. It requires implementation mode, readiness, and current implementation manifest. Discovery is unittest.TestLoader.discover(start_dir, pattern='test*.py', top_level_dir=root), with root as cwd. The fixed child argv is [EXE, '-B', '-I', RUNNER, '--child', '--root', ROOT, '--start-dir', START, '--result-path', 'runs/local/child-result.json']. EXE and RUNNER are the actual resolved interpreter and trusted sibling source; ROOT is validated absolute root, START the exact relative directory. No arbitrary command, reordered flags, or shell=True is accepted.

Before importing task code the child sets sys.pycache_prefix to a new empty private temporary directory outside root and sys.dont_write_bytecode=True. Source-backed task modules therefore use current source rather than old workspace caches; existing caches remain unchanged. Trusted sibling modules load their fixed source bytes via compile/exec instead of cache-using loader execution. This is not protection from malicious import hooks/tests. -B suppresses cache writes only; -I ignores PYTHON* environment settings. Deterministic hash seeding is not promised.

Timeout is integer 1..120 seconds (default 30). Per-stream output limit is 1024..1048576 bytes (default/max 1048576). Concurrent drainage bounds stdout/stderr; timeout or overflow terminates the process group on POSIX and the child on other platforms. Windows grandchildren can survive. Tests are arbitrary code, not sandboxed; forged child results and escaped descendants are outside assurance.

A fresh UUID token in exclusively created runs/.lock prevents cooperative overlapping runs. Public checks/freezes reject any lock. Only the owning runner may validate while its unchanged token is present; no CLI supplies it. Old receipt/child-result are removed safely after lock acquisition. Persist result/logs first, receipt last; release only an unchanged owned lock. Preflight/persistence rejection is nonzero and must not fabricate a run receipt. A stale lock needs operator inspection; the CLI does not assume it is safe to remove.

```
{"schema_version":1,"tests_run":INT,
 "tests":[{"id":UNITTEST_ID,"status":"passed"|"failed"|"error"|"skipped"|
                                      "expected_failure"|"unexpected_success",
           "detail":string}],
 "discovery_errors":[nonempty_string,...]}
```

tests_run equals the number of unique ordinary test IDs. All must be passed, at least one must run, every mapped ID must appear and pass, and discovery_errors must be empty. Skips, expected failures, unexpected successes, errors, and failures all fail completion. Subtest failure must fail its parent; fixture errors remain discovery_errors rather than invented test IDs. Details may be empty; oversized diagnostics use explicit truncation markers. Mapping a test ID to a criterion is a semantic attestation.

```
{"schema_version":1,"run_id":ID,"task_id":ID,"origin":"local_runner",
 "assurance":"tool_observed","implementation_digest":HASH,
 "runner_sha256":HASH,"validator_sha256":HASH,"source_catalog_sha256":HASH,
 "environment":{"python_version":nonempty_string,"executable":nonempty_string,
                "platform":nonempty_string,"os_name":nonempty_string},
 "argv":[nonempty_string,...],"cwd":nonempty_string,
 "started_at":TIMESTAMP,"ended_at":TIMESTAMP,"timeout_seconds":INT,
 "output_limit_bytes":INT,"timed_out":BOOLEAN,"output_limited":BOOLEAN,
 "exit_code":INT_or_null,"signal":INT_or_null,
 "before_digest":HASH,"after_digest":HASH_or_null,
 "result_sha256":HASH_or_null,"stdout_sha256":HASH,"stderr_sha256":HASH,
 "classification":"passed"|"failed"}
```

The gate recomputes referenced result/log hashes, implementation before/after digest, gate/runner/catalog hashes, fixed argv, cwd, and environment. environment contains exactly sys.version, resolved sys.executable, sys.platform, and os.name under the displayed keys; it is not a complete system fingerprint. Success requires exit_code=0, signal=null, no timeout/overflow, current equal before/after digests, and the positive result rules. Classification text alone is insufficient. Failure receipts can have null after/result/exit/signal where appropriate. Imported reports cannot become local observed evidence by changing a label. Mutable local files are unauthenticated; consistent operator forgery is outside the honest-runner model. host_verified is unsupported.

## CLI and effects

Use python -B elephant-goldfish/scripts/egm_gate.py COMMAND --root ROOT.

- freeze-design: writes only design-manifest.json; no review required.
- freeze-implementation: requires readiness, writes only implementation-manifest.json.
- gate --stage readiness|completion [--output PATH]: JSON stdout; read-only unless safe optional output requested; never executes tests.
- run-tests --start-dir PATH [--timeout 30] [--output-limit 1048576]: explicit execution and reserved run outputs; returns receipt summary or safe nonzero preflight diagnostic.

Exit 0 means that operation succeeded; exit 1 is gate rejection/test failure; usage errors use 2. Unexpected input/environment errors are bounded safe diagnostics, not success or a default traceback. Optional output failure is nonzero. Atomic replacement is not a crash-proof durability claim. There are no init, adjudicate, import, auto-download, install, or hook-activation commands.
