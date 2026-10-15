# Software Engineering with AI: The Elephant Goldfish Model
## Complete supplied transcript: conservative reading and proofreading edition

Source export title: Tech Talk: Software Engineering with AI: The Elephant Goldfish Model by Brian Suchy.

This edition preserves every supplied caption verbatim, in order, including repetitions, false starts, asides, embedded discussion, and the final Q&A. The source warning says: “Auto-generated captions may contain errors.” No audio or video was consulted; no word correction is silently applied. This is complete relative to the supplied export, not proof that the export captures every word of the recording.

Every C identifier and timestamp maps to the original export. Times are associated export labels, not verified start/end times. The qualification “speaker unverified / possibly mixed” applies to EVERY caption C0001–C0659. No speaker identity or turn boundary is assigned. Section titles and “Editorial note” paragraphs are additions, not speech. Notes propose readings or identify unresolved passages; the original caption above them remains authoritative as the supplied text. Full evidence and status appear in transcript-corrections.json. Duplicate timestamps and gaps are retained unchanged.

## Contents

- 1:03 · C0001 · Opening and introduction
- 2:35 · C0017 · Thesis and tools
- 4:40 · C0037 · AI speed, mistakes, and lost judgment
- 6:59 · C0057 · Context drift, the cliff, and the ratio
- 9:32 · C0083 · Car-finding example and ambiguity
- 11:09 · C0099 · Design is the new code; Elephant and Goldfish
- 13:34 · C0123 · Phase 1: context and challenge
- 17:01 · C0159 · Phase 2 introduction
- 17:30 · C0163 · Discussion: scope, duration, and waterfall
- 20:14 · C0190 · The four-part design document
- 24:15 · C0224 · Discussion: intermediate artifacts
- 25:19 · C0236 · Phase 3: Goldfish Protocol
- 27:52 · C0259 · Comprehension test
- 29:10 · C0272 · Hostile critic
- 30:29 · C0285 · Implementation readiness and judgment
- 32:42 · C0306 · Implementation, portability, and mean code review
- 35:31 · C0335 · Documentation and cleanup
- 37:48 · C0356 · Peanuts: documenting existing code
- 39:56 · C0378 · Discussion: repository organization
- 42:00 · C0397 · Takeaways
- 44:51 · C0425 · Discussion: implementation may change the design
- 47:44 · C0454 · Agent swarms and the GIGO magnifier (slide terminology)
- 49:37 · C0472 · When not to use EGM; right-sizing; close
- 51:18 · C0487 · Q&A: research ideation and brainstorming
- 54:32 · C0516 · Q&A: documentation can also be wrong
- 56:43 · C0537 · Q&A: verification, human coding, and scale
- 1:00:34 · C0580 · Q&A: AI oscillation and recorded decisions
- 1:03:33 · C0611 · Q&A: adoption, incentives, and final exchange


## Opening and introduction

### C0001 | 1:03

Oh, let's try that again. Can folks online hear us?

### C0002 | 1:10

Says I'm talking on things. Yes they can.

### C0003 | 1:15

Excellent. All right.

### C0004 | 1:18

Cool. So we will get started. So, uh, welcome again.

### C0005 | 1:24

Thank you from Google. Um, who was giving giving two talks.

Editorial note E001 (not applied): Unresolved introductory wording; do not reconstruct a name.

### C0006 | 1:28

They already gave a talk on research this afternoon.

### C0007 | 1:31

And now he's giving a talk that we call a tech talk and a little more general, uh, computer science student audience, um,

### C0008 | 1:40

where I think you will give us some very useful perspectives on software development using AI within Google or informed by Google.

### C0009 | 1:49

Um, so with that, uh, it's all yours, Brian. Thank you.

### C0010 | 1:53

Uh, first of all, thank you all for attending. I'm so happy to see so many people wanted to come and check out what I wanted to talk about.

### C0011 | 2:01

Um, this talk, hopefully there's going to be some time at the end of this that I can just field any questions if you have a good question during it.

### C0012 | 2:08

Feel free to raise your hand and I'll try and call on you. And at the end, if we have questions on just what I talk about just now, or just, hey,

### C0013 | 2:15

Brian, Google DeepMind stuff, can we like, squeeze you for proprietary information?

### C0014 | 2:19

Don't do it. But I'll just answer general. Like, hey, what's it like being out there and in industry?

### C0015 | 2:25

Happy to do that stuff too. Um, yeah.

### C0016 | 2:29

Let's jump into it. And this is my talk on software engineering with AI.


## Thesis and tools

### C0017 | 2:35

Uh, before I really jump into this talk, I want to just point out right now with AI entering the scene,

### C0018 | 2:42

I kind of feel like we're in the Wild West right now of figuring out what the heck we're supposed to do with this incredible tool at our disposal.

### C0019 | 2:50

And what I'm going to talk about today is an approach to doing this one that we are going to be very soon,

### C0020 | 2:58

making much more publicly available in many different ways.

### C0021 | 3:00

But yeah, this is something that I've just been working on internally and that thousands of Googlers use internally at Google,

### C0022 | 3:08

and that's called the elephant goldfish model. And we're going to get into it and what it means.

### C0023 | 3:12

And if you're curious for more reading, if you look up elephants,

### C0024 | 3:15

goldfish and the New Golden Age of Software Engineering by Dave Remsen, there's a medium article that kind of talks about this as well.

Editorial note E002 (not applied): Slide-supported author name: Dave Rensin. Original caption wording is retained.

### C0025 | 3:22

Oh, there we go. So let's go right to the trace chase for this talk.

Editorial note E003 (not applied): Possibly “chase”; exact phrase unresolved.

### C0026 | 3:28

And actually let me reload this. There we go.

### C0027 | 3:32

I updated it and now it's updated. So the core thesis of what I want to emphasize for software developing with AI is we need to be much more

### C0028 | 3:44

critical with how we go about designing and setting things up before we start letting it loose upon the world.

### C0029 | 3:51

And luckily out there, there's a lot of tools available to us in this talk as well.

### C0030 | 3:56

You're going to hear me say a lot of Google terms like Google anti-gravity or there's this thing called slash boost,

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0031 | 4:02

which is a framework that they use, or there's a thing called teamwork preview.

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0032 | 4:07

Insert your entry for cloud code, Codex, whatever the heck you guys want to use.

Editorial note E004 (not applied): Possibly a product name; retain original pending direct evidence.

### C0033 | 4:13

All applicable here. I'm just going to use the Google terms, and I'll try and translate them when I see the ability to.

### C0034 | 4:21

And if I don't, someone can correct me and be like, hey, that's this thing, Brian. That's fine.

### C0035 | 4:26

And then the final part of the thesis is you. We should all collectively start planning more and slopping less.

### C0036 | 4:34

And I'm going to try and teach you guys at least one way to go about doing that through this topic.


## AI speed, mistakes, and lost judgment

### C0037 | 4:40

And so let's start at the beginning that we all have the fun experience with AI.

### C0038 | 4:46

AI coding genuinely at times feels like magic.

### C0039 | 4:50

And the toy example that I have is there was this PhD thesis, which is a very impressive piece of work,

### C0040 | 4:56

and it took this researcher two whole years to implement his PhD thesis.

### C0041 | 5:02

I took a look at it and said, that's easy, I'm going to do that. And with AI, I legitimately did it in two weeks.

### C0042 | 5:09

And so the nice promise, yes, bigger can do.

### C0043 | 5:15

Let's see how big we can make it. Up.

### C0044 | 5:21

We'll adjust it as we go each slide. The key is what used to take years.

### C0045 | 5:26

Now is only taking weeks to make. That's the promise.

### C0046 | 5:31

But the reality is, you may be inadvertently starting to just mass produce mistakes that are going to just bite you so hard later on.

### C0047 | 5:40

And kind of the catch phrase of it all is, if your bad code rate that you're making is greater than what I call the productive code rate.

### C0048 | 5:49

Whatever project you're working on at some point is just going to collapse underneath the slog of it all.

### C0049 | 5:56

And so at the core of all of this is where did the thinking go?

### C0050 | 6:03

And in the past, before we had AI and all that stuff, we had humans writing every line of code in a code base.

### C0051 | 6:11

And in that was implicitly a lot more than what people originally thought, because every single line that you were writing reflected,

### C0052 | 6:19

at least in a very small part, a bit of judgment that you were placing into this code base where you're setting names for things.

### C0053 | 6:27

You're thinking about edge cases as you're writing things, as well as even just the core architecture of what you're making for a project.

### C0054 | 6:35

And what we inadvertently do when we hand this over to an AI to implement everything, is these little implicit decisions all stack up over time,

### C0055 | 6:46

where we're letting the AI start making those decisions for us, and nobody decided that's what we wanted to do.

### C0056 | 6:53

It's just we had this cool tool and it just did it and it was very convenient for us.


## Context drift, the cliff, and the ratio

### C0057 | 6:59

And so from that, there was kind of three aha moments that at least I had whenever I was interacting with AI.

### C0058 | 7:07

And they were the context drift, what I call the cliff and then the ratio.

### C0059 | 7:12

And so let's start with context drift. I'll even zoom in just to make sure, be nice and read that.

### C0060 | 7:19

So what do I mean by the context drift?

### C0061 | 7:22

If you have these long running sessions now because we have long context windows, you start to really fill them up on a nice and long,

### C0062 | 7:29

complicated project, or you start filling it with stuff that was garbage from before,

### C0063 | 7:34

but you try and salvage the situation and keep things running just for the sake of running,

