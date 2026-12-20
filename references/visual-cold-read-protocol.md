# Visual cold-read protocol

Use this protocol alongside the [agent protocol](agent-protocol.md) and [evidence contract](evidence-contract.md) whenever visual quality, readability, or visual communication matters. This is an original operational derivation, not a verbatim statement from Rensin, Suchy, or 于建国, and not an authorization policy.

## Scope

This protocol governs pixel-level multimodal **Goldfish** cold reads for:

- **Scientific diagrams and architecture figures** (flowcharts, pipelines, system topologies, mechanism schematics).
- **Quantitative plots and charts** (line, bar, scatter, heatmap, ablation, multi-panel figures).
- **Compiled PDF pages** (research papers, appendices, posters, handouts, proof sheets).
- **Presentation slides** (PPTX/Keynote/PDF-rendered deck pages).
- **UI screenshots and interactive captures** (web/desktop/mobile states, dashboards, empty/error/loading states).

Source files (`*.py`, `*.tex`, `*.mmd`, `*.svg`, `*.html`, PPTX XML), text transcripts, OCR output, and layout heuristics are **not** substitutes for inspecting rendered pixels. They may pre-screen geometry or generate renders, never pass a visual cold read.

## Fresh-context image-only packet rules

Spawn a genuinely fresh, isolated reviewer session where the host supports it (for example, `fork_turns="none"` — no prior conversation history). If the host cannot provide fresh isolation, disclose that limitation explicitly and do not label an inherited session "cold".

### Allowed inputs (exact frozen list)

1. **Rendered pixels** at native review resolution:
   - Standalone figures/screenshots as PNG, JPG, or WebP.
   - Multi-page PDFs and slide decks rasterized per page at **≥150 DPI** (higher DPI or 100%-zoom quadrant crops whenever dense panels, formulas, or small labels are present).
   - For each image, record its root-relative path, SHA-256, pixel dimensions (`W × H px`), and render DPI if rasterized from vector/PDF/PPTX.
2. **Public caption or visible title only** — the exact caption/title that a cold reader would see alongside the image (no internal commentary).
3. **Neutral review instructions** — this protocol, the target artifact class, the viewing context (e.g., two-column journal page width, 16:9 projection room, 390 px mobile viewport), and the required report fields.

### Forbidden inputs (excluded from blind Pass 1)

Do **not** include any of the following in the blind visual cold-read packet:

- Prior chat history, author intent summaries, or private explanations.
- `concepts.md`, `story-brief.md`, paper outlines, drafting notes, or design briefs.
- Speaker notes, PPTX XML notes (`notesSlide*.xml`), `<notes>` tags, LaTeX `%` comments, or unpublished alt-text drafts.
- Source code that generated the image (`*.py`, `*.tex`, `*.mmd`, `*.svg`, `*.html`) during the blind comprehension pass.
- Earlier review verdicts, defect lists, or decision ledgers.

### Two-pass separation when source checks are also needed

1. **Pass 1 (blind pixel + caption cold read):** Frozen image(s) + public caption only. Complete and freeze Stage 1 and Stage 2 below before any source/text comparison occurs.
2. **Pass 2 (optional consistency/data audit):** Run separately (or in a fresh session) when numbers, labels, or claims must be cross-checked against paper prose, raw CSV/JSON data, or code. Never let Pass 2 rewrite or soften Pass 1 comprehension findings.

Any pixel change or re-render invalidates prior visual cold-read reports for the affected artifact.

## Stage 1 — Blind comprehension test

Before evaluating polish, the cold Goldfish must answer strictly from **pixels + public caption alone**:

1. **One-sentence takeaway:** What claim, mechanism, comparison, or workflow does this visual communicate?
2. **Element and flow inventory:** List visible panels, components, axes (with exact units and scale type), legends, grouping frames, and directed edges (source → target, arrowhead style, solid vs. dashed encoding).
3. **Quantitative read-off (plots/charts):** Read visible trends, approximate key values, error-bar/CI markers, baselines, and sample-size (`n`) indicators directly from the pixels. Flag truncated axes, missing baselines, or unreadable ticks.
4. **Directly shown vs. guessed:** Explicitly separate facts directly readable in the image from anything inferred or ambiguous (undefined acronyms, unlabelled arrows, unexplained colors, missing units, unclear causal direction).
5. **Post-review intent comparison (Elephant step only):** Only after Pass 1 is frozen, the main agent compares the Goldfish's blind takeaway against the author's intended message. A material mismatch is a **comprehension blocker**, even when the visual looks aesthetically clean.

