# Self-application without circular certification

**Status: runtime bootstrap reviewed and tested; separate public-export checker follow-on completed.** The [verification record](../../examples/self-application/README.md) identifies actual cold reviews, a substantive design correction, managed execution, missing-review and stale-byte refusals, and final completion. Its evidence is bounded and operator-attested where specified; it does not establish publication clearance or universal enforcement.

## Separate governing and evaluated versions

The governing protocol is the pinned version used to decide how work proceeds. The object of evaluation is the candidate skill, gate, runner, or later feature. Keep their versions distinct. If both silently change together, a candidate can redefine passing around its own defects.

There is no requirement to build an infinite ladder of gates that validate their predecessors. The first executable gate has a finite bootstrap under an existing prose protocol, explicit authority, real independent reviews, and observed tests. That bootstrap has weaker machinery and must be described honestly. Later running the new gate over old artifacts is post-hoc validation; it cannot prove the gate prevented an earlier action.

## Finite bootstrap

1. Pin the existing governing protocol and identify the candidate design.
2. Obtain actual separate cold comprehension, criticism, and readiness reviews of frozen design inputs. Preserve blockers and revisions, rather than reconstructing a clean retrospective story.
3. Implement only after prose readiness and real authority. Run actual bounded tests and obtain a fresh code review.
4. Pin the reviewed gate, runner, and catalog snapshot for the next task. Retain hashes and observed results. Do not fabricate machine receipts for the period before that gate existed.

The pinned snapshot is a declared trust base, not a proof that it is flawless. A defect found later reopens the relevant claim.

## Substantive follow-on

The completed follow-on is a public-export checker: a small read-only, no-network tool that checks an explicit export directory and separately supplied staged-file list against a positive allowlist. Its reviewed design specifies bounds, symlink handling, forbidden private-source/archive cases, diagnostics, and real tests. A successful directory check must not be described as an audit of Git history or copyright ownership.

For a new self-application task, use a separate workspace and unchanged pinned gate/runner/catalog. Obtain fresh design review before implementation. The completed checker task illustrates the following required observations:

- Readiness refuses genuinely missing required review evidence.
- Real current reviews and reconciled decisions establish readiness.
- Authorized implementation runs real mapped tests.
- Changing a declared test byte causes current completion to refuse stale evidence.
- Repair, re-freeze as required, rerun, and obtain fresh code review and completion evidence.

A toy phase flag or invented report is not this demonstration. Synthetic fixtures may test the checker without disclosing private source text; label those fixtures as invented. Their test outcomes remain real observations only when executed.

## What can be concluded

The record can establish what reviewers were given, what they reported, which bytes changed, which commands actually ran, and what the local gate accepted or refused under its trust assumptions. It cannot prove general understanding, authenticate self-authored reviews, enforce arbitrary host actions, or establish that every future task will be handled correctly.

Promote a completed candidate to a future governing version only after its actual review and verification. Record the change explicitly; never retroactively change the version that governed earlier work.
