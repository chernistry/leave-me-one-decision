---
title: "Leave Me One Decision"
description: "How to look after an open source project and someone else’s evening. Seven notes on what to do for a contributor and what to leave to them."
date: "2026-12-19"
tags: ["Open Source", "Engineering", "Documentation"]
schemaType: "BlogPosting"
---

# Leave Me One Decision

*How to care for an open source project and respect someone else’s free evening*

## 1. The Evening I Asked You For

Someone offered to help. By the time I replied, we’d already shipped what they’d offered to build.[^1]

All I have to do to leave an issue open is nothing. I’m good at that. Someone else can spend their one free evening finding their way around, fixing the build and working up the nerve to show people their work for the first time. Only they know what that evening cost them.

<figure>

![A craftswoman arrives with her toolbox. The owner is taking down a notice asking for a chair. The chair is already in the workshop.](./illustrations/notice.webp)

<figcaption>“You’re just in time. Could you help me take this down?”</figcaption>

</figure>

This happened on Bernstein, a project I maintain to help people manage the work of AI agents. I showed the volunteer what we’d built, thanked them and listed the tasks still up for grabs. I don’t know how much time they’d already put in.

Before I ask you to help, I owe you an answer to one question. If you pull it off, will we still need it?

Look for a small, unclaimed issue suitable for a newcomer. The labels should give you a sense of the skills you’ll need and whether one evening will do. While you’re choosing, that list is the project’s home page.

We let a script do some of the picking. It looks for small issues where it’s clear how to get started and how to check the result. A recent comment from an outside contributor or a mention in an open pull request can put the selection on hold. Then someone has to read the thread.[^2]

Asking a question doesn’t reserve the issue. Still, I wouldn’t invite someone else to take it while you and I are talking.

Only have tonight? Say so.

> I’d like to give this a go tonight. Is it still up for grabs? I got the example to work, but I couldn’t find where the color changes. Where would you suggest I start?

At the top of one issue about color, a note asked people to hold off. A patch was already in review. I looked in after the issue closed. Both labels newcomers use to find unclaimed work were still there.[^2]

Before adding a label like that, I’d check for similar issues, look through open pull requests and ask whoever’s already halfway there. I’d say in the first line which part is still up for grabs.

## 2. Where the Instructions Ran Out

Take the published package, an empty directory and a made-up example. Follow the first page of the guide as if you’d just arrived. Had to do a step from memory? Make a mark in the margin. That’s where the instructions ran out.

I’d put one of those marks in our own guide. In December, the link for newcomers led to a volunteer program. Its main issue had closed back in November as *not planned*. The link worked perfectly.[^3]

On another project, a contributor tried the Windows installation. The build succeeded. After a fix, a manual call inside the container returned a test record. Running the command directly on Windows still failed. No one tried calling it through the assistant.[^3]

So what do we put next to Windows?

Four lines will do. Which version you installed, where you ran it, what you got back and where you stopped. For any step you didn’t reach, write *not tested*.

You can write that report before you know how to fix the code. My job is to make the distinction clear to the next Windows user. Preferably *before* the command.

Take the verb *supports* in a description. Follow it until you find the step where the user gets what you promised. Sometimes the best thing you can ship by evening is a more modest sentence in the help text. And a test that might one day earn the old sentence back.[^4]

I’d like to borrow a trick from people who count birds. One observer calls out the birds they spot. The other writes them down and adds the ones the first observer missed. Then they trade places.[^5]

<figure>

![A bird is perched on the observer’s top hat. His partner has spotted it without binoculars.](./illustrations/observers.webp)

<figcaption>“Put me down for one.”</figcaption>

</figure>

Try it in pairs. One of you installs the program from scratch, saying each step aloud. The other keeps two columns. On the left, what the guide says. On the right, what the reader already knew. Silently changed directories. Recognized a line that looked like an error and carried on.

Switch roles for the uninstall. The right column is your first draft of a patch. Show the revised page to a third person. Do they stumble in the same place?