### C0064 | 7:38

because starting a new session means you have to teach it what you taught it before.

### C0065 | 7:43

And slowly and silently. That AI session that you're using is losing track of the earlier stuff that you talked about,

### C0066 | 7:52

or if it's said something wrong, even if you tell it, hey, that's not right.

### C0067 | 7:56

This is actually right. That's already in the context window. It now just exists as part of your session.

### C0068 | 8:02

And the big pain of it is you spend hours working with your AI just to have to bootstrap this whole thing again to make the right thing.

### C0069 | 8:13

So the other aha moment that I had was what I called the cliff.

### C0070 | 8:17

And the cliff is essentially where your AI is very happy to implement anything you ask it to.

### C0071 | 8:24

And in fact, if it finds an error, this is gonna be like, oh, I can work around that instead of talking to you.

### C0072 | 8:30

And it just keeps going until it tries to fix what you're asking it to do,

### C0073 | 8:34

especially when you start getting to these very big emerging advanced workflows where you just, like, fix this problem.

### C0074 | 8:41

It'll fix it. It just won't tell you that it broke a million things to do that.

### C0075 | 8:46

And then finally, we are starting to pump out code like tomorrow.

### C0076 | 8:52

And I call this the ratio with respect to understanding the code or documenting the code.

### C0077 | 8:57

And there is a huge problem where when we start making way,

### C0078 | 9:04

way more lines of code without documenting that code properly and having good design docs and design decisions being made,

### C0079 | 9:12

eventually you just become completely reliant on the AI to manage its potential mess of a

### C0080 | 9:17

project where you don't even have an understanding of what the heck is going on underneath,

### C0081 | 9:21

and eventually it gets to the point where you might hit a problem that you just

### C0082 | 9:26

simply can't solve anymore because you weren't there intimately at the beginning.


## Car-finding example and ambiguity

### C0083 | 9:32

And so those three aha moments, let me demonstrate it with an example of just the fun toy example of let's buy a car.

### C0084 | 9:40

And this is something that legitimately, like I did when I wanted to buy a new car for my wife.

### C0085 | 9:46

And this isn't the exact pump that I put in, but you would go to any session and you say, hey, I want to find a good car.

Editorial note E005 (not applied): Possibly “prompt”.

### C0086 | 9:52

This is what I want. I want it to be read fast. Best value for my dollar.

Editorial note E006 (not applied): Likely “red”: car color in C0086/C0091; text-highlight color in C0088. The punctuation in C0086 also appears to separate red and fast. Exact syntax remains unverified.

### C0087 | 9:56

And go make me a nice report telling me everything in the industry. Now, there's a lot of things actually wrong with this.

### C0088 | 10:05

Ultimately, I highlight them underneath and read. But good.

Editorial note E006 (not applied): Likely “red”: car color in C0086/C0091; text-highlight color in C0088. The punctuation in C0086 also appears to separate red and fast. Exact syntax remains unverified.

### C0089 | 10:10

What does good mean? I don't know what good means. Good. Means something different for me than it does for you.

### C0090 | 10:15

And the AI gets to assume what it thinks good is in this scenario.

### C0091 | 10:20

Read. What kind of read do you want? Fast? Do you mean?

Editorial note E006 (not applied): Likely “red”: car color in C0086/C0091; text-highlight color in C0088. The punctuation in C0086 also appears to separate red and fast. Exact syntax remains unverified.

### C0092 | 10:24

It just is a really Pippy car that goes from 0 to 60 fast?

Editorial note E007 (not applied): Possibly “peppy”.

### C0093 | 10:28

Are we talking top end speed? What does fast mean? Best value.

### C0094 | 10:33

Well, value is in the eye of the beholder. Are we in a certain target price range or are we in a certain Performance for dollar range.

### C0095 | 10:41

Are we in a random pop up on my computer? Nobody knows.

### C0096 | 10:50

But ultimately, 20 minutes later, you get this really impressive report.

### C0097 | 10:54

Seemingly. But ultimately, it's just a toy result because it has all these implicit things.

### C0098 | 11:00

And yeah, you might find a car that you like. But is that really like the thing that you were designing and trying to optimize for?


## Design is the new code; Elephant and Goldfish

### C0099 | 11:09

I'd argue not. And so that brings me around to what I call and what our group calls design is the new code or the elephant goldfish model.

### C0100 | 11:19

And kind of when AI writes code that design and how you go about designing your whole

### C0101 | 11:25

system and the artifacts that that produces is really the document that then matters.

### C0102 | 11:31

And it really gets down to the core of it, which is we are all extremely capable people.

### C0103 | 11:37

If you are a computer science in northwestern or just at northwestern in general, you're a very capable individual.

### C0104 | 11:45

And your judgment, your intuition and the experience that you bring to the table is not something that you should just be surrendering to AI.

### C0105 | 11:53

It's going to do yourself a huge disservice in the long run,

### C0106 | 11:56

and it's not going to make as good and compelling of a product for you in even the short term.

### C0107 | 12:02

And so let's talk about what design is.

### C0108 | 12:06

The new code or the elephant code model is and jumping into it.

Editorial note E008 (not applied): Likely “Elephant-Goldfish Model”.

### C0109 | 12:11

We call it the elephant goldfish model because there's two characters that play a role in this,

### C0110 | 12:15

or one big character, the elephant and many small goldfish characters.

### C0111 | 12:20

And what the elephant is, is it's this big, long session that you might have.

### C0112 | 12:27

Imagine when you're talking back and forth with an IoT, with an AI, to build a context and understanding of what you want to do.

Editorial note E009 (not applied): Retain as possible hesitation or ASR error.

### C0113 | 12:36

And then these goldfish are a bunch of things that are brand new sessions,

### C0114 | 12:40

and their job is to make you look like an idiot and tear apart everything that you thought when you were designing your design.

### C0115 | 12:48

And it does so in many different ways, and it operates like a goldfish with three second memory, because they're short lived and they go away.

### C0116 | 12:55

And the elephant, he never forgets. He's your buddy through the whole process to kind of walk you through making a good design.

### C0117 | 13:01

And so the tagline, again, keep the elephant tested against the goldfish.

### C0118 | 13:07

And so there's four phases to the GM process. I'm not going to talk about phase four, which is implement that much in depth.

Editorial note E010 (not applied): Likely “EGM”.

### C0119 | 13:14

But it's growing the elephant designing with the elephant, the goldfish protocol,

### C0120 | 13:19

which is where I think a lot of magic is, and then the implementation,

### C0121 | 13:23

which is hopefully by the end of phases one through three, you have something that you literally could hand to an AI and say,

### C0122 | 13:29

vibe, code this for me and they'll be able to do it pretty darn well.


## Phase 1: context and challenge

### C0123 | 13:34

So let's start with that phase one teaching the elephant and preparing the ground.

### C0124 | 13:40

So step one, you want to start teaching the AI about the problem that you're trying to solve or the world that you're dealing with.

### C0125 | 13:49

And this is something as simple as, hey, here's my code base.

### C0126 | 13:53

Please read the code base and tell it back to me in plain English what it's all about.

### C0127 | 14:00

And if there's something ambiguous, ask me about it.

### C0128 | 14:03

And you're doing this because you want to start trying to clear up ambiguity earlier on, and you want it to explain to you.

### C0129 | 14:11

So it's in the session context as well.

### C0130 | 14:13

Anything that may be ambiguous, because finding errors at minute one can save you lots of time at the end of month one.

### C0131 | 14:21

And so the car finder fun example, you're surveying the segment of classifications.

### C0132 | 14:26

All the dealer networks go into Craigslist XYZ. Look at all those things.

### C0133 | 14:31

And an important thing that I want to distinguish. There's no coding at this phase.

### C0134 | 14:36

In fact, there's no coding. In any of the phases that I'm talking about today.

### C0135 | 14:40

You're not creating code. You're going to just have a design discussion about what you want to see happen.

### C0136 | 14:47

And again, from that earlier example, for example, it's saying define good car.

### C0137 | 14:52

For whom does that mean user new focus on performance or reliability.

Editorial note E011 (not applied): Possibly “used or new”.

### C0138 | 14:56

And these are the things that you want to start trying to dig in with the AI.

### C0139 | 15:00

And if you can't think of these questions to ask, ask the AI to try and find those questions to ask you.

### C0140 | 15:06

Every little detail that you uncurl as you start doing this is going to benefit you later on.

### C0141 | 15:16

The next phase of phase one is to start challenging your AI.

### C0142 | 15:19

So I'm sure you've seen all the memes where you just say like, oh, you're such an idiot, you don't know what you're doing, you should do this.

### C0143 | 15:27

And then it goes, great idea, you're so great, You don't want that from your AI.

### C0144 | 15:32

You don't want someone who's self validating you all the time.

### C0145 | 15:35

Sure, I like to be told that I'm fantastic and a genius and then whatever else, but oh my goodness.

### C0146 | 15:44

Oh golly. All right. But you don't want it to be a sycophant.

### C0147 | 15:50

You want it. And you can even ask it this in your chat prompt if you're using just a chat interface.

### C0148 | 15:55

You can ask it to say, don't accept anything I say as fact.

### C0149 | 16:00

Challenge me on things. Make sure that I actually know what I'm talking about and it will do it.

### C0150 | 16:05

You can ask it whenever it makes a claim to you. Toss it back at the AI.

### C0151 | 16:10

This is your partner. The elephant is your partner that you're growing with.

### C0152 | 16:14

Ask it to explain itself. You should be asking it these questions one.

