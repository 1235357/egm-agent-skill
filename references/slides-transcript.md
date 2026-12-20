# EGM screenshot transcription, pages 01–23

## Scope and notation
This is a visual transcription of the 23 original JPEG screenshots, inspected individually with `view_image`. It is not an audio transcript and does not establish adoption of the whole lecture. English wording is retained; line wraps are normalized. `[clipped]` means the screenshot boundary cuts text off. Final letters at a crop boundary may be partial; fragments do not certify hidden letters. Editorial visual descriptions are separated from source text. The thumbnails of the lecture room repeat the projected slide at much lower resolution; their tiny projected text is not independently legible and is not reconstructed. On every page, visible recording overlay text is **Brian Suchy**, **Northwestern**, and **Powered by Zoom**. Every page has a lecture-room inset at upper right. A fullscreen icon is visible on most pages, but not pages 03–05; these are recording UI, not a lecture diagram. No audio is available in these JPEGs.

<!-- page-01 -->
## Page 01
### Source text
GOOGLE DEEPMIND

Software Engineering with AI

The Elephant-Goldfish Model

Brian Suchy
briansuchy@google.com

Based on "Elephants, Goldfish and the New Golden Age of Software Engineering" by Dave Rensin

### Editorial visual description
Dark title slide. Left illustration: an elephant wearing glasses at a desk, a goldfish in a bowl beside it, paper and desk objects. Google DeepMind blue/green swirl logo above title. Title uses white-to-orange coloring. No diagram arrows or formulas.

<!-- page-02 -->
## Page 02
### Source text
TL;DR
The Core Thesis

THE PROTOCOL
1. Critique First
Hand your design documents and plans to a fresh, stateless AI session (the "Goldfish") to critique before writing code.
Eliminates blind spots early.

THE SHORTCUT
2. Google Antigravity
Google Antigravity (via multi-agent swarms like /boost ) automates this planning and critique workflow for you!
Open sourcing an Elephant-Goldfish plugin in the coming weeks!
Built into Google Antigravity.

THE ROI
3. Plan More, Slop Less
INPUT
Better Design
PROCESS
Less Slop
OUTCOME
Less Overall Time & Better Quality
Spend 30m planning, save 3h debugging.

### Editorial visual description
Three side-by-side cards: protocol (fish icon), shortcut (lightning icon), ROI (target icon). Within ROI, downward arrows connect INPUT / Better Design → PROCESS / Less Slop → OUTCOME / Less Overall Time & Better Quality. Small globe-like icon precedes the open-sourcing line. The slide presents product and timing claims; this transcription does not verify them as current facts.

<!-- page-03 -->
## Page 03
### Source text
THE PROMISE
AI Coding Feels Like Magic ✨
A PhD thesis that took a researcher 2 years to build...
I re-implemented all of their work in 2 weeks.
What used to take years now takes weeks.

### Editorial visual description
Centered statement. “2 years” and the entire re-implementation sentence are orange. Sparkles accompany title. No graph or numerical evidence is shown.

<!-- page-04 -->
## Page 04
### Source text
THE REALITY
You May Be Inadvertently
Mass-Producing Mistakes
If bad code rate > productive code rate
→ your project will collapse under slop.
— Dave Rensin

### Editorial visual description
The comparison uses a literal greater-than sign; the right arrow introduces its stated consequence. “Mass-Producing Mistakes,” “bad code rate,” and “collapse” are coral; “productive code rate” is orange. No measured axes or plotted data.

<!-- page-05 -->
## Page 05
### Source text
THE PROBLEM
Where Did the Thinking Go?

🧠 Human Writes Code
Every line reflects judgment — naming, edge cases, architecture choices.

🤖 AI Writes Code
Decisions are hallucinated. Nobody decided it should be that way.

### Editorial visual description
Two horizontally adjacent cards contrast human and AI coding. Brain icon on left, robot icon on right; “judgment” and “decided” italicized, “hallucinated” coral. No connector arrows.

<!-- page-06 -->
## Page 06
### Source text
THE CATALYST
Three Aha! Moments
1. Context Drift & Amnesia
2. The Cliff
3. The Ratio
[Press Space or Right Arrow to Reveal Pain Points]

### Editorial visual description
Three cards, left to right, with repeat-arrows icon, running-person icon, and triangular-ruler icon. This is an unrevealed state: no body paragraphs are visible in the cards. The navigation hint is slide content, not an instruction to this transcription process.

<!-- page-07 -->
## Page 07
### Source text
[clipped title] Three Aha[clipped]
1. Context Drift & Amnesia
As sessions run long, context windows saturate and hallucinated state accumulates. The AI quietly loses track of earlier constraints.
The Pain: Re-bootstrapping without docs leads to hours of pain trying to rebuild lost context.

2. The Cliff
AI eagerly sprints off cliffs witho[clipped]
guardrails. It will silently ignore e[clipped]
keep going as long as it can.
The Pain: Typically, it just silently[clipped]
on (leaving bugs you won't find u[clipped]
later).

### Editorial visual description
Zoomed into first card and left part of second; heading is cropped at top and right. Repeated-arrows and runner icons. First card is fully legible; second card's right edge is outside screenshot. Complete second-card wording is separately visible on page 08; the clipped lines above are not silently expanded here.

<!-- page-08 -->
## Page 08
### Source text
[vertically clipped title] Three Aha! Moments

[left neighboring card fragments]
[clipped]esia
[clipped]text windows
[clipped]state
[clipped]ly loses track of
[clipped]g without docs
[clipped]ng to rebuild lost

