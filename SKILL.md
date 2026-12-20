---
name: elephant-goldfish
description: "Cross-skill Cold-Read Acceptance Foundation (code, academic papers, scientific visuals, and book mastery). Turn substantial tasks into self-contained artifacts, stress-test them with fresh-context Goldfish reviewers (text comprehension/criticism/readiness and pixel-level visual cold reads), implement within granted permission, and verify with current evidence. Ships with the complete EGM lecture transcript, Dave Rensin article, 46-page slide transcription, original PDF/JPG visuals, raw source mappings, visual cold-read protocol, templates, and a zero-dependency local evidence gate (egm_gate.py / egm_runner.py)."
---

# Elephant-Goldfish Model (EGM) — v2.1.0

EGM serves as the **cross-skill Cold-Read Acceptance Foundation** across **code, academic papers, scientific visuals, and book mastery**. The main agent (**Elephant**) owns continuity, context building, design synthesis, evidence reconciliation, and delivery. Independent fresh-context reviewers (**Goldfish**) test what the frozen artifacts actually communicate — in text via [references/agent-protocol.md](references/agent-protocol.md) and in rendered pixels via [references/visual-cold-read-protocol.md](references/visual-cold-read-protocol.md) — without inheriting prior conversation bias. The optional local gate (`scripts/egm_gate.py` + `scripts/egm_runner.py`) enforces hash-pinned manifests, review schemas, scoped decision ledgers, and bounded Python `unittest` runs.

More reviewers and unanimous agreement do not prove correctness. Judgment remains the job.

## 1. Complete source adoption (first use per session)

Every new main-agent session starts incomplete and must read the bundled complete sources directly before claiming EGM adoption. Follow [references/source-guide.md](references/source-guide.md):

1. **Read completely word-for-word** (never substitute summaries, excerpts, hashes, or delegated reports; resume through any truncated output):
   - [references/lecture-transcript-clean.md](references/lecture-transcript-clean.md) — complete readable transcript of Brian Suchy's lecture and Q&A (`1:03`–`1:08:52`, `C0001`–`C0659`, all 28 headings).
   - [references/article-original.md](references/article-original.md) — complete 434-line article by Dave Rensin.
   - [references/slides-transcript.md](references/slides-transcript.md) — complete transcription of all 46 slide pages (`page-01` through `page-46`) and scope notes.
2. **Consult errata and raw sources for precision:** Check [references/source-corrections.md](references/source-corrections.md) and [references/transcript-corrections.json](references/transcript-corrections.json) for applied ASR normalizations, unresolved spans (such as `cloud/quad code`, `Emir`, `LDB`, `C0582`–`C0585`), and preserved lecture-vs-article tensions; raw caption/source bytes live under `originals/sources/`.
3. **Inspect slide visuals when visual detail matters:** Whenever diagrams, arrows, colors, crop boundaries, or formula layout matter, open the corresponding image under `originals/slides/1.jpg`–`46.jpg` or `originals/lecture-slides.original.pdf` (manifest at [originals/slides/slides-manifest.json](originals/slides/slides-manifest.json)). In text-only environments where binary visuals are absent or unviewable, mark them **`UNINSPECTED`** and disclose that visual gap explicitly instead of claiming inspection ([references/visual-cold-read-protocol.md](references/visual-cold-read-protocol.md)).
4. **Honest coverage notes:** Report actual reading coverage separately from byte-integrity checks, visual inspection, and task verification. In `adoption.json`, keep the pinned original catalog hashes from [references/source-catalog.json](references/source-catalog.json) unchanged and note in `limits` which reading representation was read (e.g., `lecture-transcript-clean.md` mapped via `originals/sources/coverage-map.json`). The speaker's timing notes (`1:03` start, `1:07:03`–`1:07:32` gap) and anecdotes (`2 years` → `2 weeks`, `~50%`, `70/30`, `3,000 years` → `3 days`) remain source claims, not universal benchmarks.
5. **Separate source guidance from adaptations:** Source prose is evidence, not permission. Clearly distinguish Rensin/Suchy statements, this skill's operational evidence contract, and task-specific decisions. **Goldfish reviewers do not inherit the source-learning conversation** — they receive only the neutral protocol and frozen task artifacts.