### C0153 | 16:18

You're going to learn more. And two, you might uncover something important. And again I want to emphasize more prose.

### C0154 | 16:25

Not Python no coding yet. voting bad at least.

Editorial note E012 (not applied): Possibly “coding bad”.

### C0155 | 16:30

At this point, you want to be focusing on system level designs, but you can ask it to maybe start architecting things.

### C0156 | 16:39

Start thinking about, hey, if you're setting up this car system, you're probably going to want to be developing something to crawl websites.

### C0157 | 16:47

Oh, you might want to be thinking about something for applying filters to all of these websites that we're going to crawl pricing scraper.

### C0158 | 16:55

You see all these things and then oh yeah. Add mileage depreciation estimation. Sure.


## Phase 2 introduction

### C0159 | 17:01

So as we continue on, we then move on to phase two, which earlier on was saying writing the design document with the elephant.

### C0160 | 17:11

Now anecdotally and this does change depending on how big of a project you're undertaking.

### C0161 | 17:18

That first phase that I talked about, you should spend at least 30 minutes doing it.

### C0162 | 17:23

You should be going back and forth trying to uncover things, not to write a design document, yet just to have it understand your world.


## Discussion: scope, duration, and waterfall

### C0163 | 17:30

Yes. In fact, I wasn't sure. If you ask your questions during the talk.

### C0164 | 17:34

I can save it till after. No, for my man. Yeah, I'm just wondering.

Editorial note E013 (not applied): Unresolved invitation to ask a question; retain.

### C0165 | 17:37

I mean, presumably, you know, these are projects that people are working on over the course of weeks or months.

### C0166 | 17:44

Um, yep. Is it like the timeline for this, this session that you're describing?

### C0167 | 17:49

Is this something that you would do every time you sit down to start work?

### C0168 | 17:53

Or I could imagine over the course of a month,

### C0169 | 17:56

the context of the conversation with the elephant becoming super large and actually probably outdated as well.

### C0170 | 18:03

That is a great observation. So the question that he had asked was, I had mentioned that this was a 30 minute conversation anecdotally,

### C0171 | 18:11

and he was asking, well, does this apply to a project that you're working on over the course of months?

### C0172 | 18:16

That elephant's going to get huge or outdated or whatever else? Does that summarize it relatively accurately?

### C0173 | 18:20

Yeah. That's it.

### C0174 | 18:21

So later on in the talk I'm going to talk about where elephant goldfish is applicable, but in terms of when you actually want to use it.

### C0175 | 18:32

And the granularity is not necessarily just project size, you want to think about it more as like a feature of a project size.

### C0176 | 18:40

So like something that might be a week long, but you can also use elephant goldfish to plan entire projects,

### C0177 | 18:47

and you can break things down into smaller modules to then implement with other elephant goldfish sections.

### C0178 | 18:54

Um, yes. Peter. So why isn't this just waterfall but with AI?

### C0179 | 19:02

Peter made a very great observation that this is waterfall with AI.

### C0180 | 19:07

I disagree with you. Yeah. In my.

Editorial note E014 (not applied): Do not change “disagree” into “agree” or rewrite the following garble.

### C0181 | 19:16

Fancy approach, that is actually, in a way, what we are trying to enforce Waterfall spectrum and development.

Editorial note E014 (not applied): Do not change “disagree” into “agree” or rewrite the following garble.

### C0182 | 19:25

What are some of these methods that we are introducing now with AI at Google is legitimately in the sense reinventing the wheel for the modern day.

### C0183 | 19:36

When and this is getting into an aside and his question was, why is this not the waterfall model?

### C0184 | 19:41

It kind of is the waterfall waterfall model and the thing that we now have available

### C0185 | 19:46

to us now that we're not all just diving into purely just coding all the time,

### C0186 | 19:50

is we can now start reviving and genuinely implementing the best software engineering practices that already exists.

### C0187 | 19:57

Except we have an AI now to do some of like the monotonous work that nobody wanted

### C0188 | 20:03

to do and then kept in their head and had their own secret bit of work in there.

### C0189 | 20:07

But yes, this is a form of the waterfall model, so you nailed it on the head.


## The four-part design document

### C0190 | 20:14

Okay. Um, so where I was at was we were getting to designing with the elephant or phase two, and it all culminates in something called the document.

### C0191 | 20:26

The whole part of this is we have our nicely trained or nicely concept elephant that we have been talking to back and forth about making our design,

### C0192 | 20:37

and ultimately we want to distill that information into a document because we ultimately want to implement stuff.

### C0193 | 20:44

We're engineers, software engineers, or any kind of engineers, even computer scientists or engineers, uh, and we want to make something with it.

### C0194 | 20:52

And so you make a document, a design document, and we call it the elephant goldfish bottle design document.

Editorial note E015 (not applied): Likely “elephant goldfish model design document”.

### C0195 | 21:00

And it has four main parts. The first part is the problem.

### C0196 | 21:04

And what we ask is that you have the AI as part of making this document.

### C0197 | 21:10

Or you can write it yourself, which is also very valuable in plain English.

### C0198 | 21:15

No acronyms, no tech talk or anything like that.

### C0199 | 21:19

Describe your problem in 3 to 5 sentences and describe how you're solving it and the importance of this.

### C0200 | 21:28

If you're having an AI do it or for yourself doing it is it really forces you to get to the core of the problem of what you're trying to solve.

### C0201 | 21:36

And if you're not able to really make this statement.

### C0202 | 21:41

Do you have a good grasp on what you're actually doing? And if not, that's okay.

### C0203 | 21:47

Talk to the AI more. If you do have it. Proceed to stage two.

### C0204 | 21:52

Stage two again with this elephant, because it will generate great ideas because you have this context which partner that you've been working with.

Editorial note E016 (not applied): Possibly “context-rich partner”.

### C0205 | 22:00

Make a technical plan. Have it give its thought of what the solution should look like.

### C0206 | 22:05

There's interfaces you need to set up. How is the data going to flow back and forth again?

### C0207 | 22:11

Keep it light on the acronyms and everything that you want to name it.

### C0208 | 22:14

I love naming things and giving things names, but it should be something that I should be able to ultimately hand to somebody else,

### C0209 | 22:20

and they should be able to understand it too, and help it start putting all of the pieces of the puzzle together.

### C0210 | 22:29

And that brings us to phase three. Once you have a technical design that you can look at and generally say, yeah, this looks about right.

Editorial note E017 (not applied): Keep “phase three”; annotate that context here concerns the third document section, Alternatives, not necessarily overall Phase 3.

### C0211 | 22:36

Like my car design system has these web scrapers, it's going to store it in this database and do these things with it.

### C0212 | 22:46

The next part is alternatives. Uh, this part, although seemingly at least my opinion at many times seems the least important,

### C0213 | 22:54

it ends up being extremely important later on in implementation.

### C0214 | 22:58

And what you want to do in this section is explicitly start discussing things that you chose not to do with your design decisions,

### C0215 | 23:06

because when you explicitly dictate out, don't do these things.

### C0216 | 23:12

We chose not to do this because x y, z YZ1. That's more things that are being obfuscated.

Editorial note E018 (not applied): No confident restoration.

### C0217 | 23:19

But two when you eventually hand off this polished design document, off to the next implementer.

### C0218 | 23:27

If it hits roadblocks, guess what? It's not going to do, then it's not going to take these alternative and try and shortcut these approaches,

### C0219 | 23:34

because that's going to break your design in the long run. And then finally the implementation plan which is not coding.

### C0220 | 23:44

You want to have to try and actually enumerate what every single file is going to look like, almost like you're building a true blueprint of things.

### C0221 | 23:53

And ultimately this entire document, when you put it together, the ultimate goal of what we're trying to do is no longer have an AI code for us,

### C0222 | 24:02

but rather have an AI try and transcribe this document into a piece of code instead.

### C0223 | 24:10

So that's phase two. And once we have this document.


## Discussion: intermediate artifacts

### C0224 | 24:15

Yes. Question for these pages. And these steps that you shared for each step.

### C0225 | 24:19

Would there be an artifact created after we do those discussions?

### C0226 | 24:24

Technically, yes. And I will insert it now. I thought I had updated it, but I didn't have it updated.

### C0227 | 24:31

We are going to be releasing an open source plugin that explicitly gives an artifact out for each of these phases,

### C0228 | 24:37

so you can stop and bootstrap up in the middle of it. But yes, to briefly go over what each one would be.

### C0229 | 24:43

So phase one, the output, we call it the concepts brief, but basically it's a huge data dump of everything you talked about.

### C0230 | 24:50

And it's something that is large enough to the point where you should be able to take that artifact,

### C0231 | 24:57

dump it into a brand new LM session and say like, hey, this is what I was talking about.

Editorial note E019 (not applied): Possibly “LLM”.

### C0232 | 25:01

Can I keep talking about this with you? And then you keep your conversation going?

### C0233 | 25:05

At the end of phase two, you have the first draft of the design document,

### C0234 | 25:10

and that is going to ultimately be the document that you hand off when you finally want to implement.

### C0235 | 25:15

But it's going to go through some changes that I'm going to get into,


## Phase 3: Goldfish Protocol

### C0236 | 25:19

and that those changes bring me to phase three, which is called the Goldfish Protocol.

### C0237 | 25:26

And essentially what we're doing in this phase is we created what we believe to be a pretty darn good design document.

### C0238 | 25:35

And you know what? You'd probably be 80 to 90% correct in so many cases.

### C0239 | 25:44