What I borrowed from the bird counters was the way they split the work. The number of birds spotted tells us nothing about how many steps we missed. I wouldn’t count this exercise as two independent reviews either. We could hear each other.

On release day, take yesterday’s instructions and today’s package. Follow the link on the website, run the example and try uninstalling the program. People keep bookmarks. Often in their heads.

## 3. Leave Me One Decision

Back to that color issue. We wanted to know how easy it was to read a short word on a colored warning badge. I’d start by comparing the text and background colors in the style sheet.

There’s a catch. The badge uses the same color as the letters for its fill, at fifteen percent opacity. The surface underneath shows through. If I compare two colors from the style sheet, I risk testing a combination that never appears on screen.[^6]

<figure>

![A swallow’s silhouette on a pane of glass. One wing disappears against the dark half of the background.](./illustrations/swallow.webp)

<figcaption>“Both wings are accounted for.”</figcaption>

</figure>

If I know that going in, I’ll tell you up front. I doubt you came here to spend an evening digging up what I couldn’t be bothered to write down.

In another issue, one of the questions was hiding in a collapsed prompt for an AI agent. If you came without an agent, you might never have known you had another decision to make.[^7]

I’d keep every question in plain sight in the issue description. I’d save the prompt for pointers that spare us both some digging. Here’s what I’d write for the warning badge.

> Find where the warning is drawn and where the theme colors are defined. Trace those colors through to the screen. Show a simple case where the comparison gets it wrong. Find the closest test. Tell me how to repeat the check and what you verified yourself. Leave the files untouched for now.

Close the prompt. How would you check that the text stays legible when you switch themes? What would you have to see on screen to change your mind?

<aside>

*Try this in the margin. Place the same translucent badge on a white background, then on a dark one. Keep the text color and opacity the same. What does your test pick up?*

</aside>

Let’s take the old example where the warning is hard to read and the fixed version. I’ll accept any method that can tell the two apart on the backgrounds we use.

I’d try calculating the final color by blending the layers. That way we could run the check without opening the page. You might suggest sampling colors straight from the page.

In a working copy, let’s change just the background underneath the badge and leave its own colors alone. If the word becomes illegible on screen and my formula misses it, I’ve left out a layer. My turn to change my mind.

We could add that layer to the formula. Or we could render the example every time and check the result. Which will be easier to maintain when we add another theme?

The contributor who sent in the patch chose to calculate the color with the underlying surface factored in. They explained why and kept the old failing example in the test. You can see exactly what bug it catches.[^6]

If that’s the only solution I’ll accept, why did I ask you?

Let the machine run through every theme. There’s still time for you to notice we’re testing the wrong thing and change the test.

Giving an issue back should be as easy as taking it on. One contributor asked me to unassign them. They hadn’t started and didn’t want to hold anyone up. I added a note about what we’d already done elsewhere and what was missing. The next person could start halfway through.[^8]

You don’t owe anyone an explanation. If you’ve dug anything up, a couple of lines will do.

> I’m giving this one back. I traced the setting as far as the input parser. I didn’t get to check whether the running service reads it. That’s where I’d start. I’m not working on a patch.

## 4. What Would Change My Mind

Say you want to speed up the automated checks and propose adding more machines. I’ve got yesterday’s timings. I suspect setting up each machine will eat up all the time we save.

How do we get something useful out of this argument?

We had a similar argument once. One file of tests took about eighty seconds to run. The rest of us had to wait for whichever machine drew that file. I proposed splitting the file first. We could divide it by running time or keep related tests together. Either was fine with me as long as we kept every test. The contributor chose to group them and explained why.[^9]

We agreed to vary the number of parallel workers separately. I asked for at least two runs per configuration, all on the same day.[^9]

That can be enough to spot a big difference. If the gain gets lost in the usual variation from run to run, I’d hesitate to promise a speedup.

It took me too long to get into the habit of asking myself one question during review. *If you show me exactly what I’m asking for, will that settle it?* If the answer is no, spare someone an evening. Tell them what’s bothering you before they sit down to make charts.