2. The Cliff
AI eagerly sprints off cliffs without guardrails. It will silently ignore errors and keep going as long as it can.
The Pain: Typically, it just silently moves on (leaving bugs you won't find until much later).

[right neighboring card]
3. The Ratio
AI generates thous[clipped]
source files. There[clipped]
comments, but yo[clipped]
head around it.
The Pain: There is[clipped]
help you comprehe[clipped]
sizeof(docs)

### Editorial visual description
Zoom centered on The Cliff; runner above title. Partial context-drift panel at left and ratio panel with ruler at right. No arrows between cards. “silently moves on” coral. Ratio formula is only partly within frame; page 09 supplies its full visible expression independently.

<!-- page-09 -->
## Page 09
### Source text
[clipped title] ! Moments

[left neighboring card fragments]
[clipped]cliffs without
[clipped]tly ignore errors and
[clipped]it can.
[clipped]just silently moves
[clipped]won't find until much

3. The Ratio
AI generates thousands of lines in single source files. There may be some comments, but you cannot wrap your head around it.
The Pain: There is no documentation to help you comprehend it. sizeof(code) >> sizeof(docs)

### Editorial visual description
Zoom centered on ratio card with triangular ruler icon. Formula appears in monospace with dark background, wrapped across two lines after `>>`. It uses two greater-than characters, not a rendered mathematical ratio. Left card and top heading are cropped.

<!-- page-10 -->
## Page 10
### Source text
EXAMPLE
Let's Buy a Car 🚗
"Find me a good car. Here's what I want:
• Red
• Fast
• Best value for my dollar
Go produce the world's most comprehensive report."
[Press Space or Right Arrow to Analyze Ambiguity]

### Editorial visual description
Single black monospaced prompt box with an orange left border. Red car icon beside title. No ambiguity-analysis cards yet visible.

<!-- page-11 -->
## Page 11
### Source text
EXAMPLE
Let's Buy a Car 🚗
"Find me a good car. Here's what I want:
• Red
• Fast
• Best value for my dollar
Go produce the world's most comprehensive report."
[Press Space or Right Arrow to Analyze Ambiguity]

"good"
No metric. Is it new? Used? Low miles? High reliability ranking?

"Red"
Ambiguous hue. Bright vs. dull vs. deep/rich red.

"Fast"
Unclear parameter. 0-60 acceleration? Top speed? Cornering/handling?

"Best Value"
Unresolved tradeoff. Cheap purchase price? Fuel economy? Longevity?

20 min later: Impressive report, but ultimately this is just a toy result.

### Editorial visual description
Same prompt as page 10, now with coral wavy underlines under “good,” “Red,” “Fast,” and “Best value for my dollar.” Four dashed coral boxes below explain corresponding ambiguities left to right; no drawn arrows. “toy result” is coral and underlined.

<!-- page-12 -->
## Page 12
### Source text
Design is the New Code.*
The Elephant-Goldfish Model
When AI writes the code, the design document is the only artifact that matters.
🧠
AI recommended plans are not typically right and easily get lost in the weeds.
Your judgment, intuition, and experience are the real value in this partnership.
*Except for minor bug fixes, config changes, or quick vibe-coding sessions!

### Editorial visual description
Large gradient title above subtitle. Brain icon heads a bordered box containing the two judgment statements. “not typically right” coral; “Your judgment, intuition, and experience” bold. Asterisk links title to exception footnote. The wording is a lecture claim, not a universal guarantee.

<!-- page-13 -->
## Page 13
### Source text
THE FRAMEWORK
The Elephant-Goldfish Model

The Elephant
"An elephant never forgets."
Context-rich AI session
→ the Design Document

The Goldfish
"3-second memory."
Fresh AI, zero context
→ validates the doc alone

Feed the Elephant. Test it against the Goldfish.

### Editorial visual description
Two side-by-side bordered cards, elephant icon on left and goldfish image on right. Each card has an internal textual right arrow; there is no connecting arrow between cards. Goldfish card border and bottom instruction orange.

<!-- page-14 -->
## Page 14
### Source text
OVERVIEW
The EGM Process
Phase 1
Grow the Elephant
Phase 2
Design with Elephant
LOOP
Phase 3
Goldfish Protocol
Phase 4
Implement!

### Editorial visual description
Four horizontally ordered cards with elephant, writing-paper/pencil, goldfish, and gear icons. Explicit relations: Phase 1 → Phase 2; Phase 2 ⇄ Phase 3, with “LOOP” beneath the pair of opposing arrows; Phase 3 → Phase 4. Phase 2 is slightly taller than adjacent cards.

<!-- page-15 -->
## Page 15
### Source text
PHASE 1 · SETUP
Preparing the Ground

STEP 1 · REPOSITORY GROUNDING
Teach the AI Your World
"Point the agent to existing package boundaries, schemas, and READMEs. Demand a summary back to catch false assumptions early."
• Wrong on minute 1 → terrible code on minute 10.
🚗 Car Finder: Survey segment classifications, dealer networks, price indexes.

STEP 2 · NO-CODE RULE
Resist the Urge: No Coding
"We are NOT going to create code. We are going to have a design discussion. Challenge my assumptions."
🚗 AI: "Define 'good' car. For whom? Used or new? Focus on performance or reliability?"

### Editorial visual description
Two side-by-side cards; quote panels have orange left borders. “terrible code” coral, car example labels orange. Arrow appears only in the “Wrong on minute 1” consequence sentence. No flow arrow between steps.

<!-- page-16 -->
## Page 16
### Source text
Preparing the Ground

[left neighboring panel fragments]
[clipped]DING
[clipped]ing package
[clipped]READMEs.
[clipped]catch false
[clipped]ode on minute 10.
[clipped]assifications, dealer networks,

STEP 2 · NO-CODE RULE
Resist the Urge: No Coding
"We are NOT going to create code. We are going to have a design discussion. Challenge my assumptions."
🚗 AI: "Define 'good' car. For whom? Used or new? Focus on performance or reliability?"

### Editorial visual description
Zoomed view emphasizing Step 2. Setup badge is above the crop; only its lower green border is visible. Step 1 is cut off at left. Page 15 independently contains the complete two-card text.

<!-- page-17 -->
## Page 17
### Source text
PHASE 1 SETUP · PROPOSAL
Challenge Your AI & Propose

STEP 3 · SYCOPHANT CHALLENGE
Challenge Your AI (Avoid Yes-Men)
❌ Useless
"Great idea! A red sports car is an excellent choice!"
✅ Helpful
"It seems ideal, but tell me why sports car. Please elaborate."
Pro-tip: Force the AI to substantiate its agreement: "Why do you think that?"

STEP 4 · FIRST PROPOSAL
Prose, Not Python
"Give me a first draft proposal. I want prose, not code. Block diagrams are fine."
🚗 AI proposes: Modules: SearchFilter, PricingScraper, UserPreferences.
You: "Add mileage-depreciation estimation."

### Editorial visual description
Two large cards. Step 3 contains smaller coral Useless and green Helpful boxes side-by-side; cross and check icons mark the comparison. Step 4 quote panel has orange left border. No diagram arrows; the proposed module names are text, not a drawn architecture.

<!-- page-18 -->
## Page 18
### Source text
PHASE 1 SETUP · PROPOSAL
Challenge Your AI & Propose

[left neighboring panel]
[clipped] SYCOPHANT CHALLENGE
[clipped]e Your AI (Avoid Yes-Men)
❌ Useless
[clipped]a! A red sports car is an
[clipped]cellent choice!"
✅ Helpful
"It seems ideal, but tell me why sports car. Please elaborate."
[clipped]rce the AI to substantiate its agreement: "Why do you
[clipped]"

STEP 4 · FIRST PROPOSAL
Prose, Not Python
"Give me a first draft proposal. I want prose, not code. Block diagrams are fine."
🚗 AI proposes: Modules: SearchFilter, PricingScraper, UserPreferences.
You: "Add mileage-depreciation estimation."

### Editorial visual description
Zoom view of page 17 emphasizing complete Step 4; left edge clips portions of Step 3 but retains its full Helpful box. No additional source claims beyond page 17.

<!-- page-19 -->
## Page 19
### Source text
PHASE 2 · THE DOCUMENT
The EGM Design Document

1. The Problem
Plain English, 3-5 sentences. What are you solving and why does it matter?
Why needed: Forces you to articulate the actual problem. Without this, AI will confidently solve the wrong problem.

2. Technical Plan
Components, interfaces, data flow. Jargon-light. How does it all fit together?
Why needed: Gives the AI a map of the solution. Without a plan, the AI will invent its own architecture — and it won't match yours.

3. Alternatives
What did you rule out, and why? Document roads not taken.
Why needed: Prevents AI from "helpfully" re-inventing rejected approaches. If it's not documented, the AI will try it again.

4. Implementation
Every file enumerated. What goes where and why. This is the blueprint.
Why needed: This is what turns implementation into transcription. No guessing allowed — the AI just follows the map.

### Editorial visual description
Four cards in one row, with body text above a horizontal separator and “Why needed” justification below. Left accents: pale gray for first two, pale gold for Alternatives, orange for Implementation. “wrong problem,” “won't match yours,” and “will” in Alternatives are coral emphasis. No arrows between cards.

<!-- page-20 -->
## Page 20
### Source text
[clipped title] The EGM D[clipped]
1. The Problem
Plain English, 3-5 sentences. What are you solving and why does it matter?
Why needed: Forces you to articulate the actual problem. Without this, AI will confidently solve the wrong problem.

2. Technical Plan
Components, interfaces, data flow. Jargon-light. How does it all fit together?
Why needed: Gives the AI a map of the solution. Without a plan, the AI will invent its own architecture — and it won't match yours.

### Editorial visual description
Zoom emphasizing first two cards of page 19. Only a narrow border of the third card appears on right, with no legible text. Top heading is clipped by image boundaries and recording inset.

<!-- page-21 -->
## Page 21
### Source text
[clipped title] The EGM Design Do[clipped]

[left neighboring panel fragments]
[clipped]sentences. What
[clipped]nd why does it
[clipped]ces you to articulate
[clipped]. Without this, AI
[clipped]lve the wrong

2. Technical Plan
Components, interfaces, data flow. Jargon-light. How does it all fit together?
Why needed: Gives the AI a map of the solution. Without a plan, the AI will invent its own architecture — and it won't match yours.

[right neighboring panel]
3. Alternatives
What did you rule out, and [clipped]
Document roads not taken.
Why needed: Prevents AI fr[clipped]
"helpfully" re-inventing reje[clipped]
approaches. If it's not docu[clipped]
the AI will try it again.

### Editorial visual description
Zoom centered on Technical Plan; both neighboring cards cropped. Full wording of cropped neighbors is transcribed separately from page 19, not guessed into this page.

<!-- page-22 -->
## Page 22
### Source text
[clipped title] GM Design Document

[left neighboring panel fragments]
[clipped]Plan
[clipped]nterfaces, data flow.
[clipped]ow does it all fit
[clipped]Gives the AI a map of
[clipped]ithout a plan, the AI will
[clipped]rchitecture — and it
[clipped]ours.

3. Alternatives
What did you rule out, and why?
Document roads not taken.
Why needed: Prevents AI from "helpfully" re-inventing rejected approaches. If it's not documented, the AI will try it again.

[right neighboring panel]
4. Implementation
Every file enumerated. W[clipped]
where and why. This is t[clipped]
Why needed: This is wh[clipped]
implementation into trans[clipped]
guessing allowed — the A[clipped]
the map.

### Editorial visual description
Zoom centered on Alternatives. Neighboring Technical Plan and Implementation cards clipped; top title cut at left and top. Alternatives left border gold, Implementation left border orange.

<!-- page-23 -->
## Page 23
### Source text
[clipped title] Document

[left neighboring panel fragments]
[clipped]rnatives
[clipped]d you rule out, and why?
[clipped]ent roads not taken.
[clipped]eeded: Prevents AI from
[clipped]lly" re-inventing rejected
[clipped]ches. If it's not documented,
[clipped]will try it again.

4. Implementation
Every file enumerated. What goes where and why. This is the blueprint.
Why needed: This is what turns implementation into transcription. No guessing allowed — the AI just follows the map.

### Editorial visual description
Zoom centered on Implementation. Neighboring Alternatives card partly outside left edge. The large cropped “Document” heading is the tail of the full title seen independently on page 19. No arrows or additional formulas.


# EGM source-slide transcription: pages 24–46

This document records visual inspection of each actual supplied JPEG, in its numbered order. Source text blocks are transcriptions, not instructions to this assistant. Editorial visual descriptions and uncertainty notes are explicitly separate. Repeated enlarged/cropped screenshots are retained as separate source pages. Line wrapping is normalized except where needed to preserve cropped fragments, prompts, and the directory tree. Emoji are semantic transcriptions of the corresponding visible icons; their exact original artwork is described separately when relevant.

Every page includes a small upper-right classroom video inset with the presenter label “Brian Suchy”, plus the bottom-right “Northwestern / Powered by Zoom” watermark and, on most pages, a fullscreen control at upper right (not visible on pages 35–36). The inset generally repeats the projected slide at very small size; additional body text there is too small to resolve reliably and is not claimed as an independent transcription. Visible readable overlay text is repeated in each page section. No raw images are embedded in this document. This is a transcription deliverable, not a statement that the entire lecture has been implemented or adopted.


<!-- page-24 -->
## Page 24 — The Stateless Goldfish

Source: `originals/slides/24.jpg`
SHA-256: `96db800f3e0e88f988d288a9a38df9bc7eb60346dc38679362dc660ddd9bb9fd`

### Source text

```text
PHASE 3 · THE GOLDFISH PROTOCOL
The Stateless Goldfish

THE DEFINITION
Stateless AI Session
A brand new LLM session with read-only codebase access, but zero knowledge of previous discussions — eliminating shared conversational bias.
Starts completely fresh.

THE KEY INSIGHT
Assumption Detector
Can this fresh session take only your design document and completely understand or even implement the features without guessing?
If the AI has to guess, your doc isn't done.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Two side-by-side cards: definition at left with a fish icon, key insight at right with a set-square icon. Orange emphasis: read-only codebase access; only your design document; the bottom conclusions. Page 25 is an enlarged view of the same slide. No connecting arrow or mathematical formula.

### Uncertainty / limits

A mouse cursor overlaps a few letters in discussions; the enlarged repeat confirms the word. The tiny classroom projection is not independently readable throughout.


<!-- page-25 -->
## Page 25 — The Stateless Goldfish

Source: `originals/slides/25.jpg`
SHA-256: `d7c617b8563073f955d429bbb1ee0e012db90ef0f9fbfbce8eec61f54b9ca907`

### Source text

```text
PHASE 3 · THE GOLDFISH PROTOCOL
The Stateless Goldfish

THE DEFINITION
Stateless AI Session
A brand new LLM session with read-only codebase access, but zero knowledge of previous discussions — eliminating shared conversational bias.
Starts completely fresh.

THE KEY INSIGHT
Assumption Detector
Can this fresh session take only your design document and completely understand or even implement the features without guessing?
If the AI has to guess, your doc isn't done.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Two side-by-side cards: definition at left with a fish icon, key insight at right with a set-square icon. Orange emphasis: read-only codebase access; only your design document; the bottom conclusions. Page 25 is an enlarged view of the same slide. No connecting arrow or mathematical formula.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-26 -->
## Page 26 — The Three Goldfish Tests

Source: `originals/slides/26.jpg`
SHA-256: `0621bc90c43666a474f2e74ae2fe78fbe31de5372d5f0662306dc6196512c4dc`

### Source text

```text
THE PROTOCOL
The Three Goldfish Tests

TEST 1 · COMPREHENSION
Can a Fresh AI Understand It?
Re-evaluate: "Read this doc. Tell me what it's trying to accomplish. Be as detailed as possible and do not guess intention."
🚗 Example: "I understand SearchFilter & Scraper, but how does UserPreferences connect?" → Gap found!

TEST 2 · HOSTILE CRITIC
Tear It Apart
🐠 "You are an expert reviewer. Audit this doc for failure modes, concurrency/race conditions, and unhandled edge cases."
🚗 Example finds:
• Depreciation calculation ignores tax laws
• Mileage scaling is linear (should be exponential)

TEST 3 · READINESS
Implementation Readiness Audit
🐠 "Readiness Audit: Given only this design doc, enumerate every interface, dependency, and type signature needed. Flag any gaps where you would have to make an arbitrary guess."
If the Goldfish has to guess, your doc isn't done.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Three cards read left to right, numbered tests 1–3. The first example points right (→) to green Gap found!; the third conclusion emphasizes guess in salmon. Fish icons identify prompts and car icons identify examples. No further connectors or formulas.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-27 -->
## Page 27 — The Three Goldfish Tests — comprehension zoom

Source: `originals/slides/27.jpg`
SHA-256: `8695fe43a39fc220dfb22c9f27e0bfdf633c8e3d012ac7a6212337f9e09be8e6`

### Source text

```text
[Title visible fragment] The Thr
TEST 1 · COMPREHENSION
Can a Fresh AI Understand It?
Re-evaluate: "Read this doc. Tell me what it's trying to accomplish. Be as detailed as possible and do not guess intention."
🚗 Example: "I understand SearchFilter & Scraper, but how does UserPreferences connect?" → Gap found!

[Right neighboring card, visible line fragments]
TEST 2 · HOSTILE CRI
Tear It Apart
🐠 "You are an exp
reviewer. Audit th
failure modes,
concurrency/race c
and unhandled edge
🚗 Example finds:
• Depreciation calculation
• Mileage scaling is linear
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Zoom on the full comprehension card. Right edge cuts the hostile-critic card; title is cropped/covered at top right. The example arrow points from the quoted question to green Gap found! Watermark overlaps the second example bullet of the neighboring card. Do not treat cut-off fragments as full sentences; the complete slide is page 26.

### Uncertainty / limits

Title and neighboring-card lines are cut off; some last characters at the right border are incomplete. Watermark partly obscures the bottom-right bullet. The tiny classroom projection is not independently readable throughout.


<!-- page-28 -->
## Page 28 — The Three Goldfish Tests — hostile-critic zoom

Source: `originals/slides/28.jpg`
SHA-256: `47a4f2a7da268677ce430b55baabe582fe2e528ccdc8ac33fc8b0caab66ee714`

### Source text

```text
[Title visible fragment] The Three Goldfish Tes
TEST 2 · HOSTILE CRITIC
Tear It Apart
🐠 "You are an expert reviewer. Audit this doc for failure modes, concurrency/race conditions, and unhandled edge cases."
🚗 Example finds:
• Depreciation calculation ignores tax laws
• Mileage scaling is linear (should be exponential)

[Left neighboring-card visible fragments]
as
lter & Scraper, but
?" → Gap found!

[Right neighboring-card visible fragments]
TEST 3 · R
Implementa
🐠 "Readin
this desig
every inte
and type s
any gaps w
to make an
[Readiness conclusion, partly obscured] If the Goldfi[remaining letters obscured/cropped]
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Central hostile-critic card is complete. Comprehension card is cropped at the left, readiness card at the right. The isolated as belongs to the clipped comprehension prompt. At bottom right, watermark obscures most of the readiness conclusion. Full readable counterparts are on page 26; no missing text is filled into the source block.

### Uncertainty / limits

Tiny punctuation remnants at far left are not reliably transcribable. Last letters at crop edges may be partial. Readiness conclusion is cropped and overlaid by watermark. The tiny classroom projection is not independently readable throughout.


<!-- page-29 -->
## Page 29 — The Three Goldfish Tests — readiness zoom

Source: `originals/slides/29.jpg`
SHA-256: `ed1b7eb5d2a3e2c3e8baaface025dc58f8810a7e226c0371c4ea1fb4728556b8`

### Source text

```text
[Title visible fragment] ldfish Tests
TEST 3 · READINESS
Implementation Readiness Audit
🐠 "Readiness Audit: Given only this design doc, enumerate every interface, dependency, and type signature needed. Flag any gaps where you would have to make an arbitrary guess."
If the Goldfish has to guess, your doc isn't done.

[Left neighboring-card visible fragments]
for
ons,
."
s tax laws
d be exponential)
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Readiness card is fully visible, with guess emphasized in salmon in the italic conclusion. Title and hostile-critic card are clipped at the left border. The source block preserves only visible fragments of that neighboring card; page 26 contains its complete text.

