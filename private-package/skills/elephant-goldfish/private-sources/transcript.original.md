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
Oh, let's try that again. Can folks online hear us?
1:03
Says I'm talking on things. Yes they can.
1:10
Excellent. All right.
1:15
Cool. So we will get started. So, uh, welcome again.
1:18
Thank you from Google. Um, who was giving giving two talks.
1:24
They already gave a talk on research this afternoon.
1:28
And now he's giving a talk that we call a tech talk and a little more general, uh, computer science student audience, um,
1:31
where I think you will give us some very useful perspectives on software development using AI within Google or informed by Google.
1:40
Um, so with that, uh, it's all yours, Brian. Thank you.
1:49
Uh, first of all, thank you all for attending. I'm so happy to see so many people wanted to come and check out what I wanted to talk about.
1:53
Um, this talk, hopefully there's going to be some time at the end of this that I can just field any questions if you have a good question during it.
2:01
Feel free to raise your hand and I'll try and call on you. And at the end, if we have questions on just what I talk about just now, or just, hey,
2:08
Brian, Google DeepMind stuff, can we like, squeeze you for proprietary information?
2:15
Don't do it. But I'll just answer general. Like, hey, what's it like being out there and in industry?
2:19
Happy to do that stuff too. Um, yeah.
2:25
Let's jump into it. And this is my talk on software engineering with AI.
2:29
Uh, before I really jump into this talk, I want to just point out right now with AI entering the scene,
2:35
I kind of feel like we're in the Wild West right now of figuring out what the heck we're supposed to do with this incredible tool at our disposal.
2:42
And what I'm going to talk about today is an approach to doing this one that we are going to be very soon,
2:50
making much more publicly available in many different ways.
2:58
But yeah, this is something that I've just been working on internally and that thousands of Googlers use internally at Google,
3:00
and that's called the elephant goldfish model. And we're going to get into it and what it means.
3:08
And if you're curious for more reading, if you look up elephants,
3:12
goldfish and the New Golden Age of Software Engineering by Dave Remsen, there's a medium article that kind of talks about this as well.
3:15
Oh, there we go. So let's go right to the trace chase for this talk.
3:22
And actually let me reload this. There we go.
3:28
I updated it and now it's updated. So the core thesis of what I want to emphasize for software developing with AI is we need to be much more
3:32
critical with how we go about designing and setting things up before we start letting it loose upon the world.
3:44
And luckily out there, there's a lot of tools available to us in this talk as well.
3:51
You're going to hear me say a lot of Google terms like Google anti-gravity or there's this thing called slash boost,
3:56
which is a framework that they use, or there's a thing called teamwork preview.
4:02
Insert your entry for cloud code, Codex, whatever the heck you guys want to use.
4:07
All applicable here. I'm just going to use the Google terms, and I'll try and translate them when I see the ability to.
4:13
And if I don't, someone can correct me and be like, hey, that's this thing, Brian. That's fine.
4:21
And then the final part of the thesis is you. We should all collectively start planning more and slopping less.
4:26
And I'm going to try and teach you guys at least one way to go about doing that through this topic.
4:34
And so let's start at the beginning that we all have the fun experience with AI.
4:40
AI coding genuinely at times feels like magic.
4:46
And the toy example that I have is there was this PhD thesis, which is a very impressive piece of work,
4:50
and it took this researcher two whole years to implement his PhD thesis.
4:56
I took a look at it and said, that's easy, I'm going to do that. And with AI, I legitimately did it in two weeks.
5:02
And so the nice promise, yes, bigger can do.
5:09
Let's see how big we can make it. Up.
5:15
We'll adjust it as we go each slide. The key is what used to take years.
5:21
Now is only taking weeks to make. That's the promise.
5:26
But the reality is, you may be inadvertently starting to just mass produce mistakes that are going to just bite you so hard later on.
5:31
And kind of the catch phrase of it all is, if your bad code rate that you're making is greater than what I call the productive code rate.
5:40
Whatever project you're working on at some point is just going to collapse underneath the slog of it all.
5:49
And so at the core of all of this is where did the thinking go?
5:56
And in the past, before we had AI and all that stuff, we had humans writing every line of code in a code base.
6:03
And in that was implicitly a lot more than what people originally thought, because every single line that you were writing reflected,
6:11
at least in a very small part, a bit of judgment that you were placing into this code base where you're setting names for things.
6:19
You're thinking about edge cases as you're writing things, as well as even just the core architecture of what you're making for a project.
6:27
And what we inadvertently do when we hand this over to an AI to implement everything, is these little implicit decisions all stack up over time,
6:35
where we're letting the AI start making those decisions for us, and nobody decided that's what we wanted to do.
6:46
It's just we had this cool tool and it just did it and it was very convenient for us.
6:53
And so from that, there was kind of three aha moments that at least I had whenever I was interacting with AI.
6:59
And they were the context drift, what I call the cliff and then the ratio.
7:07
And so let's start with context drift. I'll even zoom in just to make sure, be nice and read that.
7:12
So what do I mean by the context drift?
7:19
If you have these long running sessions now because we have long context windows, you start to really fill them up on a nice and long,
7:22
complicated project, or you start filling it with stuff that was garbage from before,
7:29
but you try and salvage the situation and keep things running just for the sake of running,
7:34
because starting a new session means you have to teach it what you taught it before.
7:38
And slowly and silently. That AI session that you're using is losing track of the earlier stuff that you talked about,
7:43
or if it's said something wrong, even if you tell it, hey, that's not right.
7:52
This is actually right. That's already in the context window. It now just exists as part of your session.
7:56
And the big pain of it is you spend hours working with your AI just to have to bootstrap this whole thing again to make the right thing.
8:02
So the other aha moment that I had was what I called the cliff.
8:13
And the cliff is essentially where your AI is very happy to implement anything you ask it to.
8:17
And in fact, if it finds an error, this is gonna be like, oh, I can work around that instead of talking to you.
8:24
And it just keeps going until it tries to fix what you're asking it to do,
8:30
especially when you start getting to these very big emerging advanced workflows where you just, like, fix this problem.
8:34
It'll fix it. It just won't tell you that it broke a million things to do that.
8:41
And then finally, we are starting to pump out code like tomorrow.
8:46
And I call this the ratio with respect to understanding the code or documenting the code.
8:52
And there is a huge problem where when we start making way,
8:57
way more lines of code without documenting that code properly and having good design docs and design decisions being made,
9:04
eventually you just become completely reliant on the AI to manage its potential mess of a
9:12
project where you don't even have an understanding of what the heck is going on underneath,
9:17
and eventually it gets to the point where you might hit a problem that you just
9:21
simply can't solve anymore because you weren't there intimately at the beginning.
9:26
And so those three aha moments, let me demonstrate it with an example of just the fun toy example of let's buy a car.
9:32
And this is something that legitimately, like I did when I wanted to buy a new car for my wife.
9:40
And this isn't the exact pump that I put in, but you would go to any session and you say, hey, I want to find a good car.
9:46
This is what I want. I want it to be read fast. Best value for my dollar.
9:52
And go make me a nice report telling me everything in the industry. Now, there's a lot of things actually wrong with this.
9:56
Ultimately, I highlight them underneath and read. But good.
10:05
What does good mean? I don't know what good means. Good. Means something different for me than it does for you.
10:10
And the AI gets to assume what it thinks good is in this scenario.
10:15
Read. What kind of read do you want? Fast? Do you mean?
10:20
It just is a really Pippy car that goes from 0 to 60 fast?
10:24
Are we talking top end speed? What does fast mean? Best value.
10:28
Well, value is in the eye of the beholder. Are we in a certain target price range or are we in a certain Performance for dollar range.
10:33
Are we in a random pop up on my computer? Nobody knows.
10:41
But ultimately, 20 minutes later, you get this really impressive report.
10:50
Seemingly. But ultimately, it's just a toy result because it has all these implicit things.
10:54
And yeah, you might find a car that you like. But is that really like the thing that you were designing and trying to optimize for?
11:00
I'd argue not. And so that brings me around to what I call and what our group calls design is the new code or the elephant goldfish model.
11:09
And kind of when AI writes code that design and how you go about designing your whole
11:19
system and the artifacts that that produces is really the document that then matters.
11:25
And it really gets down to the core of it, which is we are all extremely capable people.
11:31
If you are a computer science in northwestern or just at northwestern in general, you're a very capable individual.
11:37
And your judgment, your intuition and the experience that you bring to the table is not something that you should just be surrendering to AI.
11:45
It's going to do yourself a huge disservice in the long run,
11:53
and it's not going to make as good and compelling of a product for you in even the short term.
11:56
And so let's talk about what design is.
12:02
The new code or the elephant code model is and jumping into it.
12:06
We call it the elephant goldfish model because there's two characters that play a role in this,
12:11
or one big character, the elephant and many small goldfish characters.
12:15
And what the elephant is, is it's this big, long session that you might have.
12:20
Imagine when you're talking back and forth with an IoT, with an AI, to build a context and understanding of what you want to do.
12:27
And then these goldfish are a bunch of things that are brand new sessions,
12:36
and their job is to make you look like an idiot and tear apart everything that you thought when you were designing your design.
12:40
And it does so in many different ways, and it operates like a goldfish with three second memory, because they're short lived and they go away.
12:48
And the elephant, he never forgets. He's your buddy through the whole process to kind of walk you through making a good design.
12:55
And so the tagline, again, keep the elephant tested against the goldfish.
13:01
And so there's four phases to the GM process. I'm not going to talk about phase four, which is implement that much in depth.
13:07
But it's growing the elephant designing with the elephant, the goldfish protocol,
13:14
which is where I think a lot of magic is, and then the implementation,
13:19
which is hopefully by the end of phases one through three, you have something that you literally could hand to an AI and say,
13:23
vibe, code this for me and they'll be able to do it pretty darn well.
13:29
So let's start with that phase one teaching the elephant and preparing the ground.
13:34
So step one, you want to start teaching the AI about the problem that you're trying to solve or the world that you're dealing with.
13:40
And this is something as simple as, hey, here's my code base.
13:49
Please read the code base and tell it back to me in plain English what it's all about.
13:53
And if there's something ambiguous, ask me about it.
14:00
And you're doing this because you want to start trying to clear up ambiguity earlier on, and you want it to explain to you.
14:03
So it's in the session context as well.
14:11
Anything that may be ambiguous, because finding errors at minute one can save you lots of time at the end of month one.
14:13
And so the car finder fun example, you're surveying the segment of classifications.
14:21
All the dealer networks go into Craigslist XYZ. Look at all those things.
14:26
And an important thing that I want to distinguish. There's no coding at this phase.
14:31
In fact, there's no coding. In any of the phases that I'm talking about today.
14:36
You're not creating code. You're going to just have a design discussion about what you want to see happen.
14:40
And again, from that earlier example, for example, it's saying define good car.
14:47
For whom does that mean user new focus on performance or reliability.
14:52
And these are the things that you want to start trying to dig in with the AI.
14:56
And if you can't think of these questions to ask, ask the AI to try and find those questions to ask you.
15:00
Every little detail that you uncurl as you start doing this is going to benefit you later on.
15:06
The next phase of phase one is to start challenging your AI.
15:16
So I'm sure you've seen all the memes where you just say like, oh, you're such an idiot, you don't know what you're doing, you should do this.
15:19
And then it goes, great idea, you're so great, You don't want that from your AI.
15:27
You don't want someone who's self validating you all the time.
15:32
Sure, I like to be told that I'm fantastic and a genius and then whatever else, but oh my goodness.
15:35
Oh golly. All right. But you don't want it to be a sycophant.
15:44
You want it. And you can even ask it this in your chat prompt if you're using just a chat interface.
15:50
You can ask it to say, don't accept anything I say as fact.
15:55
Challenge me on things. Make sure that I actually know what I'm talking about and it will do it.
16:00
You can ask it whenever it makes a claim to you. Toss it back at the AI.
16:05
This is your partner. The elephant is your partner that you're growing with.
16:10
Ask it to explain itself. You should be asking it these questions one.
16:14
You're going to learn more. And two, you might uncover something important. And again I want to emphasize more prose.
16:18
Not Python no coding yet. voting bad at least.
16:25
At this point, you want to be focusing on system level designs, but you can ask it to maybe start architecting things.
16:30
Start thinking about, hey, if you're setting up this car system, you're probably going to want to be developing something to crawl websites.
16:39
Oh, you might want to be thinking about something for applying filters to all of these websites that we're going to crawl pricing scraper.
16:47
You see all these things and then oh yeah. Add mileage depreciation estimation. Sure.
16:55
So as we continue on, we then move on to phase two, which earlier on was saying writing the design document with the elephant.
17:01
Now anecdotally and this does change depending on how big of a project you're undertaking.
17:11
That first phase that I talked about, you should spend at least 30 minutes doing it.
17:18
You should be going back and forth trying to uncover things, not to write a design document, yet just to have it understand your world.
17:23
Yes. In fact, I wasn't sure. If you ask your questions during the talk.
17:30
I can save it till after. No, for my man. Yeah, I'm just wondering.
17:34
I mean, presumably, you know, these are projects that people are working on over the course of weeks or months.
17:37
Um, yep. Is it like the timeline for this, this session that you're describing?
17:44
Is this something that you would do every time you sit down to start work?
17:49
Or I could imagine over the course of a month,
17:53
the context of the conversation with the elephant becoming super large and actually probably outdated as well.
17:56
That is a great observation. So the question that he had asked was, I had mentioned that this was a 30 minute conversation anecdotally,
18:03
and he was asking, well, does this apply to a project that you're working on over the course of months?
18:11
That elephant's going to get huge or outdated or whatever else? Does that summarize it relatively accurately?
18:16
Yeah. That's it.
18:20
So later on in the talk I'm going to talk about where elephant goldfish is applicable, but in terms of when you actually want to use it.
18:21
And the granularity is not necessarily just project size, you want to think about it more as like a feature of a project size.
18:32
So like something that might be a week long, but you can also use elephant goldfish to plan entire projects,
18:40
and you can break things down into smaller modules to then implement with other elephant goldfish sections.
18:47
Um, yes. Peter. So why isn't this just waterfall but with AI?
18:54
Peter made a very great observation that this is waterfall with AI.
19:02
I disagree with you. Yeah. In my.
19:07
Fancy approach, that is actually, in a way, what we are trying to enforce Waterfall spectrum and development.
19:16
What are some of these methods that we are introducing now with AI at Google is legitimately in the sense reinventing the wheel for the modern day.
19:25
When and this is getting into an aside and his question was, why is this not the waterfall model?
19:36
It kind of is the waterfall waterfall model and the thing that we now have available
19:41
to us now that we're not all just diving into purely just coding all the time,
19:46
is we can now start reviving and genuinely implementing the best software engineering practices that already exists.
19:50
Except we have an AI now to do some of like the monotonous work that nobody wanted
19:57
to do and then kept in their head and had their own secret bit of work in there.
20:03
But yes, this is a form of the waterfall model, so you nailed it on the head.
20:07
Okay. Um, so where I was at was we were getting to designing with the elephant or phase two, and it all culminates in something called the document.
20:14
The whole part of this is we have our nicely trained or nicely concept elephant that we have been talking to back and forth about making our design,
20:26
and ultimately we want to distill that information into a document because we ultimately want to implement stuff.
20:37
We're engineers, software engineers, or any kind of engineers, even computer scientists or engineers, uh, and we want to make something with it.
20:44
And so you make a document, a design document, and we call it the elephant goldfish bottle design document.
20:52
And it has four main parts. The first part is the problem.
21:00
And what we ask is that you have the AI as part of making this document.
21:04
Or you can write it yourself, which is also very valuable in plain English.
21:10
No acronyms, no tech talk or anything like that.
21:15
Describe your problem in 3 to 5 sentences and describe how you're solving it and the importance of this.
21:19
If you're having an AI do it or for yourself doing it is it really forces you to get to the core of the problem of what you're trying to solve.
21:28
And if you're not able to really make this statement.
21:36
Do you have a good grasp on what you're actually doing? And if not, that's okay.
21:41
Talk to the AI more. If you do have it. Proceed to stage two.
21:47
Stage two again with this elephant, because it will generate great ideas because you have this context which partner that you've been working with.
21:52
Make a technical plan. Have it give its thought of what the solution should look like.
22:00
There's interfaces you need to set up. How is the data going to flow back and forth again?
22:05
Keep it light on the acronyms and everything that you want to name it.
22:11
I love naming things and giving things names, but it should be something that I should be able to ultimately hand to somebody else,
22:14
and they should be able to understand it too, and help it start putting all of the pieces of the puzzle together.
22:20
And that brings us to phase three. Once you have a technical design that you can look at and generally say, yeah, this looks about right.
22:29
Like my car design system has these web scrapers, it's going to store it in this database and do these things with it.
22:36
The next part is alternatives. Uh, this part, although seemingly at least my opinion at many times seems the least important,
22:46
it ends up being extremely important later on in implementation.
22:54
And what you want to do in this section is explicitly start discussing things that you chose not to do with your design decisions,
22:58
because when you explicitly dictate out, don't do these things.
23:06
We chose not to do this because x y, z YZ1. That's more things that are being obfuscated.
23:12
But two when you eventually hand off this polished design document, off to the next implementer.
23:19
If it hits roadblocks, guess what? It's not going to do, then it's not going to take these alternative and try and shortcut these approaches,
23:27
because that's going to break your design in the long run. And then finally the implementation plan which is not coding.
23:34
You want to have to try and actually enumerate what every single file is going to look like, almost like you're building a true blueprint of things.
23:44
And ultimately this entire document, when you put it together, the ultimate goal of what we're trying to do is no longer have an AI code for us,
23:53
but rather have an AI try and transcribe this document into a piece of code instead.
24:02
So that's phase two. And once we have this document.
24:10
Yes. Question for these pages. And these steps that you shared for each step.
24:15
Would there be an artifact created after we do those discussions?
24:19
Technically, yes. And I will insert it now. I thought I had updated it, but I didn't have it updated.
24:24
We are going to be releasing an open source plugin that explicitly gives an artifact out for each of these phases,
24:31
so you can stop and bootstrap up in the middle of it. But yes, to briefly go over what each one would be.
24:37
So phase one, the output, we call it the concepts brief, but basically it's a huge data dump of everything you talked about.
24:43
And it's something that is large enough to the point where you should be able to take that artifact,
24:50
dump it into a brand new LM session and say like, hey, this is what I was talking about.
24:57
Can I keep talking about this with you? And then you keep your conversation going?
25:01
At the end of phase two, you have the first draft of the design document,
25:05
and that is going to ultimately be the document that you hand off when you finally want to implement.
25:10
But it's going to go through some changes that I'm going to get into,
25:15
and that those changes bring me to phase three, which is called the Goldfish Protocol.
25:19
And essentially what we're doing in this phase is we created what we believe to be a pretty darn good design document.
25:26
And you know what? You'd probably be 80 to 90% correct in so many cases.
25:35
Excellent. But the reason that we have these goldfish and again, as a reminder of what goldfish are, is they are these short, brand new,
25:44
you can call them sub agent sessions or just brand new conversations where you provide
25:56
this document and you want to attack your design document with it in many different ways.
26:00
And the reason for this is twofold. One.
26:05
Getting a brand new reviewer to look at your document means that it doesn't have any context that could get polluted from your main elephant context,
26:09
where let's just say you ask it, hey, review this thing for X, Y, and Z, and it comes up with some crazy critique that it's going to come up with.
26:19
You can choose to ignore that critique because you're going to read the critiques and not pollute your main session.
26:27
But more importantly than the the polluting of the main session is the bias control of things.
26:32
And what I mean by that is inadvertently, when we made the very first document that we made with our elephant,
26:41
we implicitly trained the elephant to have the same biases and blind spots that we had as we train the sessions, hopefully.
26:48
And that's by design, we want them to kind of have almost an extension of us for what we're trying to do and implement what we want.
26:57
And so we bring in these goldfish which have no care for what happened before in these conversations,
27:05
no secret understandings that were like, of course, this thing is part of it.
27:11
That doesn't need to be in the design dock.
27:14
And we hand it to these stateless goldfish to just look at the design document and evaluate it for purposes X, Y or z.
27:16
And so it's going to help catch a bunch of assumptions that we made.
27:25
And again, if the AI has to guess if your document is not done or shouldn't be done.
27:30
And so here's an example of three tasks that exist.
27:39
But there is a whole suite of different types of tests that you can run.
27:44
But from a very high level they all wrap around kind of these three functions.
27:47
So the first one is comprehension. And this is the first test that you should run when you're going through the goldfish model.
27:52
And you say hey there, brand new chat session.
27:59
Here's my document which is an artifact. Read it and tell me what it's trying to do and be as detailed as possible.
28:03
Do not guess my intention and the intent of this part, as you see in the car example,
28:10
is you want it to read back to you and tell you in plain English like,
28:16
hey, you're doing this thing where you're finding the best motorcycle available to you, Brian.
28:20
And then you stop for saying, you say, I wasn't talking about motorcycles, I was talking about cars.
28:25
And you go back to your design document and you realize, oh, in this conversation the entire time,
28:31
I assume we were talking about cars because I was talking about gas mileage. I was talking about colors and speed.
28:36
And you never dictated that cars was what you were looking for, for what you wanted.
28:43
And even the same brands and all that stuff. And you want to go through potentially multiple iterations of this comprehension of having it
28:48
explain it back to you until you genuinely start getting multiple responses that are saying,
28:57
yeah, we are talking about the same thing, and you can update that design doc as you go through this first step.
29:02
That brings us to the next one, which is the hostile critic.
29:10
And again, this can take place in many different ways. I'm having one that talks about like failure modes, concurrency and race conditions.
29:14
This could be something as simple as, hey, I feel like this person is stealing work from other people.
29:22
Tell me the projects that he stole his work from and it can search the web for you and say like, oh yeah, this car finder thing.
29:27
Like, this guy built a whole API already on GitHub that already does 90% of what you want.
29:34
Guess what? We're computer scientists. We love stealing from each other and just say that like, oh yeah, third party.
29:42
It's awesome. You should use their stuff, reuse engineering things if you can, because you ain't going to need it.
29:46
And you don't need to reinvent the wheel sometimes.
29:53
Or in the hostile critic case, audit the doc for failure modes, specific failure modes, Or hey, goldfish,
29:56
look at just concurrency issues that you could see arising with the stock, and tell me how the Doc addresses those current concurrency issues.
30:03
And if it doesn't address them, maybe it's the time to start inserting your judgment on how it should do that again.
30:10
Examples. Depreciation. Mileage. Scaling is linear. Maybe it should be exponential.
30:17
I don't know. And then once you go through multiple iterations of these types of goldfish,
30:22
you bring yourself to the final goldfish, which is what I call the implementation readiness goldfish.
30:29
And this one gets as close as possible to coding without actually coding, which you can say go away.
30:34
There we go.
30:42
You can say, hey, goldfish, given only this design, doc, actually write out all the code for me and tell me if it's going to compile or not.
30:43
And the intention of this is to have it literally start trying to write that code.
30:56
You can have an attempt to write the code, but find the errors with compilers or dependencies that you might need, or figuring out type signatures.
31:02
Oh, you were saying, oh yeah, we're going to track the odometer,
31:11
but you didn't tell me if it was floating pointer int you need to tell me what you want specifically.
31:14
And you can be really pedantic and go down into instant floating points if you want.
31:20
If you feel like it's not important, your judgment is the job.
31:25
Now, if you judge that, you don't need to tell it to do floating point or int, you don't have to do that,
31:29
but you want to give the AI the opportunity to let you make that decision rather than it making it for you.
31:34
So as I was saying before, these goldfish, you can run them again and again and again and again and again and again,
31:42
and you should loop through it as many times until you feel like you have something that is bulletproof.
31:53
And even then, it may not be bulletproof, but gosh darn, it's going to be way better than what it was before.
32:01
And you're making sure that you're covering all these unaddressed things that might have cropped up.
32:08
And I want to note you can drive yourself crazy, because eyes are really good at continuing to find just random,
32:14
nitpicky things, so you can also stop at any time.
32:20
Again, we are all extremely capable people in this room. Judgment is your job and if you judge that is good enough.
32:26
Then it's time to then move on and you can't stop it.
32:34
Or if it all tells you, hey, everything's good. Like the goldfish won't cover everything.
32:37
Godspeed to you. Move ahead. And that brings us to the short phase of implementation, where hopefully with this design document now,
32:42
where dictates the technical implementations, where it tries to build all those interfaces.
32:52
We're no longer dealing with an AI writing code for you.
32:57
Hopefully at this point you are now having the AI literally provide a transcription service for you,
33:01
where you've put all that thought and engineering into that design dock, that it now becomes a much simpler step to go forward.
33:08
And in the past, I argued insert whatever you want.
33:16
It's like you could hand this off to Gemini flash lights or what's the really bad one,
33:20
haiku or whatever the original ChatGPT were or whatever, and it should be able to kind of do this pretty darn well.
33:28
I don't recommend actually doing this use like the better models,
33:36
but like you should be able to implement it with that kind of stuff and it shouldn't be too bad.
33:39
And the best part is you also now have a design dock to work from.
33:45
So let's just say you handed this thing off to Opus or Fable or whatever the heck you guys have access to,
33:50
or Gemini for Argonne, shout out we're number one again! Uh.
33:57
Let's say you hand it off to that and you hit your quota limit for the day, and it's just like, see you later.
34:03
Bye. Well, you have this design, doc.
34:08
Now, if you wanted to just start a new session where.
34:12
Oh, I was using quad code, and now let's just go over to, like, anti-gravity or whatever else that gives me different quote up.
34:16
You have the design doc, it has the code. You just hand it back to the design doc and say, hey, this is partially completed.
34:23
Here's the design doc. Keep going. Guess what? It does work.
34:28
Test it. Anecdotally it works. And so that's the main point.
34:33
The implementation hopefully isn't a problem as much anymore. You can just let it rest and go.
34:39
And then finally when you're done there's another goldfish called the mean code review.
34:46
and the quote that was literally given for the first one that was ever written of this goldfish model was.
34:51
I have a strong intuition that this code is a poor quality. Please tear it to shreds and tell me all the way it sucks.
34:57
Honestly, that helps out a lot.
35:04
And in a lot of new frameworks they have like these auditing and reviewer tools very much in the same vein as this kind of stuff.
35:07
But yeah, have it review your code and be super mean.
35:15
It has the document. It's another goldfish. All of these things are made to just help you make the best thing you can make.
35:18
And yeah, there's something with floating point currency and pricing scrapers.
35:25
Fantastic. And then finally, the thing that I recommend is a nice cleanup phase when you actually do end up implementing the code.
35:31
Come on now. There's a zoom thing.
35:42
Oh, yeah. You guys can see it. Okay.
35:46
What are we doing here? You should drag it out. I'm just going to go back to this.
35:51
All right. When you finally finish your implementation code, review it and everything else.
35:56
What you should do at the end, because it's literally almost free. Now have the AI that implemented it.
36:01
Make a Readme file for you. Have it explain what it implemented in the directories that it implemented it in.
36:07
Because you can either have your elephant that you were working with before, create or modify an existing Readme.
36:14
That happened because you're adding a brand new feature to your project or start it up from scratch,
36:18
and that will help you so much more later on when you want to add another new feature to your project,
36:23
because you can then have that elephant start reading the readme that you vetted to help have a much better understanding of what you were doing.
36:30
And again, I would argue so much so that those design documents that you made make a new directory in your
36:38
project called Design Documents and have it dump those files in there with all of the stuff in AI.
36:45
It's just markdown files. It's not that much lines of code and code is free at this point.
36:51
Just dump those design documents. Have those Readme.
36:56
These documentation is super free now, and if you inject yourself now in those parts of code development,
36:59
it's going to save you boatloads of time later on. And I go so far as to say it should be new required source code to have a README.md file.
37:07
I stand by it. It's probably a good idea to have this stuff. Documenting code is good.
37:18
And so at the end of all this, what you should have now is working reviewed code from at least the goldfish that passed that mean code review.
37:24
You should have a Readme file and design documents that give you durable knowledge basis for future sessions,
37:31
and any new AI that you toss at your code base should be able to explore it and just learn what you're trying to do way quicker than before.
37:37
Um, and now getting into some of the epilog things for it before we wrap up everything.
37:48
Um, there's this thing called peanuts, and, hey, because we're dealing with elephants,
37:54
basically all this is about is, hey, you can do this to stuff that already exists in your code base.
37:58
We have a genetic swarms. Now, you can straight up go to it and say, hey, AI agent,
38:04
please look at my car finder directory and create a Readme that explains of all the source code in this directory is doing,
38:11
and you can recursively shoot that down your entire project directory line and have it mass produce a bunch of Readme files.
38:16
Now those Readme files need to be reviewed by you because your judgment is key.
38:24
And a very brief study that now probably out of date, maybe A has gotten better.
38:30
Maybe it's gotten even worse. We haven't updated it about 50% of all AI generated Readme.
38:36
These need a significant correction. Not just minor corrections, but a significant one.
38:43
Maybe it's gotten better with how things have gone now, but this is something where you make it a team effort,
38:49
and I'll just practically say Doctor Linda's project that he works on is Nautilus.
38:54
That thing is huge. I would never wish upon my enemy to have them read through every single read me that would be generated by an AI making it.
38:59
But what I would wish upon him is him delegating to him and all of his students to
39:07
spend one week or a couple files a day reading through a readme and confirming it.
39:14
And I think that would go so many miles forward to just helping out bootstrapping.
39:19
And yeah, the fun thing is motorcycle pricing scraper. This is a car, not a motorcycle.
39:25
And ultimately, this is a very recursive process. You generate the README.md of the lowest leaf directories.
39:30
And guess what the next directory phase up just needs to read the readme.
39:37
It doesn't need to read the source code that was already there.
39:41
Just reads the readme to make the next Readme file, and you work your way up to the top level of the directory.
39:43
All right. So for takeaways and next steps.
39:51
The biggest takeaway that I want you guys yes I see a question. Um what if your project isn't organized in terms of these sorts of directories.
39:56
Great question. So. Before I answer, could you give me an example of what you're thinking of more specialized.
40:06
Like let's say that you just organize it in a way that you as a human being, like like do you think you should ask the AI like, hey,
40:15
can you first reorganize this entire software repository in a way that would be convenient for this thing I will subsequently ask you to do?
40:22
Um, but like, uh, yeah.
40:30
I don't know if, like, the recommendation you're giving, it seems like a particular directory structure.
40:34
Yeah, that's a great question. So just to reiterate for the online audience,
40:39
what he was asking about is what about things that don't naturally fit into the structure of that top level directory document?
40:43
And I think the answer is kind of multi-part, in which one,
40:51
in many cases with software engineering designs where you are expanding and coordinating with multiple groups,
40:56
things do naturally tend to flow towards structures like this.
41:03
But then the second part is there is genuine parts where it's just like, hey, for me person,
41:08
I just work this way and this isn't something that's going to be a huge project that's going to be taken on by all the people,
41:14
should have the ambition for that. But maybe you do work in a specific, different way.
41:20
I would say at a bare minimum,
41:27
having a centralized location for those design documents organized by some sort of project independent of the code is something worth having.
41:29
I think it is an open question for figuring out how to match it to the structure of the stuff you code with,
41:38
but having at least a centralized location that even an AI can then go look at and try and understand what's going on in your special setup,
41:44
that is very important. Yes. Good question. Um, getting back to the key takeaways.
41:53
The biggest thing that I want people to come away with out of anything else in this talk is that judgment is the job.
42:00
At this point, we've all seen Llms do crazy stuff, and our jobs as computer scientists are no longer just ripping out lines of code,
42:08
where now we have to use our smarts and our intellect and our ability to design and think, to actually apply our judgment to what we're doing.
42:19
And whenever we choose to surrender that judgment. That's where I think we have a lot of the problems currently going on in the Arab world.
42:30
Again, comprehension is greater than speed.
42:39
I don't care if you can fork off a thousand different agents to all attack this problem, and they're all coordinating really well together.
42:41
If you don't understand what it's going to do, it may not be today, but at some point things will topple over and not work out.
42:48
An intent over binary. Same words, different. Same sentence, different words and durable contexts.
42:55
Build that documentation. Documenting code is something that has been super repressed for all time in computer science.
43:03
I'm the biggest guilty party probably around, but now that we have the time to do it and it's almost free to do, we should be doing it.
43:10
And then again, things that are out there today are in anti-gravity.
43:19
Make your translation as needed for your development environment. There's things like boost that exist,
43:24
that are authentic environments that have these reviewers and auditors attached and implementer one and implementer two.
43:29
You can try and hijack those if you use something like boost or any cloud equivalent and things like that.
43:37
You can tell it like, hey, go read the elephant goldfish article or don't even do that.
43:42
Just say like, hey, I have this idea, I want you to press me on it.
43:47
And we're also going to review it with sub agents, spawn sub agents review my stuff.
43:51
And another thing I recommend. Pick a peanut. Start small.
43:58
Don't don't decide to take the entire Nautilus code base and say we're going to do everything all at once.
44:02
Take a small little subsection of a larger project and say,
44:07
I'm going to start with this nice little corner to get myself started with spec driven development,
44:10
which is kind of what this is, and then critique first.
44:15
Place it into an AI session and say, tear this apart. There's no pride here.
44:20
If the AI really upsets you and makes you feel bad, kill it.
44:24
What's it going to do? Maybe I'll live to regret that.
44:30
Years. I'll be on the trial. So again, the complete picture.
44:34
Phase one. We're teaching our new elephant pal. Phase two.
44:41
We're now designing a design document with our elephant pal that has our biases and judgment.
44:45
Yes. What's up? So the design document, like how precise is it?
44:51
Like, I feel like even if I could come up with, like, the a good design document ahead of time, I give it to a model to go implement it.
44:56
There are some challenges and some problems you might have during implementation.
45:04
They're going to require you to make different decisions. Absolutely.
45:09
So is this more of like a like a loop or would you be between like phases two, three and four?
45:12
Six quick or so you will be split between phases two and three.
45:23
But phase four should be the full fledged design document.
45:26
What I had presented in phase two was more of a generic template.
45:31
I think it covers 90% of use cases. And also just to reiterate the question, he was saying, if I'm correct,
45:35
that there's different problems essentially that may require different designs and things might
45:43
change over time and things are more complex than what you're just presenting the drawing.
45:48
Is that accurate or did I miss something? Well, sorry. I'm pretty much saying that you can get the design document correct.
45:53
Yes, you may think that's correct,
46:00
but there are some problems that you may encounter during implementation that are going to require further refinements to your design document.
46:02
Excellent. The correction to that is you might have the bulletproof design document when it comes to implementation.
46:09
There still might be things that pop up and dealing with that.
46:17
Yeah, I guess in some ways phase four, if you make a significant enough change, well, I'd ask yourself one of two things.
46:21
One, is this a change that genuinely was something ambiguous that should have been caught?
46:28
If the answer is no, like nobody could have seen this coming. It's time to update the design doc.
46:34
If the answer is oh, maybe it was something that should have been caught by the ambiguity.
46:40
Maybe it's time to go back to phase two, scrap the implementation and start again.
46:45
And the thing is, it's cheap now to scrap the implementation and start again, because you have that design doc and you can say,
46:50
hey, it started doing this thing and you suck because XYZ, like, why didn't we not think about that?
46:57
And then that nice AI session, we'll say, you're absolutely right, I didn't do this right.
47:04
I'm going to figure out what to do. And you just go again and again.
47:09
At the end of the day, this is a guideline I'm not gonna be policing you guys saying, hey, why didn't you do phase three long enough?
47:14
It's going to be more like as you use the tools more and more and as you guys become fantastic engineers, I know you guys all can be.
47:23
You're going to start getting a feel for this stuff, and you're going to know when to deviate and when to stick to the plan,
47:32
because again, your judgment is ultimately, in my opinion, the thing that you should be honing the most while you're here.
47:37
And how do you apply that in the best way? Um, another section.
47:44
I'm not going to spend too much time on this, but from orchestrator to supervisor, because we have a ton of work.
47:50
I saw a question about good. I mean, yeah, it's a slightly different topic.
47:58
So great. I, I will finish up then because I'm very close to the end.
48:02
But we will go down that topic then. Okay. The main point is we now have a genetic swarms.
48:06
We need to focus on utilizing them to the best of our ability.
48:13
You can fork sub agents. It's how they did that millennium problem. They spawned 3000 years of effort and they just compressed it in three days.
48:17
And there's just so many incredible opportunities and we should be leveraging them for ourselves.
48:26
Genetic swarms in action. You can even give them their own specialized roles, like the goldfish roles that I was talking about,
48:31
different auditors and stuff like that, the elephant role and things along that, and use things like boost or teamwork preview.
48:37
Give it a Google after this. Those can help you majorly and get you further along the way.
48:44
And one thing I want to point out about all of this stuff, though, with all these workflows, is what I call the ego magnifier.
48:50
And what it basically means is garbage in, garbage out. If you decide not to be very careful with how you design things and make sure
49:02
that you're designing the right things and framing the problem correctly.
49:11
But once when we first started using AI was a single session making just a bad implementation.
49:15
When you have a whole authentic workflow. You're going to start creating catastrophes.
49:21
And so it even makes it more important that you are in the loop of what the heck is going on.
49:25
Yeah. As I said right there, unsupervised swarms generate architectural catastrophes at scale.
49:30
So as a final, final thing, I believe, uh, two more things when not to use EPM.
49:37
Don't use it to just fix simple bugs. If you spend 30 minutes talking about a bug,
49:44
that should take an alarm like 30s to fix because it just is really good because they're really good, now don't do it.
49:49
In fact, I would go so far as to say five code five coding is actually great if you use it in the right way.
49:57
Implement the thing that you want. Start with a session and say implement the fastest,
50:04
quickest implementation of this tool possible and Ram your head as fast as you can into the walls and sharp edges.
50:10
That's going to teach you the stuff that you need to know to explore new areas.
50:17
But then when you have your cuts and bruises, you can then go back to the original elephant goldfish model and say, hey, I want to implement this.
50:21
And then you are more informed as you're starting that design process.
50:28
So fantastic for prototyping, not for production.
50:33
Also, as we talked about earlier, right sizing, you can decompose a super big project into smaller feature sizes to implement.
50:38
You can even make the project as the implementation of features. But don't try and shoot the moon.
50:46
We don't have the context windows yet to shoot the moon yet, and so feed the elephant.
50:53
Test it against goldfish. Come for the speed, stay for the comprehension and is very weird or cheesy like your car is ready.
51:00
Thank you. What's up?
51:09
So, uh, I'm wondering how you think about this model in the context of, I guess, sort of like research ideation and concept development in practice.
51:18
Like, you know, I'm not I'm not going into a research project knowing sort of the system level feature that I want to build.
51:28
Right. It's like I'm trying to, uh,
51:38
sort of push like whatever the state of the art is with respect to some kind of methodology or maybe develop a new methodology.
51:42
And so it's like it can get pretty messy. And, you know, even if I'm chatting with a, with an LLM, for example,
51:48
it's like I have some high level goal and like there's maybe five potential paths I could imagine to achieving that.
51:55
You know, and I sort of need to try all of them in the, in the that in my estimation of whatever the best order is.
52:03
So I'm curious how you think about that. If you feel like that is like another phase that's a part of this process or.
52:10
Yeah. So not in this presentation because it hasn't been released yet.
52:19
Hopefully in the next couple of weeks we're going to get the open source Health and Goldfish plugin,
52:24
which hopefully will work with like quad code and anti-gravity and whatever environment have you.
52:28
We renamed the um, Elephant goldfish design or context building session to be instead called Elephant Goldfish Brainstorm,
52:35
which is a combination of that because I recognize that although this presentation
52:44
is focused around the idea of software developing and software engineering,
52:49
I do research every day in my job.
52:53
And when I was using this initially, I had the exact same dilemma as you where I was thinking like, man, this is kind of a cool thing.
52:55
Is there a way to structure how I can go about actually like brainstorming the next step for something?
53:05
And I think the context building part where you're teaching the elephant can have a almost phase zero quality,
53:12
where you want to brainstorm with the elephant or learn with the elephant, where, hey, there's this brand new topic in compilers where, I don't know,
53:20
Emir decided that they want to have a new dialect that does something special and something else.
53:32
I don't know. I'm coming up on the fly here,
53:39
having a session that you learn with and have that then pass into the teaching elephant if you want to weaponize it in the way of making a new design.
53:43
I think that's super valuable.
53:53
I don't have the greatest answer of how to perfectly make the workflow for research yet, but in the terms of hey, I have five ideas.
53:56
If you can spend three hours designing the document for how you go about even testing those ideas out and their validity.
54:04
Making an elephant goldfish plan. Not even for designing what those ideas are, but for just saying like, hey,
54:14
here's a plan for how we're going to even evaluate if these are good ideas.
54:20
I think you can get a lot of the way there and save yourself a boatload of time at the end of the day.
54:23
I don't know if that answered it perfectly or not, but yeah, it's an open question trying to be figured out.
54:27
Yes. Yeah. Um, so, uh, great talk.
54:32
Thank you. Um, and essentially, like, we're documenting a process to hand it off like a very untrusted contractor.
54:36
Yes. Um, my concern is on documentation.
54:44
Yes. So it's sort of the same problem as generating code, right?
54:50
Like things slip in with the specification. Yep. And the trick is that reviewing documentation as a human is a very hard problem.
54:54
It's easy enough to spot typos.
55:04
It's, uh, maybe medium challenging to, like, look at a sentence and go, oh, this doesn't quite say what I wanted to say.
55:06
And it's very difficult to realize that something hasn't been included in the documentation at all.
55:15
Right? Like, that's missing requires a lot of thought.
55:21
And so I just like, push back slightly when you're like, well, we should generate read these like for I think.
55:25
But the problem is, is that AI generated documentation has a lot of challenges in doing that review.
55:32
Yes it does, I think that. So just to clarify the question comments was, hey, you said Brian, make all these reasons.
55:38
You know, AI makes code and it's sloppy code. Why is it not making sloppy documentation where it's missing things here and there?
55:49
And the answer is you're absolutely right.
55:56
This is something that I think is an active area to just try and figure out, because the best right now that we have, in my opinion,
55:59
is we have the idea of these auditors, which again are kind of goldfish, where you say, hey, here's this readme, produce an audit report.
56:07
Look at the code, look at that, and actually confirm that everything there is here and it's accurate.
56:17
And even that, can you really trust it? And I think this is an open problem for all of engineering.
56:23
And if people want to be working on these problems,
56:28
these are the kinds of things that I think are going to become increasingly important as we continue pushing forward, because that is a problem.
56:31
I don't know the answer, but that is a good question.
56:38
Yes, I have two questions. That's okay.
56:43
Absolutely. So only one purpose. Continue.
56:47
Sorry.
56:51
So the first my first question is if I understand that, like the whole point of the model is to like build better, quote unquote more robust code.
56:51
Yes. I assume that you at the end of the day, you still have to ultimately like verify yourself that the code is doing,
57:01
like kind of what you want to do, because even if it has like a design document, yep.
57:08
You can still like it might still deviate or like you don't.
57:12
You might not. It will still be it. Yeah, right.
57:16
Or like you might not necessarily trust it to fully implement what you're like, what you want to implement.
57:18
And so like how does the model kind of like reduce that code review time at the end of the day.
57:23
And you kind of still have to do it in my eyes. Mhm. And then the second one is you mentioned in one of your slides that speed is better than sorry.
57:28
Comprehension is better than speed. Yes. So why if that is the case then wouldn't it be better to like do all the like idea iteration
57:37
maybe like the idea discussion with the and the design doc discussion with the agent,
57:48
but then write the code yourself. Yeah. And then, um, if you like encounter any problems that you can, like,
57:53
immediately think of a way to or like you encounter like freebie was mentioning it earlier,
57:59
like those implementation or engineering decisions that kind of pop up during implementation.
58:03
Like then you consult the agent for and then you redo that brainstorming session.
58:08
Ultimately, you're still writing the book. Yeah, that makes sense. Yeah.
58:12
And to iterate it for the live audience.
58:15
Um, question if I can try and paraphrase, it was, hey, we made this design document.
58:19
When the AI actually implements it, there's still a chance that's going to mess up.
58:26
And that is true. It probably will still mess up.
58:29
And he followed it by saying, why not just have the human do the implementation?
58:33
We did all the big thinking work with the AI. Why don't we just implement it?
58:37
And the answer is you can still implement it. And in fact, if you have the time to go about doing it, yeah, you should do it.
58:41
In fact, what I originally wrote in the presentation and then people weren't so enthused.
58:48
I'm just like, treat all your friends as goldfish and you just hand them your design document and tell them,
58:53
hey, tell me what this means, iterate it back to me and stuff like that.
58:59
And the main point of what I'm getting at is every single step here.
59:03
I think individually with a human doing it rather than the goldfish is going to be better.
59:08
I think it is, at least right now, going to be better where each individual goldfish,
59:15
or just talking back and forth with your advisor or anybody else building that context is better.
59:19
But we have this resource available to us which is not infinitely scalable, but a huge, scalable, relatively intelligent resource available to us.
59:26
And this is more focused on seeing what we can do with that resource available to us and then potentially doing more.
59:36
And what I'm getting at with this is that PhD thesis thing that I talked about all the way at the beginning.
59:44
I do it with elephant goldfish.
59:50
I'd like to say I'm doing a good job with it, but that is one entire project of five that I'm simultaneously doing at the same time now.
59:52
And there is zero way to scale myself to that level to actually code it all day.
1:00:00
And so I'm trying to figure out how to make these tools work so I can leverage
1:00:06
the best tool that I have available to me to do the most amount of work,
1:00:11
which is trying to apply my knowledge, my judgment, what I learned here and there.
1:00:14
And yeah, it still makes mistakes sometimes, and it's really painful sometimes when it makes certain mistakes that are really my new,
1:00:19
but gosh darn, it reduces a whole lot of that turmoil by doing this kind of stuff way more than you might expect.
1:00:25
Thank you for the question though. What's up? I have a question. I don't know if the question is to repeat.
1:00:34
Just I have encountered such a situation that there is a problem in my document
1:00:40
and I use the solution a the first time I screw this problem to air has
1:00:44
decided that a solution is bad solution and large solution for a serious
1:00:49
problem seven times to change its mind and the solution and practice solution.
1:00:55
What I'm trying to say is that data is kind of like statistical machine, and it doesn't have solid opinion,
1:01:01
but sometimes it will change its sentiment and the process of designing design documents,
1:01:08
sometimes getting to a stage that is endless and kind of meaningless because,
1:01:14
you know, AI is like, um, fluctuating between different opinions and passes.
1:01:20
So I'm wondering that if the conversation gets into that stage, what's the best way to,
1:01:27
like, jump out of this changing the strategy of cycling and have the best outcome?
1:01:32
Yes. So the question in my words was, sometimes with these AI sessions, you reach a decision point where the AI might make recommendation A,
1:01:40
and all of a sudden it tries to do it and then it says back to you, oh, actually recommendation B was better.
1:01:52
Let's do that. No, A was better. No, B was better. That's great.
1:01:57
And it fluctuates back and forth. And there's two parts to this one for like the practical engineering session it's time to kill that session.
1:02:01
So seriously, if you're another hack, if your session gets polluted, it's polluted.
1:02:11
There's no correcting it. There's no saying, hey, this was wrong. Please, like, understand this.
1:02:19
If it gets polluted, done for. Start a new session. It's just how llms work with attention.
1:02:24
Um. But two that gets.
1:02:30
So kill it. Start a new session. Get your artifacts in order.
1:02:34
Do a once over to make sure that that's cut out. Start a new session and try again. Part two, which is underlying thing, goes back into that.
1:02:38
Alternatives. Consider if it's jumping between two solutions.
1:02:45
It's time to start applying your judgment. It's starting to say like, hey, our ones aren't able to do this.
1:02:49
Lambs feel like magic. They're not magic. They're just tools.
1:02:56
And we need to treat them like that. That's telling me it's time that you dive in and figure out this design decision.
1:03:01
And when you come to a decision that you feel good about.
1:03:09
You write that in The Alternatives Considered and you say, hey, we kept going back and forth on this.
1:03:11
Here's the answer. Stop questioning me on it.
1:03:16
And maybe later on in the implementation, it'll finally hit the brick wall and you have to start all over again.
1:03:18
Way better to start all over again this week than three months from now.
1:03:24
So does that help answer it? Do you feel satisfied?
1:03:28
Excellent. Any other questions? Yes. We have questions on zoom.
1:03:33
Oh, is there a question online? Yeah. Me?
1:03:41
Sure. You can go ahead. So I really enjoyed this talk.
1:03:44
I thought it was a very excellent outline of the procedures that one can try to follow.
1:03:49
I think the biggest obstacle that I see is it reminds me of everyone says design your code before your code and it reminds me of.
1:03:55
Be sure to comment your code well. And we as humans, we don't want to do this right.
1:04:02
So what kind of psychological tricks have you used to get humans to actually follow this procedure, rather than just plunging in?
1:04:07
Right. Because you just want to see something work, right? So I think there's two parts of that.
1:04:16
So the first part is the human element does just want to implement.
1:04:24
It just does I don't want to comment stuff. I don't want to document stuff.
1:04:31
I legitimately don't want to do stuff. I'm a lazy guy by nature.
1:04:34
And earlier on, like, I legitimately think the best thing that you could do is vibe code first, straight up vibe code first.
1:04:38
Do it with the understanding you might be making garbage, but vibe code first because hey, if it's something simple enough and it just works.
1:04:49
Chalk it up to a win for the big frontier companies. Good job. Oh, um,
1:04:57
but hopefully what you do on that vibe code is you get a first hand experience
1:05:02
of what happens when you don't document and you don't do the things right,
1:05:09
and you start getting your cuts and bruises because there's fun toy examples that we can make here,
1:05:13
or for engineering or researching on a lower scale where you can make mistakes and something's 80 to 90%.
1:05:21
Right. Yeah. So quick, quick follow up. Yeah, I saw that that that the what you ended with the idea of vibe coding first.
1:05:29
I think that's also a great idea. But then you're still yeah,
1:05:34
you're going to get cuts and bruises and then you're going to go back to the drawing board and you're still going to want to plunge ahead.
1:05:37
Right. Just because we're humans and we don't, we get cuts and bruises and we're like, okay, I've recovered.
1:05:42
I want to go get something fast again.
1:05:47
Like, do you have any sort of psychological tricks that take us through that really painful elephant goldfish process,
1:05:49
which, you know, take is going to take a really long time. Any tricks come up with?
1:05:55
So there's two things on that. And honestly, I think about it as the carrot and the stick.
1:06:02
So on the carrot side, and for those unfamiliar with the analogy, you can offer someone a carrot that they can eat in it's pleasant experience,
1:06:10
or you whack them with the stick and it's negative experience on the carrot side using elephant goldfish.
1:06:18
There was a talk that I gave earlier today about an academic piece of work that's going to become open source eventually,
1:06:24
where I passed what's out there in state of the art academia, and I had way less experience than the people that published the state of the art.
1:06:30
I still don't have as much experience. They're extremely smart people.
1:06:38
But because I approached it in a principled way with elephant goldfish,
1:06:42
my carrot is At some point in the near future, I get to go to the LDB and it's going to be a fun time.
1:06:46
That's my carrot. You are going to be producing better things, I promise you that with this approach, as opposed to just by coding on the stick end.
1:06:53
And then I'll get to Peter on the stick end when you're out there in industry.
1:07:03
One that goes into production that's in charge of billion dollar revenue streams.
1:07:32
If a mistake gets made, there's the whole idea of blameless postmortem culture where they look at the mistake and nobody gets in trouble.
1:07:37
And that's true for the most part, as long as they genuinely feel like learning is happening.
1:07:46
But if this blameless postmortem happens and your name is attached to a mistake that gets made over and over again,
1:07:51
guess who is eventually not going to be working at this company anymore? That's a huge stick, at least for me.
1:07:59
Oh, and again, you're still going to make mistakes.
1:08:06
I don't know about a great way to shift the mentality to wanting to do this first.
1:08:11
Outside of I would recommend you try it. And I personally I started doing this back at Gemini 2.5 Pro or like opus 4.5 ERA of Things,
1:08:17
and it was a legitimate step function improvement of things that was happening.
1:08:29
And I think the carrot is much stronger than the stick.
1:08:34
And I don't have the psychological one weird trick to do it outside of.
1:08:38
Just try it out. I think it can get you a lot of miles there.
1:08:43
Is that good enough, or do you have any follow ups? No. Thank you.
1:08:48
Thanks very much. It's a hard problem. Yeah. Yes it is.
1:08:52

Slides Changed in Below time

0:09 0:18 0:54 3:24 4:39 5:30 5:54 6:57 7:18 8:12 8:45 10:03 11:12 12:06 13:06 13:33 15:12 23:39 24:09 24:45 27:39 27:48 27:54 30:24 30:39 31:42 32:48 34:45 35:54 37:21 37:48 38:09 38:15 44:36 47:48 48:30 48:51 49:36 50:36 50:57