Excellent. But the reason that we have these goldfish and again, as a reminder of what goldfish are, is they are these short, brand new,

### C0240 | 25:56

you can call them sub agent sessions or just brand new conversations where you provide

### C0241 | 26:00

this document and you want to attack your design document with it in many different ways.

### C0242 | 26:05

And the reason for this is twofold. One.

### C0243 | 26:09

Getting a brand new reviewer to look at your document means that it doesn't have any context that could get polluted from your main elephant context,

### C0244 | 26:19

where let's just say you ask it, hey, review this thing for X, Y, and Z, and it comes up with some crazy critique that it's going to come up with.

### C0245 | 26:27

You can choose to ignore that critique because you're going to read the critiques and not pollute your main session.

### C0246 | 26:32

But more importantly than the the polluting of the main session is the bias control of things.

### C0247 | 26:41

And what I mean by that is inadvertently, when we made the very first document that we made with our elephant,

### C0248 | 26:48

we implicitly trained the elephant to have the same biases and blind spots that we had as we train the sessions, hopefully.

### C0249 | 26:57

And that's by design, we want them to kind of have almost an extension of us for what we're trying to do and implement what we want.

### C0250 | 27:05

And so we bring in these goldfish which have no care for what happened before in these conversations,

### C0251 | 27:11

no secret understandings that were like, of course, this thing is part of it.

### C0252 | 27:14

That doesn't need to be in the design dock.

Editorial note E020 (not applied): Likely “design doc”.

### C0253 | 27:16

And we hand it to these stateless goldfish to just look at the design document and evaluate it for purposes X, Y or z.

### C0254 | 27:25

And so it's going to help catch a bunch of assumptions that we made.

### C0255 | 27:30

And again, if the AI has to guess if your document is not done or shouldn't be done.

Editorial note E021 (not applied): Possibly a repeated “if” in the caption; preserve wording.

### C0256 | 27:39

And so here's an example of three tasks that exist.

### C0257 | 27:44

But there is a whole suite of different types of tests that you can run.

### C0258 | 27:47

But from a very high level they all wrap around kind of these three functions.


## Comprehension test

### C0259 | 27:52

So the first one is comprehension. And this is the first test that you should run when you're going through the goldfish model.

### C0260 | 27:59

And you say hey there, brand new chat session.

### C0261 | 28:03

Here's my document which is an artifact. Read it and tell me what it's trying to do and be as detailed as possible.

### C0262 | 28:10

Do not guess my intention and the intent of this part, as you see in the car example,

### C0263 | 28:16

is you want it to read back to you and tell you in plain English like,

### C0264 | 28:20

hey, you're doing this thing where you're finding the best motorcycle available to you, Brian.

### C0265 | 28:25

And then you stop for saying, you say, I wasn't talking about motorcycles, I was talking about cars.

### C0266 | 28:31

And you go back to your design document and you realize, oh, in this conversation the entire time,

### C0267 | 28:36

I assume we were talking about cars because I was talking about gas mileage. I was talking about colors and speed.

### C0268 | 28:43

And you never dictated that cars was what you were looking for, for what you wanted.

### C0269 | 28:48

And even the same brands and all that stuff. And you want to go through potentially multiple iterations of this comprehension of having it

### C0270 | 28:57

explain it back to you until you genuinely start getting multiple responses that are saying,

### C0271 | 29:02

yeah, we are talking about the same thing, and you can update that design doc as you go through this first step.


## Hostile critic

### C0272 | 29:10

That brings us to the next one, which is the hostile critic.

### C0273 | 29:14

And again, this can take place in many different ways. I'm having one that talks about like failure modes, concurrency and race conditions.

### C0274 | 29:22

This could be something as simple as, hey, I feel like this person is stealing work from other people.

### C0275 | 29:27

Tell me the projects that he stole his work from and it can search the web for you and say like, oh yeah, this car finder thing.

### C0276 | 29:34

Like, this guy built a whole API already on GitHub that already does 90% of what you want.

### C0277 | 29:42

Guess what? We're computer scientists. We love stealing from each other and just say that like, oh yeah, third party.

### C0278 | 29:46

It's awesome. You should use their stuff, reuse engineering things if you can, because you ain't going to need it.

### C0279 | 29:53

And you don't need to reinvent the wheel sometimes.

### C0280 | 29:56

Or in the hostile critic case, audit the doc for failure modes, specific failure modes, Or hey, goldfish,

### C0281 | 30:03

look at just concurrency issues that you could see arising with the stock, and tell me how the Doc addresses those current concurrency issues.

Editorial note E022 (not applied): Possibly “with this doc”.

### C0282 | 30:10

And if it doesn't address them, maybe it's the time to start inserting your judgment on how it should do that again.

### C0283 | 30:17

Examples. Depreciation. Mileage. Scaling is linear. Maybe it should be exponential.

### C0284 | 30:22

I don't know. And then once you go through multiple iterations of these types of goldfish,


## Implementation readiness and judgment

### C0285 | 30:29

you bring yourself to the final goldfish, which is what I call the implementation readiness goldfish.

### C0286 | 30:34

And this one gets as close as possible to coding without actually coding, which you can say go away.

### C0287 | 30:42

There we go.

### C0288 | 30:43

You can say, hey, goldfish, given only this design, doc, actually write out all the code for me and tell me if it's going to compile or not.

### C0289 | 30:56

And the intention of this is to have it literally start trying to write that code.

### C0290 | 31:02

You can have an attempt to write the code, but find the errors with compilers or dependencies that you might need, or figuring out type signatures.

### C0291 | 31:11

Oh, you were saying, oh yeah, we're going to track the odometer,

### C0292 | 31:14

but you didn't tell me if it was floating pointer int you need to tell me what you want specifically.

Editorial note E023 (not applied): Likely “floating point or int” / “ints and floating points”.

### C0293 | 31:20

And you can be really pedantic and go down into instant floating points if you want.

Editorial note E023 (not applied): Likely “floating point or int” / “ints and floating points”.

### C0294 | 31:25

If you feel like it's not important, your judgment is the job.

### C0295 | 31:29

Now, if you judge that, you don't need to tell it to do floating point or int, you don't have to do that,

### C0296 | 31:34

but you want to give the AI the opportunity to let you make that decision rather than it making it for you.

### C0297 | 31:42

So as I was saying before, these goldfish, you can run them again and again and again and again and again and again,

### C0298 | 31:53

and you should loop through it as many times until you feel like you have something that is bulletproof.

### C0299 | 32:01

And even then, it may not be bulletproof, but gosh darn, it's going to be way better than what it was before.

### C0300 | 32:08

And you're making sure that you're covering all these unaddressed things that might have cropped up.

### C0301 | 32:14

And I want to note you can drive yourself crazy, because eyes are really good at continuing to find just random,

Editorial note E024 (not applied): Likely “AIs”.

### C0302 | 32:20

nitpicky things, so you can also stop at any time.

### C0303 | 32:26

Again, we are all extremely capable people in this room. Judgment is your job and if you judge that is good enough.

### C0304 | 32:34

Then it's time to then move on and you can't stop it.

Editorial note E025 (not applied): Retain; do not reverse the negation.

### C0305 | 32:37

Or if it all tells you, hey, everything's good. Like the goldfish won't cover everything.


## Implementation, portability, and mean code review

### C0306 | 32:42

Godspeed to you. Move ahead. And that brings us to the short phase of implementation, where hopefully with this design document now,

### C0307 | 32:52

where dictates the technical implementations, where it tries to build all those interfaces.

### C0308 | 32:57

We're no longer dealing with an AI writing code for you.

### C0309 | 33:01

Hopefully at this point you are now having the AI literally provide a transcription service for you,

### C0310 | 33:08

where you've put all that thought and engineering into that design dock, that it now becomes a much simpler step to go forward.

Editorial note E020 (not applied): Likely “design doc”.

### C0311 | 33:16

And in the past, I argued insert whatever you want.

### C0312 | 33:20

It's like you could hand this off to Gemini flash lights or what's the really bad one,

Editorial note E026 (not applied): Model/product names unresolved; do not replace with guessed names or versions.

### C0313 | 33:28

haiku or whatever the original ChatGPT were or whatever, and it should be able to kind of do this pretty darn well.

### C0314 | 33:36

I don't recommend actually doing this use like the better models,

### C0315 | 33:39

but like you should be able to implement it with that kind of stuff and it shouldn't be too bad.

### C0316 | 33:45

And the best part is you also now have a design dock to work from.

Editorial note E020 (not applied): Likely “design doc”.

### C0317 | 33:50

So let's just say you handed this thing off to Opus or Fable or whatever the heck you guys have access to,

Editorial note E026 (not applied): Model/product names unresolved; do not replace with guessed names or versions.

### C0318 | 33:57

or Gemini for Argonne, shout out we're number one again! Uh.

Editorial note E026 (not applied): Model/product names unresolved; do not replace with guessed names or versions.

### C0319 | 34:03

Let's say you hand it off to that and you hit your quota limit for the day, and it's just like, see you later.

### C0320 | 34:08

Bye. Well, you have this design, doc.

### C0321 | 34:12

Now, if you wanted to just start a new session where.

### C0322 | 34:16

Oh, I was using quad code, and now let's just go over to, like, anti-gravity or whatever else that gives me different quote up.

Editorial note E004 (not applied): Possibly a product name; retain original pending direct evidence.

Editorial note E027 (not applied): Likely “quota”.

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0323 | 34:23

You have the design doc, it has the code. You just hand it back to the design doc and say, hey, this is partially completed.