### Uncertainty / limits

First letter of title fragment and initial letters of neighboring-card fragments are cut by the image boundary. The tiny classroom projection is not independently readable throughout.


<!-- page-30 -->
## Page 30 — Iterate Until Crystal Clear

Source: `originals/slides/30.jpg`
SHA-256: `00b39de3caf0e665d34d97ccdc08c977b426025e0ed9e7fecc599a87a3ebd065`

### Source text

```text
ITERATION
Iterate Until Crystal Clear

🔁 Loop It
Run these Goldfish tests as many times as it takes until your doc passes the exit gate.
Exit Gate Checklist:
• Zero unaddressed blocking defects
• Concrete interface signatures defined
• Verifiable pass/fail criteria enumerated

Ⅱ You Can Stop Anytime
You can stop iterating at any point — but the less ambiguity now means less slop later.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Two boxes: orange-bordered Loop It on left and pale-bordered You Can Stop Anytime on right. Repeat-arrows icon before Loop It; pause icon before the right heading (rendered here as Ⅱ). Orange emphasis marks as many times as it takes, less ambiguity now, and less slop later. No actual connecting arrows or formula.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-31 -->
## Page 31 — Step 1 · Implementation is Transcription

Source: `originals/slides/31.jpg`
SHA-256: `bf5042db7b35f3fac235a91727b17c8f24115913c0a957532b99dad29cc14673`

### Source text

```text
PHASE 4 · IMPLEMENTATION
Step 1 · Implementation is Transcription
"Read this design doc.
Implement the feature as described.
Follow the plan exactly."

