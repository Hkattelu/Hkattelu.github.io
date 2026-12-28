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
description: "déjà vu every time someone tells me they made a game"
teaser: "Very familiar ways of announcing you made a browser game"
---

These last couple of weeks, I've been randomly seeing posts about people making browser games across
my various feeds at a rate that I had never seen before.

Now, obviously this is to be expected as more and more people are using LLMs to code.

Every single time I would open my app or refresh a feed, I would see a game post from a different person,
and I wasn't even engaging with any of them. So, I started to look a little closer and started to
recognize a few patterns.

I think a big part of this boom is AI quota, since subscription usage expires if you don't use it and a browser game is an easy thing to spend it on.

*[What do these posts tell you about demand for coding tools, and what would you tell a game studio reading the same feed?]*

The first egregious example I found was about cyberpunk racers.

{{< comparison "racers" >}}"a genuine AAA racing game"{{< /comparison >}}

Look pretty similar if you ask me, down to the 23 words in a row that [Token Gremlin](https://agentplugins.pro/ai-games/gpt-6-3-astra/cyberpunk-open-world-racing/) and [Ali Romman](https://agentplugins.pro/ai-games/gpt-6-3-astra/one-shot-cyberpunk-city-racer/) used in their prompts.

<details class="examples">
<summary>How often did the prompts match?</summary>

Of the [43 entries with prompt text](prompts.csv) in the December 27 snapshot of AgentPlugins’ [Astra](https://agentplugins.pro/ai-games/gpt-6-3-astra/) and [Opus](https://agentplugins.pro/ai-games/claude-opus-5-6/) galleries, three pairs shared at least ten consecutive words. In two pairs both posts came from the same account, leaving the two racers above as the only match across accounts at that cutoff.

The comparison used all 903 possible pairs, ignoring capitalization and treating each run of letters or digits as a word. This works better in some languages than others, and some entries only include excerpts.

A third racing game shows up in Jason Zhu’s archive, where [Token Gremlin’s two prompts](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2132062028676112460) and [August’s](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2133580606076297447) match for **all 234 words** after excluding the labels between the prompts. The archive can’t tell us who wrote them first.

</details>

Then there are the city games.

{{< comparison "cities" >}}Apparently both of these people saw [*Bike Around NYC*](https://neongamewall.com/game/bike-around-nyc) and decided to make their own versions.{{< /comparison >}}

## Friday-night quotas

This wave coincides with two model launches ten days apart. On December 11, [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/) announced three times as much GPT-6.3 Astra usage as GPT-6.2 Astra on ChatGPT Plus, Pro and Business. On December 21, [Anthropic released Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and began a [holiday promotion](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion) doubling usage on eligible Claude plans through January 3. Some subscribers also got a one-time reset to use by 11:59 p.m. Pacific on Christmas Eve.

Suppose it’s Friday night and you’ve used 42% of your coding plan with eleven hours to go before it resets. You could start a long-running job to just make a game!

- In the [README](https://github.com/RiteshPokharel/endless-surf/blob/b43e3dc57491e349f2116ba33ac514ffb21d5a1b/README.md) for [*Endless Surf*](https://surf.riteshpokharel.com.np/), Ritesh Pokharel writes “claude gave everyone 2x tokens for christmas so I had to burn them all lol.”
- There’s a Claude Code plugin called [burn-my-usage](https://github.com/FantasticSalad/burn-my-usage).
- [High Sierra Labs](https://highsierralabs.github.io/End_of_week_challenge/) lists 18 leftover-quota projects, including an interactive polyhedron and a cosmic ray simulation.
- [One Reddit poster](https://www.reddit.com/r/ClaudeCode/comments/1wydcos/i_gave_cc_10_hours_and_50_of_my_weekly_x20_limit/) gave Claude Code ten hours and half a weekly allowance to make a deliberately pointless game. [Another](https://www.reddit.com/r/ClaudeGameDev/comments/1xaaqgn/what_one_claude_max_weekly_limit_can_build_a/) framed a space sim around a week’s Claude Max limit.
- Reformed IT, a British IT company, [built 24 arcade games](https://reformed-it.co.uk/how-we-built-advent-arcade-with-claude-code/) for an Advent calendar in about two days. They used at most 22% of one week’s Claude allowance, which they price at £4.57.
- On Christmas night, [an Ask HN poster](https://news.ycombinator.com/item?id=51055923) had a holiday reset and a weekly reset coming up. One of the jobs they queued was polishing a 3D browser game they estimated was already 80% done.

Some people even report how much of their quota a game took, in this case 2% and 4% of two different plans.

{{< post-lines "rain" >}}

{{< still "rain" 0 >}}*Black Rain: Requiem*. Token Gremlin used Astra and Binkg used Opus.{{< /still >}}

*[How do you decide what to do with your own leftover quota?]*

## The wall of clones

Apparently BananaOfMercy spent [a week in November](https://x.com/BananaOfMercy/status/2123037856398733438) telling Fable 5.2 about the handling on a downhill mountain bike game called *Fall Line*. Nine days after the [December 13 camera update](https://x.com/BananaOfMercy/status/2132060849145819221), another game with the exact name pops up.

{{< comparison "bikes" >}}Both games are called *Fall Line* and pressing **R** moves you back.{{< /comparison >}}

I found it funny that these had name collisions though, so I wondered what the people making winter sports games had settled on.

{{< comparison "frostline" >}}To be fair, these games are a bit different, but again, one’s called *Frostline* and the other’s called *Frostline Wildrun*.{{< /comparison >}}

But let's not forget zombie shooters!

{{< comparison "signal" >}}Yea bro you can have the homework just change it a little{{< /comparison >}}

In both games you’re looking down a pistol at a stretch of wet ground, with your health in the bottom left and your ammo in the bottom right.

Another great name collision is *Low Sun*, a sunset game where you move fast on 4 wheels!

{{< comparison "sun" >}}Well, they both have 4 wheels{{< /comparison >}}

NeonGameWall added [“Longboard”](https://neongamewall.com/game/low-sun-longboard) to resolve the name collision. The [car game](https://neongamewall.com/game/low-sun) won out! Odin’s [original racer](https://browsergaming.com/games/low-sun/) was already out earlier to be fair, and his post was just an update.

*Dusk Patrol*(s) is a great example of how even the controls and the displays are the same!

{{< comparison "dusk" >}}F to fire, Shift to boost, but R is different depending on which one you’re playing.{{< /comparison >}}

Both projects credit Claude Opus 5.5 in their histories. [Josh Hamilton’s](https://github.com/nearbycoder/dusk-patrol/commit/32110faef8702972404ae95527437ed0e9b70ad3) is just about flying. In [jeiel85’s](https://github.com/jeiel85/dusk-patrol/commit/a79b65bbf6a69b750af9c28a0ba38fc3f9d6d2ed), you’re fighting off waves of enemies.

<details class="examples">
<summary>More games with similar names</summary>

Even a simple brick breaker gets the same name twice.

{{< comparison "breaker" >}}Two games called *Neon Breaker*, in two languages{{< /comparison >}}

I couldn’t establish whether either [Neon](https://github.com/guozihan851-sys/neon-breaker) [Breaker](https://github.com/pikachu-code-ai/neon-breaker) developer used AI, though.

{{< comparison "emberdeep" >}}They agree on the name, the gold lettering and the word *descent* in small type underneath.{{< /comparison >}}

[A-z-i-z-z](https://github.com/A-z-i-z-z/emberdeep#built-100-locally-with-qwen4-strata-studio) describes building the nine-floor version locally with Qwen. The [first commit](https://github.com/jeffrichards314/emberdeep/commit/48454e2dcaf331b6869658f8e8899180392eac1e) for the endless one credits Claude Sonnet 5.5. Some of these games go back to October.

Once you start looking for lanterns you get a lot of moths. I found two games called *Mothlight*, though they are pretty different.

{{< comparison "mothlight" >}}One is a party game and the other is more of an arcade game{{< /comparison >}}

</details>

## Why they all look the same

In May, Cornell researchers Sil Hamilton and David Mimno posted [*Elias in the Lighthouse, Again?*](https://arxiv.org/abs/2605.26492). They sampled 20,000 stories from four models using five prompts. **88.3%** contained at least one word from a list of eleven, including *Mara*, *Elias*, *lighthouse* and *clockmaker*. More than half featured a lighthouse.

Now go look at [*Lantern Cove: The Borrowed Light*](https://lantern-cove.akartit.chatgpt.site/). Its opening line is “The lighthouse has gone dark.” Sure enough, the protagonist is named **Mara.**

{{< lantern-cove >}}

Even [Fal’s own game tutorial](https://fal.ai/learn/tools/how-to-build-a-game-with-gpt-6-astra) tells the model to make the rim light amber.

## NO GAME ENGINE BRO!!!!!

The posts repeat themselves as much as the games do, usually with something like "Free. In the browser. No game engine needed" or some crappy variation of that.

{{< post-lines "boats" >}}

Just looking at surfing games, I found the exact phrase “no game engine” in two posts and two READMEs. I threw in *Offshore* and *Lướt Sóng* at the bottom for comparison.

{{< game-gallery "compare-surf" >}}

If you ever get lost in either of the first two games, keep the mountains on your left and the wall of turquoise water on your right.

Also, how did *Surf* and *SurfSaga* manage to list “the wave, sky, cliffs, surfer” in the exact same order?

My favorite variation on this pitch comes from Leo himself, who opened two posts three days apart like this.

{{< game-gallery "surfing-posts" >}}

*[Who’s the audience for “no game engine”?]*

## Can you estimate how much quota is left over?

Anyway, this is just my feed. I looked a bit more into NeonGameWall since it hosts a lot. [NeonGameWall explains how it picks games](https://neongamewall.com/how-we-check), and anything based on what makes it into a social feed has already been through a round of selection.

*[What would you expect to happen to the number of browser game posts as people get closer to their weekly reset?]*

The table counts distinct X posts linked from five sources on the day after each model launch, including updates and some non-game demos. Each post counts once per row even if several sites linked to it.

| Where I looked | Dec 12 | Dec 22 |
| :--- | ---: | ---: |
| All five sources combined | 198 | 50 |
| Leaving out Frontier Games | 75 | 50 |
| Just NeonGameWall | 10 | 23 |

Frontier Games was the only source for 123 of the December 12 posts and none of the December 22 posts, which helps explain why the first two rows look so different.

<details class="examples">
<summary>Where the counts came from</summary>

The [248 links in the spreadsheet](posts.csv) came from [What People Made](https://www.whatpeoplemade.com/), [Frontier Games](https://github.com/theolundqvist/frontier-games/blob/main/data/games.yaml), the [Astra](https://github.com/JackChen-me/awesome-gpt-6.3-astra-games) and [Opus](https://github.com/JackChen-me/awesome-claude-opus-5.6-games) lists grouped together as GameLists, [NeonGameWall](https://neongamewall.com/) and [Player1AI](https://player1ai.com/). Dates come from the X post IDs in UTC.

The December 27 collection favored particular genres and the sites cover different dates. Even a single project can turn up twice, as Thomas Ricouard’s *Afterlight* did on [December 12](https://x.com/Dimillian/status/2131676819099361417) and [December 22](https://x.com/Dimillian/status/2135276440866496993) after [an update](https://neongamewall.com/game/afterlight).

</details>

<details class="examples">
<summary>How much quota would 100 posts represent?</summary>

Suppose 10,000 people on the same plan post 100 games in a week, each made to use up spare quota. For this example, assume each game takes [the 4% of a weekly allowance Binkg reported for *Blackout District*](https://x.com/dummerspast39/status/2135111025188065743).

- If people post one game in ten, 1,000 games would use 40 full weekly allowances, or **0.4%** of the group’s quota.
- If people post one in a hundred, 10,000 games would use 400 full weekly allowances, or **4%** of the group’s quota.

Both estimates depend on an assumed posting rate and leave out any quota that actually expires unused.

</details>

*[How would you test this when Anthropic’s promotion ends on January 3, given that people are also coming back from the holidays?]*

## Who plays them?

On December 11, [Thomas Ricouard](https://x.com/Dimillian/status/2131480908460957867) posted his Paris Métro simulator and the next day [Nil Ni](https://x.com/_nilni/status/2131881125442420767) shared *Paris Metro Driver*. Both cover all 16 lines.

{{< comparison "paris" >}}Both screenshots show Line 6, one on the Pont de Bir-Hakeim and the other at Trocadéro.{{< /comparison >}}

[*Paris Metro Driver*](https://www.aigameshare.com/games/paris-metro-driver) had 1,165 plays and just under 38 hours of playtime in AIGameShare’s December 28 snapshot of the last 30 days, or about **two minutes a play**.

## What about Astrocade?

On December 9, [Astrocade announced a $60 million round](https://www.astrocade.com/blog/astrocade-125-million-funding) co-led by Sequoia and Peak XV, bringing its total funding to $125 million.

[Sequoia describes Astrocade](https://sequoiacap.com/companies/astrocade) as a place to create and discover games. The last column shows plays per monthly player using [Astrocade’s figures](https://www.astrocade.com/blog/astrocade-125-million-funding).

| Month | Monthly players | Plays | Plays per player |
| :--- | ---: | ---: | ---: |
| May 2026 | About 5 million | 140 million | About 28 |
| October 2026 | Over 15 million | 350 million | About 23 or fewer |

The monthly totals don’t tell us how many of the people who played in May came back in October, or how often they came back to play a different game.

*[How would you evaluate Sequoia’s investment if players kept coming back to Astrocade but never played the same game twice?]*

## Back to Fall Line

If I were trying to figure out whether to spend the next year of my life making a mountain biking game, I'd run a much cheaper experiment.

I'd randomly split the audience for the same clip of *Fall Line*. One group sees a caption about which model made it and how long it took. The other gets a challenge to beat my time down the mountain. Both get the same Play link.

For every thousand people who saw each version, how many came back the next day for another run?

That's where I'd start worrying about what happens when you hit a tree. Both games let you press **R** when you screw up.

If you're wearing [orange sleeves](https://neongamewall.com/game/fall-line-raster-rain), you go back to the last checkpoint. The clock keeps running. If you're wearing [blue sleeves](https://neongamewall.com/game/fall-line), you rewind about two seconds. Hold the key down and you can go back further.

If I miss the same turn five times, I'd really like to be able to practice that turn without riding down half the mountain again. If I'm racing a friend, I have some pretty strong opinions about letting him rewind time.

[BananaOfMercy reportedly logged 59 riding sessions in a week](https://neongamewall.com/game/fall-line). If I were making a mountain biking game, I'd get more out of reading about two of those sessions than I got out of scrolling through hundreds of launch posts.

What felt so wrong about riding that bike on Tuesday that you went back and changed it on Wednesday?