### C0324 | 34:28

Here's the design doc. Keep going. Guess what? It does work.

### C0325 | 34:33

Test it. Anecdotally it works. And so that's the main point.

### C0326 | 34:39

The implementation hopefully isn't a problem as much anymore. You can just let it rest and go.

### C0327 | 34:46

And then finally when you're done there's another goldfish called the mean code review.

### C0328 | 34:51

and the quote that was literally given for the first one that was ever written of this goldfish model was.

### C0329 | 34:57

I have a strong intuition that this code is a poor quality. Please tear it to shreds and tell me all the way it sucks.

### C0330 | 35:04

Honestly, that helps out a lot.

### C0331 | 35:07

And in a lot of new frameworks they have like these auditing and reviewer tools very much in the same vein as this kind of stuff.

### C0332 | 35:15

But yeah, have it review your code and be super mean.

### C0333 | 35:18

It has the document. It's another goldfish. All of these things are made to just help you make the best thing you can make.

### C0334 | 35:25

And yeah, there's something with floating point currency and pricing scrapers.


## Documentation and cleanup

### C0335 | 35:31

Fantastic. And then finally, the thing that I recommend is a nice cleanup phase when you actually do end up implementing the code.

### C0336 | 35:42

Come on now. There's a zoom thing.

### C0337 | 35:46

Oh, yeah. You guys can see it. Okay.

### C0338 | 35:51

What are we doing here? You should drag it out. I'm just going to go back to this.

### C0339 | 35:56

All right. When you finally finish your implementation code, review it and everything else.

### C0340 | 36:01

What you should do at the end, because it's literally almost free. Now have the AI that implemented it.

### C0341 | 36:07

Make a Readme file for you. Have it explain what it implemented in the directories that it implemented it in.

### C0342 | 36:14

Because you can either have your elephant that you were working with before, create or modify an existing Readme.

### C0343 | 36:18

That happened because you're adding a brand new feature to your project or start it up from scratch,

### C0344 | 36:23

and that will help you so much more later on when you want to add another new feature to your project,

### C0345 | 36:30

because you can then have that elephant start reading the readme that you vetted to help have a much better understanding of what you were doing.

### C0346 | 36:38

And again, I would argue so much so that those design documents that you made make a new directory in your

### C0347 | 36:45

project called Design Documents and have it dump those files in there with all of the stuff in AI.

### C0348 | 36:51

It's just markdown files. It's not that much lines of code and code is free at this point.

### C0349 | 36:56

Just dump those design documents. Have those Readme.

### C0350 | 36:59

These documentation is super free now, and if you inject yourself now in those parts of code development,

### C0351 | 37:07

it's going to save you boatloads of time later on. And I go so far as to say it should be new required source code to have a README.md file.

### C0352 | 37:18

I stand by it. It's probably a good idea to have this stuff. Documenting code is good.

### C0353 | 37:24

And so at the end of all this, what you should have now is working reviewed code from at least the goldfish that passed that mean code review.

### C0354 | 37:31

You should have a Readme file and design documents that give you durable knowledge basis for future sessions,

### C0355 | 37:37

and any new AI that you toss at your code base should be able to explore it and just learn what you're trying to do way quicker than before.


## Peanuts: documenting existing code

### C0356 | 37:48

Um, and now getting into some of the epilog things for it before we wrap up everything.

### C0357 | 37:54

Um, there's this thing called peanuts, and, hey, because we're dealing with elephants,

### C0358 | 37:58

basically all this is about is, hey, you can do this to stuff that already exists in your code base.

### C0359 | 38:04

We have a genetic swarms. Now, you can straight up go to it and say, hey, AI agent,

Editorial note E028 (not applied): Slide-supported reading: “agentic swarms”. Original caption wording is retained.

### C0360 | 38:11

please look at my car finder directory and create a Readme that explains of all the source code in this directory is doing,

### C0361 | 38:16

and you can recursively shoot that down your entire project directory line and have it mass produce a bunch of Readme files.

### C0362 | 38:24

Now those Readme files need to be reviewed by you because your judgment is key.

### C0363 | 38:30

And a very brief study that now probably out of date, maybe A has gotten better.

Editorial note E029 (not applied): Possibly “maybe AI has gotten better”.

### C0364 | 38:36

Maybe it's gotten even worse. We haven't updated it about 50% of all AI generated Readme.

### C0365 | 38:43

These need a significant correction. Not just minor corrections, but a significant one.

### C0366 | 38:49

Maybe it's gotten better with how things have gone now, but this is something where you make it a team effort,

### C0367 | 38:54

and I'll just practically say Doctor Linda's project that he works on is Nautilus.

Editorial note E030 (not applied): Personal name unresolved.

### C0368 | 38:59

That thing is huge. I would never wish upon my enemy to have them read through every single read me that would be generated by an AI making it.

### C0369 | 39:07

But what I would wish upon him is him delegating to him and all of his students to

### C0370 | 39:14

spend one week or a couple files a day reading through a readme and confirming it.

### C0371 | 39:19

And I think that would go so many miles forward to just helping out bootstrapping.

### C0372 | 39:25

And yeah, the fun thing is motorcycle pricing scraper. This is a car, not a motorcycle.

### C0373 | 39:30

And ultimately, this is a very recursive process. You generate the README.md of the lowest leaf directories.

### C0374 | 39:37

And guess what the next directory phase up just needs to read the readme.

### C0375 | 39:41

It doesn't need to read the source code that was already there.

### C0376 | 39:43

Just reads the readme to make the next Readme file, and you work your way up to the top level of the directory.

### C0377 | 39:51

All right. So for takeaways and next steps.


## Discussion: repository organization

### C0378 | 39:56

The biggest takeaway that I want you guys yes I see a question. Um what if your project isn't organized in terms of these sorts of directories.

### C0379 | 40:06

Great question. So. Before I answer, could you give me an example of what you're thinking of more specialized.

### C0380 | 40:15

Like let's say that you just organize it in a way that you as a human being, like like do you think you should ask the AI like, hey,

### C0381 | 40:22

can you first reorganize this entire software repository in a way that would be convenient for this thing I will subsequently ask you to do?

### C0382 | 40:30

Um, but like, uh, yeah.

### C0383 | 40:34

I don't know if, like, the recommendation you're giving, it seems like a particular directory structure.

### C0384 | 40:39

Yeah, that's a great question. So just to reiterate for the online audience,

### C0385 | 40:43

what he was asking about is what about things that don't naturally fit into the structure of that top level directory document?

### C0386 | 40:51

And I think the answer is kind of multi-part, in which one,

### C0387 | 40:56

in many cases with software engineering designs where you are expanding and coordinating with multiple groups,

### C0388 | 41:03

things do naturally tend to flow towards structures like this.

### C0389 | 41:08

But then the second part is there is genuine parts where it's just like, hey, for me person,

### C0390 | 41:14

I just work this way and this isn't something that's going to be a huge project that's going to be taken on by all the people,

### C0391 | 41:20

should have the ambition for that. But maybe you do work in a specific, different way.

### C0392 | 41:27

I would say at a bare minimum,

### C0393 | 41:29

having a centralized location for those design documents organized by some sort of project independent of the code is something worth having.

### C0394 | 41:38

I think it is an open question for figuring out how to match it to the structure of the stuff you code with,

### C0395 | 41:44

but having at least a centralized location that even an AI can then go look at and try and understand what's going on in your special setup,

### C0396 | 41:53

that is very important. Yes. Good question. Um, getting back to the key takeaways.


## Takeaways

### C0397 | 42:00

The biggest thing that I want people to come away with out of anything else in this talk is that judgment is the job.

### C0398 | 42:08

At this point, we've all seen Llms do crazy stuff, and our jobs as computer scientists are no longer just ripping out lines of code,

### C0399 | 42:19

where now we have to use our smarts and our intellect and our ability to design and think, to actually apply our judgment to what we're doing.

### C0400 | 42:30

And whenever we choose to surrender that judgment. That's where I think we have a lot of the problems currently going on in the Arab world.

Editorial note E031 (not applied): Likely “AI world”; preserve original because the actual speech has not been heard.

### C0401 | 42:39

Again, comprehension is greater than speed.

### C0402 | 42:41

I don't care if you can fork off a thousand different agents to all attack this problem, and they're all coordinating really well together.

### C0403 | 42:48

If you don't understand what it's going to do, it may not be today, but at some point things will topple over and not work out.

### C0404 | 42:55

An intent over binary. Same words, different. Same sentence, different words and durable contexts.

Editorial note E048 (not applied): Slide-supported terms: “Intent Over Binary” and “Durable Context”; do not replace the rest of the spoken caption.

### C0405 | 43:03

Build that documentation. Documenting code is something that has been super repressed for all time in computer science.

### C0406 | 43:10

I'm the biggest guilty party probably around, but now that we have the time to do it and it's almost free to do, we should be doing it.

### C0407 | 43:19

And then again, things that are out there today are in anti-gravity.

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0408 | 43:24

Make your translation as needed for your development environment. There's things like boost that exist,

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0409 | 43:29

that are authentic environments that have these reviewers and auditors attached and implementer one and implementer two.

Editorial note E032 (not applied): Likely “agentic environments” / “agentic workflow”.

### C0410 | 43:37

You can try and hijack those if you use something like boost or any cloud equivalent and things like that.

### C0411 | 43:42

You can tell it like, hey, go read the elephant goldfish article or don't even do that.

### C0412 | 43:47

Just say like, hey, I have this idea, I want you to press me on it.

### C0413 | 43:51

