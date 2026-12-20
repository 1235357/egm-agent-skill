# Source Corrections, Unresolved Captions, and Preserved Tensions

This companion documents the editorial normalizations applied in [lecture-transcript-clean.md](lecture-transcript-clean.md), the genuinely unresolved spans retained without speculation, and the key methodological tensions across the lecture and article. The full 50-entry caption ledger lives in [transcript-corrections.json](transcript-corrections.json).

## Applied high-confidence normalizations

Confirmed against the supplied lecture slides (`originals/slides/`), Dave Rensin's article ([article-original.md](article-original.md)), or unambiguous surrounding context:

- **Proper names & product spellings:** `Dave Remsen` → `Dave Rensin` (slide 1 & article); `Google anti-gravity` / `anti-gravity` → `Google Antigravity` / `Antigravity`; `slash boost` / `boost` → `/boost`; `teamwork preview` → `/teamwork-preview` (slide 41).
- **Method names:** `GM` / `EPM` / `elephant code model` / `elephant goldfish bottle` / `Health and Goldfish` → `Elephant-Goldfish Model (EGM)` / `Elephant-Goldfish` (title, slides, and article).
- **Slide-confirmed terminology:** `a genetic swarms` / `Genetic swarms` → `agentic swarms` (slide 41); `authentic environments` / `authentic workflow` → `agentic environments` / `agentic workflow`; `ego magnifier` → `GIGO Magnifier` (slide 43); `slog` → `slop` (slide 4); `five code` / `five coding` / `by coding` → `vibe code` / `vibe coding` (slide 44); `An intent over binary ... durable contexts` → `Intent Over Binary` / `Durable Context` (slide 37).
- **Unambiguous ASR homophones & formatting:** `pump` → `prompt`; `read` → `red` (car color / text highlight, slides 10–11); `Pippy` → `peppy`; `user new` → `used or new` (slide 11); `context which` → `context-rich` (article definition); `LM` / `alarm` / `our ones` / `Lambs` / `A` → `LLM` / `LLMs` / `AI`; `design dock` / `the stock` → `design doc` / `this doc`; `floating pointer int` / `instant floating points` → `floating point or int` / `ints and floating points`; `eyes` → `AIs`; `quote up` → `quota`; `Arab world` → `AI world`; `writing the book` → `writing the code`; `my new` → `minute`; `read me` / `Readme` / `read these` / `reasons` → `README` / `READMEs`.

## Unresolved spans retained without speculation

Do not silently replace these items with guessed names, expansions, or reversals:

- `C0005` (`E001`): garbled introductory wording before "from Google".
- `C0025` (`E003`): `"trace chase"` (likely `"chase"`, exact speech unverified).
- `C0032`, `C0322`, `C0497` (`E004`): `"cloud code"` / `"quad code"` (product name not established in supplied text/slides).
- `C0154` (`E012`): `"voting bad at least"` (possibly `"coding bad, at least"`).
- `C0164` (`E013`): `"No, for my man"` (garbled invitation to ask a question).
- `C0180`–`C0181` (`E014`): `"I disagree with you. Yeah. In my. Fancy approach... Waterfall spectrum and development"` — retain `"disagree"` and note the speaker affirms a relation to waterfall right afterward.
- `C0210` (`E017`): `"phase three"` used where context points to the third document section (*Alternatives*), not overall Phase 3 (*Goldfish Protocol*).
- `C0216` (`E018`): `"YZ1. That's more things that are being obfuscated"`.
- `C0304` (`E025`): `"you can't stop it"` negation retained verbatim (compare `C0302`, `"you can also stop at any time"`).
- `C0312`, `C0317`, `C0318` (`E026`): `"Gemini flash lights"`, `"Fable"`, `"Gemini for Argonne"` — exact model names/versions unverified.
- `C0367` (`E030`): `"Doctor Linda's"` — personal name unverified.
- `C0430`–`C0431` (`E033`–`E034`): `"Six quick or so"` and spoken phase numbering (`"phase four should be the full fledged design document"`).
- `C0460` (`E035`): `"millennium problem ... 3000 years of effort ... compressed it in three days"` — unverified speaker claim with no citation.
- `C0506` (`E039`): `"Emir"` — compiler-related proper noun unverified.
- `C0538` (`E041`): `"So only one purpose. Continue."` — mixed-speaker aside.
- `C0551` (`E042`): `"freebie"` — participant/name reference unverified.
- `C0582`–`C0585` (`E045`): heavily garbled audience question on AI oscillation (use the speaker's own paraphrase at `C0591`–`C0593`).
- `C0643` (`E047`): `"the LDB"` — conference/venue acronym unverified.
- Export boundaries: starts at `1:03` (not `0:00`), ends at `1:08:52`, and contains a 29-second timestamp gap at `1:07:03`–`1:07:32`.

## Tensions to keep visible

1. **Waterfall nuance (`18:54`–`20:07`):** An apparent disagreement (`C0180`) is immediately followed by the speaker confirming EGM *is* a form of waterfall adapted with AI (`C0184`, `C0189`). Quote both sides honestly.
2. **Readiness probes vs. no-code framing (`30:29`–`31:34`):** Readiness is introduced as getting close to coding without coding, then concrete coding/compiler/dependency probing is described. Distinguish design review from separately authorized isolated probes.
3. **Critique loops vs. completeness (`31:42`–`32:42`):** Repeated critiques improve rigor but never guarantee completeness; stopping is a judgment call, not proof of correctness.
4. **README error rate (`38:30`–`38:49`):** "~50% of AI-generated READMEs need significant correction" is cited as a brief, possibly outdated study — not a universal measured rate.
5. **Implementation feeds back into design (`46:21`–`47:37`):** Real discoveries during implementation may require updating the design doc or returning to Phase 2 and restarting; EGM is a guideline, not a rigid irreversible waterfall.
6. **Research ideation / "Phase 0" (`52:19`–`54:27`):** Exploratory only; Brian Suchy explicitly notes he does not yet have a perfect research workflow.
7. **Documentation omissions (`54:36`–`56:38`):** AI-generated docs and even doc-auditing Goldfish can miss omissions; auditor trust remains an open engineering problem.
8. **Human implementation & scaling (`57:01`–`1:00:25`):** AI still makes mistakes; humans may write the code or review directly. Scaling across multiple projects is the claimed motivation, not removing human judgment or testing.
9. **Restarting oscillating sessions (`1:02:01`–`1:03:24`):** Killing a polluted/oscillating session and recording the resolved choice in *Alternatives Considered* is practical operational advice, not a formal theorem.
10. **Article vs. lecture differences:** Dave Rensin's article and Brian Suchy's lecture differ in phase naming, concepts brief emphasis, README retention, readiness probes, and research brainstorming. Keep both visible rather than silently merging them.

## External source locators

- Dave Rensin article: [Google Research publication page](https://research.google/pubs/elephants-goldfish-and-the-new-golden-age-of-software-engineering/) / [Medium article](https://drensin.medium.com/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874)
- Brian Suchy talk: [Northwestern event page](https://planitpurple.northwestern.edu/event/647083) / [Panopto recording reference](https://northwestern.hosted.panopto.com/Panopto/Pages/Viewer.aspx?id=91ca7939-a630-4eb1-b881-b4d600fbb537)
- 于建国, 《学习观》: [author's book page](https://www.modevol.com/p/xxg) (methodological attribution for testing comprehension on genuinely new scenarios; not a prerequisite for using EGM)

Figures mentioned in the talk (`10x`, `2 years` → `2 weeks`, `30%`, `50%`, `70/30` budget, `3,000 years` → `3 days`) are speaker claims/anecdotes, not independently verified benchmarks.