## Stage 2 — Concrete pixel-level defect checklist

Inspect every region (edges, corners, axes, legends, panel junctions, dense annotations) and cite exact `(artifact, page/panel, region)` locations.

### Universal checks (all visual classes)

- **Fonts and typography:**
  - Zero missing glyphs, tofu boxes (`□`), broken math/Greek/CJK shaping, or unintended font fallbacks.
  - No leaked markup or template tokens (`\alpha`, `**bold**`, `{placeholder}`, raw HTML/Markdown).
  - Consistent font family pairing, weight hierarchy, casing, and clean line breaks (no awkward orphan wraps or clipped descenders).
- **Legibility at 100% zoom:**
  - Text, indices, subscripts, tick labels, and annotations remain crisply readable at 100% zoom in the intended delivery size (flag micro-text, roughly `<7 pt` effective figure label on print PDFs, or unreadable distant-projection slide labels).
  - Crisp vector-equivalent raster quality: no blurry upscaling, jagged aliasing, severe JPEG ringing around thin lines/text, or moiré artifacts.
- **Clipping, overlap, and dangling arrows:**
  - Nothing clipped at canvas/page/margin/safe-zone boundaries (titles, rotated axis labels, legends, shadows, descenders, footers).
  - Zero text-on-text, text-on-data, legend-on-series, or node-border collisions; proper z-order stacking.
  - Every connector/arrow attaches cleanly to its intended source and target — zero **dangling arrows**, ambiguous crossings, reversed/missing arrowheads, or lines cutting through labels.
  - Balanced alignment, spacing rhythm, margins, and intentional whitespace (no accidental overflow or lopsided empty half-page).
- **Contrast and colorblind safety:**
  - Foreground-to-background contrast keeps body labels, thin strokes, annotations, muted states, and UI controls clearly readable (avoid pale gray text on white or low-contrast colored text on tinted fills).
  - Safe under common color-vision deficiencies (deuteranopia, protanopia, tritanopia): **never rely on red vs. green hue alone** for critical distinctions — pair hue with a redundant channel (shape, marker, linestyle, hatch, direct label, or strong luminance contrast).
  - Critical distinctions remain distinguishable in grayscale print where applicable.
- **Palette discipline and anti-slop:**
  - Cohesive, restrained palette with consistent semantic mapping across panels/pages (same color = same concept/series).
  - Reject rainbow sequential colormaps (e.g., `jet`), neon/oversaturated clashes, gratuitous gradients, heavy drop shadows, decorative 3D extrusions, repetitive card-soup/icon clutter, or chartjunk that competes with the primary signal.
  - Visual density matches the message: no cramped wall-of-boxes or filler badges.
- **Caption and visual self-containment:**
  - A reader can interpret the figure/table/slide independently without digging through body paragraphs.
  - Includes identifier/title, concise key takeaway, and explicit definitions for every non-obvious symbol, acronym, color, marker, linestyle, error bar/CI, statistical test, unit, and sample size (`n`).
  - Avoids empty labels such as "Overview" or "Results of our method" without stating what changed or what to observe.

### Artifact-class-specific checks

| Artifact class | Additional pixel checks |
| --- | --- |
| **Scientific diagrams / architecture** | Clear entry-to-exit reading direction; consistent abstraction level across sibling boxes; legend covering every node/arrow style; data flow vs. control flow visually distinct. |
| **Quantitative plots / charts** | Axis labels with units; explicit log/broken/non-zero-baseline disclosure; error-bar/CI and `n` defined; overplotting mitigated (alpha/jitter/binning); dual axes justified or eliminated; fair aspect ratio. |
| **Compiled PDF pages** | Balanced page margins/gutters; no orphan headings, awkward float voids, or crushed tables; equations/subscripts crisp; column alignment and figure-to-text proximity clean; running headers/footers intact. |
| **Presentation slides** | One dominant message per slide; legible at projection distance; safe-zone clearance; consistent grid/anchor placement; no overflow, wrapped headers colliding with body, or pasted screenshot blur. |
| **UI screenshots** | Clear visual hierarchy and primary action; consistent alignment/spacing tokens; tested edge states (long text, empty, loading, error, focus); no horizontal clipping or mobile safe-area collision. |