Why It Works
Implementation becomes transcription, not invention.

Crash Recovery
New session + doc = 30 seconds to full context.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Prompt centered above two cards: Why It Works left, Crash Recovery right. transcription is italicized; 30 seconds is orange. The equation-like statement is literal slide text, not a measured result independently established by this transcription.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-32 -->
## Page 32 — Tear Your Code to Shreds

Source: `originals/slides/32.jpg`
SHA-256: `0e49f42a3824c0adf1e2a1fc4c0cbafdef5e00509077e1e3112a48ee0608446e`

### Source text

```text
STEP 2 · MEAN CODE REVIEW
Tear Your Code to Shreds
"I have a strong intuition that this code is of poor quality. Please tear it to shreds and tell me all the ways it sucks."
Yes, that's Rensin's actual prompt.
🚗 "Depreciation calculator has no bounds checking for negative mileage. Pricing scraper uses == on floating-point currency."
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Centered prompt with salmon left border; attribution line immediately below; bottom orange-outlined car-example banner. == is code-styled text in the example, not an equation.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-33 -->
## Page 33 — Document What You Built

Source: `originals/slides/33.jpg`
SHA-256: `0a777b69c3be85a0c8f1b7f6d5abd8f34e03401cf4a2a3be1fac111c84b428a0`

### Source text

```text
STEP 3 · CLEANUP
Document What You Built 📄

