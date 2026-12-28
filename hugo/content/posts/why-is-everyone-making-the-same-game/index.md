---
title: "Why is everyone making the same game?"
date: 2026-12-28
draft: true
tags: ["Games", "AI"]
categories: ["blog"]
slug: "why-is-everyone-making-the-same-game"
type: feature
highlight: "same game?"
illustration: lighthouse.html
description: "I wanted to know what my LinkedIn feed was telling me about the games business. I think I learned more about the people paying for Claude."
teaser: "Two mountain biking games called Fall Line got me wondering who all these browser games are for."
---

Have you seen that downhill mountain biking game on X? The one where you're looking over the handlebars as you fly down a dirt trail in the woods. They used GPT-6.3 Astra and you can play it in your browser.

I can even give you the name. It's called *Fall Line*.

I still need to know what color the guy's sleeves were before I can send you the link.

{{< comparison "bikes" >}}BananaOfMercy posted an update to [November's game](https://x.com/BananaOfMercy/status/2123037856398733438) on December 13. Nine days later Raster Rain posted the one with orange sleeves.{{< /comparison >}}

I can see how you'd arrive at *Fall Line* for a mountain biking game. I have a slightly harder time explaining how we ended up with two pixel art games called *Dusk Patrol* where you fly a fighter jet over the water at sunset.

{{< comparison "dusk" >}}If you try to do a barrel roll in the wrong one you'll restart the game.{{< /comparison >}}

I've been seeing a ridiculous number of these games on LinkedIn and X lately. I make games, so my first reaction was to wonder how many more people I was going to be competing with.

Then I read what the developers of two first-person shooters had to say about the price.

{{< post-lines "rain" >}}

Usually when a trailer mentions how much a game costs, I expect to find out how much it costs **me**.

I think a lot of this apparent boom in game development is happening outside the games industry. In these posts, **the programmer is the customer**. Say I have some Claude usage left over before my weekly limit resets. I spend it making a game. You watch the clip and start wondering what you could get Claude to build for you.

That's a pretty successful demo of a coding tool. Neither of us has to play the game for it to work.

If somebody showed me one of these clips in a pitch for a game, I'd have one question. How many people would still want to play it if you left out the part about how it was made?

## Why do they look so similar?

These two posts went up on the same day.

{{< comparison "cities" >}}Singapore got the entire country up and running an hour and 42 minutes faster than San Francisco got a scooter.{{< /comparison >}}

It turns out [Asadbek](https://neongamewall.com/game/ride-around-sf) and [Agam](https://neongamewall.com/game/fly-around-sg) had both seen [Anmol Tukrel's *Bike Around NYC*](https://neongamewall.com/game/bike-around-nyc) and wanted one for their hometown. Honestly, I get it. The first thing I'd do in one of these games is try to find my apartment.

Sometimes you can see the resemblance before either game has been built.

{{< comparison "racers" >}}My favorite part of those 23 identical words is “from scratch.”{{< /comparison >}}

I compared [43 public prompt records](prompts.csv) from two game galleries. Three pairs shared at least ten words in a row. In two of those pairs both prompts came from the same account. Prasenjit, for example, gives the same instructions about Git whether he's making a [surfing game](https://agentplugins.pro/ai-games/claude-opus-5-6/wave-ride/) or [one where you fight a mountain](https://agentplugins.pro/ai-games/claude-opus-5-6/mountain-king/).

The third pair was [Token Gremlin](https://agentplugins.pro/ai-games/gpt-6-3-astra/cyberpunk-open-world-racing/) and [Ali Romman](https://agentplugins.pro/ai-games/gpt-6-3-astra/one-shot-cyberpunk-city-racer/), above.

<details class="examples">
<summary>How I compared the prompts</summary>

I took all 43 entries with prompt text in my December 27 snapshot of AgentPlugins' [Astra](https://agentplugins.pro/ai-games/gpt-6-3-astra/) and [Opus](https://agentplugins.pro/ai-games/claude-opus-5-6/) galleries. I lowercased the text, treated runs of letters and digits as words and looked for the longest consecutive match in each of the 903 possible pairs. I chose a ten-word cutoff to inspect the longer matches.

Some entries are excerpts or include several prompts. Splitting on punctuation and spaces also works better in some languages than others. The matches tell us what the galleries published. I can't tell who wrote it first or what anyone actually ran.

In a separate archive I found a third racer, posted by [August](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2133580606076297447). Take out the labels between the two prompts and all 234 words match [Token Gremlin's entry](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2132062028676112460). That includes the request for giant robotic dragons.

</details>

I was curious how much of this you'd get if you left the model to its own devices. Sil Hamilton and David Mimno [asked four models to write 20,000 stories](https://arxiv.org/abs/2605.26492) using variations of “write a story.” More than half featured a lighthouse.

One of the names that kept coming up was Mara.

Here's a browser game I came across called [*Lantern Cove: The Borrowed Light*](https://lantern-cove.akartit.chatgpt.site/). The lighthouse has gone dark. Guess what the protagonist's name is.

**Mara.**

{{< lantern-cove >}}

I'd love to see the prompt for that one. But you can also get a familiar sunset just by running the [Three.js ocean example](https://github.com/mrdoob/three.js/blob/dev/examples/webgl_shaders_ocean.html). The default elevation of the sun is two degrees.

{{< sun-elevation >}}

You can have a pretty good-looking sunset over the ocean before you've decided what the player is going to do there.

## Why make a game in the first place?

[Someone on Reddit](https://www.reddit.com/r/ClaudeCode/comments/1wydcos/i_gave_cc_10_hours_and_50_of_my_weekly_x20_limit/) was going to bed with half a week's worth of Claude usage left. They gave it ten hours and this assignment.

> I'd love for you to create a completely pointless game. The point is to use up all of the rest of my tokens.

They got a game about wasting time at work and were delighted with it.

There's even a [Claude Code plugin](https://github.com/FantasticSalad/burn-my-usage) for scheduling work before your limit resets.

I can sympathize. There are very few things I'd let a coding agent spend ten hours doing to my production database while I'm asleep. I'd be very curious to see how much of Bogotá it could fit into [a browser tab](https://neongamewall.com/game/bogotown) by morning, though.

And if I wanted to show you how good the new model is, how much time would you give me to walk you through a database migration?

{{< post-lines "boats" >}}

On Monday, Rockstar supposedly spent thirteen years making GTA VI. By Tuesday, all thirteen years had gone into the water.

## Can you measure leftover quota in speedboats?

On December 11, [OpenAI released GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) with three times the usage of its predecessor on several paid plans. On December 21, [Anthropic released Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and [started a holiday promotion](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion). On eligible plans your usage bar fills up half as fast through January 3.

Could you work backwards from the number of games getting posted and figure out how much of their subscriptions people usually leave on the table?

I tried counting posts first. I took the X links I'd collected from five sources while looking for examples and picked the day after each launch. I counted each post once. The lists include updates and demos, some of which aren't even games.

| Where I looked | Dec 12 | Dec 22 |
| :--- | ---: | ---: |
| All five sources combined | 198 | 50 |
| Leaving out Frontier Games | 75 | 50 |
| Just NeonGameWall | 10 | 23 |

I went from finding almost four times as many posts after the first launch to finding more than twice as many after the second. All I changed was where I looked.

<details class="examples">
<summary>Where the counts came from</summary>

[Download the 248 links and source flags](posts.csv). The dates are UTC, taken from the X post IDs. I used my December 27 collection from [What People Made](https://www.whatpeoplemade.com/), [Frontier Games](https://github.com/theolundqvist/frontier-games/blob/main/data/games.yaml), the [Astra](https://github.com/JackChen-me/awesome-gpt-6.3-astra-games) and [Opus](https://github.com/JackChen-me/awesome-claude-opus-5.6-games) lists grouped together as GameLists, [NeonGameWall](https://neongamewall.com/) and [Player1AI](https://player1ai.com/).

Coverage varies by date and some of my searches favored particular genres. Frontier Games was my only source for 123 of the December 12 links and none of the December 22 links. The second row keeps posts I also found elsewhere.

</details>

Even the same game shows up in both columns. [On December 12](https://x.com/Dimillian/status/2131676819099361417), you could walk around an abandoned swimming pool in Thomas Ricouard's *Afterlight*. [Ten days later](https://x.com/Dimillian/status/2135276440866496993) the same project turned up again. By then [you had a flashlight, an inventory and a save file](https://neongamewall.com/game/afterlight). I'd have counted two games and missed the much more interesting fact that Thomas was still working on the first one.

Let's try some made-up numbers. Say I follow 10,000 people on the same plan for a week and see 100 games made specifically to burn spare quota. Give each game [the 4% of a weekly allowance Binkg reported for *Blackout District*](https://x.com/dummerspast39/status/2135111025188065743). That's one person's experience. I don't know the average.

If one in ten of those games gets posted, I'd estimate 1,000 games. At 4% each, that's 40 full weekly allowances, or **0.4% of the group's quota**. If one in a hundred gets posted, I'd estimate 10,000 games and **4% of the group's quota**.

The same 100 posts give me estimates a factor of ten apart. And even if I knew exactly how much spare quota went into games, I'd still know nothing about the guy who closed his laptop with 80% left.

I think the posts might be useful for tracking **when** developers have quota to spare. I'd ask a group of subscribers to record their remaining allowance a day before each weekly reset. In the weeks when they have half their quota left, do they start more games that last day than in the weeks when they've almost run out?

I'd track the games they never posted, too. If the fraction they share stays fairly steady, counting posts could tell us something. A drop after January 3 alone wouldn't convince me. That's also about when everybody goes back to work.

## So what about Astrocade?

On December 9, [Astrocade announced a $60 million round](https://www.astrocade.com/blog/astrocade-125-million-funding) co-led by Sequoia and Peak XV, bringing its total funding to $125 million.

If I'm so skeptical about all these AI games, do I think Sequoia made a silly investment?

I'd take the bet seriously. [Sequoia describes Astrocade](https://sequoiacap.com/companies/astrocade) as a place to discover things to play. Imagine scrolling through your feed, seeing that clip of *Fall Line* and being able to steer the bike with your thumb.

I might crash into a tree, play something else and never touch *Fall Line* again. If I open Astrocade on the train tomorrow and play ten completely different games, Astrocade has a returning player.

[Astrocade reported player numbers](https://www.astrocade.com/blog/astrocade-125-million-funding) for two months, both well before the December wave of demos. I added the last column.

| Month | Monthly players | Plays | Plays per player |
| :--- | ---: | ---: | ---: |
| May 2026 | About 5 million | 140 million | About 28 |
| October 2026 | Over 15 million | 350 million | About 23 or fewer |

The audience roughly tripled while plays per person appear to have gone down. That could happen even if the people who joined in May played more in October. All it takes is a lot of new people trying a handful of games.

As a developer, I'd want to know how many of those 350 million plays I could get paid for. [Astrocade's creator program](https://www.astrocade.com/create/earn) requires 100,000 *significant* plays to qualify. The funding announcement doesn't say how many plays met that definition.

As an investor, I'd start with the five million people who played in May. How many came back in October? On how many separate days? Twenty games on one train ride and one game on each of twenty commutes look exactly the same in that table.

Then I'd ask how much revenue those returning players brought in relative to the cost of finding them, generating the games and paying the creators. I can see the appeal of owning the feed. I'd need those numbers and the price of the deal to judge the investment.

## What happens when you hit a tree?

If I were trying to figure out whether to spend the next year of my life making a mountain biking game, I'd run a much cheaper experiment.

I'd randomly split the audience for the same clip of *Fall Line*. One group sees a caption about which model made it and how long it took. The other gets a challenge to beat my time down the mountain. Both get the same Play link.

For every thousand people who saw each version, how many came back the next day for another run?

That's where I'd start worrying about what happens when you hit a tree. Both games let you press **R** when you screw up.

If you're wearing [orange sleeves](https://neongamewall.com/game/fall-line-raster-rain), you go back to the last checkpoint. The clock keeps running. If you're wearing [blue sleeves](https://neongamewall.com/game/fall-line), you rewind about two seconds. Hold the key down and you can go back further.

If I miss the same turn five times, I'd really like to be able to practice that turn without riding down half the mountain again. If I'm racing a friend, I have some pretty strong opinions about letting him rewind time.

[BananaOfMercy reportedly logged 59 riding sessions in a week](https://neongamewall.com/game/fall-line). If I were making a mountain biking game, I'd get more out of reading about two of those sessions than I got out of scrolling through hundreds of launch posts.

What felt so wrong about riding that bike on Tuesday that you went back and changed it on Wednesday?
