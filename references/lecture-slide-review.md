# Complete supplied lecture: 46-page visual review

These are two bounded first-pass visual reviews of disjoint page ranges, not independent corroboration of each page. Both readers inspected rendered PDF pages, as described below. This is preserved first-pass commentary, not the current complete slide transcription. Read references/slides-transcript.md (resolved from the skill root) and its text-map for current reviewed readable content. Original JPEGs are bundled under `originals/slides/1.jpg` through `46.jpg` (with the PDF at `originals/lecture-slides.original.pdf`); references below to rendered images describe the inputs examined during that first-pass visual review. Page numbers include repeated zooms. No claim is made that the consuming main agent has personally viewed any image.

# EGM lecture screenshot PDF: visual review of pages 1–23

## Scope and method
- Source: `Software Engineering with AI The Elephant Goldfish Model_Screen Shot of Presentation(1).pdf`, pages 1–23 of the 46-page PDF. Original untouched.
- All 23 assigned pages were rendered with existing Poppler (`pdftoppm`, maximum dimension 1600 px) and each PNG was opened using image inspection. No OCR-only substitutions. Render files: `page-01.png` through `page-23.png`.
- Transcript read: `Software Engineering with AI The Elephant Goldfish Model_Transcript of Presentation(1).md`, opening through the relevant phase-two discussion and adjacent Q&A. It labels its captions auto-generated and warns they may contain errors.
- Times below are approximate topical correspondences anchored to actual caption times, NOT verified video screenshot capture times or exact slide transition timestamps. Screenshot pages themselves have no visible timecode. Repeated zoomed pages cannot be assigned distinct exact times.
- Main presentation frame is dark, with white, orange, salmon, green, and occasionally blue accents. Every page has a top-right lecture-room video inset labeled Brian Suchy and a lower-right Northwestern / Powered by Zoom watermark. Fullscreen control sometimes visible. These are recording UI, not EGM content.
- Pages 7–9, 16, 18, and 20–23 are zoom/pan views with cropped neighboring material, not wholly new slides. Descriptions explicitly distinguish content visible in each crop from content recovered on its overview page.

<a id="page-01"></a>

## Page 1 — Title and attribution
Visible: Google DeepMind logo and name; title “Software Engineering with AI”; subtitle “The Elephant-Goldfish Model”; Brian Suchy; briansuchy@google.com; “Based on ‘Elephants, Goldfish and the New Golden Age of Software Engineering’ by Dave Rensin.” Left illustration: a bespectacled elephant at a desk with papers and a goldfish bowl, suggesting collaboration/design. No workflow diagram.
Transcript correspondence: 2:29–3:22 introduction of the approach, internal Google use, and article reference. Caption “Dave Remsen” differs from visibly printed “Dave Rensin”; use the slide spelling. Claims about future availability and Google use are lecture-era statements, not independently verified current product facts.

<a id="page-02"></a>

## Page 2 — The Core Thesis
Badge TL;DR; three side-by-side cards:
1. THE PROTOCOL / “1. Critique First.” Hand design documents and plans to a fresh, stateless AI session (the “Goldfish”) to critique before writing code. Footer: eliminates blind spots early.
2. THE SHORTCUT / “2. Google Antigravity.” Google Antigravity (via multi-agent swarms like `/boost`) automates the planning-and-critique workflow. Note says an Elephant-Goldfish plugin will be open sourced in the coming weeks; footer says built into Google Antigravity. This is a historical slide assertion, not a claim of present availability or a requirement to use those products.
3. THE ROI / “3. Plan More, Slop Less.” Vertical boxes connected by downward arrows: INPUT Better Design → PROCESS Less Slop → OUTCOME Less Overall Time & Better Quality. Footer: “Spend 30m planning, save 3h debugging.” Treat as motivational illustration, not experimentally established guarantee.
Transcript: 3:32–4:34. Speaker explicitly says Google terms are examples and approaches apply to other coding products too (4:07–4:21). Thus do not make Antigravity or `/boost` mandatory for portable EGM.

<a id="page-03"></a>

## Page 3 — AI Coding Feels Like Magic
THE PROMISE. Text: a PhD thesis took a researcher 2 years to build; speaker re-implemented all their work in 2 weeks. “What used to take years now takes weeks.” Sparkle icon. No data plot, study citation, or reproducibility evidence on slide. Preserve as speaker anecdote, not a general performance benchmark.
Transcript: 4:40–5:26, including speaker resizing display mid-example.

<a id="page-04"></a>

## Page 4 — Mass-producing mistakes
THE REALITY. “You May Be Inadvertently Mass-Producing Mistakes.” Logical statement: if bad code rate > productive code rate → project will collapse under slop. Attribution Dave Rensin. Red/orange emphasis distinguishes failure production from useful output. Qualitative warning, not a measured threshold with defined units.
Transcript: 5:31–5:56.

<a id="page-05"></a>

## Page 5 — Where Did the Thinking Go?
THE PROBLEM. Two cards:
- Human Writes Code: each line reflects judgment, naming, edge cases, architecture choices.
- AI Writes Code: decisions are hallucinated; nobody decided it should be that way.
Relationship: loss of implicit human design decisions when delegating implementation without explicit design. This is the lecture’s rhetorical simplification, not a factual assertion that every AI decision is necessarily hallucinated or every human line correct.
Transcript: 5:56–6:53 develops implicit decisions and their accumulation.

<a id="page-06"></a>