Sometimes it works the other way round. Someone brings me the answer to a question I never thought to ask.

A contributor was testing installation on Linux. In their setup, one worker could take two jobs. The worker was marked unavailable. They ran the demo without a program it needed. The demo failed as expected.

But now the slot for a second job was open. Just before it failed, the demo had declared the worker healthy.[^10]

<figure>

![One leg of a bench is broken. A man is about to sit down at the other end.](./illustrations/bench.webp)

<figcaption>“The second seat is free.”</figcaption>

</figure>

If I’d just asked for a screenshot of the error, I’d have seen exactly what I expected.

When something breaks, try the next ordinary step in a disposable copy. What can another user do now?

Thank the contributor for a good experiment right away. Name exactly what they spotted. If you’d like to tell the story outside the thread, ask their permission first.

## 5. The Line We Kept Apologizing For

Six open pull requests. Each in a different part of the project. All six had to add a line to the same release notes file.[^11]

Imagine the exchange. Please update your branch. Thanks. Sorry, we just merged another patch. Could you update it again?

<figure>

![Six clerks, quills in hand, lean over a single line in a shared ledger.](./illustrations/ledger.webp)

<figcaption>“You may work in any order.”</figcaption>

</figure>

After a while it gets embarrassing to apologize. We’re the ones who left a single line on the form for all the signatures.

Now each change gets its own file. Write down what will change for the user. We can assemble the notes automatically before the release.[^11]

Keep a list of things you’ve apologized for twice. There’s bound to be an unusually good engineering problem in there somewhere.

How do you know if it’s worth taking on? Before the next release, I’d put a prediction in writing. How often will patches get in each other’s way solely because they share a release notes file? How many cases will I look at, and what result would persuade me to try separate files?[^12]

If you’re short of examples by the deadline, the question stays open. After the switch, count again. And ask the person putting the release together how much of the work we’ve shifted onto them.

Two changes can each work fine on their own and break the build together. Find out what was tested together. Tell the author what you saw and who’s taking the next step. After the merge, check the main branch. If a required check fails, clear the way for a fix first.[^11]

If we can’t try every pair, which two changes should we test first?

Once a week I’d start the morning with a question like that. I’d open a paper, pull up a fellow developer’s code and closed issues, and read the latest release notes for a tool we depend on. Alongside them I’d put an example of something that went wrong for us.

One of our issues cited a study and proposed starting with pairs of changes that touch some of the same files.[^13]

Suppose one patch changes the program’s response. Another, in a neighboring file, expects the old response. That’s where the idea we borrowed might let us down.

Write down who you got the method from and what it assumes. How could you compare it with ours at little cost? What result would make you drop it? Check the license before you borrow anything.

If the latest version of the tool has already solved your problem, go ahead and close the notebook. That’s one whole feature we won’t have to build.

## 6. The Second Invitation

One question is enough to get started. Could you try installing it on Windows?

We merged the patch. Now I’d offer its author something else. They’ve already spotted what I missed. Why put them through another audition?[^14]

> Would you like to look after the Windows installation notes? You’d decide what to test and when to set us straight if the guide promises too much. I’ll be the second reader on your first change. If you only came to fix the installation, we’re done. If you take this on and change your mind, you can hand it back.

<figure>

![A gardener holds out a watering can. His colleague examines a leaf on a small lemon tree through a magnifying glass.](./illustrations/lemon.webp)

<figcaption>“Are you sure it needs water?”</figcaption>

</figure>

On our UI issue board, we invited people to choose the direction of their own part of the project. You can decide the fate of one screen without signing up to redo the rest.[^8]

I’d put in writing what you can decide without me. From day one you can collect reports and submit patches from your own fork. Later you might need permission to triage issues in a single repository. Giving an approval that counts toward a merge, changing the build and publishing a package are three separate conversations.[^14]

Did the automation request a review? Check that the reviewer actually appears on the list. In our project the job can go green with a note saying the request never went out.[^14]

