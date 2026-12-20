# Software Engineering with AI: The Elephant-Goldfish Model — Clean Lecture Transcript

**Speaker:** Brian Suchy (Google DeepMind)  
**Venue:** Northwestern University Tech Talk  
**Source title:** *Tech Talk: Software Engineering with AI: The Elephant Goldfish Model by Brian Suchy*  
**Reference article:** Dave Rensin, *Elephants, Goldfish, and the New Golden Age of Software Engineering* (bundled at [article-original.md](article-original.md))  
**Caption span:** `1:03`–`1:08:52` (raw export captions `C0001`–`C0659`, preserved verbatim in [originals/sources/transcript.cleaned.md](../originals/sources/transcript.cleaned.md) and [originals/sources/transcript.original.md](../originals/sources/transcript.original.md))

## Editorial note

This readable edition reflows the supplied auto-generated captions into clean prose under all 28 topic headings while preserving 100% of the talk's substantive content, examples, caveats, embedded discussions, and final Q&A.

- **Applied corrections:** High-confidence ASR errors confirmed by the slides, Dave Rensin's article, or immediate surrounding context (tracked in [transcript-corrections.json](transcript-corrections.json) and [source-corrections.md](source-corrections.md)) — for example *Dave Rensin*, *Elephant-Goldfish Model (EGM)*, *red*, *prompt*, *LLM*, *design doc*, *floating point or int*, *AIs*, *quota*, *agentic swarms*, *GIGO Magnifier*, *vibe coding*, *Antigravity*, `/boost`, `/teamwork-preview`, *AI world*, *README*, *slop*, and *minute* — have been corrected cleanly.
- **Unresolved passages:** Proper nouns, product/model names, mixed-speaker asides, and garbled spans that cannot be established reliably from the supplied text or slides retain concise bracketed notes instead of guessed reconstructions.
- **Omitted non-substantive noise:** Opening microphone check (`C0001`–`C0003`), mid-talk Zoom/display clicks (`C0336`–`C0338`), vocal fillers (`uh`, `um`, filler `like`), stuttered word doubles, and empty false starts are stripped for readability.
- **Formatting boundaries:** Topic headings, paragraph breaks, and inferred audience/presenter turn labels in Q&A are editorial aids, not audio-verified speaker assignments. The caption export begins at `1:03` (not `0:00`) and includes one 29-second timestamp gap (`1:07:03`–`1:07:32`). No recording audio was consulted.

## Contents