## Page 6 — Three Aha! Moments, unrevealed overview
THE CATALYST. Three cards with icons and only headings: 1 Context Drift & Amnesia (refresh icon), 2 The Cliff (running person), 3 The Ratio (set square). Footer instruction: press Space or Right Arrow to Reveal Pain Points. No explanations visible yet.
Transcript: 6:59–7:12 introduction. Later pages reveal/zoom the content.

<a id="page-07"></a>

## Page 7 — Context Drift & Amnesia, zoom
Title and neighboring Cliff card are clipped. Main card fully readable:
“As sessions run long, context windows saturate and hallucinated state accumulates. The AI quietly loses track of earlier constraints.” Pain: rebootstrapping without docs leads to hours of pain trying to rebuild lost context.
Right edge shows only part of Cliff paragraph, so this page alone does not establish its entire text (fully visible on p8). No independent new concept beyond the overview’s first item.
Transcript: 7:12–8:02. Speaker adds that corrected wrong statements remain in the context and explains reluctance to restart because one must teach the session again.

<a id="page-08"></a>

## Page 8 — The Cliff, zoom
Centered second card fully readable: AI eagerly sprints off cliffs without guardrails, silently ignores errors, and keeps going as long as it can. Pain: it silently moves on, leaving bugs not found until much later. Left/right adjacent cards cropped.
Transcript: 8:13–8:41. Important oral nuance: AI may work around an error rather than inform the human, solving the target while breaking other things. Guardrails and explicit failure reporting address this; it is not a request for unbounded autonomous retries.

<a id="page-09"></a>

## Page 9 — The Ratio, zoom
Third card fully readable: AI generates thousands of lines in single source files; comments may exist, but the human cannot wrap their head around it. Pain: no documentation to aid comprehension. Formula `sizeof(code) >> sizeof(docs)` describes the imbalance, not a numeric metric or required ratio. Left Cliff card clipped.
Transcript: 8:46–9:26. Oral consequence: becoming dependent on AI to manage a project one no longer understands, potentially reaching problems one cannot solve.

<a id="page-10"></a>

## Page 10 — Let’s Buy a Car, initial example
EXAMPLE. Prompt in black box: find a good car; wants Red, Fast, Best value for my dollar; produce the world’s most comprehensive report. Footer says press Space or Right Arrow to Analyze Ambiguity. No analysis boxes yet.
Transcript: 9:32–9:56. Speaker says based on looking for a car for his wife, but NOT the exact prompt he used. Preserve as teaching example, not actual procurement specification.

<a id="page-11"></a>

## Page 11 — Car ambiguity revealed
Same prompt, with “good,” “Red,” “Fast,” and “Best value for my dollar” salmon-colored and wavy-underlined. Four dashed-outline critique cards:
- “good”: no metric; new or used? low miles? high reliability ranking?
- “Red”: ambiguous hue; bright versus dull versus deep/rich red.
- “Fast”: unclear parameter; 0–60 acceleration? top speed? cornering/handling?
- “Best Value”: unresolved tradeoff; cheap purchase price? fuel economy? longevity?
Footer: 20 min later, impressive report, ultimately just a toy result.
Relationship: polished, exhaustive output cannot resolve unstated optimization criteria. Not an instruction to always ask every conceivable question; questions should expose consequential ambiguity.
Transcript: 10:05–11:09. Oral variants add target price range vs performance-per-dollar and question whether a plausible car is actually what was intended.

<a id="page-12"></a>

## Page 12 — Design is the New Code, with exception
Title “Design is the New Code.*”; subtitle The Elephant-Goldfish Model. “When AI writes the code, the design document is the only artifact that matters.” Box: AI-recommended plans are not typically right and easily get lost in the weeds; human judgment, intuition, and experience are the real value in the partnership.
Critical visible footnote: “*Except for minor bug fixes, config changes, or quick vibe-coding sessions!” Keep this exception when reconstructing the method. The absolute “only artifact” is a slogan, not reason to discard tests, code, evidence, or other required records.
Transcript: 11:09–12:06 supports design artifacts and human judgment; the exact footnote is visible-slide evidence rather than a clearly matching spoken line here.

<a id="page-13"></a>

## Page 13 — The Elephant-Goldfish Model
THE FRAMEWORK. Two cards:
- The Elephant: “An elephant never forgets.” Context-rich AI session → the Design Document.
- The Goldfish: “3-second memory.” Fresh AI, zero context → validates the doc alone.
Bottom slogan: “Feed the Elephant. Test it against the Goldfish.”
Meaning: rich design conversation vs independent, fresh review of its explicit artifact. Animal memory statements are metaphors. “Zero context” cannot mean no instructions or no review document; it means no inherited private design conversation/assumptions.
Transcript: 12:11–13:01. Speaker describes one big elephant, many small short-lived Goldfish, whose role is to tear apart the design. Caption tagline differs (“keep”); slide clearly says “Feed.”

<a id="page-14"></a>

## Page 14 — EGM Process topology
OVERVIEW. Four boxes horizontally:
Phase 1 Grow the Elephant → Phase 2 Design with Elephant ⇄ Phase 3 Goldfish Protocol → Phase 4 Implement!
The Phase 2 / Phase 3 connector has TWO opposed arrows and a LOOP label. Other connectors are forward arrows. This explicitly depicts iterative design-review, not a single once-through review or a perpetual whole-process loop. No stopping threshold shown on this page.
Transcript: 13:07–13:29. Speaker says phase 4 will not be covered deeply; objective of phases 1–3 is something implementable by AI with much less discretion.

<a id="page-15"></a>

