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

One wrinkle with counting words is that if you look for the word *ember* you’ll find [GPT-6 Astra’s *EMBER DEEP*](https://jerryliu369.github.io/noita-benchmark/astra/) and completely miss [Claude Opus 5.5’s *EMBERDEEP*](https://jerryliu369.github.io/noita-benchmark/opus55/). These two were entries in [the same benchmark](https://github.com/JerryLiu369/noita-benchmark).

So I tried it both ways on [all 635 games in the December 13 version of Frontier Games](https://github.com/theolundqvist/frontier-games/blob/13118d66ba0c4af2dd5aefaceb5caaa3e3d1f8ae/README.md). Six titles contain *tide* and six contain *ember*. Half the *ember* ones are variations of *Emberdeep*, including, of course, [*Emberdeep: The Lantern Keeper*](https://github.com/theolundqvist/frontier-games/blob/13118d66ba0c4af2dd5aefaceb5caaa3e3d1f8ae/catalog/adventure.md#work-emberdeep-the-lantern-keeper).

{{< title-words >}}

I also got nine hits for *rain*, which seemed reasonable enough until I realized that five of them were trains, one was a rainbow and one was [*A Garden in a Grain*](https://github.com/theolundqvist/frontier-games/blob/13118d66ba0c4af2dd5aefaceb5caaa3e3d1f8ae/catalog/puzzles.md#work-a-garden-in-a-grain).

Even [Fal’s own game tutorial](https://fal.ai/learn/tools/how-to-build-a-game-with-gpt-6-astra) tells the model to make the rim light amber.

## NO GAME ENGINE BRO!!!!!

The posts repeat themselves as much as the games do, usually with something like "Free. In the browser. No game engine needed" or some crappy variation of that.

{{< post-lines "boats" >}}

Just looking at surfing games, I found the exact phrase “no game engine” in two posts and two READMEs. I threw in *Offshore* and *Lướt Sóng* at the bottom for comparison.

{{< game-gallery "compare-surf" >}}

If you ever get lost in either of the first two games, keep the mountains on your left and the wall of turquoise water on your right.

Also, how did *Surf* and *SurfSaga* manage to list “the wave, sky, cliffs, surfer” in the exact same order?

*[Who’s the audience for “no game engine”?]*

## Can you estimate how much quota is left over?

Anyway, could you work backwards from the number of browser games posted every week and get some idea of how much quota people had left over?

On December 12, [Mr Tactical](https://x.com/MrTacticalX/status/2131780630589350290) posted a stealth game that he said took [about 90% of his weekly limit](https://www.whatpeoplemade.com/i/astra-6-3-ran-11-hours-and-built-a-game-with-5-maps-and-350290.html). Less than four hours later, [Alex Nguyen](https://x.com/alexcooldev/status/2131840938893087001) posted a tower defense game that took [5% of his](https://www.whatpeoplemade.com/i/3d-tower-defense-game-built-with-5-of-weekly-codex-limit-087001.html). Both used Astra 6.3. I have no idea if they were even paying for the same plan, let alone what either of them would’ve done with those tokens otherwise.

Even figuring out how many games got posted turned out to be a bit of a pain.

On December 27 I pulled the X posts linked from five sites that collect these things. After getting rid of duplicates I had [**1,623 posts from 1,103 accounts**](screened.csv). I went through all 235 previews in the two AgentPlugins galleries and compared the [43 entries that included prompts](prompts.csv). And if you’re wondering why there are so many pictures of people coming down mountains in this article, I was literally searching the titles for things like skiing and downhill biking.

Of the 706 posts I found between December 11 and 26, **612 only turned up on one site**. That becomes a bit of a problem when you try to compare the day after Astra came out with the day after Opus came out.

{{< mirage-posts >}}

I could write a pretty convincing tweet about how Astra got almost four times as many posts as Opus. Unfortunately, [the Frontier Games list stops on December 13](https://github.com/theolundqvist/frontier-games/blob/13118d66ba0c4af2dd5aefaceb5caaa3e3d1f8ae/data/games.yaml), over a week before Opus came out. I found 123 of the 198 posts on the 12th there and nowhere else. Had I stuck to NeonGameWall, I could’ve written a tweet about how Opus got more than twice as many posts as Astra.

And Thomas Ricouard’s [*Afterlight*](https://neongamewall.com/game/afterlight) shows up twice because he posted it on [December 12](https://x.com/Dimillian/status/2131676819099361417) and [updated it on the 22nd](https://x.com/Dimillian/status/2135276440866496993).

<details class="examples">
<summary>How much quota would 100 posts represent?</summary>

Suppose I’m following 10,000 subscribers on the same plan. In a week I see 100 different games made to use up spare quota. Let’s assume each took [4% of a weekly allowance, as Binkg reported for *Blackout District*](https://x.com/dummerspast39/status/2135111025188065743).

If I’m seeing one game in ten, that’s 1,000 games at 4% each, or 40 full weekly allowances. That works out to **0.4%** of the group’s quota. If I only see one in a hundred, I get **4%**.

I made up both rates, and neither one tells me how much quota actually expired.

</details>

If I wanted to test my theory, I’d ask people to share their usage graphs and when they started working on each game. I’d expect to see a lot more games started in the last few hours before a reset on weeks when they had a ton of quota left. If all we see is a drop in posts after [the holiday bonus ends on January 3](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion), my first guess would be that everybody went back to work.

The funny thing is that if I do manage to blow my remaining 58% on a surfing game on Friday night, you’ll see one more game on your feed and I’ll have **zero** quota expire.

## Who plays them?

On December 11, [Thomas Ricouard](https://x.com/Dimillian/status/2131480908460957867) posted his Paris Métro simulator and the next day [Nil Ni](https://x.com/_nilni/status/2131881125442420767) shared his. You can drive all 16 lines in both [Thomas’s *Métro Paris*](https://metro-paris-simulator.openai.chatgpt.site/) and [Nil’s *Paris Metro Driver*](https://www.aigameshare.com/games/paris-metro-driver).

{{< comparison "paris" >}}Both screenshots show Line 6, one on the Pont de Bir-Hakeim and the other at Trocadéro.{{< /comparison >}}

Now, if you tried both games just to see how similar they are, I’ve already found a player for each of them.

[AIGameShare actually shows you how long people played Nil’s game](https://www.aigameshare.com/games/paris-metro-driver#activity-title). When I checked on December 28, it had recorded 1,261 plays and 42 hours and 27 minutes of playtime over the last 30 days, or about two minutes a play. I couldn’t find equivalent numbers for Thomas’s game.

{{< metro-plays >}}

December 17 and 27 both had exactly 67 plays, but people spent almost two and a half times as long playing on the 17th. What I’d love to know is how many of the people who drove a train that day were still driving trains ten days later.

As a game developer I’m probably a terrible person to have in your analytics. If I’m making a surfing game I have a very good reason to open all six of the ones I linked earlier, and once I’ve figured out how you did the water I’m going right back to working on mine.

## Who’s filling up all these sites?

By the way, [Nil Ni also made AIGameShare](https://www.aigameshare.com/about), the site I got those playtime numbers from. He watched somebody make a game with GPT over the course of a meal and [built the first version of the site that same day](https://www.aigameshare.com/history).

If I wanted to convince you that everybody spent their Christmas holidays making video games, I’d send you straight to [AIGameShare’s stats page](https://www.aigameshare.com/stats). **547 games** went up in the four weeks ending December 27, almost ten times as many as in the previous four weeks.

Then I went through [the listings](aigameshare-listings.csv) to see who’d posted them.

| Games added to AIGameShare | Nov 2–29 | Nov 30–Dec 27 |
| :--- | ---: | ---: |
| [Nil’s account](https://www.aigameshare.com/profile/nil) | 13 | 476 |
| Everybody else | 44 | 71 |
| Total | 57 | 547 |

On December 26 alone, 237 of the 239 games linked back to Nil’s account. I can actually link you to the other two, [*Alien Shipwrecks*](https://www.aigameshare.com/games/alienshipwrecks) and [*TIME SCAR*](https://www.aigameshare.com/games/timescar).

I have no idea how many of those games Nil made himself, or when. The [number of other accounts posting games](#listing-sources) went from 8 to 30, which is a pretty big jump in itself. But 463 of the 490 extra listings came from the account of the guy who runs the site.

I keep seeing new places to put a browser game, and I was starting to wonder who exactly these sites were being marketed to. Here’s how Playgama describes itself in two different browser tabs.

- [Playgama](https://playgama.com/) — “Free Online Games — Play now on Playgama”
- [Playgama for coding agents](https://playgama.com/mcp) — “Your Agent Publishes, We Bring the Players”

Just for browser games, I found **29 sites** where the same coding assistant that made your game can help you get it online.

I figured I’d stacked the deck pretty heavily in favor of developers by picking the sites that way. But when I went back and looked at [what each homepage was asking me to do](#homepage-check), **18 of the 29** wanted me to play a game. Six led with making or publishing one and five pitched me on both.

Here’s how I grouped them. The links go to each site’s publishing instructions.

<div class="examples" id="publishing-sites">

**Play a game (18)**

- [Agent Games](https://agentgames.dev/docs/mcp)
- [AIGameShare](https://www.aigameshare.com/publish)
- [aimade.games](https://aimade.games/docs/mcp)
- [Astrocade](https://www.astrocade.com/blog/introducing-astrocade-mcp)
- [Fifth Door](https://play.fifthdoor.com/docs/mcp)
- [Gamealia](https://gamealia.app/docs/publishing-with-ai)
- [IDC Games](https://developer.idcgames.com/en-US/quick-start)
- [Jest](https://docs.jest.com/dev-console/mcp)
- [Mable](https://mable.gg/publish-html-game)
- [Mana](https://mana.gs/skill.md)
- [Mixel](https://mixel.games/developers)
- [PlayDrop](https://www.playdrop.ai/create/learn/mcp-publishing)
- [Playgama](https://playgama.com/blog/main/built-a-game-with-ai-get-your-first-players-and-ad-revenue-with-playgama-mcp/)
- [Sekai](https://sekai.ai/blog/can-my-ai-publish-my-game)
- [Spawn](https://www.spawn.co/about/bring-a-game)
- [VibeGameBox](https://vibegamebox.com/mcp/)
- [YouGame](https://yougame.co/plugin)
- [Zyplo](https://zyplo.io/en/integrate)

**Make or publish a game (6)**

- [Dedi](https://dedi.run/)
- [GameFoundry](https://www.gamefoundry.net/help/publish-via-mcp)
- [Genex](https://genex.games/docs/guide/publish-your-game)
- [OriginGame](https://www.origingame.ai/docs?hl=en)
- [Phaser](https://phaser.io/cli/deep-agents)
- [Rosebud](https://rosebud.ai/docs/connector)

**Both (5)**

- [Arcadible](https://developer.arcadible.com/build/ai-agents)
- [Clawcade](https://clawcade.gg/publish)
- [Moonspell](https://docs.moonspell.app/start/publish-to-moonspell)
- [Nimble Fox](https://nimblefox.ai/docs/agents)
- [Rallycade](https://rallycade.games/docs/mcp)

</div>

Now, there’s a pretty big difference between Dedi giving me a link I can send to my friends and Playgama offering to go out and find me some players. On Gamealia, GameFoundry and [Jest](https://docs.jest.com/dev-console/apps), the game still has to pass review before it goes live.

On November 5, the same day [Spawn explained how it was paying creators](https://www.spawn.co/about/make-games-full-time), [Jest announced a second developer fund](https://about.jest.com/blog/jest-fund-ii-now-open/). Jest says the first one doubled its catalogue from 30 to 60 apps in ten weeks.

If you went by [Spawn’s](https://www.spawn.co/) browser tab, “Your Place to Make Games with Friends,” you’d probably think it was aimed at people making games. When I opened it, the big Play button was for a game called *earth (modded)* and “Make a game” was a little button up in the corner.

I went back and looked for that little button on the other sites too. On **12 of the 18** that led with play, I could see something like “Make a game,” “Upload a game” or “For developers” without scrolling.

<div id="social-posts">

Remember all that extra quota over Christmas? Here’s [Playgama on X](https://x.com/PlaygamaCom/status/2136768514505519115) and [LinkedIn](https://www.linkedin.com/posts/playgama_everyones-on-holiday-but-were-here-for-activity-7542529428661297152-9mES) on December 26.

> So if you finish a game somewhere between Christmas dinner and New Year’s fireworks, send it our way.

I went looking for more posts like that on X and LinkedIn. Of the [148 posts I could check from 17 of the 29 companies](#social-check), **72** recommended a game, a playable demo or a collection of games. **61** had something for creators, like [Jest’s advice on what to show players in the first five minutes](https://www.linkedin.com/posts/jest-com_carousel-activity-7525616228636381184-Fp56).

I counted [this Astrocade thread](https://x.com/PlayAstrocade/status/2137021836621951322) in both groups because it starts out teaching me how to prompt for wet roads and snow spray and then [invites me to play *Rimeburn*](https://x.com/PlayAstrocade/status/2137021837876023390).

Only **11 posts** asked for submissions or showed me how to get my game onto the platform. All 11 came from [IDC Games](https://x.com/idcgames/status/2133514027082952827), [Mixel](https://x.com/mixelgames1/status/2128816327242711436), [Playgama](https://www.linkedin.com/posts/playgama_still-the-only-person-whos-played-your-game-activity-7539658353086656514-OHqt) and [VibeGameBox](https://x.com/vibegamebox/status/2127774386140930088), four sites I’d put in the *Play* group above.

</div>

What I find funny is that when I open one of these sites as a developer, the thing they’re trying to sell me is *you*.

## What about Astrocade?

So was it silly of Sequoia to [co-lead a $60 million round in Astrocade with Peak XV](https://www.astrocade.com/blog/astrocade-125-million-funding), bringing the total raised to $125 million?

When [Dentsu Ventures announced its investment in May](https://www.group.dentsu.com/en/news/release/001671.html), one of the things it singled out about Astrocade’s founders was that they were looking at this from outside the games industry. Dentsu said it could help them expand in Japan through the creators and brands it works with.

I can’t think of a much more tempting place to dump my leftover quota. I can [publish straight from Codex or Claude Code](https://www.astrocade.com/blog/introducing-astrocade-mcp) and Astrocade will [put my game in front of a random sample of its players](https://www.astrocade.com/blog/analytics-transforming-creation). Do you know how hard it is to get a bunch of strangers to playtest an indie game?

If you look at [how Astrocade pitches the iPhone app to players](https://www.astrocade.com/blog/astrocade-now-on-ios), it’s a quick race on the bus or a puzzle while you’re waiting for a friend. [Sequoia’s David Cahn](https://x.com/DavidCahn6/status/2130742601351610419) actually compares the way people use Astrocade to TikTok. I think the competition here is whatever you’d normally be scrolling through on the bus.

I think that’s a pretty reasonable bet for [Sequoia](https://sequoiacap.com/companies/astrocade/) to make. If you play a different surfing game on your commute every morning for six days, Astrocade has a daily player and each of those six developers has a player who never came back. And if I blow the rest of my Codex allowance making you a seventh one, I’m the one paying for the privilege of keeping Astrocade’s feed full.

In its [December 9 funding announcement](https://www.astrocade.com/blog/astrocade-125-million-funding), Astrocade gave figures for two months, both well before the holiday promotions. I added the last column.

| Month | Monthly players | Plays | Plays per player |
| :--- | ---: | ---: | ---: |
| May 2026 | About 5 million | 140 million | About 28 |
| October 2026 | Over 15 million | 350 million | Under 23⅓ |

The audience roughly tripled while plays per player appear to have gone down. I could rack up 23 plays in one sitting checking out what other developers are making. Someone else could come back on 23 separate days and we’d look identical in that last column.

[Cahn also says](https://x.com/DavidCahn6/status/2130742601351610419) that “many users” spend an hour a day playing. Out of 15 million people, how many is “many”?

I’m pretty skeptical of the **350 million plays**, especially since Astrocade gets a lot pickier about what counts as a play when it comes time to pay developers. To qualify for the [creator program](https://www.astrocade.com/create/earn) you need 100,000 “significant plays,” which means [somebody stuck around for at least 30 seconds](https://www.astrocade.com/blog/analytics-transforming-creation). How many of October’s plays made it that far?

I’m also curious how many plays came from developers testing their own games, bots or people farming engagement by agreeing to play each other’s games. Astrocade’s [creator contest rules](https://www.astrocade.com/contests/100k-creator-contest-2026/rules) exclude starts in the editor and let it throw out self-plays, bots, click farms and play swaps. I couldn’t find anything in the funding announcement about which of those filters applied to October’s numbers or how many plays they’d remove.

[Astrocade already tracks return visits and how much people interact with a game](https://www.astrocade.com/blog/hardest-recommendation-problem-in-tech). If I were sitting in on that Sequoia meeting I’d want to see a graph for each week’s new players, leaving out anybody who’d published a game. **What percentage came back the following week and spent at least 30 seconds playing somebody else’s game?**

## A personal note

I think my feed could’ve filled up with browser games over Christmas just from people trying to use up their extra quota, even if the audience for those games hadn’t grown at all.

*[Which of your own games did you want to make even though you could already play a dozen versions of it?]*

*[What did you spend way too much time tweaking just for your own amusement?]*

I mean, if I told you I was going to spend Friday night making a surfing game and you sent me all six links from earlier in this article, I’d probably thank you and spend Friday night making a surfing game anyway.

## Appendix and sources

- {{< source-index >}} including the posts, games and screenshot credits in the comparisons.
- [All 1,623 posts with links to the directories that listed them](screened.csv) and [just the 248 posts from December 12 and 22](posts.csv).
- [The 43 prompt entries and their matches](prompts.csv). Each match appears on both rows so you can follow it in either direction.
- [Daily plays and minutes for *Paris Metro Driver*](paris-activity.csv) and [the live activity chart](https://www.aigameshare.com/games/paris-metro-driver#activity-title).
- [Python script to check the counts](check-counts.py). Save it alongside the four data files above and run `python check-counts.py`. It uses the saved numbers and links, so you don’t need an X account.

The same script can also recount the [635 titles](game-titles.csv), [29 homepages](platforms.csv), [social posts](social-posts.csv) with [the account list](social-accounts.csv), [catalogue totals](aigameshare-growth.csv) and [individual listings](aigameshare-listings.csv) if you save those files alongside it.

<details class="examples" id="platform-sources">
<summary>How did I count the publishing sites?</summary>

I counted a service once if its own instructions showed how a coding assistant could upload or import a browser game for testing, review or publication. I included game hosts and playtest links, and left out general web hosting and sites where I could only upload a ZIP by hand. The [links in the list](#publishing-sites) go to those instructions. I didn’t try publishing a game on all 29.

Here are five dated examples from 2026. The dates are from the pages themselves, so a feature may have been available earlier.

| Site | What the developer can do |
| :--- | :--- |
| [AIGameShare, June 12](https://www.aigameshare.com/history) | [Publish through an AI tool](https://www.aigameshare.com/developers). |
| [Playgama, September 11](https://playgama.com/blog/main/built-a-game-with-ai-get-your-first-players-and-ad-revenue-with-playgama-mcp/) | Put a build in the Sandbox for its first players. |
| [Astrocade, October 12](https://www.astrocade.com/blog/introducing-astrocade-mcp) | Send a game straight to the feed. |
| [Mable, November 25](https://mable.gg/publish-html-game) | Submit a build and see who played past 30 seconds. |
| [Sekai, December 1](https://sekai.ai/blog/can-my-ai-publish-my-game) | Publish to the feed from the same chat. |

My [earlier title count](platforms-original.csv) included [CrazyGames](https://docs.crazygames.com/), [Arkadium](https://corporate.arkadium.com/newsroom/arkadium-unveils-new-third-party-publishing-for-game-developers-alongside-its-apf1-one-million-dollar-fund/) and [Neon Gamewall](https://neongamewall.com/about). Those three are outside the 29. Arkadium had already announced a $1 million publishing fund in 2024. Neon Gamewall reviews games hosted elsewhere and said it had picked six of 92 submissions.

</details>

<details class="examples" id="homepage-check">
<summary>Who was each homepage talking to?</summary>

On December 28, 2026, I opened each of the 29 homepages in a fresh browser session, signed out, with the language set to US English. I used a 1366 × 768 window and looked at what was visible before scrolling. [GameFoundry](https://www.gamefoundry.net/) and [Phaser](https://phaser.io/) showed me verification screens, so I used the text of their homepages from the search index. Leaving those two out gives me 18 for play, four for making games and five for both.

I went by the headline, the most prominent buttons and what took up the most space. A featured game or a catalogue counted as *Play*. A prompt to make a game, a set of development tools or an offer to host my game counted as *Make*. I counted invitations to first-time creators as well as pitches to professional developers. I used *Both* when the page made a big pitch for each. [Nimble Fox](https://nimblefox.ai/) literally split the screen down the middle. [Clawcade](https://clawcade.gg/) was a closer call because it offered to make a game for me right above two rows of games I could already play.

On the 18 pages I put under *Play*, I also looked for a button or link with words inviting me to make, submit or publish a game, or a link explicitly for developers. I left out unlabeled icons and anything I’d have to open a menu to find.

{{< homepage-notes >}}

By coincidence, *play* appeared as a whole word in 18 page titles too. Only 13 were the same sites. [Download my notes and all 29 titles](platforms.csv) if you want to change any of my calls and [rerun the count](check-counts.py).

I picked these sites because they support publishing from a coding assistant. This tells me what they put on the homepage that day. I don’t know who actually visited or where the companies spent their advertising money.

</details>

<details class="examples" id="social-check">
<summary>Were the posts asking people to play a game or publish one?</summary>

I looked for company accounts on X and LinkedIn for the [same 29 sites](social-accounts.csv). On December 28 (US Eastern time) I took up to ten of the most recent posts I could see on each account dated November 1 through December 28, 2026 (UTC). I used the first public timeline page on [Teapawt](https://www.nitter.cf/playastrocade) for X and the updates on each public LinkedIn company page. I checked account links against the companies’ sites, announcements or the web addresses in their profiles.

I found posts I could use for 17 companies. The other 12 may well be posting somewhere I couldn’t see. Public feeds can be incomplete or out of date, and a company posting five times a day can fill its ten slots in a weekend. I don’t know how many people saw each post.

| What the company posted | X | LinkedIn | Total |
| :--- | ---: | ---: | ---: |
| Play only | 49 | 12 | 61 |
| Creators only | 29 | 21 | 50 |
| Both | 8 | 3 | 11 |
| Neither | 22 | 4 | 26 |
| Total | 108 | 40 | 148 |

I counted a specific game, playable demo or collection as a recommendation. Saying a game was made with Codex didn’t automatically make the post a pitch to developers. I looked for an invitation to make something, tools, advice or funding. I left general company news, reactions and greetings in *Neither*.

Of the 61 posts for creators, seven on X and four on LinkedIn invited uploads, offered to host a demo or walked through getting a game onto the service. Jest’s three [calls for fund applications](https://www.linkedin.com/posts/jest-com_jest-fund-jestcom-activity-7538732711495077888-RaTC) count as funding. I excluded tool announcements from the submission count when they mentioned publishing as a feature without asking for games or explaining how to submit one.

I sorted by date so pinned posts got no special treatment. I counted a thread once, including the company’s own follow-ups shown with it. I used the company’s words and links, excluding replies to other accounts, plain reposts, quoted authors’ words and anything shown only in a video. I counted the same message on two networks twice.

Only Astrocade, IDC Games, Playgama and Rosebud had posts in my sample on both networks. Even among those four, I found game recommendations in 19 of 34 posts on X and three of 17 on LinkedIn.

[All 148 posts with links, dates and my notes](social-posts.csv) · [Accounts and coverage](social-accounts.csv) · [Recount the results](check-counts.py)

</details>

<details class="examples" id="listing-sources">
<summary>How did I check who posted the games on AIGameShare?</summary>

I saved [the daily catalogue totals](aigameshare-growth.csv) from [AIGameShare’s stats page](https://www.aigameshare.com/stats) at 9:45 p.m. UTC on December 28 and matched them to [the first 17 pages of listings](aigameshare-listings.csv) sorted [newest first](https://www.aigameshare.com/games?sort=new#all-games). I compared two four-week periods ending on Sundays and left out December 28, which was still in progress. The site only counts games still up when I checked.

The listings file shows the date inferred from that order and the profile credited on each game. I checked the publication times on both sides of the cutoffs and on the two December 26 games credited to other accounts. Those 12 timestamps are in the last column. I also checked the links against [Nil’s profile](https://www.aigameshare.com/profile/nil). A game listed under an account could have been made earlier or by somebody else.

</details>

<details class="examples">
<summary>Which sites did I check and what counts as a duplicate?</summary>

The December 27 snapshot covers posts dated August 24 through December 27, 2026. Here’s how many distinct X posts I found in each source.

| Source | Posts |
| :--- | ---: |
| [Frontier Games](https://github.com/theolundqvist/frontier-games/blob/13118d66ba0c4af2dd5aefaceb5caaa3e3d1f8ae/data/games.yaml) | 648 |
| [What People Made](https://www.whatpeoplemade.com/) | 559 |
| AgentPlugins’ [Astra](https://agentplugins.pro/ai-games/gpt-6-3-astra/) and [Opus](https://agentplugins.pro/ai-games/claude-opus-5-6/) galleries together | 235 |
| [NeonGameWall](https://neongamewall.com/how-we-check) | 193 |
| [Player1AI](https://player1ai.com/) | 161 |

That adds up to 1,796 because, for example, four sites linked to [the same post about *Slopwater*](https://x.com/theo/status/2131472985521607127). I counted each post ID once, took its date in UTC from the ID and ignored capitalization when counting handles. I dropped a truncated link to [*Blackout District*](https://neongamewall.com/game/blackout-district) that was also present in full.

In the full file, each directory column links to the listing where I found the post. GameLists is the two AgentPlugins galleries. One post appears on two NeonGameWall pages, so I kept the second link in an extra column. In the smaller file, 1 means I found the post there and 0 means I didn’t.

I used genre searches on NeonGameWall and looked at Player1AI pages updated since November 1. The directories also include updates, reposts and demos that aren’t games. Where X wouldn’t load I used the copies on the listing pages. The pictures earlier in the article include games I found separately on GitHub.

</details>

<details class="examples">
<summary>Where did the playtime and player numbers come from?</summary>

I copied the daily labels from AIGameShare’s 30-day chart on December 28. They add up to 1,261 plays and 2,540 minutes. The site’s separate total for the period was 2,547 minutes, which is what I used for the average. The daily labels only show whole minutes. The chart above leaves out the 13 days with zero plays.

For Astrocade I divided [each month’s plays by that month’s players](https://www.astrocade.com/blog/astrocade-125-million-funding). For October, 350 million divided by 15 million is 23⅓. Astrocade says it had *more than* 15 million players, so the actual ratio would be lower using that play count.

The [creator dashboard](https://www.astrocade.com/blog/analytics-transforming-creation) explains the 30-second threshold. The [contest rules](https://www.astrocade.com/contests/100k-creator-contest-2026/rules) define a play for that competition and describe how Astrocade handles invalid plays in sections 10.2 and 10.3.

</details>