Ask how much time the person is willing to give you. A good patch is silent on the subject. If you need someone on duty every Friday, say so and talk about pay. You can’t quietly make a weekly shift part of the price of getting a patch accepted.

I want to go away for a week and come back to find decisions I wouldn’t have made myself. Otherwise all I’ve left you is the typing.

At the time, our project rules let colleagues with the right permissions merge routine changes without me. Releases and changes to protected files had to wait. Even a single line in an automation file could land on the waiting list.[^15]

Who worked on the patch? Who can approve it? Which revision did they see? Will their approval still count after the next change? The answer may be different in the project next door.

Before you go, name the next routine decision, the person who’s agreed to make it, where they’ll record it and the first thing that can wait. Have your colleague show you what they’d do with a real patch. If the whole answer is *send me a message*, there’s my next task.

## 7. Friday Without Me

There’s a practice exercise where a team puts out a weekly report like clockwork until one day it’s late. The instructions end just where the person filling in needs them.[^16]

Here’s my version for two people. The rules are made up. All you need is a sheet of paper and a pencil.

> **Friday.** You’re looking after the project. The guide says you can accept a documentation patch if a reader has reproduced the example and an independent reviewer with the right permissions has approved that exact revision. Only the maintainer who’s away can publish the package. In this exercise the reviewer has one day to respond. Then the request goes to their backup. The space for the backup’s name is blank.

> **First envelope.** A reader has reproduced the corrected example. An independent reviewer with the right permissions has approved this revision. All required checks are green. Write down your decision and the line in the guide that allows it.

> **Second envelope.** The reader got the same result. Yesterday morning the review request failed to go out. The job that sends it is green. There’s no approval. The author wants the package released today. Where do you stop? What do you write back?

Hand your notes and pencil to your partner. Have them change one sentence in the guide and play through the second envelope again. This time without your help.

<figure>

![A mail carrier holds out a sealed envelope to an empty chair.](./illustrations/post.webp)

<figcaption>“I come to this address every Friday.”</figcaption>

</figure>

<details>
<summary>A Closer Look at the Two Envelopes</summary>

I’d accept the first patch. Alongside the decision I’d leave links to the revision, the reader’s report and the approval. The next person can check that the reader reproduced the example and the reviewer approved the very patch I accepted.

The second envelope is missing an independent approval. I’d write something like this.

> A reader has already reproduced the example. Our review request never reached anyone. I’ll take care of finding a reviewer and post an update here on Monday, even if I’m still looking. The package release will have to wait for the maintainer. You don’t need to resubmit the patch.

Put the name of the person who’s agreed to cover for the reviewer on your practice roster, along with a way to reach them. Did the request fail to go out, or has a day gone by without a reply? Contact the backup. Make sure the request got through. That doesn’t give anyone the right to publish the package.[^17]

</details>

---