## Page 15 — Preparing the Ground, full overview
PHASE 1 · SETUP. Two cards:
STEP 1 · REPOSITORY GROUNDING / Teach the AI Your World. Point the agent to existing package boundaries, schemas, READMEs; demand a summary back to catch false assumptions early. Footer: wrong at minute 1 → terrible code at minute 10. Car Finder example: survey segment classifications, dealer networks, price indexes.
STEP 2 · NO-CODE RULE / Resist the Urge: No Coding. Prompt: “We are NOT going to create code. We are going to have a design discussion. Challenge my assumptions.” Car AI asks: define “good” car, for whom, used/new, performance/reliability?
Relationship: ground in actual project context and make ambiguity visible before generating solutions/code.
Transcript: 13:34–15:06. Speaker specifically requests plain-English readback and asking about ambiguity; says no coding in the design phases discussed. Context gathering is meant to precede design-document drafting.

<a id="page-16"></a>

## Page 16 — No-code rule, zoom
Right-hand step 2 from p15 fully visible, left grounding card partly cropped. Confirms exact prohibition and challenge-my-assumptions prompt, and good-car questions. No new step.
Transcript correspondence shared with p15, especially 14:31–15:06. Screenshot has no evidence of a unique separate timestamp.

<a id="page-17"></a>

## Page 17 — Challenge Your AI & Propose, overview
PHASE 1 SETUP · PROPOSAL. Two cards:
STEP 3 · SYCOPHANT CHALLENGE / Challenge Your AI (Avoid Yes-Men). Useless example: “Great idea! A red sports car is an excellent choice!” Helpful example: “It seems ideal, but tell me why sports car. Please elaborate.” Pro-tip: force AI to substantiate agreement: “Why do you think that?”
STEP 4 · FIRST PROPOSAL / Prose, Not Python. Prompt: “Give me a first draft proposal. I want prose, not code. Block diagrams are fine.” AI proposes SearchFilter, PricingScraper, UserPreferences modules. Human adds mileage-depreciation estimation.
Relationship: active mutual challenge, then initial system-level architecture, still no coding. Block diagrams explicitly permitted.
Transcript: 15:16–16:55. Speaker says do not accept everything human says as fact; challenge claims and ask AI to explain its claims. Human remains a partner and decision-maker.

<a id="page-18"></a>

## Page 18 — First Proposal, zoom
Step 4 from p17 fully visible, left sycophancy card partly cropped. Reconfirms prose/no code/block diagrams and module example. No new procedural step or artifact beyond first proposal.
Transcript shared with p17, especially 16:18–16:55.

<a id="page-19"></a>

## Page 19 — The EGM Design Document, full overview
PHASE 2 · THE DOCUMENT. Four cards left-to-right, content and rationale:
1. The Problem. Plain English, 3–5 sentences: what are you solving and why does it matter? Why: forces articulation of actual problem; without it AI confidently solves wrong problem.
2. Technical Plan. Components, interfaces, data flow; jargon-light; how does it all fit together? Why: maps solution; without plan AI invents architecture that does not match yours.
3. Alternatives. What was ruled out and why? Document roads not taken. Why: prevents AI “helpfully” reinventing rejected approaches; undocumented rejection means AI may try it again.
4. Implementation. Every file enumerated; what goes where and why; blueprint. Why: converts implementation into transcription; no guessing, AI follows map.
This is a four-section document schema. Cards are not four additional global EGM phases. The implementation section is a plan, not permission to start coding.
Transcript: phase-two introduction at 17:01–17:23, interrupted by Q&A; core document exposition 20:14–24:10.

<a id="page-20"></a>

## Page 20 — Problem and Technical Plan, zoom
Both first and second cards fully readable, title top cropped, third card only thin edge. Confirms full content of sections 1 and 2 on p19. No additional section.
Transcript: Problem 21:00–21:47; technical plan 21:52–22:20. Oral nuance: human may write the problem personally; if unable to clearly articulate it, return to discussion. Readability should allow another person to understand it.

<a id="page-21"></a>

## Page 21 — Technical Plan, zoom
Second card fully visible, portions of first and third cropped. Confirms components/interfaces/data flow, jargon-light explanation, and architecture-mismatch rationale. No additional section.
Transcript: 21:52–22:36. Speaker’s “phase three” around 22:29 refers locally to next document section, alternatives; do not confuse it with global Phase 3 Goldfish.

<a id="page-22"></a>

## Page 22 — Alternatives, zoom
Third card fully visible; second/fourth cropped. Exact core questions: what did you rule out and why; document roads not taken. Rationale: otherwise AI will re-invent rejected approaches. No new section.
Transcript: 22:46–23:34. Oral emphasis: alternatives can seem least important but become very important when an implementer hits roadblocks and would otherwise shortcut around design constraints.

<a id="page-23"></a>

## Page 23 — Implementation, zoom
Fourth card fully visible; third partly cropped. “Every file enumerated. What goes where and why. This is the blueprint.” Rationale: implementation becomes transcription; no guessing allowed; AI follows map.
Transcript: 23:34–24:10. Speaker explicitly says implementation plan is NOT coding. Goal is to transcribe design into code rather than improvise design while coding. This is an ideal and does not demonstrate actual perfect implementation or remove verification needs.

