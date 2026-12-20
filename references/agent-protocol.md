# Agent protocol

Use the [evidence contract](evidence-contract.md) for exact schemas and refusal rules. This is an original operational derivation, not a verbatim source or authorization policy.

## Roles

- Main agent: reads sources, frames the task, maintains continuity, writes the design, reconciles evidence, checks authority, integrates, and reports accurately.
- Comprehension reviewer: explains the design's intended behavior and identifies ambiguities without filling them in silently.
- Criticism reviewer: develops concrete counterexamples and failure modes, including boundary and sequencing problems. Labels hypotheses as hypotheses.
- Readiness reviewer: walks the implementation plan and finds material missing interfaces, representations, failures, dependencies, or acceptance criteria.
- Implementer: changes only assigned artifacts under the reviewed contracts and actual permissions; reports deviations and observed checks.
- Code reviewer: compares exact implementation bytes and raw test evidence with the reviewed design; distinguishes a defect from an untested suspicion.

## Packet and isolation

Each assignment identifies the outcome, exact frozen inputs, allowed reads/writes, forbidden effects, ownership, required result, and stop conditions. Do not include hidden reasoning or personal conversation history.

Actually use separate fresh sessions when available. In a host with native collaboration tools, choose a no-history fork, such as fork_turns="none". This is conversation isolation, not proof that model priors or system instructions are independent. Do not create a remote environment or acquire new permissions merely to satisfy the method.

The runtime's provided/read input sets must match its manifest-derived review packet exactly. Concepts, earlier verdicts, ledgers, and conversation are not cold-review inputs. If a reviewer cannot read an input, it reports the gap. It may not privately obtain a missing explanation from the main agent and still claim an uncontaminated cold read.

## Review and reconciliation

Each review supplies role, report/session identity, exact target, inspected inputs, gaps, interpretation, findings, verdict, and limitations. Each finding names a location, evidence, consequence, required action, severity/blocking status, and uncertainty. A clean verdict means no blocker was found in that review, not that the artifact is correct.

Use comprehension, criticism, then readiness by default. Independent review of one immutable draft may run in parallel as a labeled adaptation; reconcile comprehension before treating readiness as usable. Never change frozen files while a review is in progress. Revised inputs require new current evidence under the contract.

The main agent decides from evidence, records reasons, and requests a human decision where needed. Do not count votes. Separate design and code ledgers. An open conflict or accepted-but-unfixed finding is unresolved. A current blocker cannot be made passing by changing its ledger disposition. Preserve old reports as history, outside active evidence slots.

## Implementation and resumption

Partition write ownership. Wait on unsettled contracts. A shared filesystem does not make simultaneous edits to shared interfaces safe. The main agent integrates actual artifacts and checks their current bytes.

Resume from a verified design version, scoped decisions, actual changed files, and observed results. Never infer completion from a worker saying done. If a newly discovered defect contradicts completion, reopen the affected work even when prior tests were green.

Pause dependent work for missing authority, incomplete adoption, contaminated reviews, unresolved blockers, changed contracts, or unavailable safe validation. Continue independent permitted work. The result should explain what changed, what was observed, what remains uncertain, and what decision is required.