1. [Opening and introduction (1:03)](#opening-and-introduction)
2. [Thesis and tools (2:35)](#thesis-and-tools)
3. [AI speed, mistakes, and lost judgment (4:40)](#ai-speed-mistakes-and-lost-judgment)
4. [Context drift, the cliff, and the ratio (6:59)](#context-drift-the-cliff-and-the-ratio)
5. [Car-finding example and ambiguity (9:32)](#car-finding-example-and-ambiguity)
6. [Design is the new code; Elephant and Goldfish (11:09)](#design-is-the-new-code-elephant-and-goldfish)
7. [Phase 1: context and challenge (13:34)](#phase-1-context-and-challenge)
8. [Phase 2 introduction (17:01)](#phase-2-introduction)
9. [Discussion: scope, duration, and waterfall (17:30)](#discussion-scope-duration-and-waterfall)
10. [The four-part design document (20:14)](#the-four-part-design-document)
11. [Discussion: intermediate artifacts (24:15)](#discussion-intermediate-artifacts)
12. [Phase 3: Goldfish Protocol (25:19)](#phase-3-goldfish-protocol)
13. [Comprehension test (27:52)](#comprehension-test)
14. [Hostile critic (29:10)](#hostile-critic)
15. [Implementation readiness and judgment (30:29)](#implementation-readiness-and-judgment)
16. [Implementation, portability, and mean code review (32:42)](#implementation-portability-and-mean-code-review)
17. [Documentation and cleanup (35:31)](#documentation-and-cleanup)
18. [Peanuts: documenting existing code (37:48)](#peanuts-documenting-existing-code)
19. [Discussion: repository organization (39:56)](#discussion-repository-organization)
20. [Takeaways (42:00)](#takeaways)
21. [Discussion: implementation may change the design (44:51)](#discussion-implementation-may-change-the-design)
22. [Agent swarms and the GIGO magnifier (47:44)](#agent-swarms-and-the-gigo-magnifier)
23. [When not to use EGM; right-sizing; close (49:37)](#when-not-to-use-egm-right-sizing-close)
24. [Q&A: research ideation and brainstorming (51:18)](#qa-research-ideation-and-brainstorming)
25. [Q&A: documentation can also be wrong (54:32)](#qa-documentation-can-also-be-wrong)
26. [Q&A: verification, human coding, and scale (56:43)](#qa-verification-human-coding-and-scale)
27. [Q&A: AI oscillation and recorded decisions (1:00:34)](#qa-ai-oscillation-and-recorded-decisions)
28. [Q&A: adoption, incentives, and final exchange (1:03:33)](#qa-adoption-incentives-and-final-exchange)

---

## Opening and introduction

*(1:03–2:29 · C0004–C0016; opening mic check C0001–C0003 omitted)*

**Host:** Cool, so we will get started. Welcome again. Thank you [unresolved introductory wording before "from Google"] from Google, who is giving two talks. He already gave a talk on research this afternoon, and now he is giving a talk that we call a tech talk for a little more general computer science student audience, where I think he will give us some very useful perspectives on software development using AI within Google or informed by Google. So with that, it's all yours, Brian. Thank you.

**Brian Suchy:** First of all, thank you all for attending. I'm so happy to see so many people wanted to come and check out what I wanted to talk about. Hopefully there's going to be some time at the end of this that I can field any questions. If you have a good question during it, feel free to raise your hand and I'll try and call on you. And at the end, if we have questions on just what I talked about, or "Hey, Brian, Google DeepMind stuff, can we squeeze you for proprietary information?" — don't do it. But I'll answer general things like, "Hey, what's it like being out there in industry?" Happy to do that stuff too. Let's jump into it. This is my talk on software engineering with AI.

## Thesis and tools

*(2:35–4:34 · C0017–C0036)*

Before I really jump into this talk, I want to point out that right now, with AI entering the scene, I feel like we're in the Wild West of figuring out what the heck we're supposed to do with this incredible tool at our disposal. What I'm going to talk about today is an approach to doing this — one that we are going to be making much more publicly available in many different ways very soon. This is something that I've been working on internally and that thousands of Googlers use internally at Google, and it's called the Elephant-Goldfish Model. We're going to get into it and what it means. If you're curious for more reading, look up *Elephants, Goldfish, and the New Golden Age of Software Engineering* by Dave Rensin; there's a Medium article that talks about this as well.

Let's go right to the chase *[caption: "trace chase"]* for this talk — let me reload this; I updated it and now it's updated. The core thesis of what I want to emphasize for software development with AI is that we need to be much more critical with how we go about designing and setting things up before we start letting it loose upon the world.

Luckily, there are a lot of tools available to us. In this talk, you're going to hear me say a lot of Google terms like Google Antigravity, or `/boost`, which is a framework they use, or `/teamwork-preview`. Insert your entry for cloud code *[unresolved product name in caption]*, Codex, or whatever you guys want to use — all are applicable here. I'm just going to use the Google terms, and I'll try and translate them when I see the ability to. If I don't, someone can correct me and say, "Hey, that's this thing, Brian." That's fine.

The final part of the thesis is that we should all collectively start planning more and slopping less. I'm going to try and teach you at least one way to go about doing that through this talk.

## AI speed, mistakes, and lost judgment

*(4:40–6:53 · C0037–C0056)*

Let's start at the beginning, the fun experience we all have with AI: AI coding genuinely at times feels like magic. The toy example I have is a PhD thesis — a very impressive piece of work — that took the researcher two whole years to implement. I took a look at it and said, "That's easy, I'm going to do that." And with AI, I legitimately did it in two weeks. So that's the nice promise *(adjusts slide zoom)*. We'll adjust it as we go each slide. The key is: what used to take years now is only taking weeks to make. That's the promise.

But the reality is that you may be inadvertently starting to mass-produce mistakes that are going to bite you so hard later on. The catchphrase of it all is: if the bad code rate you're making is greater than what I call the productive code rate, whatever project you're working on is at some point going to collapse underneath the slop of it all.

At the core of all of this is: where did the thinking go? In the past, before we had AI, we had humans writing every line of code in a codebase. Implicitly, there was a lot more in that than people originally thought, because every single line you were writing reflected, at least in a small part, a bit of judgment you were placing into the codebase — setting names for things, thinking about edge cases as you wrote, as well as the core architecture of what you were making for a project. When we hand this over to an AI to implement everything, these little implicit decisions all stack up over time. We're letting the AI start making those decisions for us, and nobody decided that's what we wanted to do. It's just that we had this cool tool, it did it, and it was very convenient for us.

## Context drift, the cliff, and the ratio

*(6:59–9:26 · C0057–C0082)*

From that, there were three "Aha!" moments that I had whenever I was interacting with AI: **context drift**, what I call **the cliff**, and **the ratio**.

Let's start with **context drift** *(zooms in on slide)*. Because we now have long context windows, if you have long-running sessions, you start to really fill them up on a long, complicated project — or you start filling them with stuff that was garbage from before — and you try to salvage the situation and keep things running just for the sake of running, because starting a new session means you have to teach it what you taught it before. Slowly and silently, that AI session is losing track of the earlier stuff you talked about. Or if it said something wrong, even if you tell it, "Hey, that's not right, this is actually right," that wrong statement is already in the context window — it now exists as part of your session. The big pain of it is you spend hours working with your AI only to have to bootstrap the whole thing again to make the right thing.

The other "Aha!" moment I had was what I call **the cliff**. The cliff is where your AI is very happy to implement anything you ask it to. In fact, if it finds an error, it says, "Oh, I can work around that," instead of talking to you. It just keeps going until it tries to fix what you're asking it to do — especially when you start getting into very big, emerging advanced workflows where you say, "Fix this problem." It'll fix it. It just won't tell you that it broke a million things to do that.

Finally, we are starting to pump out code like there's no tomorrow. I call this **the ratio**, with respect to understanding the code or documenting the code. There is a huge problem when we start making way, way more lines of code without documenting that code properly and without having good design docs and design decisions being made. Eventually you become completely reliant on the AI to manage its potential mess of a project, where you don't even have an understanding of what the heck is going on underneath. Eventually it gets to the point where you might hit a problem that you simply can't solve anymore, because you weren't there intimately at the beginning.

## Car-finding example and ambiguity

*(9:32–11:00 · C0083–C0098)*

Let me demonstrate those three "Aha!" moments with the fun toy example of "Let's buy a car." This is something I legitimately did when I wanted to buy a new car for my wife. This isn't the exact prompt that I put in, but you would go to any session and say: "Hey, I want to find a good car. This is what I want: I want it to be red, fast, best value for my dollar. Go make me a nice report telling me everything in the industry."

Now, there's a lot of things actually wrong with this, which I highlight underneath in red.

- **"Good":** What does *good* mean? I don't know what good means. *Good* means something different for me than it does for you. And the AI gets to assume what it thinks good is in this scenario.
- **"Red":** What kind of red do you want?
- **"Fast":** Do you mean a really peppy car that goes from 0 to 60 fast? Are we talking top-end speed? What does *fast* mean?
- **"Best value":** Value is in the eye of the beholder. Are we in a certain target price range, or in a certain performance-per-dollar range? Are we in a random pop-up on my computer? Nobody knows.

Ultimately, 20 minutes later, you get this really impressive report — seemingly. But ultimately, it's just a toy result because it has all these implicit assumptions baked in. Yeah, you might find a car that you like, but is that really the thing you were designing and trying to optimize for?

## Design is the new code; Elephant and Goldfish

*(11:09–13:29 · C0099–C0122)*

I'd argue not. That brings me around to what I call — and what our group calls — *Design is the New Code*, or the **Elephant-Goldfish Model**. When AI writes code, that design, how you go about designing your whole system, and the artifacts that produces are really the document that matters.

It really gets down to the core of it: we are all extremely capable people. If you are in computer science at Northwestern, or just at Northwestern in general, you're a very capable individual. Your judgment, your intuition, and the experience that you bring to the table are not things you should just be surrendering to AI. Doing that is going to do yourself a huge disservice in the long run, and it's not going to make as good and compelling of a product even in the short term.

So let's talk about what *Design is the New Code* — the Elephant-Goldfish Model — actually is. We call it the Elephant-Goldfish Model because there are two kinds of characters that play a role: one big character, the **Elephant**, and many small **Goldfish** characters.

- The **Elephant** is a big, long session where you talk back and forth with an AI *[caption had false start "with an IoT"]* to build context and understanding of what you want to do. The Elephant never forgets — it's your buddy through the whole process to walk you through making a good design.
- The **Goldfish** are a bunch of brand-new sessions whose job is to make you look like an idiot and tear apart everything you thought when you were designing your design. They do this in many different ways and operate like a goldfish with a three-second memory, because they're short-lived and they go away.

So the tagline again: *keep the Elephant, test it against the Goldfish.*

There are four phases to the EGM process. I'm not going to talk about Phase 4 (Implement) in that much depth today, but the four phases are: (1) growing the Elephant, (2) designing with the Elephant, (3) the Goldfish Protocol — which is where I think a lot of the magic is — and (4) implementation, where hopefully by the end of Phases 1 through 3 you have something you could literally hand to an AI and say, "Vibe code this for me," and it will be able to do it pretty darn well.

## Phase 1: context and challenge

*(13:34–16:55 · C0123–C0158)*

Let's start with **Phase 1: teaching the Elephant and preparing the ground.**

Step one: start teaching the AI about the problem you're trying to solve or the world you're dealing with. This is something as simple as: *"Hey, here's my codebase. Please read the codebase and tell it back to me in plain English what it's all about. And if there's something ambiguous, ask me about it."* You're doing this because you want to start clearing up ambiguity early on, and you want the AI to explain it back so it's in the session context as well. Finding errors at minute one can save you lots of time at the end of month one. In the car-finder example, you're surveying the segment classifications, dealer networks, Craigslist, XYZ — looking at all those things.

An important distinction I want to emphasize: **there's no coding at this phase.** In fact, there's no coding in any of the phases I'm talking about today. You're not creating code; you're having a design discussion about what you want to see happen. Again, from that earlier example, it's saying: define "good car." For whom? Does that mean used or new? Focus on performance or reliability? These are the things you want to dig into with the AI. And if you can't think of the questions to ask, ask the AI to find those questions to ask you. Every little detail you uncurl as you do this is going to benefit you later on.

The next part of Phase 1 is to **start challenging your AI.** I'm sure you've seen all the memes where you say, "Oh, you're such an idiot, you don't know what you're doing, you should do this," and it goes, "Great idea! You're so great!" You don't want that from your AI. You don't want someone who's self-validating you all the time. Sure, I like to be told I'm fantastic and a genius, but you don't want it to be a sycophant. Even in a plain chat interface, you can ask it: *"Don't accept anything I say as fact. Challenge me on things. Make sure that I actually know what I'm talking about."* And it will do it. Whenever it makes a claim to you, toss it back at the AI. The Elephant is your partner that you're growing with — ask it to explain itself. One, you're going to learn more; two, you might uncover something important.

Again, I want to emphasize: **more prose, not Python.** No coding yet — *[caption: "voting bad at least"; possibly "coding bad, at least"]*. At this point, you want to focus on system-level designs, though you can ask it to start architecting things: *"Hey, if we're setting up this car system, we're probably going to want something to crawl websites. We might want something for applying filters to all those websites — a pricing scraper. Oh yeah, add mileage depreciation estimation. Sure."*

## Phase 2 introduction

*(17:01–17:23 · C0159–C0162)*

As we continue on, we move to Phase 2: writing the design document with the Elephant. Anecdotally — and this does change depending on how big of a project you're undertaking — you should spend at least 30 minutes on that first phase. You should be going back and forth trying to uncover things, not to write a design document yet, just to have the AI understand your world.

## Discussion: scope, duration, and waterfall

*(17:30–20:07 · C0163–C0189)*

**Audience question:** I wasn't sure if we ask questions during the talk — I can save it till after. *(Presenter's invitation garbled in caption: "No, for my man" — audience continues.)* I'm just wondering: presumably these are projects that people are working on over the course of weeks or months. Is the timeline for this session you're describing something you would do every time you sit down to start work? Because I could imagine over the course of a month the context of the conversation with the Elephant becoming super large and actually probably outdated as well.

**Brian Suchy:** That is a great observation. So to summarize for everyone: I mentioned anecdotally a 30-minute conversation, and he was asking whether this applies to a project over months — wouldn't the Elephant get huge or outdated? *(Audience confirms: "Yeah, that's it.")*

Later on in the talk I'm going to cover where Elephant-Goldfish is applicable, but in terms of granularity: it's not necessarily project size — you want to think about it more as a **feature** of a project size, like something that might be a week long. You can also use Elephant-Goldfish to plan entire projects, and break things down into smaller modules to then implement with separate Elephant-Goldfish sessions.

**Audience question (Peter):** So why isn't this just waterfall, but with AI?

**Brian Suchy:** Peter made a very great observation that this is waterfall with AI. I disagree with you — *(caption garbled in C0180–C0181: "I disagree with you. Yeah. In my. Fancy approach, that is actually, in a way, what we are trying to enforce Waterfall spectrum and development" — note speaker affirms a connection to waterfall immediately afterward)*. Some of these methods we're introducing now with AI at Google are legitimately reinventing the wheel for the modern day. His question was, why is this not the waterfall model? It *kind of is* the waterfall model. What we now have available to us, now that we're not all just diving into purely coding all the time, is we can start reviving and genuinely implementing the best software engineering practices that already existed — except we have an AI now to do some of the monotonous work that nobody wanted to do, that people used to keep in their head as their own secret bit of work. But yes, this is a form of the waterfall model, so you nailed it on the head.

## The four-part design document

*(20:14–24:10 · C0190–C0223)*

Okay, where I was at: Phase 2, designing with the Elephant, which culminates in a document. We have our nicely concepted Elephant that we've been talking to back and forth about our design, and ultimately we want to distill that information into a document because we want to implement stuff — we're engineers, software engineers, computer scientists, and we want to make something with it. So you write a design document — the **Elephant-Goldfish Model design document** — and it has four main parts:

1. **The Problem.** Have the AI draft this, or write it yourself (which is also very valuable), in **plain English — no acronyms, no tech talk**. Describe your problem in three to five sentences, how you're solving it, and its importance. Doing this really forces you to get to the core of what you're trying to solve. If you're not able to make this statement clearly, do you have a good grasp on what you're actually doing? If not, that's okay — talk to the AI more. If you do have it, proceed to stage two.
2. **The Technical Plan.** Again with this Elephant — it will generate great ideas because it's this context-rich partner you've been working with — make a technical plan. Have it lay out what the solution should look like: what interfaces you need to set up, how data is going to flow back and forth. Keep it light on the acronyms and jargon. I love naming things and giving things names, but it should be something you can ultimately hand to somebody else and they can understand it too, and start putting all the pieces of the puzzle together.
3. **Alternatives Considered.** *(Speaker briefly says "phase three" here while referring to the third document section — see `C0210` in [source-corrections.md](source-corrections.md).)* Once you have a technical design where you can generally say, "Yeah, this looks about right — my car design system has these web scrapers, it's going to store it in this database and do these things with it," the next part is **Alternatives**. Although seemingly — at least in my opinion many times — the least important section, it ends up being extremely important later on in implementation. Here, explicitly list what you chose *not* to do in your design decisions: *"Don't do these things; we chose not to do this because X, Y, Z"* *[caption garbled: "YZ1. That's more things that are being obfuscated"]*. That matters for two reasons: first, it surfaces constraints that would otherwise stay implicit; second, when you hand this polished design document off to the next implementer and it hits roadblocks, it won't try to shortcut into those rejected alternatives and break your design in the long run.
4. **The Implementation Plan** *(not coding)*. Enumerate what every single file is going to look like, almost like building a true blueprint.

When you put all four parts together, the ultimate goal is no longer to have an AI *code* for us, but rather to have an AI **transcribe this document into a piece of code**. That is Phase 2.

## Discussion: intermediate artifacts

*(24:15–25:15 · C0224–C0235)*

**Audience question:** For these steps you shared, would there be an artifact created after each discussion?

**Brian Suchy:** Technically, yes — I thought I had updated the slides, but I didn't. We are going to be releasing an open-source plugin that explicitly produces an artifact for each phase so you can stop and bootstrap up in the middle of it. To briefly go over what each one would be:

- **End of Phase 1:** The **Concepts Brief** — basically a huge data dump of everything you talked about, large enough that you can dump it into a brand-new LLM session and say, *"Hey, this is what I was talking about. Can I keep talking about this with you?"* and keep your conversation going.
- **End of Phase 2:** The **first draft of the design document**, which is ultimately the document you'll hand off when you finally want to implement — after it goes through some changes that I'm about to get into.

## Phase 3: Goldfish Protocol

*(25:19–27:47 · C0236–C0258)*

Those changes bring me to **Phase 3: the Goldfish Protocol.**

Here, we've created what we believe to be a pretty darn good design document — and you know what, you'd probably be 80 to 90% correct in many cases. The reason we bring in Goldfish — short, brand-new sub-agent sessions or brand-new conversations where you hand over the document and attack it in many different ways — is twofold:

1. **Avoiding context pollution:** Getting a brand-new reviewer means it doesn't pollute your main Elephant context. If you ask it to review for X, Y, and Z and it comes up with some crazy critique, you can read the critiques and choose to ignore them without polluting your main session.
2. **Bias control** *(even more important)*: Inadvertently, when we made the very first document with our Elephant, we implicitly trained the Elephant to have the same biases and blind spots we had — hopefully, and by design, because we wanted it to be almost an extension of us to build what we want. So we bring in these stateless Goldfish that have no care for what happened in prior conversations and no secret understandings like, *"Of course this thing is part of it — that doesn't need to be in the design doc."* We hand them the design document to evaluate for purposes X, Y, or Z, and they catch assumptions we made. Again: **if the AI has to guess, your document is not done.**

Here is an example of three tasks. There is a whole suite of different tests you can run, but from a high level they all wrap around these three functions.

## Comprehension test

*(27:52–29:02 · C0259–C0271)*

The first one is **comprehension**, and this is the first test you should run when going through the Goldfish Protocol. You say to a brand-new chat session: *"Here's my document, an artifact. Read it and tell me what it's trying to do, and be as detailed as possible. Do not guess my intention."*

The intent, as in the car example, is to have it read back to you in plain English something like: *"Hey, you're doing this thing where you're finding the best motorcycle available to you, Brian."* Then you stop and say, *"I wasn't talking about motorcycles, I was talking about cars!"* You go back to your design document and realize: *"Oh, in my head the whole time I assumed we were talking about cars because I talked about gas mileage, colors, and speed — and I never actually stated that cars were what I was looking for, or the brands, and all that."*

You may go through multiple iterations of this comprehension test, having it explain the doc back to you until you genuinely start getting multiple responses saying, *"Yeah, we are talking about the same thing."* You update the design doc as you go through this first step.

## Hostile critic

*(29:10–30:22 · C0272–C0284)*

That brings us to the next one: the **hostile critic**. This can take place in many different ways — for example, one that looks at failure modes, concurrency, and race conditions. Or it could be as simple as: *"Hey, I feel like this person is stealing work from other people — tell me the projects they stole from."* It can search the web and come back with: *"Oh yeah, this car-finder thing — this guy built a whole API on GitHub that already does 90% of what you want."* We're computer scientists; we love reusing each other's work! Third-party libraries are awesome; reuse existing engineering if you can, because you ain't gonna need to reinvent the wheel sometimes.

In the hostile critic case, you can also say: *"Audit the doc for specific failure modes,"* or *"Hey Goldfish, look at concurrency issues that could arise with this doc, and tell me how the doc addresses those concurrency issues."* If it doesn't address them, maybe it's time to insert your judgment on how it should — for example, *"Depreciation mileage scaling is linear; maybe it should be exponential — I don't know."* Then, after going through multiple iterations of these types of Goldfish...

## Implementation readiness and judgment

*(30:29–32:37 · C0285–C0305)*

...you bring yourself to the final Goldfish, which I call the **implementation readiness Goldfish.**

This one gets as close as possible to coding without actually coding — wait, let me dismiss this popup. You can say: *"Hey Goldfish, given only this design doc, actually write out all the code for me and tell me if it's going to compile or not."* The intention is to have it literally start trying to write that code: attempt to write it, find errors with compilers or dependencies you might need, or pin down type signatures. For instance: *"Oh, you said we're going to track the odometer, but you didn't tell me if it was floating point or int — you need to tell me what you want specifically."* You can be really pedantic and go down into ints and floating points if you want. If you feel it's not important, remember: **judgment is the job.** If you judge that you don't need to specify floating point or int, you don't have to — you just want to give the AI the opportunity to let *you* make that decision rather than making it for you.

As I said before, you can run these Goldfish again and again and again, looping through as many times as needed until you feel you have something bulletproof. Even then, it may not be bulletproof, but gosh darn it's going to be way better than before, covering all sorts of unaddressed issues that cropped up.

I also want to note: **you can drive yourself crazy**, because AIs are really good at continuing to find random, nitpicky things — so you can also stop at any time. Again, we are all extremely capable people in this room. Judgment is your job, and if you judge that it is good enough, then it's time to move on and you can't stop it *[caption negation retained verbatim as supplied: "you can't stop it"; compare C0302 "you can also stop at any time"]*. Or if it tells you everything's good — remember, the Goldfish won't cover everything.

## Implementation, portability, and mean code review

*(32:42–35:25 · C0306–C0334)*

Godspeed to you — move ahead. That brings us to the short phase of **implementation**, where hopefully this design doc dictates the technical implementation and builds all those interfaces. We're no longer dealing with an AI writing code for you; hopefully at this point the AI is literally providing a **transcription service**, where you've put all that thought and engineering into the design doc so going forward becomes a much simpler step.

In the past, I argued — insert whatever model you want — that you could hand this off to Gemini flash lights *[model name unverified in caption]*, or Haiku, or whatever the original ChatGPT models were, and it should be able to do this pretty darn well. I don't recommend actually doing that — use the better models — but you *should* be able to implement it with that kind of stuff and it shouldn't be too bad.

And the best part is you also now have a portable design doc to work from. Let's say you handed this off to Opus, or Fable *[unverified model/product name in caption]*, or Gemini for Argonne *[unverified name in caption]* — shout out, we're number one again! — and you hit your quota limit for the day, and it's just, "See you later, bye." Well, you have this design doc. If you want to start a new session — "Oh, I was using quad code *[unresolved product name in caption]*, and now let's go over to Antigravity or whatever else gives me a different quota" — you have the design doc, it has the code, and you just hand it back with the design doc and say: *"Hey, this is partially completed. Here's the design doc. Keep going."* Guess what? It does work. Test it. Anecdotally it works. That's the main point: implementation hopefully isn't as much of a problem anymore — you can just let it run.

Finally, when you're done, there's another Goldfish called the **mean code review**. The quote that was literally given for the first one ever written of this Goldfish model was: *"I have a strong intuition that this code is of poor quality. Please tear it to shreds and tell me all the ways it sucks."* Honestly, that helps out a lot. Many new frameworks have auditing and reviewer tools very much in the same vein as this. Have it review your code and be super mean — it has the design document; it's another Goldfish. All of these things are made to help you make the best thing you can make. And yeah — there's something with floating-point currency and pricing scrapers.

## Documentation and cleanup

*(35:31–37:37 · C0335–C0355; mid-talk Zoom/display clicks C0336–C0338 omitted)*

Fantastic. Finally, the thing I recommend is a nice **cleanup phase** once you actually end up implementing the code. When you finish your implementation, code review, and everything else, what you should do at the end — because it's literally almost free now — is have the AI that implemented it make a `README` file for you. Have it explain what it implemented in the directories that it implemented it in. You can have the Elephant you were working with before create or modify an existing `README` because you're adding a brand-new feature or starting from scratch. That will help you so much more later when you want to add another new feature, because you can have that Elephant start reading the `README` you vetted to get a much better understanding of what you were doing.

I would argue so much so that for the design documents you made, you should create a new directory in your project called `Design Documents` (or similar) and put those files in there. It's just Markdown files — not that many lines — and code is free at this point. Keep those design documents; keep those `README` files. Documentation is super free now, and if you inject yourself into those parts of development, it's going to save you boatloads of time later on. I go so far as to say it should be newly required source code to have a `README.md` file. I stand by it — documenting code is good.

So at the end of all this, what you should have is working, reviewed code from at least the Goldfish that passed that mean code review, plus `README` files and design documents that give you a durable knowledge base for future sessions. Any new AI you toss at your codebase should be able to explore it and learn what you're trying to do way quicker than before.

## Peanuts: documenting existing code

*(37:48–39:51 · C0356–C0377)*

Now getting into some of the epilogue things before we wrap up: there's this thing called **Peanuts** (because we're dealing with elephants!). Basically, all this is about is doing this to stuff that already exists in your codebase. We have **agentic swarms** now. You can straight up go to an agent and say: *"Hey AI agent, please look at my car-finder directory and create a `README` that explains what all the source code in this directory is doing."* You can recursively shoot that down your entire project directory tree and have it mass-produce a bunch of `README` files.

Now, those `README` files need to be reviewed by you, because your judgment is key. In a very brief study — probably out of date now; maybe AI has gotten better, maybe it's gotten even worse, we haven't updated it — about **50% of all AI-generated `README`s need a significant correction**, not just minor corrections, a significant one. Maybe it's gotten better with how things have gone now, but this is where you make it a team effort. I'll practically say Dr. Linda's *[personal name unverified in caption]* project that he works on — Nautilus — that thing is huge. I would never wish upon my enemy to read through every single `README` generated by an AI. What I *would* wish upon him is delegating to himself and all of his students to spend a week, or a couple files a day, reading through a `README` and confirming it. That goes so many miles forward toward bootstrapping. *(Slide joke/example: "motorcycle pricing scraper" — "This is a car, not a motorcycle!")*

Ultimately, this is a very recursive process: you generate the `README.md` of the lowest leaf directories first. Then the next directory level up just needs to read the `README`s below it — it doesn't need to read the source code that was already covered. It reads the child `README`s to write the next `README`, and you work your way up to the top level of the directory tree.

## Discussion: repository organization

*(39:56–41:53 · C0378–C0396)*

**Audience question:** What if your project isn't organized in terms of these sorts of directories?

**Brian Suchy:** Great question. Before I answer, could you give me an example of what you're thinking of?

**Audience question:** Let's say you just organize it in a way that works for you as a human being. Do you think you should ask the AI: *"Hey, can you first reorganize this entire software repository in a way that would be convenient for this thing I will subsequently ask you to do?"* It seems like the recommendation you're giving assumes a particular directory structure.

**Brian Suchy:** Yeah, that's a great question. Just to reiterate for the online audience: he was asking what about things that don't naturally fit into the structure of that top-level directory documentation. I think the answer is multi-part. First, in many software engineering designs where you are expanding and coordinating across multiple groups, things do naturally tend to flow toward directory structures like this. Second, there are genuine cases where someone says, "For me personally, I just work this way, and this isn't a huge project taken on by lots of other people." Maybe you work in a specific, different way. At a bare minimum, having a **centralized location for those design documents**, organized by project and independent of the code, is worth having. I think figuring out how to match documentation to the structure of what you code with is still an open question — but having at least a centralized location that an AI can go look at to understand what's going on in your special setup is very important. Good question.

## Takeaways

*(42:00–44:45 · C0397–C0424)*

Getting back to the key takeaways — the biggest thing I want people to come away with out of anything else in this talk is that **judgment is the job.** At this point, we've all seen LLMs do crazy stuff, and our jobs as computer scientists are no longer just ripping out lines of code. Now we have to use our smarts, our intellect, and our ability to design and think to apply our judgment to what we're doing. Whenever we choose to surrender that judgment, that's where I think we have a lot of the problems currently going on in the AI world.

Again: **comprehension is greater than speed.** I don't care if you can fork off a thousand different agents to attack a problem and they're all coordinating really well together — if you don't understand what it's going to do, it may not be today, but at some point things will topple over and not work out.

And **Intent Over Binary** *(same sentence, different words)* and **Durable Context**: build that documentation. Documenting code has been super repressed for all time in computer science — I'm probably the biggest guilty party around — but now that we have the time to do it and it's almost free to do, we should be doing it.

Again, the tools out there today include Antigravity — make your translation as needed for your development environment. Things like `/boost` exist, which are agentic environments that have reviewers, auditors, implementer one, and implementer two attached. You can hijack those if you use `/boost` or any equivalent tool. You can tell it, "Go read the Elephant-Goldfish article," or don't even do that — just say, *"Hey, I have this idea, I want you to press me on it, and we're also going to review it with sub-agents — spawn sub-agents to review my stuff."*

Another recommendation: **pick a peanut — start small.** Don't decide to take the entire Nautilus codebase and say, "We're going to do everything all at once." Take a small little subsection of a larger project and say, *"I'm going to start with this nice little corner to get myself started with spec-driven development"* (which is kind of what this is). Then **critique first**: place it into an AI session and say, *"Tear this apart."* There's no pride here. If the AI really upsets you and makes you feel bad, kill it. What's it going to do? *(Jokes: maybe I'll live to regret that in future years — "I'll be on trial!")*

So again, the complete picture: Phase 1, teaching our new Elephant pal; Phase 2, designing a design document with our Elephant pal that reflects our biases and judgment...

## Discussion: implementation may change the design

*(44:51–47:37 · C0425–C0453)*

**Audience question:** How precise is the design document? Even if I come up with a good design document ahead of time and give it to a model to implement, there are challenges and problems during implementation that are going to require making different decisions. *(Brian agrees: "Absolutely.")* So is this more of a loop between Phases 2, 3, and 4?

**Brian Suchy:** *[Garbled start: "Six quick or so"]* you will be split between Phases 2 and 3, but Phase 4 should be the full-fledged design document *[spoken phase numbering retained as captioned]*. What I presented in Phase 2 was more of a generic template — I think it covers 90% of use cases. Also, to reiterate the question, he was saying (if I'm correct) that different problems may require different designs and things might change over time and be more complex than what's in the drawing — is that accurate or did I miss something?

**Audience clarification:** Pretty much — you may *think* you got the design document correct, yes, but there are still problems you may encounter during implementation that require further refinements to your design document.

**Brian Suchy:** Excellent. The correction is: you might have a "bulletproof" design document, and when it comes to implementation, things still pop up. If you make a significant enough change during Phase 4, I'd ask yourself one of two questions:

1. **Was this genuinely an ambiguity that should have been caught earlier?** If **no** — nobody could have seen this coming — it's time to **update the design doc**.
2. **If yes** — maybe it *should* have been caught during ambiguity checks — maybe it's time to **go back to Phase 2, scrap the implementation, and start again.**

And the thing is, it's cheap now to scrap the implementation and start again because you have that design doc. You can say: *"Hey, it started doing this thing and you suck because X, Y, Z — why didn't we think about that?"* And that AI session will say, *"You're absolutely right, I didn't do this right — I'm going to figure out what to do."* And you just go again and again.

At the end of the day, this is a guideline. I'm not going to be policing you saying, "Hey, why didn't you do Phase 3 long enough?" As you use the tools more and more and become fantastic engineers (which I know you all can be), you're going to get a feel for this and know when to deviate and when to stick to the plan — because again, your judgment is ultimately the thing you should be honing the most while you're here.

## Agent swarms and the GIGO magnifier

*(47:44–49:30 · C0454–C0471)*

And how do you apply that in the best way? Another section — I'm not going to spend too much time on this — is "from orchestrator to supervisor," because we have a ton of work. *(Acknowledges a question about continuing to finish slides first, since he's very close to the end.)*

The main point is: we now have **agentic swarms**, and we need to focus on utilizing them to the best of our ability. You can fork sub-agents — it's how they did that millennium problem, where they spawned 3,000 years of effort and compressed it into three days *[unverified speaker claim in talk; no citation supplied]*. There are so many incredible opportunities and we should be leveraging them for ourselves.

With **Agentic Swarms in Action**, you can even give them their own specialized roles — like the Goldfish roles I talked about, different auditors, the Elephant role, and things like `/boost` or `/teamwork-preview`. Give those a Google after this; they can help you majorly and get you further along the way.

One thing I want to point out about all these workflows, though, is what I call the **GIGO Magnifier** — garbage in, garbage out. If you decide not to be very careful with how you design things, making sure you're designing the right things and framing the problem correctly: once, when we first started using AI, a single session would make a bad implementation; when you have a whole **agentic workflow**, you're going to start creating **catastrophes**. That makes it even more important that you are in the loop of what the heck is going on. As the slide says: *unsupervised swarms generate architectural catastrophes at scale.*

## When not to use EGM; right-sizing; close

*(49:37–51:09 · C0472–C0486)*

As a final thing — two more points: **when not to use EGM.** Don't use it just to fix simple bugs. If you spend 30 minutes talking about a bug that should take an LLM like 30 seconds to fix — because they're really good now — don't do it.

In fact, I would go so far as to say **vibe code — vibe coding is actually great if you use it in the right way.** Start a session and say: *"Implement the fastest, quickest implementation of this tool possible,"* and ram your head as fast as you can into the walls and sharp edges. That's going to teach you the stuff you need to know to explore new areas. Then, when you have your cuts and bruises, you can go back to the Elephant-Goldfish Model and say, *"Hey, I want to implement this,"* and you are much more informed starting that design process. So: **fantastic for prototyping, not for production.**

Also, as we talked about earlier, **right-sizing**: decompose a super big project into smaller feature sizes to implement. You can even frame the project as the implementation of features — just don't try to shoot the moon. We don't have the context windows to shoot the moon yet.

So: feed the Elephant, test it against Goldfish. Come for the speed, stay for the comprehension. *(Jokes about the cheesy closing line, "Your car is ready.")* Thank you! What's up?

## Q&A: research ideation and brainstorming

*(51:18–54:27 · C0487–C0515)*

**Audience question:** I'm wondering how you think about this model in the context of research ideation and concept development in practice. I'm not going into a research project knowing the system-level feature I want to build. I'm trying to push whatever the state of the art is with respect to some methodology, or maybe develop a new methodology. It can get pretty messy — even chatting with an LLM, I have some high-level goal and maybe five potential paths I could imagine achieving it, and I sort of need to try all of them in my estimation of the best order. I'm curious if you feel like that's another phase that's part of this process.

**Brian Suchy:** Yeah — not in this presentation because it hasn't been released yet. Hopefully in the next couple of weeks we're going to release the open-source **Elephant-Goldfish** plugin, which hopefully will work with quad code *[unresolved product name in caption]*, Antigravity, and whatever environment you have. We renamed the Elephant-Goldfish design or context-building session to be called **Elephant-Goldfish Brainstorm**, because I recognize that although this presentation focuses on software engineering, I do research every day in my job.

When I was using this initially, I had the exact same dilemma as you: is there a way to structure how I go about brainstorming the next step for something? I think the context-building part where you're teaching the Elephant can have an almost **Phase 0** quality — where you brainstorm or learn with the Elephant. Say there's a brand-new topic in compilers where Emir *[compiler-related proper noun unverified in caption]* decided they want a new dialect that does something special (I'm coming up with this on the fly). Having a session you *learn* with, and then passing that into teaching the Elephant when you want to turn it into a new design — I think that's super valuable.

I don't have the greatest answer for how to perfectly make a workflow for research yet. But in terms of "Hey, I have five ideas": if you can spend three hours designing a document for how you'll go about *testing* those ideas out and their validity — making an Elephant-Goldfish plan not even for designing what those ideas are, but just for *"Here's a plan for how we're going to evaluate if these are good ideas"* — I think you can get a lot of the way there and save yourself a boatload of time. I don't know if that answered it perfectly, but yeah, it's an open question being figured out.

## Q&A: documentation can also be wrong

*(54:32–56:38 · C0516–C0536)*

**Audience question:** Great talk. *(Brian: "Thank you.")* Essentially we're documenting a process to hand off like a very untrusted contractor. My concern is on documentation — it's sort of the same problem as generating code, right? Things slip in with the specification. Reviewing documentation as a human is a very hard problem. It's easy enough to spot typos; it's maybe medium challenging to look at a sentence and go, "Oh, this doesn't quite say what I wanted to say"; and it's *very* difficult to realize that something hasn't been included in the documentation at all — spotting what's missing requires a lot of thought. So I'd push back slightly on generating `README`s *[caption garbled in C0525: "well, we should generate read these like for I think"]* — the problem is that AI-generated documentation has a lot of challenges in doing that review.

**Brian Suchy:** Yes, it does. To clarify the comment for everyone: "You said, Brian, make all these `README`s — AI makes sloppy code; why isn't it making sloppy documentation where it's missing things here and there?" And the answer is: **you're absolutely right.**

This is an active area to figure out. The best we have right now, in my opinion, is the idea of **auditors** — which again are kind of Goldfish — where you say: *"Hey, here's this `README`, produce an audit report. Look at the code, look at that, and actually confirm that everything there is here and accurate."* And even then — can you really trust it? I think this is an open problem for all of engineering. If people want to work on hard problems, these kinds of questions are going to become increasingly important as we push forward. I don't know the answer, but it's a good question.

## Q&A: verification, human coding, and scale

*(56:43–1:00:25 · C0537–C0579)*

**Audience question:** I have two questions, if that's okay. *(Brian: "Absolutely." Mixed-speaker aside in caption: "So only one purpose. Continue." Audience: "Sorry.")*

First: if I understand correctly, the whole point of the model is to build better, more robust code. I assume at the end of the day you still ultimately have to verify yourself that the code is doing what you want, because even with a design document it might still deviate — or you might not trust it to fully implement what you want. So how does the model reduce that code-review time at the end of the day, if you still have to do it in my eyes?

Second: you mentioned on one of your slides — sorry, *comprehension* is better than speed. If that's the case, wouldn't it be better to do all the idea iteration and design-doc discussion with the agent, and then **write the code yourself**? And if you encounter any problems — like freebie *[participant/name reference unverified in caption]* mentioned earlier, those implementation or engineering decisions that pop up during implementation — you consult the agent and redo the brainstorming session, while ultimately still writing the code *[caption: "writing the book"]*?

**Brian Suchy:** Yeah, that makes sense. To iterate it for the live audience: we made this design document; when the AI implements it, there's still a chance it's going to mess up — and that is true, it probably *will* still mess up. And he followed up by asking: why not just have the human do the implementation, since we did all the big thinking work with the AI?

The answer is: **you can still implement it.** In fact, if you have the time to go about doing it, yeah, you should do it. What I originally wrote in the presentation (and people weren't so enthused) was: *treat all your friends as Goldfish* — hand them your design document and tell them, *"Hey, tell me what this means, iterate it back to me."* The main point I'm getting at is: **every single step here, I think individually with a human doing it rather than an AI Goldfish is going to be better** — at least right now, talking back and forth with your advisor or anybody else building that context is better.

But we have this resource available to us — not infinitely scalable, but a huge, scalable, relatively intelligent resource. This talk is more focused on seeing what we can do with that resource to potentially do more. Remember that PhD thesis I talked about at the beginning? I do it with Elephant-Goldfish — I'd like to say I'm doing a good job with it — **but that is one entire project out of five that I'm simultaneously doing right now.** There is zero way to scale myself to that level to actually code it all day. So I'm trying to figure out how to make these tools work so I can leverage the best resource available to do the most amount of work, applying my knowledge, my judgment, and what I learn. Yeah, it still makes mistakes sometimes, and it's really painful when it makes certain minute mistakes — but gosh darn, it reduces a whole lot of that turmoil way more than you might expect.

## Q&A: AI oscillation and recorded decisions

*(1:00:34–1:03:28 · C0580–C0610)*

**Audience question:** I've encountered a situation where there's a problem in my document *[C0582–C0585 heavily garbled in caption — preserved verbatim in originals/sources/transcript.cleaned.md; see speaker's paraphrase immediately below]*. What I'm trying to say is that it's a statistical machine and doesn't have a solid opinion, so sometimes it changes its sentiment during design-doc iteration, getting to a stage that is endless and meaningless because the AI fluctuates between different opinions and paths. If the conversation gets into that stage, what's the best way to jump out of that cycling and get the best outcome?

**Brian Suchy:** To put the question in my words: sometimes with these AI sessions, you reach a decision point where the AI makes recommendation A, and all of a sudden it tries to do it and says back to you, *"Oh, actually recommendation B was better — let's do that."* Then, *"No, A was better. No, B was better."* And it fluctuates back and forth.

There are two parts to this:

1. **Practical engineering — kill that session.** Seriously, if your session gets polluted, it's polluted. There's no correcting it — no saying, *"Hey, this was wrong, please understand this."* Once it's polluted, it's done for. It's just how LLMs work with attention. Kill it, get your artifacts in order, do a once-over to make sure the junk is cut out, start a new session, and try again.
2. **Underlying design — *Alternatives Considered*.** If it's jumping between two solutions, that's telling you LLMs aren't able to decide this. LLMs feel like magic, but they're not magic — they're just tools, and we need to treat them like that. It's time to dive in, apply your judgment, and figure out that design decision yourself. Once you reach a decision you feel good about, **write it in *Alternatives Considered***: *"Hey, we kept going back and forth on this. Here's the answer. Stop questioning me on it."* Maybe later in implementation it hits a brick wall and you have to start over — way better to start over this week than three months from now.

Does that help answer it? Do you feel satisfied?

## Q&A: adoption, incentives, and final exchange

*(1:03:33–1:08:52 · C0611–C0659)*

**Host / Brian:** Excellent. Any other questions? Yes, we have a question on Zoom — go ahead.

**Online audience question:** I really enjoyed this talk; it was an excellent outline of procedures one can try to follow. The biggest obstacle I see is that it reminds me of *"design your code before you code"* and *"be sure to comment your code well"* — and as humans, we don't want to do this, right? What kind of psychological tricks have you used to get humans to actually follow this procedure, rather than just plunging in because you want to see something work?

**Brian Suchy:** I think there are two parts to that. First, the human element *does* just want to implement. I don't want to comment stuff, I don't want to document stuff — I'm a lazy guy by nature. And as I said earlier, I legitimately think the best thing you can do is **vibe code first** — straight up vibe code first, with the understanding you might be making garbage. Because if it's simple enough and it just works, chalk it up to a win for the big frontier companies. Good job! But hopefully what happens on that vibe code is you get firsthand experience of what happens when you don't document and don't do things right — you start getting your cuts and bruises on fun toy examples, or engineering/researching at a smaller scale where you can make mistakes and get 80–90% of the way there.

**Online audience follow-up:** Quick follow-up — I love the idea of vibe coding first. But then you get cuts and bruises, go back to the drawing board, and you're still going to want to plunge ahead, right? Because we're humans — we recover and want to get something fast again. Do you have any psychological tricks that actually take us through the painful Elephant-Goldfish process, which is going to take a long time?

**Brian Suchy:** Two things on that — honestly, I think about it as **the carrot and the stick.**

- **The carrot** (the pleasant incentive): Using Elephant-Goldfish, there was a talk I gave earlier today about an academic piece of work that's going to become open source eventually, where I surpassed the state of the art in academia — and I had way less experience than the people who published it (I still don't have as much experience; they're extremely smart people). Because I approached it in a principled way with Elephant-Goldfish, my carrot is that at some point in the near future I get to go to the LDB *[conference/venue acronym unverified in caption]* and it's going to be a fun time. You are going to produce better things with this approach — I promise you that — as opposed to just vibe coding.
- **The stick** (the negative incentive): *(Note: I'll get to Peter next.)* On the stick end, when you're out there in industry...

*[Note: 29-second timestamp gap in supplied captions, `1:07:03`–`1:07:32`; exact intervening words unknown.]*

...on a system that goes into production in charge of billion-dollar revenue streams: if a mistake gets made, there's the whole idea of blameless postmortem culture, where they look at the mistake and nobody gets in trouble. That's true for the most part, as long as they genuinely feel learning is happening. But if that blameless postmortem happens and your name is attached to a mistake that gets made over and over again, guess who eventually isn't going to be working at that company anymore? That's a huge stick, at least for me.

Again, you're still going to make mistakes. I don't know a great way to shift the mentality toward wanting to do this first outside of recommending you try it. Personally, I started doing this back around the Gemini 2.5 Pro / Opus 4.5 era, and it was a legitimate step-function improvement. I think the carrot is much stronger than the stick — and I don't have a psychological "one weird trick" beyond: *just try it out.* I think it can get you a lot of miles.

Is that good enough, or do you have any follow-ups?

**Online audience:** No, thank you. Thanks very much — it's a hard problem.

**Brian Suchy:** Yeah. Yes, it is.