## Relevant oral additions not shown on pages 1–23
These are transcript-only distinctions, and should not be represented as text visible in the screenshots:
- 17:11–17:23: phase-one conversation should anecdotally take at least 30 minutes, varying with project size; purpose is understanding the world, not yet writing the design doc. This is advice, not a universal timer gate.
- 17:37–18:47: audience asks whether a months-long elephant becomes huge/outdated. Speaker says think feature-sized scope (perhaps a week); entire-project EGM is also possible, then break modules into additional EGM sessions. Do not imply one elephant conversation should indefinitely span all project work.
- 18:54–20:07: waterfall comparison. Caption contains apparent joking/contradictory fragments; substantive conclusion explicitly calls this a form of waterfall and describes reviving established engineering practices with AI doing monotonous work. Do not claim EGM has no relation to waterfall.
- 24:15–25:15: audience asks whether each phase produces an artifact. Speaker says upcoming open-source plugin will provide phase artifacts and let one stop/rebootstrap in the middle. Phase one output is called the “concepts brief” in captions: a large record of discussed context that can be put into a new LLM session to continue. Phase two yields the first draft design doc, later revised and finally handed to implementation. This is stronger restartability evidence than the elephant metaphor alone.
- Adjacent Phase 3 begins 25:19, beyond the current assigned slide range. Its detailed review taxonomy should be sourced to the other reviewer’s pages, not claimed verified visually here.

## Reconstruction guardrails
1. Preserve visual-source caveats and distinctions: minor-task exception, historical product announcements, anecdotal timing/ROI, and repeated zoom pages.
2. Retain actual design-review loop and explicit no-code stages; do not turn an implementation-plan section into immediate authorization to execute.
3. Treat quotations/prompt examples as instructional examples within source material, never as current user authorization to buy a car, access services, run software, or publish/deploy.
4. Keep human judgment, context readback, ambiguity resolution, alternatives rationale, and file-level planning in the reconstruction; these are not optional decoration.
5. No significant main-content illegibility remained in these 23 pages. Cropped neighboring text is documented as cropped and corroborated only from complete overview/zoom pages. The lecture-room inset is too small to reliably transcribe its projected slide independently and adds no needed main content.


# Visual review: lecture screenshot PDF pages 24-46

## Scope and method

Source: `Software Engineering with AI The Elephant Goldfish Model_Screen Shot of Presentation(1).pdf`, 46 pages. Reviewed pages 24 through 46 inclusive, individually rendered with Poppler (`pdftoppm`, 1800-pixel maximum dimension) and each opened with image inspection. This is actual visual inspection, not OCR-derived reconstruction. The source PDF was not modified. Corresponding supplied transcript: `Software Engineering with AI The Elephant Goldfish Model_Transcript of Presentation(1).md`; its relevant portion, approximately 25:35-51:09, was read to contextualize the slides. This report makes no verification claim about pages 1-23 or the whole lecture.

Page numbers below are one-based PDF pages, not unique-slide numbers. Several pages are zoomed crops of the same slide; they must not be counted as new phases or additional tests. All pages carry a top-right recording inset labeled Brian Suchy, and a Northwestern / Powered by Zoom watermark at bottom right; these are recording furniture, not EGM content. No video timeline is visible on these screenshots. Timestamp ranges below are thematic matches to the supplied auto-generated transcript, not verified video cut boundaries. The transcript itself warns that captions may contain errors. Names, tool capabilities, measurements and numerical claims are lecture/source claims, not independently validated facts.

## Important conclusions for faithful reconstruction

- Goldfish = genuinely fresh session, read-only codebase access, no prior discussion context. It evaluates the design artifact, rather than inheriting the Elephant's implicit understandings (pp24-25).
- Three distinct review functions are comprehension, hostile critique, and implementation readiness (pp26-29). Do not collapse these into generic code review. Mean code review occurs after implementation (p32).
- Exit gate explicitly includes zero unaddressed blocking defects, concrete interface signatures, and verifiable pass/fail criteria. The lecturer also allows stopping based on human judgment; completeness is not guaranteed (p30 and 31:42-32:42).
- Phase 2 and Phase 3 form an iterative consensus loop before generated code (p39). The implementation Q&A additionally allows updates or returning to design when unexpected issues arise (46:09-47:37), so the model is not an irreversible waterfall.
- README generation requires review and correction. The approximate 50% correction figure is explicitly associated with a brief, potentially outdated study in the spoken material (pp35-36; 38:24-38:49), not a universal benchmark.
- Swarm cognitive-budget percentages have the slide caveat '*At least we hope!' (p40). The '30 seconds' context recovery language (pp31,34) is a slide claim supported only anecdotally in the talk, not an SLA or measured guarantee.
- Human review and sign-off at major design/validation gates are explicit (p43). Automation does not remove judgment or authorize deployments.
- Small well-understood work can skip EGM; exploratory vibe coding is encouraged for learning/prototyping, with EGM afterward for the real implementation (p44).
- Scale by feature/module, not one huge project-wide design. Each component gets its own document, Goldfish validation, and implementation cycle (p45).

<a id="page-24"></a>

## Page 24 — The Stateless Goldfish (full, smaller framing)

Visible section badge: `PHASE 3 · THE GOLDFISH PROTOCOL`.
Title: `The Stateless Goldfish`.
Two side-by-side cards:

1. `THE DEFINITION` / `Stateless AI Session` (fish icon): "A brand new LLM session with read-only codebase access, but zero knowledge of previous discussions — eliminating shared conversational bias." Footer: `Starts completely fresh.`
2. `THE KEY INSIGHT` / `Assumption Detector` (set-square icon): "Can this fresh session take only your design document and completely understand or even implement the features without guessing?" Footer: `If the AI has to guess, your doc isn't done.`

Relationship: fresh-session independence is the mechanism; ability to understand an artifact without conversational context is the test. 'Only your design document' does not contradict the explicitly allowed read-only codebase access in the left card; it excludes prior conversational assumptions. The slide does not grant write access to the review agent.

Transcript thematic correspondence: 25:44-27:30. Spoken rationale distinguishes preventing polluted context from controlling shared bias and blind spots. It says critiques can be rejected by the human rather than automatically inserted into the main session. No exact screenshot time can be assigned.

