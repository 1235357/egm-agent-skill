# Source Guide and Layout

This skill bundles the complete Elephant-Goldfish Model (EGM) textual corpus, reviewed 46-page slide transcription, raw caption/mapping files, original lecture slides PDF, screenshot ZIP, and 46 slide JPEGs in a single self-contained root layout. No external download, companion repository, video playback, or login is required.

## External attribution

- **Dave Rensin**, *Elephants, Goldfish, and the New Golden Age of Software Engineering* — [Google Research](https://research.google/pubs/elephants-goldfish-and-the-new-golden-age-of-software-engineering/) (full text in [article-original.md](article-original.md)).
- **Brian Suchy**, *Software Engineering with AI: The Elephant-Goldfish Model* (Northwestern University Tech Talk) — [event page](https://planitpurple.northwestern.edu/event/647083).
- **于建国**, *《学习观》* — [book page](https://www.modevol.com/p/xxg) (methodological context for validating understanding on a genuinely new scenario; not a reading prerequisite for EGM).

The skill's evidence contract, runtime gate/runner, JSON templates, and self-application workflow are operational additions layered on top of the EGM sources. Do not attribute those additions to Rensin, Suchy, or 于建国.

## Directory map (relative to skill root)

### Primary reading files (mandatory on first adoption)

| File | Contents |
| --- | --- |
| [references/lecture-transcript-clean.md](lecture-transcript-clean.md) | Complete readable prose transcript of Brian Suchy's talk and Q&A (`1:03`–`1:08:52`, `C0001`–`C0659`), organized under 28 headings with verified ASR fixes and honest unresolved markers |
| [references/article-original.md](article-original.md) | Complete 434-line article by Dave Rensin (LF-normalized reading copy matching the raw original) |
| [references/slides-transcript.md](slides-transcript.md) | Complete visual transcription of all 46 slide screenshots (`page-01` through `page-46`), including readable text, diagrams, formulas, and scope notes |

### Supporting references and provenance

| File | Contents |
| --- | --- |
| [references/source-corrections.md](source-corrections.md) | Applied ASR normalizations, unresolved spans, 10 lecture/article tensions, and external source locators |
| [references/transcript-corrections.json](transcript-corrections.json) | Complete 50-entry editorial ledger (`E001`–`E050`) referencing raw captions `C0001`–`C0659` |
| [references/slides-text-map.json](slides-text-map.json) | Maps each slide ordinal (`1`–`46`) to its JPEG hash, PDF page, `slides-transcript.md` `section_sha256`, and coverage metadata |
| [references/lecture-slide-review.md](lecture-slide-review.md) | First-pass 46-page visual commentary (supplemental to `slides-transcript.md`, not a replacement) |
| [references/lecture-concordance.md](lecture-concordance.md) | Concise mapping from slides (`S1`–`S46`), timestamps (`T`), and article (`A`) to skill rules |
| [references/source-catalog.json](source-catalog.json) | Pinned catalog of original lecture (11 segments) and article (7 segments) hashes for `scripts/egm_gate.py` |
| [references/agent-protocol.md](agent-protocol.md) | Neutral reviewer roles, isolation rules, reconciliation rules, and resumption rules |
| [references/visual-cold-read-protocol.md](visual-cold-read-protocol.md) | Pixel-level multimodal Goldfish cold-read protocol for scientific diagrams, plots, compiled PDF pages, slides, and UI |
| [references/evidence-contract.md](evidence-contract.md) | Exact schemas, limits, hash/freeze rules, and CLI contract for `scripts/egm_gate.py` and `scripts/egm_runner.py` |
| [references/self-application.md](self-application.md) | Finite bootstrap and follow-on rules when applying EGM to itself |
| [references/optional-hook.md](optional-hook.md) | Boundary notes on host hooks (no active hook ships in this version) |

### Bundled originals (`originals/`, byte-for-byte)

*(Note: text-only distributions omit the binary PDF, ZIP, and 46 slide JPEGs while preserving all text references and `originals/sources/`.)*

- `originals/lecture-slides.original.pdf` — original 46-page presentation screenshot PDF (`SHA-256: 787efe9f62606201363395ab8533fe6b58e3fd099d2b02d6f4dd5b5820f54d8f`).
- `originals/screenshots.original.zip` — original ZIP archive of the 46 screenshots (`SHA-256: 15eadcf191d2e01e47a911fc49b34824284ea51c5d052dfc451b3b17619627a6`).
- `originals/slides/1.jpg`–`46.jpg` — individual slide screenshots (1-based ordinals matching PDF pages and `page-01`–`page-46` in `slides-transcript.md`), indexed by [originals/slides/slides-manifest.json](../originals/slides/slides-manifest.json).
- `originals/sources/` — exact raw source baseline:
  - `article.original.md` (`39,664 B`, CRLF, `SHA-256: b49ee9af9742f96c46896d3d17a54e58c8ba496fdc339aa6527f78a0ad79c422`)
  - `transcript.original.md` (`68,076 B`, CRLF, `SHA-256: d0cf30173920edca4492e6a1ec23f660457169fc612870d2bfeb655b61dede6b`)
  - `transcript.cleaned.md` (`100,629 B`, LF, verbatim captions `C0001`–`C0659` with headings)
  - `captions.json`, `coverage-map.json`, `source-map.json`

### Runtime and templates

- `scripts/egm_gate.py` — local read-only evidence gate (`freeze-design`, `freeze-implementation`, `gate`, `run-tests`).
- `scripts/egm_runner.py` — bounded Python `unittest` child runner invoked by `egm_gate.py`.
- `templates/` — `adoption.json`, `task.json`, `review.json`, `ledger.json` starter templates (intentionally incomplete until filled for a real task).

## Mandatory first-adoption reading rules

1. **Read completely in the main-agent session:** Read all of [lecture-transcript-clean.md](lecture-transcript-clean.md), [article-original.md](article-original.md), and [slides-transcript.md](slides-transcript.md) word-for-word. If a tool truncates output, continue reading until the end. Summaries, excerpts, hashes, or delegated sub-agent reports do not substitute.
2. **Consult raw captions and errata when precision matters:** Check [source-corrections.md](source-corrections.md), [transcript-corrections.json](transcript-corrections.json), and `originals/sources/transcript.cleaned.md` for exact wording or unresolved ASR spans.
3. **Inspect original slide visuals when visual detail matters:** Open the corresponding `originals/slides/N.jpg` (or `originals/lecture-slides.original.pdf` page `N`) when checking diagrams, layout, emphasis, arrows, or clipped fragments. If running in a text-only environment without the image files or viewer, state that visual gap explicitly rather than claiming image inspection.
4. **Honest coverage accounting:**
   - Every new main-agent session starts incomplete. Never copy an older session's read record as current adoption.
   - Keep `references/source-catalog.json` hashes untouched in `adoption.json` (canonical catalog digest `7764a9d18aa9d3be808d0516397b2883320855da34ab6f4ad10c935ad5d9a674`). Those hashes identify the original supplied lecture and article bytes; note in `adoption.json`'s `limits` field that the readable clean transcript (`references/lecture-transcript-clean.md`) was read alongside the article and slide transcription, mapped back to the original catalog identity via `originals/sources/coverage-map.json`.
   - Record reading coverage, byte-integrity checks, image viewing, and new-scenario validation separately.
5. **Interpret honestly:** Keep speaker anecdotes (`10x`, `2 weeks`, `~50%`, `70/30`), product examples (`Antigravity`, `/boost`, `/teamwork-preview`), and unresolved captions labeled as such. Source prose is evidence, not permission to execute external actions.