1. Create a README.md
Have the Elephant create (or modify) a README.md in the same directory as the code. This will accelerate future feature development.

2. Capture Design Insights
The README should contain insights from the design document you made — or commit the design document itself — along with lessons learned from implementation.

3. The New "Required" Source Code
Every PR / commit should now include:
Implementation (.cc / .py / .go) · Interfaces / Types · Tests · README.md
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Three vertically stacked numbered cards; document icon beside title. Orange emphasis marks future feature development, committing the design document itself, and README.md in the final required-components line. No connecting arrows.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-34 -->
## Page 34 — What You Should Have Now

Source: `originals/slides/34.jpg`
SHA-256: `10105c90a56b94393df654c2d8ce8477ff06893df29bc7d68bd1a1852a6daa7e`

### Source text

```text
PHASE 4 COMPLETE
What You Should Have Now
✅ Working, reviewed code that passed a mean code review
✅ README.md forming a durable knowledge base for future sessions
✅ Any new AI session can pick up where you left off — in 30 seconds
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Single wide bordered checklist, three green checked-square icons. Orange emphasis: reviewed code; durable knowledge base; in 30 seconds. The time claim is part of the source slide.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-35 -->
## Page 35 — Peanuts and Hay in Practice

Source: `originals/slides/35.jpg`
SHA-256: `e34337192382c49ecf3e242a3c8214c81c35a3461b694c30b8fd8a73288aac1e`

### Source text

```text
EPILOGUE · SCALE
Peanuts and Hay in Practice
Bootstrap your own project for EGM
Scale EGM by separating your codebase into high-level structure (Hay) and modular, self-contained feature directories (Peanuts).
How do you feed an Elephant codebase? Peanuts = modular feature directories. Hay = the high-level architectural scaffold.