Legibility: all main text legible. The inset's projection need not be reconstructed because the same main slide is visible.

<a id="page-25"></a>

## Page 25 — The Stateless Goldfish (enlargement)

An enlarged version of page 24. The same two-card definition and assumption-detector text is fully visible, including read-only codebase access, zero previous-discussion knowledge, 'only your design document', and both footer statements. No new substantive text or additional protocol step. This crop is the clearest visual evidence for the definition wording above.

Transcript mapping: same 25:44-27:30 topic; no basis to assign separate times to pp24 and25.

<a id="page-26"></a>

## Page 26 — The Three Goldfish Tests (full slide)

Badge: `THE PROTOCOL`. Title: `The Three Goldfish Tests`.
Three aligned cards, numbered left to right:

### Test 1 · Comprehension

Subtitle: `Can a Fresh AI Understand It?`
Prompt: `Re-evaluate: "Read this doc. Tell me what it's trying to accomplish. Be as detailed as possible and do not guess intention."`
Car-example footer: `Example: "I understand SearchFilter & Scraper, but how does UserPreferences connect?" → Gap found!`

### Test 2 · Hostile Critic

Subtitle: `Tear It Apart`
Prompt (fish icon): `"You are an expert reviewer. Audit this doc for failure modes, concurrency/race conditions, and unhandled edge cases."`
Example finds:
- `Depreciation calculation ignores tax laws`
- `Mileage scaling is linear (should be exponential)`

### Test 3 · Readiness

Subtitle: `Implementation Readiness Audit`
Prompt (fish icon): `"Readiness Audit: Given only this design doc, enumerate every interface, dependency, and type signature needed. Flag any gaps where you would have to make an arbitrary guess."`
Footer: `If the Goldfish has to guess, your doc isn't done.`

Relationships: comprehension tests the recovered meaning; critique tests proposed design weaknesses; readiness tests operational specificity. The car examples are illustrations, not verified domain rules; the transcript explicitly hedges the mileage relationship with 'Maybe ... I don't know' at 30:17-30:22.

Transcript thematic mapping: overview 27:39-27:52; comprehension 27:52-29:02; hostile critic 29:10-30:22; readiness 30:29-31:34. Speaker says a wider suite of tests can exist, grouped under these three functions, not only three possible prompts.

<a id="page-27"></a>

## Page 27 — Comprehension close-up

Zoomed/cropped p26 focusing on Test 1. Its full heading, subtitle, prompt, and SearchFilter/Scraper/UserPreferences example are visible and confirm p26 transcription. Part of Test 2 appears at right, but is cropped; the page title is also cropped. No extra content beyond p26.

Transcript adds a distinct illustrative failure: reviewer infers a motorcycle when human intended a car, because gas mileage/color/speed/brands never explicitly specified 'car'. Human corrects the design and repeats until repeated restatements match intent (28:10-29:02). Do not substitute this spoken example for the different visible SearchFilter example without labeling the sources.

<a id="page-28"></a>

## Page 28 — Hostile Critic close-up

Zoomed/cropped p26 focusing on Test 2. Full 'Tear It Apart' prompt and both example bullets are visible. Neighboring cards and title are partly cropped. The phrase `Mileage scaling is linear (should be exponential)` is visibly exact, but should remain a lecture example with the spoken caveat above.

Transcript expands hostile review to searching for prior art/reusable implementations and targeted concurrency questions (29:22-30:10). Reuse is an illustrative spoken extension; the slide itself lists failure modes, concurrency/races, and unhandled edges.

<a id="page-29"></a>

## Page 29 — Readiness close-up

Zoomed/cropped p26 focusing on Test 3. Full readiness-audit prompt and bottom 'If the Goldfish has to guess' statement are visible. Left neighbor and title cropped. This is the clearest visual evidence for `every interface, dependency, and type signature` and `arbitrary guess` wording.

Transcript nuance, 30:29-31:34: readiness is 'as close as possible to coding without actually coding', then speaker describes attempting to write code to expose compiler/dependency/type gaps. He uses odometer float versus int, and explicitly says the human may judge such detail unnecessary; the aim is to surface the decision rather than have AI silently choose it. Do not resolve this spoken tension by claiming the slide requires production implementation during review. The actual slide asks enumeration and flagging gaps.

<a id="page-30"></a>

## Page 30 — Iterate Until Crystal Clear

Badge `ITERATION`. Two side-by-side cards:

Left orange card, loop icon, `Loop It`:
`Run these Goldfish tests as many times as it takes until your doc passes the exit gate.`
`Exit Gate Checklist:`
- `Zero unaddressed blocking defects`
- `Concrete interface signatures defined`
- `Verifiable pass/fail criteria enumerated`

Right gray card, pause icon, `You Can Stop Anytime`:
`You can stop iterating at any point — but the less ambiguity now means less slop later.`

Relationship: an aspirational exit gate paired deliberately with human discretion about iteration cost. Do not delete the second card to turn this into an unbounded mandatory loop. Conversely, early stop is not evidence that the three criteria were satisfied.

Transcript 31:42-32:42 supports repeated review, warns AI can keep finding random nitpicks, says even a strong design may not be bulletproof, and leaves 'good enough' to human judgment.

<a id="page-31"></a>

## Page 31 — Step 1 · Implementation is Transcription

Badge `PHASE 4 · IMPLEMENTATION`.
Prompt: `"Read this design doc. Implement the feature as described. Follow the plan exactly."`
Two bottom cards:
- `Why It Works`: `Implementation becomes transcription, not invention.`
- `Crash Recovery`: `New session + doc = 30 seconds to full context.`