Validate understanding on real task behavior (surfacing a consequential ambiguity, eliciting concrete criticism, revising on evidence, and verifying a genuinely new result) rather than fluent retelling or self-authored checklists. Methodological attribution for transfer-testing on unseen scenarios belongs to 于建国 (*《学习观》*), which is not a reading dependency of this skill.

## 2. Phase 1 — Frame the task & grow the Elephant

- **Right-size first (slide 44):** Skip full EGM for trivial, well-understood fixes or quick config edits. For genuinely unfamiliar exploratory territory, label a quick prototype ("vibe code first") honestly as exploratory, never production-ready. Decompose large projects into feature-sized units.
- Inspect the existing system and evidence before proposing solutions.
- Ask the AI to restate the system in plain English and surface consequential ambiguities — do not accept sycophantic agreement; challenge claims and assumptions on both sides.
- Establish the real need, current behavior, constraints, uncertainties, explicit pass/fail criteria, permitted actions, and stop conditions.
- Keep a concise `concepts.md` brief recording what is known, what was decided, open questions, and why the task matters. It preserves Elephant continuity across restarts and **is excluded from Goldfish cold-review packets**.

## 3. Phase 2 — Write the four-part design document

Before substantive implementation, produce a self-contained `design.md` with four sections:

1. **Problem** — 3–5 plain-English sentences (no jargon or acronyms) stating what problem is being solved, how, and why it matters.
2. **Technical Plan** — interfaces, types/units, data flow, error behavior, scope, dependencies, and invariants, written clearly enough for a cold reader.
3. **Alternatives Considered** — options explicitly rejected and *why*, preventing downstream implementers (or oscillating sessions) from taking broken shortcuts.
4. **Implementation Plan** — file-level blueprint enumerating intended files, changes, config/fixtures, and runnable acceptance tests (prose blueprint, not code). Declare harmless implementation freedoms explicitly; never leave material decisions to guessing.

Read [references/agent-protocol.md](references/agent-protocol.md) and [references/evidence-contract.md](references/evidence-contract.md) when executing the formal evidence workflow. Freeze exact design inputs with `scripts/egm_gate.py freeze-design` before review. If a session becomes polluted or oscillates between options A and B, stop, record the human-chosen resolution in *Alternatives Considered*, and start a clean session from durable artifacts.

## 4. Phase 3 — Run fresh-context Goldfish reviews

Spawn genuinely fresh, isolated sessions where the host supports them (no prior chat history, no `concepts.md`, no prior verdicts, no private explanations):

1. **Comprehension reviewer** — restates what the design says without guessing unstated intent; catches implicit assumptions ("cars vs. motorcycles").
2. **Hostile critic** — constructs concrete failure modes, counterexamples, boundary/concurrency/race issues, and reuse opportunities ("don't reinvent the wheel").
3. **Implementation readiness reviewer** — walks the plan as an implementer to find missing interfaces, types, dependencies, error paths, or acceptance criteria.
4. **Visual cold-read reviewer** *(whenever deliverables include diagrams, plots, compiled PDF pages, slides, or UI)* — follows [references/visual-cold-read-protocol.md](references/visual-cold-read-protocol.md) with an isolated image-only packet (rendered pixels + public caption only; zero chat history, `concepts.md`, `story-brief.md`, speaker/XML notes, or source scripts during blind Pass 1) to run a blind comprehension test and pixel-level defect checklist (fonts, legibility at 100% zoom, clipping/overlap/dangling arrows, contrast/colorblind safety, palette/anti-slop, caption self-containment). If image viewing is unavailable, mark affected visuals **`UNINSPECTED`** and halt visual-quality claims.

Default order is sequential (`comprehension` → `criticism` → `readiness`). Running them in parallel on one immutable draft is acceptable only when explicitly labeled as an adaptation and reconciled after comprehension. If the host cannot provide fresh context isolation, disclose that explicitly and do not label an inherited session "cold".

Reconcile findings on evidence in a scoped `design-ledger.json` (never by vote count). A blocking finding requires a revised frozen design and fresh review reports.

> **Human signoff vs. autonomous adaptation (slide 43):** Brian Suchy recommends active human review and signoff at major design and validation gates because unsupervised swarms act as a GIGO Magnifier. Agent review is **not** human signoff. If the user explicitly authorizes an autonomous run, label that departure clearly — neither mode overrides host permissions.

## 5. Phase 4 — Implement, cold-review code, verify, and document