Step 1: Generate
"Please look at the car-finder/ directory and create a README.md that explains what all the source code in this directory is doing."

Step 2: Correct
AI output: "This module implements a motorcycle pricing scraper with core specs"
You: "This is a car, not a motorcycle." ~50% of AI-generated READMEs need correction.

Step 3: Roll Up
car-finder-project/
├─ scraper/ README.md ✅
├─ search_filter/ README.md ✅
├─ preferences/ README.md ✅
└─ README.md ← AI reads child READMEs + its own source code → writes its own README.md
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Three stacked steps: generate, correct, roll up. In the AI output, the words motorcycle pricing scraper with core specs are salmon and struck through; this is an explicitly rejected example, not a factual description of the module. The directory tree has three checked child README entries and a green root README entry. The left-pointing arrow links the root README to the explanation; the right-pointing arrow links reading child READMEs plus own source to writing its own README. ~50% is a slide claim, not independently measured here.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-36 -->
## Page 36 — Peanuts and Hay in Practice — enlarged view

Source: `originals/slides/36.jpg`
SHA-256: `91289f3dcefdb5e9e8e0d9bd6c974d4241d9a8fb39ddf107ff57e029203f93fb`

### Source text

```text
Peanuts and Hay in Practice
Bootstrap your own project for EGM
Scale EGM by separating your codebase into high-level structure (Hay) and modular, self-contained feature directories (Peanuts).
How do you feed an Elephant codebase? Peanuts = modular feature directories. Hay = the high-level architectural scaffold.

Step 1: Generate
"Please look at the car-finder/ directory and create a README.md that explains what all the source code in this directory is doing."

Step 2: Correct
AI output: "This module implements a motorcycle pricing scraper with core specs"
You: "This is a car, not a motorcycle." ~50% of AI-generated READMEs need correction.

Step 3: Roll Up
car-finder-project/
├─ scraper/ README.md ✅
├─ search_filter/ README.md ✅
├─ preferences/ README.md ✅
└─ README.md ← AI reads child READMEs + its own source code → writes its own README.md

[Visible video caption]
Maybe it's gotten even worse. We haven't updated it about 50% of all AI generated Readme.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Three stacked steps: generate, correct, roll up. In the AI output, the words motorcycle pricing scraper with core specs are salmon and struck through; this is an explicitly rejected example, not a factual description of the module. The directory tree has three checked child README entries and a green root README entry. The left-pointing arrow links the root README to the explanation; the right-pointing arrow links reading child READMEs plus own source to writing its own README. ~50% is a slide claim, not independently measured here. Enlarged repeat of page 35; top of the title is clipped, but the words remain identifiable. EPILOGUE badge is outside the crop. Bottom video subtitle is recorded separately from slide text.

### Uncertainty / limits

Title is clipped along its top edge. Subtitle grammar is preserved as displayed, not corrected. The tiny classroom projection is not independently readable throughout.


<!-- page-37 -->
## Page 37 — Takeaways & Next Steps — key takeaways zoom

Source: `originals/slides/37.jpg`
SHA-256: `4187ebcc8b19681a6c7716f305464fc63c512d7171282ea0c8231ac01b86b0f0`

### Source text

```text
[Title visible fragment] Takeaways & N
🧠 Key Takeaways
• Judgment is the Job: The human role in software engineering has changed. Your judgment is now the primary role you enact on the SWE pipeline (go/judgement-is-the-job).
• Comprehension > Speed: AI writes code instantly. EGM ensures you actually understand what was built.
• Intent Over Binary: Design documents are the only durable artifacts of human engineering intent.
• Durable Context: Modular structures and READMEs prevent future session context drift.