Relationship: after design and review, implementation should express already-made decisions. Durable design enables fresh-session recovery. '30 seconds' is asserted on the slide, not experimentally demonstrated here.

Transcript 32:42-34:39: repeatedly says 'hopefully'; mentions a thought experiment of weaker models implementing a sufficiently specific doc but explicitly recommends using better models. Discusses quota interruption, moving to another tool, and resuming partial code from the design doc. Calls this anecdotal at about34:33. Preserve this qualification rather than promising effortless universal portability.

<a id="page-32"></a>

## Page 32 — Tear Your Code to Shreds

Badge `STEP 2 · MEAN CODE REVIEW`.
Prompt: `"I have a strong intuition that this code is of poor quality. Please tear it to shreds and tell me all the ways it sucks."`
Attribution: `Yes, that's Rensin's actual prompt.`
Car-example band: `"Depreciation calculator has no bounds checking for negative mileage. Pricing scraper uses == on floating-point currency."`

Relationship: this is post-implementation review of actual code, distinct from pre-code hostile design critique. Spoken passage34:46-35:31 describes another Goldfish, with the document, reviewing code critically. The harsh phrasing concerns work quality, not treatment of people. The examples illustrate bounds and numerical-comparison defects; do not turn them into universal domain validation claims.

<a id="page-33"></a>

## Page 33 — Document What You Built

Badge `STEP 3 · CLEANUP`. Three vertically stacked numbered cards:
1. `Create a README.md`: Have the Elephant create or modify a `README.md` in the same directory as the code; this accelerates future feature development.
2. `Capture Design Insights`: README should contain insights from the design document, or commit the design document itself, along with lessons learned from implementation.
3. `The New "Required" Source Code`: Every PR/commit should now include `Implementation (.cc / .py / .go) · Interfaces / Types · Tests · README.md`.

Relationship: implementation lessons and design intent become durable, code-adjacent context for later sessions. The example file extensions are examples, not an exclusive supported language list. 'Required' is lecturer recommendation, not a claim that every repository enforces a gate.

Transcript35:56-37:18 adds creating a Design Documents directory, keeping vetted READMEs, and preserving design documents as Markdown. It emphasizes human vetting and low documentation cost; 'almost free' is rhetoric, not a literal zero-cost guarantee.

<a id="page-34"></a>

## Page 34 — What You Should Have Now

Badge `PHASE 4 COMPLETE`.
Single checklist card:
- `Working, reviewed code that passed a mean code review`
- `README.md forming a durable knowledge base for future sessions`
- `Any new AI session can pick up where you left off — in 30 seconds`

Transcript37:24-37:48 discusses reviewed code and README/design documents giving durable knowledge; spoken wording says a new AI should learn the codebase 'way quicker than before'. The slide's30-second statement is not a measured result established by the transcript. No claim here that review substitutes for running tests.

<a id="page-35"></a>

## Page 35 — Peanuts and Hay in Practice (full slide)

Badge `EPILOGUE · SCALE`. Subtitle `Bootstrap your own project for EGM`.
Definition: `Scale EGM by separating your codebase into high-level structure (Hay) and modular, self-contained feature directories (Peanuts).`
Italic explanatory line: `How do you feed an Elephant codebase? Peanuts = modular feature directories. Hay = the high-level architectural scaffold.`
Three vertical cards:
1. `Step 1: Generate`: `"Please look at the car-finder/ directory and create a README.md that explains what all the source code in this directory is doing."`
2. `Step 2: Correct`: AI output `"This module implements a motorcycle pricing scraper with core specs"`; the motorcycle-pricing-scraper phrase is struck through. Human: `"This is a car, not a motorcycle."` Followed by `~50% of AI-generated READMEs need correction.`
3. `Step 3: Roll Up`: directory tree:
   - `car-finder-project/`
   - `scraper/ README.md` checked
   - `search_filter/ README.md` checked
   - `preferences/ README.md` checked
   - parent `README.md ← AI reads child READMEs + its own source code → writes its own README.md`

Relationship: generate and human-correct leaf documentation first, then roll verified information up to the architecture level. Parent consumes children’s READMEs and its own source, rather than indiscriminately rereading every descendant source file. These are structure/knowledge bootstrapping steps, not independent Goldfish tests.

Transcript37:54-39:43 matches. It calls the approximately50% statistic a brief, now potentially outdated study, says significant correction, and concedes models may have improved or worsened. It recommends distributing review across a team rather than expecting one person to check a huge codebase alone.

<a id="page-36"></a>

## Page 36 — Peanuts and Hay enlargement

Same slide as p35, zoomed. Title top is partially cut off, all three substantive cards remain visible. The directory tree and parent `child READMEs + its own source code` wording are clearer here. Recording caption at bottom reads approximately: `Maybe it's gotten even worse. We haven't updated it about 50% of all AI generated Readme.` This is an overlaid auto-caption fragment, not a fourth slide instruction. It supports associating this screenshot with transcript around38:36, but cannot alone establish exact frame time or repair the grammar.

Important adjacent Q&A39:56-41:53: if an existing project does not fit this directory pattern, speaker does not prescribe unconditional repository reorganization. Minimum suggestion is a centralized location for design docs organized by project, independent of code; matching unusual structures remains an open question. A faithful plugin should not silently impose destructive architecture reorganization based on this slide.

<a id="page-37"></a>

## Page 37 — Takeaways & Next Steps, left-card close-up