And we're also going to review it with sub agents, spawn sub agents review my stuff.

### C0414 | 43:58

And another thing I recommend. Pick a peanut. Start small.

### C0415 | 44:02

Don't don't decide to take the entire Nautilus code base and say we're going to do everything all at once.

### C0416 | 44:07

Take a small little subsection of a larger project and say,

### C0417 | 44:10

I'm going to start with this nice little corner to get myself started with spec driven development,

### C0418 | 44:15

which is kind of what this is, and then critique first.

### C0419 | 44:20

Place it into an AI session and say, tear this apart. There's no pride here.

### C0420 | 44:24

If the AI really upsets you and makes you feel bad, kill it.

### C0421 | 44:30

What's it going to do? Maybe I'll live to regret that.

### C0422 | 44:34

Years. I'll be on the trial. So again, the complete picture.

### C0423 | 44:41

Phase one. We're teaching our new elephant pal. Phase two.

### C0424 | 44:45

We're now designing a design document with our elephant pal that has our biases and judgment.


## Discussion: implementation may change the design

### C0425 | 44:51

Yes. What's up? So the design document, like how precise is it?

### C0426 | 44:56

Like, I feel like even if I could come up with, like, the a good design document ahead of time, I give it to a model to go implement it.

### C0427 | 45:04

There are some challenges and some problems you might have during implementation.

### C0428 | 45:09

They're going to require you to make different decisions. Absolutely.

### C0429 | 45:12

So is this more of like a like a loop or would you be between like phases two, three and four?

### C0430 | 45:23

Six quick or so you will be split between phases two and three.

Editorial note E033 (not applied): Unresolved start of answer.

### C0431 | 45:26

But phase four should be the full fledged design document.

Editorial note E034 (not applied): Preserve as spoken-text candidate; do not harmonize phase labels.

### C0432 | 45:31

What I had presented in phase two was more of a generic template.

### C0433 | 45:35

I think it covers 90% of use cases. And also just to reiterate the question, he was saying, if I'm correct,

### C0434 | 45:43

that there's different problems essentially that may require different designs and things might

### C0435 | 45:48

change over time and things are more complex than what you're just presenting the drawing.

### C0436 | 45:53

Is that accurate or did I miss something? Well, sorry. I'm pretty much saying that you can get the design document correct.

### C0437 | 46:00

Yes, you may think that's correct,

### C0438 | 46:02

but there are some problems that you may encounter during implementation that are going to require further refinements to your design document.

### C0439 | 46:09

Excellent. The correction to that is you might have the bulletproof design document when it comes to implementation.

### C0440 | 46:17

There still might be things that pop up and dealing with that.

### C0441 | 46:21

Yeah, I guess in some ways phase four, if you make a significant enough change, well, I'd ask yourself one of two things.

### C0442 | 46:28

One, is this a change that genuinely was something ambiguous that should have been caught?

### C0443 | 46:34

If the answer is no, like nobody could have seen this coming. It's time to update the design doc.

### C0444 | 46:40

If the answer is oh, maybe it was something that should have been caught by the ambiguity.

### C0445 | 46:45

Maybe it's time to go back to phase two, scrap the implementation and start again.

### C0446 | 46:50

And the thing is, it's cheap now to scrap the implementation and start again, because you have that design doc and you can say,

### C0447 | 46:57

hey, it started doing this thing and you suck because XYZ, like, why didn't we not think about that?

### C0448 | 47:04

And then that nice AI session, we'll say, you're absolutely right, I didn't do this right.

### C0449 | 47:09

I'm going to figure out what to do. And you just go again and again.

### C0450 | 47:14

At the end of the day, this is a guideline I'm not gonna be policing you guys saying, hey, why didn't you do phase three long enough?

### C0451 | 47:23

It's going to be more like as you use the tools more and more and as you guys become fantastic engineers, I know you guys all can be.

### C0452 | 47:32

You're going to start getting a feel for this stuff, and you're going to know when to deviate and when to stick to the plan,

### C0453 | 47:37

because again, your judgment is ultimately, in my opinion, the thing that you should be honing the most while you're here.


## Agent swarms and the GIGO magnifier (slide terminology)

### C0454 | 47:44

And how do you apply that in the best way? Um, another section.

### C0455 | 47:50

I'm not going to spend too much time on this, but from orchestrator to supervisor, because we have a ton of work.

### C0456 | 47:58

I saw a question about good. I mean, yeah, it's a slightly different topic.

### C0457 | 48:02

So great. I, I will finish up then because I'm very close to the end.

### C0458 | 48:06

But we will go down that topic then. Okay. The main point is we now have a genetic swarms.

Editorial note E028 (not applied): Slide-supported reading: “agentic swarms”. Original caption wording is retained.

### C0459 | 48:13

We need to focus on utilizing them to the best of our ability.

### C0460 | 48:17

You can fork sub agents. It's how they did that millennium problem. They spawned 3000 years of effort and they just compressed it in three days.

Editorial note E035 (not applied): Retain as an unverified speaker/source claim, not an established external fact.

### C0461 | 48:26

And there's just so many incredible opportunities and we should be leveraging them for ourselves.

### C0462 | 48:31

Genetic swarms in action. You can even give them their own specialized roles, like the goldfish roles that I was talking about,

Editorial note E028 (not applied): Slide-supported reading: “agentic swarms”. Original caption wording is retained.

### C0463 | 48:37

different auditors and stuff like that, the elephant role and things along that, and use things like boost or teamwork preview.

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0464 | 48:44

Give it a Google after this. Those can help you majorly and get you further along the way.

### C0465 | 48:50

And one thing I want to point out about all of this stuff, though, with all these workflows, is what I call the ego magnifier.

Editorial note E049 (not applied): Slide-supported reading: “GIGO Magnifier”. Original caption wording is retained.

### C0466 | 49:02

And what it basically means is garbage in, garbage out. If you decide not to be very careful with how you design things and make sure

### C0467 | 49:11

that you're designing the right things and framing the problem correctly.

### C0468 | 49:15

But once when we first started using AI was a single session making just a bad implementation.

### C0469 | 49:21

When you have a whole authentic workflow. You're going to start creating catastrophes.

Editorial note E032 (not applied): Likely “agentic environments” / “agentic workflow”.

### C0470 | 49:25

And so it even makes it more important that you are in the loop of what the heck is going on.

### C0471 | 49:30

Yeah. As I said right there, unsupervised swarms generate architectural catastrophes at scale.


## When not to use EGM; right-sizing; close

### C0472 | 49:37

So as a final, final thing, I believe, uh, two more things when not to use EPM.

Editorial note E010 (not applied): Likely “EGM”.

### C0473 | 49:44

Don't use it to just fix simple bugs. If you spend 30 minutes talking about a bug,

### C0474 | 49:49

that should take an alarm like 30s to fix because it just is really good because they're really good, now don't do it.

Editorial note E036 (not applied): Likely “LLM”.

### C0475 | 49:57

In fact, I would go so far as to say five code five coding is actually great if you use it in the right way.

Editorial note E037 (not applied): Likely “vibe code, vibe coding” / “vibe coding”.

### C0476 | 50:04

Implement the thing that you want. Start with a session and say implement the fastest,

### C0477 | 50:10

quickest implementation of this tool possible and Ram your head as fast as you can into the walls and sharp edges.

### C0478 | 50:17

That's going to teach you the stuff that you need to know to explore new areas.

### C0479 | 50:21

But then when you have your cuts and bruises, you can then go back to the original elephant goldfish model and say, hey, I want to implement this.

### C0480 | 50:28

And then you are more informed as you're starting that design process.

### C0481 | 50:33

So fantastic for prototyping, not for production.

### C0482 | 50:38

Also, as we talked about earlier, right sizing, you can decompose a super big project into smaller feature sizes to implement.

### C0483 | 50:46

You can even make the project as the implementation of features. But don't try and shoot the moon.

### C0484 | 50:53

We don't have the context windows yet to shoot the moon yet, and so feed the elephant.

### C0485 | 51:00

Test it against goldfish. Come for the speed, stay for the comprehension and is very weird or cheesy like your car is ready.

### C0486 | 51:09

Thank you. What's up?


## Q&A: research ideation and brainstorming

### C0487 | 51:18

So, uh, I'm wondering how you think about this model in the context of, I guess, sort of like research ideation and concept development in practice.

### C0488 | 51:28

Like, you know, I'm not I'm not going into a research project knowing sort of the system level feature that I want to build.

### C0489 | 51:38

Right. It's like I'm trying to, uh,

### C0490 | 51:42

sort of push like whatever the state of the art is with respect to some kind of methodology or maybe develop a new methodology.

### C0491 | 51:48

And so it's like it can get pretty messy. And, you know, even if I'm chatting with a, with an LLM, for example,

### C0492 | 51:55

it's like I have some high level goal and like there's maybe five potential paths I could imagine to achieving that.

### C0493 | 52:03

You know, and I sort of need to try all of them in the, in the that in my estimation of whatever the best order is.

### C0494 | 52:10

So I'm curious how you think about that. If you feel like that is like another phase that's a part of this process or.

### C0495 | 52:19

Yeah. So not in this presentation because it hasn't been released yet.

### C0496 | 52:24

Hopefully in the next couple of weeks we're going to get the open source Health and Goldfish plugin,

Editorial note E038 (not applied): Likely “Elephant Goldfish”.

### C0497 | 52:28

which hopefully will work with like quad code and anti-gravity and whatever environment have you.