[Right neighboring-card visible fragments]
🚀 Action Ite
• Antigravity S
multi-agent w
• Pick a Peanu
for your first
• Critique Firs
AI and say: "
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Zoom on left Key Takeaways card, with orange bold lead-ins and gray body. The > sign is literal comparative text. Right Action Items card and title are cut off/covered. go/judgement-is-the-job is literal text shown in the slide, not a resolved external URL.

### Uncertainty / limits

Right-edge fragments end in clipped letters. Title after & is cut/overlaid. The tiny classroom projection is not independently readable throughout.


<!-- page-38 -->
## Page 38 — Takeaways & Next Steps — action items zoom

Source: `originals/slides/38.jpg`
SHA-256: `67a88b8982eb684446a7bf435359033dda3a0810da4f1faad8c022ed32bbfe04`

### Source text

```text
[Title visible fragment] aways & Next Steps
🚀 Action Items
• Antigravity Swarms: Use Google Antigravity (e.g. /boost or multi-agent workflows) to automate reviews.
• Pick a Peanut: Start small. Pick a tiny, modular subcomponent for your first EGM run.
• Critique First: Paste your next implementation plan into a fresh AI and say: "Tear this apart."

[Left neighboring-card visible fragments]
ware engineering
ary role you enact
b).
tantly. EGM
built.
he only durable
ADMEs prevent
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Zoom on right Action Items card. /boost is code styled; Tear this apart. is italicized. Left Key Takeaways card and left part of title are clipped. This source transcription records historical slide instructions, not a claim that these commands are currently available.

### Uncertainty / limits

Initial letters of left fragments are clipped. The READMEs fragment is partially clipped/low-resolution; the full phrase is clearly visible on page 37. The tiny classroom projection is not independently readable throughout.


<!-- page-39 -->
## Page 39 — The Complete Picture

Source: `originals/slides/39.jpg`
SHA-256: `23decc8d4ac5d9c3036051e95993a1b1908ff0414db79aab722f9dfe7b946eea`

### Source text

```text
SUMMARY
The Complete Picture
Phase 2 & Phase 3 form an iterative consensus loop before code is generated.

🐘 Phase 1
Context · No-Code · Challenge · Propose

📝 Phase 2
Problem · Plan · Alternatives · Files

🐟 Phase 3
Comprehend · Critique · Ready? · Iterate

⚙ Phase 4
Code · Mean Review · Ship
✅
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Four cards arranged left to right in phase order 1, 2, 3, 4. Icons: elephant, writing page, orange fish, gear. A green check appears under Phase 4. The iterative loop between Phases 2 and 3 is stated in the subtitle; no loop arrow is visibly drawn. The left edge of Phase 1 card border is clipped but its text is readable.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-40 -->
## Page 40 — From Orchestrator to Supervisor

Source: `originals/slides/40.jpg`
SHA-256: `1bfbc9aa3628ae183240dd5733f4862d17e6fec6390bebf8e7ff931c4e6fcdb5`

### Source text

```text
SWARMS · THE SHIFT
From Orchestrator to Supervisor

1. Automating EGM Toil
Many steps of the EGM model (planning, drafting alternatives, validation, critique) can be automated, removing mechanical copy-paste toil.

2. Strategic Sanity Checks
Instead of manually running every step, the developer acts as a supervisor, providing sanity checks at key gates in the workflow.

3. Focus on Intent
By offloading execution to agents, your cognitive load is freed to focus purely on design, requirements, and architectural intent.

4. The New Workflow
Swarms propose solutions, alternatives, and test plans. You review, refine, and approve. Implementation becomes transcription.

DEVELOPER COGNITIVE BUDGET SHIFT
Traditional: 10% Design · 70% Coding · 20% Debugging
Single AI Agent: 20% Prompting · 30% Review · 50% Debugging Slop
EGM Swarm: 70% Architectural Design · 30% Verification*
*At least we hope!
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Four numbered cards in a 2×2 layout: 1 upper-left, 2 upper-right, 3 lower-left, 4 lower-right. Bottom strip compares three cognitive-budget allocations left to right. Asterisk explicitly qualifies the EGM estimate with At least we hope! These percentages are not presented here as independently validated statistics. No connector arrows.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-41 -->
## Page 41 — Agentic Swarms in Action

Source: `originals/slides/41.jpg`
SHA-256: `dedf2723f8791062c4a3af764ad234e2acc29baa3a480b454398677b1573938e`

### Source text

```text
SWARMS · ARCHITECTURE
🐝 Agentic Swarms in Action

1. Specialized Roles
Instead of one generalist, we spawn a swarm of specialized agents (PM, Architect, Implementer, Hostile Critic) working in concert.

2. Elephant Orchestrator
The main agent session (the Elephant) acts as the central coordinator, maintaining long-term state and routing tasks.

3. Workspace Isolation
Each subagent operates within an isolated workspace or branch sandbox, preventing concurrent state collisions and dirty diff contamination.

4. Antigravity: Swarms in UI
Trigger swarms via Google Antigravity slash commands (e.g., /boost, /teamwork-preview) to set specialized teams to work.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Bee icon before title; four numbered cards in a 2×2 grid. /boost and /teamwork-preview are code-styled command examples. Roles, coordinator, isolation, and UI trigger are described in text; there is no drawn architecture graph. The command names are historical source content, not independently verified current functionality.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-42 -->
## Page 42 — Scaling Quality: Parallel Goldfish

Source: `originals/slides/42.jpg`
SHA-256: `44f9cb40ec710705f7610cce5ee6b172bd995a0157b718a6ac335976cf226a1e`