Overall title cropped, showing `Takeaways & ...`. Left card `Key Takeaways` (brain icon), four bullets fully visible:
- `Judgment is the Job`: human software-engineering role has changed; judgment is now the primary role enacted on the SWE pipeline. Parenthetical visible internal-style reference: `(go/judgement-is-the-job)`.
- `Comprehension > Speed`: `AI writes code instantly. EGM ensures you actually understand what was built.`
- `Intent Over Binary`: `Design documents are the only durable artifacts of human engineering intent.`
- `Durable Context`: `Modular structures and READMEs prevent future session context drift.`

Right Action Items card is cropped; its content should be taken from p38, not guessed here. The `go/` reference is visible text, not a verified publicly accessible URL. The 'only durable artifacts' and 'ensures' language is lecture framing, not proof of a universal theorem.

Transcript41:53-43:19 strongly matches these bullets. ASR has an apparent 'Arab world' anomaly near42:30, but the slide cannot determine exact spoken words. 'Intent Over Binary' is visually verified (and mirrored near42:55).

<a id="page-38"></a>

## Page 38 — Takeaways & Next Steps, right-card close-up

Title and left card partially cropped. Right `Action Items` card (rocket icon), all bullets visible:
- `Antigravity Swarms`: `Use Google Antigravity (e.g. /boost or multi-agent workflows) to automate reviews.`
- `Pick a Peanut`: `Start small. Pick a tiny, modular subcomponent for your first EGM run.`
- `Critique First`: `Paste your next implementation plan into a fresh AI and say: "Tear this apart."`

Transcript43:19-44:30: explicitly says translate this to your development environment. Tool names/commands are lecture examples, not requirements that all platforms support them. No live tool availability was checked in this review.

<a id="page-39"></a>

## Page 39 — The Complete Picture

Badge `SUMMARY`.
Subtitle: `Phase 2 & Phase 3 form an iterative consensus loop before code is generated.`
Four horizontal cards:
1. Elephant icon, `Phase 1`: `Context · No-Code · Challenge · Propose`
2. Memo icon, `Phase 2`: `Problem · Plan · Alternatives · Files`
3. Goldfish icon, `Phase 3`: `Comprehend · Critique · Ready? · Iterate`
4. Gear icon, `Phase 4`: `Code · Mean Review · Ship` plus green check.

Relationships: ordering and the explicit2↔3 loop are textual; there are no visible connecting arrows. Do not invent a diagram arrow from the checkmark. 'Ship' is a summary outcome, not authorization to push, deploy, publish, or waive existing gates.

Transcript44:34-44:45 introduces summary, followed by Q&A44:51-47:44. Critical nuance: when implementation reveals an unforeseeable issue, update the design; if an ambiguity should have been caught, consider returning to phase2 and scrapping/restarting implementation. Speaker calls the method a guideline and emphasizes judgment about deviation. This qualifies any rigid reading of 'follow the plan exactly' on p31.

<a id="page-40"></a>

## Page 40 — From Orchestrator to Supervisor

Badge `SWARMS · THE SHIFT`. Four cards in2×2 layout:
1. `Automating EGM Toil`: planning, drafting alternatives, validation and critique can be automated, removing mechanical copy-paste work.
2. `Strategic Sanity Checks`: developer supervises instead of manually running every step, providing checks at key workflow gates.
3. `Focus on Intent`: offload execution to agents to focus cognitive effort on design, requirements, architectural intent.
4. `The New Workflow`: swarms propose solutions, alternatives and test plans; human reviews, refines and approves; implementation becomes transcription.

Bottom `DEVELOPER COGNITIVE BUDGET SHIFT` band:
- `Traditional: 10% Design · 70% Coding · 20% Debugging`
- `Single AI Agent: 20% Prompting · 30% Review · 50% Debugging Slop`
- `EGM Swarm: 70% Architectural Design · 30% Verification*`
- Footnote `*At least we hope!`

This is an explicitly aspirational comparison. No sample sizes, study, axes or measurement method appear. Preserve footnote if retaining percentages, or omit percentages from operational instructions rather than laundering them into empirical evidence.

Transcript47:50-48:26 loosely matches shift/automation topic; interrupted by question and brief discussion. Do not assign every card an exact spoken counterpart.

<a id="page-41"></a>

## Page 41 — Agentic Swarms in Action

Badge `SWARMS · ARCHITECTURE`; bee icon. Four cards in2×2 layout:
1. `Specialized Roles`: replace one generalist with coordinated specialized agents `(PM, Architect, Implementer, Hostile Critic)`.
2. `Elephant Orchestrator`: main Elephant session is central coordinator, maintains long-term state, routes tasks.
3. `Workspace Isolation`: each subagent uses an isolated workspace or branch sandbox to prevent concurrent state collisions and dirty-diff contamination.
4. `Antigravity: Swarms in UI`: trigger specialized teams with Google Antigravity slash commands, examples `/boost`, `/teamwork-preview`.

Relationship: Elephant orchestrates; specialists execute bounded roles; workspace isolation addresses state collision, which is separate from Goldfish conversational independence. Merely naming an agent Goldfish does not prove either isolation property. Platform-specific commands remain examples.

Transcript48:31-48:44 directly corresponds. ASR 'Genetic swarms in action' is contradicted by visibly exact `Agentic Swarms in Action`; correction of this heading is supported by slide evidence.

<a id="page-42"></a>

## Page 42 — Scaling Quality: Parallel Goldfish

Badge `SWARMS · QUALITY`. Four cards:
1. `Modularize the Process`: break complex tasks into smaller subcomponents and run EGM recursively on each.
2. `Specialized Ensemble`: specialized Goldfish auditors `(Security, Performance, Contract boundaries)` report into a `structured defect ledger`.
3. `Gaps Found Early`: more parallel critiques expose edge cases, logical flaws, contradictions `*before*` code is written (asterisks visibly literal).
4. `Better Final Results`: a heavily stress-tested design leads to clean, robust, correct implementation on first try.