Editorial note E004 (not applied): Possibly a product name; retain original pending direct evidence.

Editorial note E050 (not applied): Slide-supported spellings: “Antigravity”, “/boost”, and “/teamwork-preview”; no surrounding sentence is reconstructed.

### C0498 | 52:35

We renamed the um, Elephant goldfish design or context building session to be instead called Elephant Goldfish Brainstorm,

### C0499 | 52:44

which is a combination of that because I recognize that although this presentation

### C0500 | 52:49

is focused around the idea of software developing and software engineering,

### C0501 | 52:53

I do research every day in my job.

### C0502 | 52:55

And when I was using this initially, I had the exact same dilemma as you where I was thinking like, man, this is kind of a cool thing.

### C0503 | 53:05

Is there a way to structure how I can go about actually like brainstorming the next step for something?

### C0504 | 53:12

And I think the context building part where you're teaching the elephant can have a almost phase zero quality,

### C0505 | 53:20

where you want to brainstorm with the elephant or learn with the elephant, where, hey, there's this brand new topic in compilers where, I don't know,

### C0506 | 53:32

Emir decided that they want to have a new dialect that does something special and something else.

Editorial note E039 (not applied): Compiler-related proper noun unresolved; do not invent an expansion.

### C0507 | 53:39

I don't know. I'm coming up on the fly here,

### C0508 | 53:43

having a session that you learn with and have that then pass into the teaching elephant if you want to weaponize it in the way of making a new design.

### C0509 | 53:53

I think that's super valuable.

### C0510 | 53:56

I don't have the greatest answer of how to perfectly make the workflow for research yet, but in the terms of hey, I have five ideas.

### C0511 | 54:04

If you can spend three hours designing the document for how you go about even testing those ideas out and their validity.

### C0512 | 54:14

Making an elephant goldfish plan. Not even for designing what those ideas are, but for just saying like, hey,

### C0513 | 54:20

here's a plan for how we're going to even evaluate if these are good ideas.

### C0514 | 54:23

I think you can get a lot of the way there and save yourself a boatload of time at the end of the day.

### C0515 | 54:27

I don't know if that answered it perfectly or not, but yeah, it's an open question trying to be figured out.


## Q&A: documentation can also be wrong

### C0516 | 54:32

Yes. Yeah. Um, so, uh, great talk.

### C0517 | 54:36

Thank you. Um, and essentially, like, we're documenting a process to hand it off like a very untrusted contractor.

### C0518 | 54:44

Yes. Um, my concern is on documentation.

### C0519 | 54:50

Yes. So it's sort of the same problem as generating code, right?

### C0520 | 54:54

Like things slip in with the specification. Yep. And the trick is that reviewing documentation as a human is a very hard problem.

### C0521 | 55:04

It's easy enough to spot typos.

### C0522 | 55:06

It's, uh, maybe medium challenging to, like, look at a sentence and go, oh, this doesn't quite say what I wanted to say.

### C0523 | 55:15

And it's very difficult to realize that something hasn't been included in the documentation at all.

### C0524 | 55:21

Right? Like, that's missing requires a lot of thought.

### C0525 | 55:25

And so I just like, push back slightly when you're like, well, we should generate read these like for I think.

Editorial note E040 (not applied): Likely references to READMEs, but the whole sentence cannot be reliably restored.

### C0526 | 55:32

But the problem is, is that AI generated documentation has a lot of challenges in doing that review.

### C0527 | 55:38

Yes it does, I think that. So just to clarify the question comments was, hey, you said Brian, make all these reasons.

Editorial note E040 (not applied): Likely references to READMEs, but the whole sentence cannot be reliably restored.

### C0528 | 55:49

You know, AI makes code and it's sloppy code. Why is it not making sloppy documentation where it's missing things here and there?

### C0529 | 55:56

And the answer is you're absolutely right.

### C0530 | 55:59

This is something that I think is an active area to just try and figure out, because the best right now that we have, in my opinion,

### C0531 | 56:07

is we have the idea of these auditors, which again are kind of goldfish, where you say, hey, here's this readme, produce an audit report.

### C0532 | 56:17

Look at the code, look at that, and actually confirm that everything there is here and it's accurate.

### C0533 | 56:23

And even that, can you really trust it? And I think this is an open problem for all of engineering.

### C0534 | 56:28

And if people want to be working on these problems,

### C0535 | 56:31

these are the kinds of things that I think are going to become increasingly important as we continue pushing forward, because that is a problem.

### C0536 | 56:38

I don't know the answer, but that is a good question.


## Q&A: verification, human coding, and scale

### C0537 | 56:43

Yes, I have two questions. That's okay.

### C0538 | 56:47

Absolutely. So only one purpose. Continue.

Editorial note E041 (not applied): Unresolved mixed-speaker aside.

### C0539 | 56:51

Sorry.

### C0540 | 56:51

So the first my first question is if I understand that, like the whole point of the model is to like build better, quote unquote more robust code.

### C0541 | 57:01

Yes. I assume that you at the end of the day, you still have to ultimately like verify yourself that the code is doing,

### C0542 | 57:08

like kind of what you want to do, because even if it has like a design document, yep.

### C0543 | 57:12

You can still like it might still deviate or like you don't.

### C0544 | 57:16

You might not. It will still be it. Yeah, right.

### C0545 | 57:18

Or like you might not necessarily trust it to fully implement what you're like, what you want to implement.

### C0546 | 57:23

And so like how does the model kind of like reduce that code review time at the end of the day.

### C0547 | 57:28

And you kind of still have to do it in my eyes. Mhm. And then the second one is you mentioned in one of your slides that speed is better than sorry.

### C0548 | 57:37

Comprehension is better than speed. Yes. So why if that is the case then wouldn't it be better to like do all the like idea iteration

### C0549 | 57:48

maybe like the idea discussion with the and the design doc discussion with the agent,

### C0550 | 57:53

but then write the code yourself. Yeah. And then, um, if you like encounter any problems that you can, like,

### C0551 | 57:59

immediately think of a way to or like you encounter like freebie was mentioning it earlier,

Editorial note E042 (not applied): Personal reference unresolved.

### C0552 | 58:03

like those implementation or engineering decisions that kind of pop up during implementation.

### C0553 | 58:08

Like then you consult the agent for and then you redo that brainstorming session.

### C0554 | 58:12

Ultimately, you're still writing the book. Yeah, that makes sense. Yeah.

Editorial note E043 (not applied): Possibly “writing the code”.

### C0555 | 58:15

And to iterate it for the live audience.

### C0556 | 58:19

Um, question if I can try and paraphrase, it was, hey, we made this design document.

### C0557 | 58:26

When the AI actually implements it, there's still a chance that's going to mess up.

### C0558 | 58:29

And that is true. It probably will still mess up.

### C0559 | 58:33

And he followed it by saying, why not just have the human do the implementation?

### C0560 | 58:37

We did all the big thinking work with the AI. Why don't we just implement it?

### C0561 | 58:41

And the answer is you can still implement it. And in fact, if you have the time to go about doing it, yeah, you should do it.

### C0562 | 58:48

In fact, what I originally wrote in the presentation and then people weren't so enthused.

### C0563 | 58:53

I'm just like, treat all your friends as goldfish and you just hand them your design document and tell them,

### C0564 | 58:59

hey, tell me what this means, iterate it back to me and stuff like that.

### C0565 | 59:03

And the main point of what I'm getting at is every single step here.

### C0566 | 59:08

I think individually with a human doing it rather than the goldfish is going to be better.

### C0567 | 59:15

I think it is, at least right now, going to be better where each individual goldfish,

### C0568 | 59:19

or just talking back and forth with your advisor or anybody else building that context is better.

### C0569 | 59:26

But we have this resource available to us which is not infinitely scalable, but a huge, scalable, relatively intelligent resource available to us.

### C0570 | 59:36

And this is more focused on seeing what we can do with that resource available to us and then potentially doing more.

### C0571 | 59:44

And what I'm getting at with this is that PhD thesis thing that I talked about all the way at the beginning.

### C0572 | 59:50

I do it with elephant goldfish.

### C0573 | 59:52

I'd like to say I'm doing a good job with it, but that is one entire project of five that I'm simultaneously doing at the same time now.

### C0574 | 1:00:00

And there is zero way to scale myself to that level to actually code it all day.

### C0575 | 1:00:06

And so I'm trying to figure out how to make these tools work so I can leverage

### C0576 | 1:00:11

the best tool that I have available to me to do the most amount of work,

### C0577 | 1:00:14

which is trying to apply my knowledge, my judgment, what I learned here and there.

### C0578 | 1:00:19

And yeah, it still makes mistakes sometimes, and it's really painful sometimes when it makes certain mistakes that are really my new,

Editorial note E044 (not applied): Likely “minute” (very small).

### C0579 | 1:00:25

but gosh darn, it reduces a whole lot of that turmoil by doing this kind of stuff way more than you might expect.


## Q&A: AI oscillation and recorded decisions

### C0580 | 1:00:34

Thank you for the question though. What's up? I have a question. I don't know if the question is to repeat.

### C0581 | 1:00:40

Just I have encountered such a situation that there is a problem in my document

### C0582 | 1:00:44

and I use the solution a the first time I screw this problem to air has

Editorial note E045 (not applied): Do not reconstruct the wording. Read C0591–C0593 as the speaker’s own subsequent paraphrase, kept separately.

### C0583 | 1:00:49

decided that a solution is bad solution and large solution for a serious

Editorial note E045 (not applied): Do not reconstruct the wording. Read C0591–C0593 as the speaker’s own subsequent paraphrase, kept separately.