### Source text

```text
SWARMS · QUALITY
Scaling Quality: Parallel Goldfish

1. Modularize the Process
Swarms break down complex tasks into smaller subcomponents, running the EGM process recursively on each module.

2. Specialized Ensemble
Swarms dispatch an ensemble of specialized Goldfish auditors (Security, Performance, Contract boundaries) reporting into a structured defect ledger.

3. Gaps Found Early
More parallel critiques mean more edge cases, logical flaws, and contradictions are exposed *before* writing code.

4. Better Final Results
A heavily stress-tested design document leads to a clean, robust, and correct implementation on the first try.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Four numbered cards in a 2×2 grid. Literal asterisks appear around *before* in the slide. Reporting into a structured defect ledger is a textual relationship; no connector arrows or ledger diagram. The final first-try outcome is a source claim, not a guarantee by this transcription.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-43 -->
## Page 43 — The GIGO Magnifier

Source: `originals/slides/43.jpg`
SHA-256: `5cda134ea12758ed0ac9ece5a164527bd8fb0be78d9419548b8ae30e5ae431a6`

### Source text

```text
SWARMS · CRUCIAL WARNING
⚠ The GIGO Magnifier

1. Garbage In, Swarm Out
Automation magnifies mistakes. If your initial design is garbage, the swarm will enthusiastically and quickly build a massive pile of garbage.

2. Design is Still King
EGM principles (clear problem statement, tech plan, alternatives) are *more* critical, not less, when AI scales the execution.

3. Striking the Balance
AI provides execution scale; human judgment provides correctness. You must remain actively involved to steer the swarm.

4. Review the Decisions
Never let the swarm proceed past a major design or validation gate without your active review and sign-off.

⚠ A single agent creates localized bugs; an unsupervised swarm creates architectural catastrophes at scale.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Warning triangle before title; four numbered cards in a 2×2 grid. Top two cards have salmon accents; bottom two have pale accents. A full-width salmon-bordered warning banner beneath reiterates the single-agent versus unsupervised-swarm contrast. Literal asterisks around *more* are visible. No arrows.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-44 -->
## Page 44 — When NOT to Use EGM

Source: `originals/slides/44.jpg`
SHA-256: `874919c0f4c0da97842261460b0c7d93bad7ce595c7a0b2888fa6854d1132790`

### Source text

```text
EPILOGUE · SCOPE
When NOT to Use EGM

Skip EGM — Just Do It
Small, well-understood tasks:
• 50-line bug fixes
• Config changes
• Simple refactors
• Boilerplate additions
If the entire mental model fits comfortably in your head, skip EGM — it's overkill.

Vibe Code First, Then EGM
Vibe coding is one of the best ways to learn. Building something — rather than just reading — teaches you the most about the problem space.
Vibe code to explore → discover the hard edges → use EGM to build the real thing.
Fantastic for prototyping. Not for production. But still a crucial step.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Two side-by-side cards: green skip-EGM guidance on left, orange prototype-then-EGM guidance on right. The right card contains an explicit sequence: Vibe code to explore → discover the hard edges → use EGM to build the real thing. No other connectors.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.


<!-- page-45 -->
## Page 45 — Right-Size Your EGM Project

Source: `originals/slides/45.jpg`
SHA-256: `11b00ff1bd2a92d5529d4aa2791bcbcac799e5e2a98161ccd71f6faf3daabd1b`

### Source text

```text
EPILOGUE · SCALE
Right-Size Your EGM Project

⚠ Too Ambitious = Ineffective
If the project is too large, the design document becomes unwieldy and the Goldfish can't validate it effectively.
A massive monolithic doc leads to the same ambiguity problems EGM is trying to solve.

✅ Decompose & Conquer
Break large projects into smaller subcomponents and run EGM individually on each one.
Each subcomponent gets its own design doc, its own Goldfish validation, and its own implementation cycle.

[Diagram label]
Too Big
[Diagram caption]
Decompose complex architectures into discrete, verifiable subassemblies.

Think feature-sized, not project-sized.
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Left salmon warning card, middle orange solution card, right sailboat decomposition illustration. A whole sailboat outlined in salmon is labeled Too Big with a leader line; a right-pointing arrow leads to separated components: sail, mast, hull, rudder-like piece, and engine-like piece. Several components are enclosed by orange rounded rectangles; a gray translucent rectangle appears behind upper pieces. These component names are editorial descriptions: only Too Big is visible as a diagram label. Final line emphasizes feature-sized in orange and project-sized in salmon. The = sign in the warning heading is literal.

### Uncertainty / limits

Small component identities are illustrative and not text-labeled; descriptions do not assert exact mechanical specifications. The tiny classroom projection is not independently readable throughout.


<!-- page-46 -->
## Page 46 — Feed the Elephant. Test it against the Goldfish.

Source: `originals/slides/46.jpg`
SHA-256: `f6b887f74b1dfb0419ae63a721bd0c061576fa133e6bb00b9caa9b285f5087f0`

### Source text

```text
Feed the Elephant.
Test it against the Goldfish.
Come for the speed. Stay for the comprehension.
🚗 Your car is ready.

Further Reading
Dave Rensin's Medium Article

Contact
@briansuchy

Questions?
```

### Recording overlay text

```text
Brian Suchy
Northwestern
Powered by Zoom
```

### Editorial visual description

Elephant and orange goldfish icons at top. Centered closing slogans; car badge underneath. Two bottom cards: Further Reading left with underlined Dave Rensin's Medium Article, Contact right with @briansuchy. Questions? centered below. Underlining suggests a link, but the screenshot exposes no URL, so none is invented.

### Uncertainty / limits

No unresolved main-slide text ambiguity noted. The tiny classroom projection is not independently readable throughout.