Important: structured defect ledger is explicit slide content, not an added implementation invention. No ledger schema, severity taxonomy, IDs or retry counts are specified on this page; any such additions require labeling as plugin adaptations. 'First try' is benefit framing, not guarantee. The transcript jumps quickly from specialized swarms to warning; no clear, unique spoken passage confirms all four bullets. Map only to broad48:31-48:50 neighborhood with low specificity, not invented exact times.

<a id="page-43"></a>

## Page 43 — The GIGO Magnifier

Badge `SWARMS · CRUCIAL WARNING`; warning icon. Four cards:
1. `Garbage In, Swarm Out`: automation magnifies mistakes; poor initial design lets swarm rapidly create a massive pile of garbage.
2. `Design is Still King`: clear problem statement, technical plan, alternatives are `*more*` critical as AI scales execution.
3. `Striking the Balance`: AI provides execution scale; human judgment provides correctness; remain actively involved in steering.
4. `Review the Decisions`: `Never let the swarm proceed past a major design or validation gate without your active review and sign-off.`

Bottom warning band: `A single agent creates localized bugs; an unsupervised swarm creates architectural catastrophes at scale.`

Relationship: this warning directly constrains the automation optimism of pp40-42. Human sign-off is explicitly part of the lecture model. It should not be replaced by agent self-approval without identifying that as a change. Human judgment is asserted as essential, not itself infallible.

Transcript48:50-49:30 maps clearly, including garbage-in/garbage-out and unsupervised catastrophes. ASR's 'ego magnifier' can be corrected to the exact slide title `GIGO Magnifier` with source evidence; 'authentic workflow' remains an audio uncertainty rather than a slide-exact phrase.

<a id="page-44"></a>

## Page 44 — When NOT to Use EGM

Badge `EPILOGUE · SCOPE`. Two cards:

Left green `Skip EGM — Just Do It`:
`Small, well-understood tasks:`
- `50-line bug fixes`
- `Config changes`
- `Simple refactors`
- `Boilerplate additions`
`If the entire mental model fits comfortably in your head, skip EGM — it's overkill.`

Right orange `Vibe Code First, Then EGM`:
`Vibe coding is one of the best ways to learn. Building something — rather than just reading — teaches you the most about the problem space.`
`Vibe code to explore → discover the hard edges → use EGM to build the real thing.`
`Fantastic for prototyping. Not for production. But still a crucial step.`

Relationship: size and understanding, not a hard50-line automatic exemption, guide scope. Exploration is an information-gathering precursor; production work still needs deliberate design. Skipping this method never means skipping security/permission/testing requirements.

Transcript49:37-50:33 directly supports this. ASR 'EPM' in the introduction is corrected by the visible title EGM; repeated 'five code' corresponds thematically to visibly written vibe coding but should be marked as slide-supported ASR repair, not audio verification.

<a id="page-45"></a>

## Page 45 — Right-Size Your EGM Project

Badge `EPILOGUE · SCALE`.
Left coral card `Too Ambitious = Ineffective`:
If project is too large, the design becomes unwieldy and Goldfish cannot validate effectively. A massive monolithic doc recreates the ambiguity EGM is meant to solve.
Middle orange card `Decompose & Conquer`:
Break large projects into smaller subcomponents; run EGM separately for each. Each gets its own design doc, Goldfish validation, and implementation cycle.
Right diagram: a complete sailboat labeled `Too Big` points right to disassembled, separately framed components. Visible pieces include sail, mast, hull, rudder-like component, and engine-like component; a gray sail-shaped component/frame is partly overlapping at upper left. Do not interpret the decorative shapes as a specific software architecture or invent component labels not present. Caption: `Decompose complex architectures into discrete, verifiable subassemblies.`
Bottom large maxim: `Think feature-sized, not project-sized.`

Transcript50:38-50:53 directly matches decomposition and context-window limitations. No mandated module size or token budget is given.

<a id="page-46"></a>

## Page 46 — Closing slide

Elephant and goldfish icons above:
`Feed the Elephant.`
`Test it against the Goldfish.`
`Come for the speed. Stay for the comprehension.`
Car badge `Your car is ready.`
Two bottom cards:
- `Further Reading`: underlined `Dave Rensin's Medium Article` (actual link target not visible in image; do not invent one).
- `Contact`: `@briansuchy`.
Bottom `Questions?`

Transcript50:53-51:09 matches closing and transition into questions. The car badge closes the running example, not evidence of a real shipped application. Contact text is visually legible; this review does not resolve a platform or validate an account.

## Uncertainty and source limitations checklist

- All23 main page images were visually opened and inspected. Main instructional text was readable at rendered size; partially cropped neighbors are explicitly noted rather than invented.
- No OCR-only content or invisible hyperlink destinations were used.
- Timestamp matches are transcript topic matches, not screenshot metadata. Duplicate zooms cannot be given independent exact times.
- p42 has no uniquely matching full narration in the reviewed transcript excerpt; its content remains slide-supported.
- The README50% finding,30-second recovery claim, and cognitive-budget percentages require the qualifications above.
- Tool examples (`/boost`, `/teamwork-preview`, Antigravity) reflect what the lecture says. They were not live-tested and are not prerequisites for a platform-neutral implementation.
- Source guidance does not grant external writes, deployments, production access, account authorization, or permission expansion. These pages were analyzed only; no plugin or repository was modified by this reviewer.