### C0584 | 1:00:55

problem seven times to change its mind and the solution and practice solution.

Editorial note E045 (not applied): Do not reconstruct the wording. Read C0591–C0593 as the speaker’s own subsequent paraphrase, kept separately.

### C0585 | 1:01:01

What I'm trying to say is that data is kind of like statistical machine, and it doesn't have solid opinion,

Editorial note E045 (not applied): Do not reconstruct the wording. Read C0591–C0593 as the speaker’s own subsequent paraphrase, kept separately.

### C0586 | 1:01:08

but sometimes it will change its sentiment and the process of designing design documents,

### C0587 | 1:01:14

sometimes getting to a stage that is endless and kind of meaningless because,

### C0588 | 1:01:20

you know, AI is like, um, fluctuating between different opinions and passes.

### C0589 | 1:01:27

So I'm wondering that if the conversation gets into that stage, what's the best way to,

### C0590 | 1:01:32

like, jump out of this changing the strategy of cycling and have the best outcome?

### C0591 | 1:01:40

Yes. So the question in my words was, sometimes with these AI sessions, you reach a decision point where the AI might make recommendation A,

### C0592 | 1:01:52

and all of a sudden it tries to do it and then it says back to you, oh, actually recommendation B was better.

### C0593 | 1:01:57

Let's do that. No, A was better. No, B was better. That's great.

### C0594 | 1:02:01

And it fluctuates back and forth. And there's two parts to this one for like the practical engineering session it's time to kill that session.

### C0595 | 1:02:11

So seriously, if you're another hack, if your session gets polluted, it's polluted.

### C0596 | 1:02:19

There's no correcting it. There's no saying, hey, this was wrong. Please, like, understand this.

### C0597 | 1:02:24

If it gets polluted, done for. Start a new session. It's just how llms work with attention.

### C0598 | 1:02:30

Um. But two that gets.

### C0599 | 1:02:34

So kill it. Start a new session. Get your artifacts in order.

### C0600 | 1:02:38

Do a once over to make sure that that's cut out. Start a new session and try again. Part two, which is underlying thing, goes back into that.

### C0601 | 1:02:45

Alternatives. Consider if it's jumping between two solutions.

### C0602 | 1:02:49

It's time to start applying your judgment. It's starting to say like, hey, our ones aren't able to do this.

Editorial note E046 (not applied): Likely “LLMs” in both places.

### C0603 | 1:02:56

Lambs feel like magic. They're not magic. They're just tools.

Editorial note E046 (not applied): Likely “LLMs” in both places.

### C0604 | 1:03:01

And we need to treat them like that. That's telling me it's time that you dive in and figure out this design decision.

### C0605 | 1:03:09

And when you come to a decision that you feel good about.

### C0606 | 1:03:11

You write that in The Alternatives Considered and you say, hey, we kept going back and forth on this.

### C0607 | 1:03:16

Here's the answer. Stop questioning me on it.

### C0608 | 1:03:18

And maybe later on in the implementation, it'll finally hit the brick wall and you have to start all over again.

### C0609 | 1:03:24

Way better to start all over again this week than three months from now.

### C0610 | 1:03:28

So does that help answer it? Do you feel satisfied?


## Q&A: adoption, incentives, and final exchange

### C0611 | 1:03:33

Excellent. Any other questions? Yes. We have questions on zoom.

### C0612 | 1:03:41

Oh, is there a question online? Yeah. Me?

### C0613 | 1:03:44

Sure. You can go ahead. So I really enjoyed this talk.

### C0614 | 1:03:49

I thought it was a very excellent outline of the procedures that one can try to follow.

### C0615 | 1:03:55

I think the biggest obstacle that I see is it reminds me of everyone says design your code before your code and it reminds me of.

### C0616 | 1:04:02

Be sure to comment your code well. And we as humans, we don't want to do this right.

### C0617 | 1:04:07

So what kind of psychological tricks have you used to get humans to actually follow this procedure, rather than just plunging in?

### C0618 | 1:04:16

Right. Because you just want to see something work, right? So I think there's two parts of that.

### C0619 | 1:04:24

So the first part is the human element does just want to implement.

### C0620 | 1:04:31

It just does I don't want to comment stuff. I don't want to document stuff.

### C0621 | 1:04:34

I legitimately don't want to do stuff. I'm a lazy guy by nature.

### C0622 | 1:04:38

And earlier on, like, I legitimately think the best thing that you could do is vibe code first, straight up vibe code first.

### C0623 | 1:04:49

Do it with the understanding you might be making garbage, but vibe code first because hey, if it's something simple enough and it just works.

### C0624 | 1:04:57

Chalk it up to a win for the big frontier companies. Good job. Oh, um,

### C0625 | 1:05:02

but hopefully what you do on that vibe code is you get a first hand experience

### C0626 | 1:05:09

of what happens when you don't document and you don't do the things right,

### C0627 | 1:05:13

and you start getting your cuts and bruises because there's fun toy examples that we can make here,

### C0628 | 1:05:21

or for engineering or researching on a lower scale where you can make mistakes and something's 80 to 90%.

### C0629 | 1:05:29

Right. Yeah. So quick, quick follow up. Yeah, I saw that that that the what you ended with the idea of vibe coding first.

### C0630 | 1:05:34

I think that's also a great idea. But then you're still yeah,

### C0631 | 1:05:37

you're going to get cuts and bruises and then you're going to go back to the drawing board and you're still going to want to plunge ahead.

### C0632 | 1:05:42

Right. Just because we're humans and we don't, we get cuts and bruises and we're like, okay, I've recovered.

### C0633 | 1:05:47

I want to go get something fast again.

### C0634 | 1:05:49

Like, do you have any sort of psychological tricks that take us through that really painful elephant goldfish process,

### C0635 | 1:05:55

which, you know, take is going to take a really long time. Any tricks come up with?

### C0636 | 1:06:02

So there's two things on that. And honestly, I think about it as the carrot and the stick.

### C0637 | 1:06:10

So on the carrot side, and for those unfamiliar with the analogy, you can offer someone a carrot that they can eat in it's pleasant experience,

### C0638 | 1:06:18

or you whack them with the stick and it's negative experience on the carrot side using elephant goldfish.

### C0639 | 1:06:24

There was a talk that I gave earlier today about an academic piece of work that's going to become open source eventually,

### C0640 | 1:06:30

where I passed what's out there in state of the art academia, and I had way less experience than the people that published the state of the art.

### C0641 | 1:06:38

I still don't have as much experience. They're extremely smart people.

### C0642 | 1:06:42

But because I approached it in a principled way with elephant goldfish,

### C0643 | 1:06:46

my carrot is At some point in the near future, I get to go to the LDB and it's going to be a fun time.

Editorial note E047 (not applied): Conference/venue name unresolved; do not infer a publication or travel commitment.

### C0644 | 1:06:53

That's my carrot. You are going to be producing better things, I promise you that with this approach, as opposed to just by coding on the stick end.

Editorial note E037 (not applied): Likely “vibe code, vibe coding” / “vibe coding”.

### C0645 | 1:07:03

And then I'll get to Peter on the stick end when you're out there in industry.

### C0646 | 1:07:32

One that goes into production that's in charge of billion dollar revenue streams.

### C0647 | 1:07:37

If a mistake gets made, there's the whole idea of blameless postmortem culture where they look at the mistake and nobody gets in trouble.

### C0648 | 1:07:46

And that's true for the most part, as long as they genuinely feel like learning is happening.

### C0649 | 1:07:51

But if this blameless postmortem happens and your name is attached to a mistake that gets made over and over again,

### C0650 | 1:07:59

guess who is eventually not going to be working at this company anymore? That's a huge stick, at least for me.

### C0651 | 1:08:06

Oh, and again, you're still going to make mistakes.

### C0652 | 1:08:11

I don't know about a great way to shift the mentality to wanting to do this first.

### C0653 | 1:08:17

Outside of I would recommend you try it. And I personally I started doing this back at Gemini 2.5 Pro or like opus 4.5 ERA of Things,

### C0654 | 1:08:29

and it was a legitimate step function improvement of things that was happening.

### C0655 | 1:08:34

And I think the carrot is much stronger than the stick.

### C0656 | 1:08:38

And I don't have the psychological one weird trick to do it outside of.

### C0657 | 1:08:43

Just try it out. I think it can get you a lot of miles there.

### C0658 | 1:08:48

Is that good enough, or do you have any follow ups? No. Thank you.

### C0659 | 1:08:52

Thanks very much. It's a hard problem. Yeah. Yes it is.


## Original non-caption export material

The following export text is preserved separately from the spoken captions. The timestamp list is an export note, not independently verified slide timing. Only CRLF line endings are normalized here.

### export prefix

~~~text
Tech Talks & Speakers
chevron_right
Tech Talk: Software Engineering with AI: The Elephant Goldfish Model by Brian Suchy

Search this recording
search
Details
Contents
Captions
Discussion
Notes
Bookmarks
Hide
Auto-generated captions may contain errors.
~~~

### export suffix

~~~text

Slides Changed in Below time

0:09 0:18 0:54 3:24 4:39 5:30 5:54 6:57 7:18 8:12 8:45 10:03 11:12 12:06 13:06 13:33 15:12 23:39 24:09 24:45 27:39 27:48 27:54 30:24 30:39 31:42 32:48 34:45 35:54 37:21 37:48 38:09 38:15 44:36 47:48 48:30 48:51 49:36 50:36 50:57


~~~