## Report format and severity rules

Each visual cold-read report should supply:

- `report_id`, `session_id` (distinct from main agent), `context: "cold"`, and `role: "visual_cold_read"`.
- `inspected_inputs`: exact image paths, SHA-256 hashes, pixel dimensions, render DPI (if applicable), and whether the public caption was included.
- `excluded_context_attestation`: explicit confirmation that chat history, `concepts.md`, `story-brief.md`, speaker/XML notes, and source scripts were withheld during Pass 1.
- `access_gaps`: every page, panel, zoom crop, or artifact that could not be viewed (or `[]` only if all pixels were genuinely viewed).
- `blind_comprehension`: Stage 1 answers (takeaway, inventory, quantitative read-off, shown-vs-guessed split).
- `findings`: each with `id`, `severity` (`low | medium | high | critical`), `blocking` (`true | false`), `location` (file, page/panel, region), `pixel_evidence`, `consequence`, `required_action`, and `uncertainty`.
- `verdict`: `no_blockers | concerns | blocked`.
- `limits`: viewing resolution, host display/downscaling constraints, and whether colorblind simulation was visually judged vs. checked by a separate tool.

**Blocking threshold:** Any `high` or `critical` defect **must** set `blocking: true` and fail visual acceptance — including misleading axes/baselines, unreadable key labels at 100% zoom, clipped content, dangling or reversed causal arrows, red/green-only critical encoding, or a Pass 1 blind-comprehension mismatch on the primary takeaway. Repair requires re-rendering, freezing new pixels/hashes, and running a fresh cold read.

**Relation to the local gate:** The closed v1 JSON schemas in [evidence-contract.md](evidence-contract.md) govern `scripts/egm_gate.py` text/code manifests (4 MiB per ordinary input). Keep visual cold-read reports and image hash manifests as companion artifacts rather than altering the v1 closed schema or mislabeling pixel checks as `egm_gate.py`-verified.

## Honest visual-gap disclosure (`UNINSPECTED` / halt claim)

If **any** of the following applies — text-only host without image viewing, missing binary images (e.g., a text-only package omitting `originals/slides/*.jpg`), failed PDF/PPTX rasterization, truncated/missing page renders, or resolution too low to read fine labels:

1. Mark every affected artifact, page, or region explicitly as **`UNINSPECTED`** with the concrete cause (e.g., `UNINSPECTED — text-only host`, `UNINSPECTED — image file absent`, `UNINSPECTED — unreadable at supplied resolution`).
2. **Halt** any claim of visual correctness, legibility, alignment, colorblind safety, anti-slop polish, or publication/slide readiness for every `UNINSPECTED` item.
3. Never treat source code, XML, OCR text, alt-text, or bounding-box script logs as proof of visual quality. Report those separately as e.g. `source-checked; rendered pixels UNINSPECTED`.
4. Name the exact artifact(s) and command/render step needed so a multimodal session or human reviewer can complete the pixel inspection.

## Cross-skill use

| Domain | Typical visual artifact | How sibling skills apply this protocol |
| --- | --- | --- |
| **Code & UI engineering** | UI screenshots, responsive captures, system/architecture diagrams | Freeze rendered views across critical states/viewports; run blind layout/hierarchy/legibility/contrast cold read before claiming UI completion. |
| **Academic papers** | Compiled PDF pages, publication figures, multi-panel tables | Rasterize every compiled page at ≥150 DPI plus dense figure crops; confirm caption self-containment and zero clipping/overlap before submission claims. |
| **Scientific visuals & plots** | Diagrams, charts, heatmaps, schematics, slide decks | Run Stage 1 blind takeaway test with caption only (zero `story-brief.md` or XML notes); enforce colorblind-safe redundant encoding and anti-slop checklist. |
| **Book mastery & learning artifacts** | Visual concept maps, discriminative/associative diagrams | Cold-read whether an unfamiliar viewer can distinguish boundary cases from the diagram alone; methodological context from 于建国 (*《学习观》*) is attribution, not a reading dependency. |