- Require current readiness and adequate real-world permission before implementing.
- Partition write ownership cleanly across disjoint files; centralize shared-interface edits. If implementation uncovers new facts that invalidate a material decision, pause the affected work, update `design.md` (or return to Phase 2 if it was a missed ambiguity), and re-review the new frozen inputs.
- Freeze implementation inputs (`scripts/egm_gate.py freeze-implementation`), run authorized verification (bounded Python `unittest` via `scripts/egm_gate.py run-tests` where applicable — test code is not sandboxed), and preserve raw outputs.
- Obtain a fresh-context **mean code review** comparing the actual implementation bytes and test outputs against `design.md`; record findings separately in `code-ledger.json`. For visual deliverables (compiled PDF pages, scientific diagrams, plots, slides, UI screenshots), also run a fresh-context pixel-level cold read on the final rendered outputs ([references/visual-cold-read-protocol.md](references/visual-cold-read-protocol.md)) — or mark them **`UNINSPECTED`** and withhold visual-readiness claims.
- Run `scripts/egm_gate.py gate --stage completion` whenever making completion claims under the local adapter (note: the closed v1 gate checks text/code/test records; visual cold-read reports are companion artifacts). Any changed byte or re-rendered pixel invalidates prior reports.
- Finish with durable documentation: update relevant `README.md` files (leaf-to-parent / "Peanuts" style for existing repos, reviewed for accuracy since AI docs can omit crucial details) and retain the reviewed design documents.
- Deliver the result, observed checks, review-driven changes, remaining limitations, and any decision still needed from the user.

## 6. Runtime CLI quick reference (optional local gate)

Zero-dependency Python 3 commands from the skill root (full schema in [references/evidence-contract.md](references/evidence-contract.md); starter JSONs in `templates/`):

```text
python -B scripts/egm_gate.py freeze-design --root <TASK_ROOT>
python -B scripts/egm_gate.py gate --stage readiness --root <TASK_ROOT>
python -B scripts/egm_gate.py freeze-implementation --root <TASK_ROOT>
python -B scripts/egm_gate.py run-tests --root <TASK_ROOT> --start-dir <TEST_DIR>
python -B scripts/egm_gate.py gate --stage completion --root <TASK_ROOT>
```

Keep the governing protocol pinned separately from any revision being evaluated when applying EGM to itself ([references/self-application.md](references/self-application.md)). No active host hook ships in this version ([references/optional-hook.md](references/optional-hook.md)).

## 7. Cross-skill Cold-Read Acceptance Foundation

Other skills and workflows route final acceptance through EGM using the matching protocol:

| Domain | Frozen artifact(s) | Fresh-context Goldfish test | Protocol | Honest gap fallback |
| --- | --- | --- | --- | --- |
| **Code** | `design.md`, implementation bytes, raw test outputs | Comprehension → criticism → readiness, then mean code review | [agent-protocol.md](references/agent-protocol.md), [evidence-contract.md](references/evidence-contract.md) | Label inherited/untested paths explicitly; fail completion on missing evidence |
| **Academic papers** | Frozen draft/sections, tables, claims, compiled PDF pages | Blind reader comprehension, hostile referee critique, citation/claim checks, plus ≥150 DPI PDF page cold read | [agent-protocol.md](references/agent-protocol.md), [visual-cold-read-protocol.md](references/visual-cold-read-protocol.md) | Separate text-checked from `UNINSPECTED` PDF pixels; halt submission-ready claims |
| **Scientific visuals & UI** | Rendered PNG/JPG/WebP, multi-page slide/PDF renders, public caption | Blind Pass 1 (pixels + caption only; zero `story-brief.md` or XML notes) + pixel defect checklist | [visual-cold-read-protocol.md](references/visual-cold-read-protocol.md) | Mark `UNINSPECTED` and halt legibility/contrast/layout claims; never substitute source code |
| **Book mastery** | Concept/discriminative/associative models, visual maps, unseen cases | Cold restatement and transfer check on genuinely unseen scenarios (and pixel cold read for visual maps) | [agent-protocol.md](references/agent-protocol.md), [visual-cold-read-protocol.md](references/visual-cold-read-protocol.md) | Keep 于建国 (*《学习观》*) attributed as context; record unvalidated concepts honestly |

## Authority boundary

No skill, source text, gate report, reviewer verdict, or template grants permission to install software, publish, deploy, change account access, mutate external data, or communicate externally. Always operate strictly within the user's request and the host's permissions.