Let’s be human about it. <sup>[18](https://www.sefaria.org/Leviticus.19.18?lang=bi)</sup> <sup>[19](https://www.sefaria.org/Sanhedrin.56a.24?lang=bi)</sup>

I could stand to remember that myself when it would be so easy to sit down and take over the very task you came here to figure out.

I’m happy to give the project my whole evening tonight. I can’t promise it every evening I have left. I’d like to keep some time for another project. I think you would too.

I picture someone opening an issue here for the first time a year from now and asking where to start. I’m just about to write down how I’d solve it when I see your reply.

You’ve already shown the newcomer an example where my way gives the wrong answer. And you’ve left them the best part. How do you fix it?

## Notes and Sources

These notes draw on public discussions and code from four projects as of December 19, 2026. I’ve paraphrased the conversations. I wrote the exercises, prediction and sample replies for these notes. My accounts of the studies are based on their abstracts. Check the project itself for the current rules.

[Bernstein](https://github.com/sipyourdrink-ltd/bernstein/commit/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781) · [Hireex](https://github.com/sipyourdrink-ltd/hireex/commit/030623c679f05f5c89a56fe9c0ecf92384da2a5e) · [Roplu](https://github.com/sipyourdrink-ltd/roplu/commit/823c79ec5726d55d3079bb5a3756e99faf6318b4) · [Yople](https://github.com/sipyourdrink-ltd/yople/commit/b3452b6ff403880c2d7323aa841db7d8dec4aee4)

[^1]: **When the reply came late.** The thread records an offer to help and a reply listing the work still available. There’s no way to tell how much time the contributor had already spent. [Offer and reply](https://github.com/sipyourdrink-ltd/bernstein/issues/204#issuecomment-4174002390) · [The conversation continues](https://github.com/sipyourdrink-ltd/bernstein/issues/204#issuecomment-4174911323)

[^2]: **Finding an issue.** Size and labels give you a starting point. If a contributor has already joined the discussion, first find out who’s doing what. [How issues are selected](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/scripts/issue_shelf.py#L122-L193) · [The color issue](https://github.com/sipyourdrink-ltd/bernstein/issues/3589) · [Review process](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/docs/governance/review-charter.md)

[^3]: **Where the guide takes you.** The link check and the installation report concern different projects. The Windows report describes a manual call inside a container. It doesn’t confirm a call through the assistant. [Contributor guide](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/CONTRIBUTING.md#L22-L95) · [Closed program](https://github.com/sipyourdrink-ltd/bernstein/issues/3863) · [Installation report](https://github.com/sipyourdrink-ltd/hireex/pull/127)

[^4]: **What “supports” means.** A passing test run can include an expected failure. Find out what the check guarantees and which part of the promise it leaves untested. [Tracing a promise in the docs](https://github.com/sipyourdrink-ltd/bernstein/issues/3127) · [Restart tests](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/docs/contributing/testing.md#L11-L37)

[^5]: **Two observers.** The division of roles comes from the abstract of a paper on bird counts. Reading a guide in pairs is my suggestion. [Nichols et al., The Auk, 2000](https://www.usgs.gov/publications/a-double-observer-approach-estimating-detection-probability-and-abundance-point-counts)

[^6]: **The color you see.** The merged patch accounted for color blending. Sampling the rendered page is another possible approach. I chose the demonstration colors for these notes. [The issue](https://github.com/sipyourdrink-ltd/bernstein/issues/3589) · [The contributor’s choice](https://github.com/sipyourdrink-ltd/bernstein/pull/4164) · [Test with the original example](https://github.com/sipyourdrink-ltd/bernstein/blob/d8de7c1fc94573ccec157c90ff70c5836682b2ef/tests/unit/test_webui_contrast.py#L335-L361)

[^7]: **The question inside the prompt.** In the original issue, a question tucked inside the agent prompt asked how an older version of the program should read an unfamiliar field. I wrote the color prompt here as an example. [Catalog issue](https://github.com/sipyourdrink-ltd/bernstein/issues/3865) · [Color issue](https://github.com/sipyourdrink-ltd/bernstein/issues/3589)

[^8]: **Giving work back or choosing what to take on.** The handover note is an example. In the actual thread, the contributor asked to be unassigned before starting work. [The contributor’s request](https://github.com/sipyourdrink-ltd/bernstein/issues/3133#issuecomment-5669064669) · [The reply and the work still to do](https://github.com/sipyourdrink-ltd/bernstein/issues/3133#issuecomment-5703745655) · [Parts of the interface](https://github.com/sipyourdrink-ltd/bernstein/issues/1262)

[^9]: **What we agreed on before the comparison.** The thread includes the initial timing, the decision to group related tests and a request to compare configurations. We draw no conclusion here about a speedup. [The issue](https://github.com/sipyourdrink-ltd/bernstein/issues/4756) · [Conditions for comparison](https://github.com/sipyourdrink-ltd/bernstein/issues/4756#issuecomment-5463038137) · [The contributor’s choice](https://github.com/sipyourdrink-ltd/bernstein/issues/4756#issuecomment-5463088322) · [Next step](https://github.com/sipyourdrink-ltd/bernstein/issues/4756#issuecomment-5463155257)

[^10]: **What changed after the error.** In the contributor’s report, the demo ran without Docker. The second slot on the same worker became available to reserve. That’s enough to prompt the next question. There’s no claim here that anyone ran another person’s job in that slot. [Contributor report](https://github.com/sipyourdrink-ltd/roplu/pull/13) · [Recognizing contributions](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/CONTRIBUTING.md#recognition)

[^11]: **One line for everyone.** The thread mentions six open pull requests. I imagined the exchange about updating a branch. Separate notes make the list easier to compile, but the changes themselves can still conflict. [The problem](https://github.com/sipyourdrink-ltd/bernstein/issues/4474) · [Individual release notes](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/docs/release-notes/README.md) · [Compiling the list](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/scripts/rotate_release_notes.py#L59-L83) · [Merge queue](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/CONTRIBUTING.md#L194-L205)

[^12]: **A sample prediction.** This is a practice exercise. Each morning until the release, pick the two oldest pull requests ready for review that touch different parts of the project. If they’re the same age, take the lower number first. Use each pull request once. Test each pair against a common base in a temporary working copy. If at least three out of ten pairs conflict only in the shared release notes file, try separate files. If you have fewer than ten pairs, leave the question open. I made up the threshold for the exercise. [The story behind the example](https://github.com/sipyourdrink-ltd/bernstein/issues/4474)

[^13]: **Where the hypothesis came from.** The idea of using predictions to choose pairs for trial merges comes from the paper’s abstract. The suggestion to start with changes that touch the same files came from the project issue. [Project proposal](https://github.com/sipyourdrink-ltd/bernstein/issues/3279) · [Owhadi-Kareshk, Nadi and Rubin, 2019](https://arxiv.org/abs/1907.06274)

[^14]: **What follows a first patch.** The second invitation is an example. One project’s guide suggests inviting a contributor to look after an area once they’ve had three changes accepted there. No permissions are granted automatically. [Original patch](https://github.com/sipyourdrink-ltd/hireex/pull/127) · [Inviting someone to look after an area](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/CONTRIBUTING.md#L22-L95) · [How the review request is sent](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/.github/workflows/area-steward-review.yml#L32-L74) · [Which approvals count](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/docs/governance/review-charter.md)

[^15]: **Who gets to decide.** It matters whether the patch itself changed or the same patch moved to an updated base. Check which rules your project currently applies to this revision. [Rules at the time of writing](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/docs/governance/review-charter.md) · [What the queue tests](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/CONTRIBUTING.md#L194-L205)

[^16]: **Where Friday came from.** The starting point was an exercise about a late report. I made up the envelopes, roles and restrictions for this rehearsal. [Handover exercise](https://github.com/sipyourdrink-ltd/yople/blob/b3452b6ff403880c2d7323aa841db7d8dec4aee4/data/workflows/handover-rehearsal.json) · [A real example of a review request](https://github.com/sipyourdrink-ltd/bernstein/blob/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/.github/workflows/area-steward-review.yml#L32-L74)

[^17]: **The rules behind the answers.** Both decisions depend on the fictional rules for this Friday. Whether the documentation is ready and whether the package can be published are separate questions. [Walkthrough of the original exercise](https://github.com/sipyourdrink-ltd/yople/blob/b3452b6ff403880c2d7323aa841db7d8dec4aee4/data/answers/handover-rehearsal.json)

---

<small>AI helped with editing and translation. Gemini 4 Carbon suggested alternative versions of paragraphs and read the notes from several readers’ perspectives. GPT Image created the seven illustrations.</small>

<small>One stroke in the margin of a John Tenniel illustration for Lewis Carroll’s “Alice’s Adventures in Wonderland” can draw your eye to a telling detail. The collection “Alice. All 92 Illustrations, Digitized” gives the same drawing a page of its own, leaving you time to pause. From “The New Yorker 90th Anniversary Book of Cartoons” (2015) I borrowed the trick of using a short caption to change the meaning of what you’ve just seen.</small>
