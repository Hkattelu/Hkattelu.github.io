---
title: "The Overnight Dream Game Mirage"
date: 2026-12-27
draft: false
tags: ["Games", "AI"]
categories: ["blog"]
slug: "the-overnight-dream-game-mirage"
type: feature
highlight: Mirage
illustration: lighthouse.html
charts: mirage
description: "déjà vu every time someone tells me they made a game"
teaser: "Very familiar ways of announcing you made a browser game"
---

These last couple of weeks, I've been randomly seeing posts about people making browser games across
my various feeds. At a rate that I had never seen before.

Now, obviously this is to be expected as more and more people are using LLMs to code. This wave coincides with two
model launches ten days apart. OpenAI released [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) on 
December 11, 2026. Anthropic followed with [Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) on December 21. 

Every single time I would open my app or refresh a feed, I would see a game post from a different person.
And I wasn't even engaging with any of them. So, I started to look a little closer and started to
recognize a few patterns.

I think a big part of this boom is AI quota. Subscription usage expires if you don't use it, and a browser game is an easy thing to spend it on.

The first egregious example I found was about cyberpunk racers.

{{< comparison "racers" >}}"a genuine AAA game"{{< /comparison >}}

Look pretty similar if you ask me. In Jason Zhu’s archive, [Token Gremlin’s two prompts](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2132062028676112460) and [August’s](https://jasonzhu.ai/en/prompts/gpt-6-3-astra/2133580606076297447) match for **all 234 words**. The only difference is one says “Prompt 2,” the other says “and.”

Then there are the city games.

{{< comparison "cities" >}}Apparently both of these people saw [*Bike Around NYC*](https://neongamewall.com/game/bike-around-nyc) and decided to dump quota on their own versions.{{< /comparison >}}

## Friday-night quotas and the sunk cost fallacy

The timing lines up with how the subscriptions work. On December 11, [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/) announced three times as much GPT-6.3 Astra usage as GPT-6.2 Astra on ChatGPT Plus, Pro and Business. On December 21, **Anthropic** began a [holiday promotion](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion) doubling usage on eligible Claude plans through January 3. Some subscribers also got a one-time reset to use by 11:59 p.m. Pacific on Christmas Eve.

Suppose it’s Friday night. You’ve used 42% of your coding plan and the allowance resets in eleven hours. You could start a long running job to just make a game instead! People are already doing versions of this:

- There’s a Claude Code plugin called [burn-my-usage](https://github.com/FantasticSalad/burn-my-usage).
- [High Sierra Labs](https://highsierralabs.github.io/End_of_week_challenge/) lists 18 leftover-quota projects, including an interactive polyhedron and a cosmic ray simulation.
- [One Reddit poster](https://www.reddit.com/r/ClaudeCode/comments/1wydcos/i_gave_cc_10_hours_and_50_of_my_weekly_x20_limit/) gave Claude Code ten hours and half a weekly allowance to make a deliberately pointless game. [Another](https://www.reddit.com/r/ClaudeGameDev/comments/1xaaqgn/what_one_claude_max_weekly_limit_can_build_a/) framed a space sim around a week’s Claude Max limit.
- Reformed IT, a British IT company, [built 24 arcade games](https://reformed-it.co.uk/how-we-built-advent-arcade-with-claude-code/) for an Advent calendar in about two days. They used at most 22% of one week’s Claude allowance, which they price at £4.57.
- On Christmas night, [an Ask HN poster](https://news.ycombinator.com/item?id=51055923) had a holiday reset and a weekly reset coming up. One of the jobs they queued was polishing a 3D browser game they estimated was already 80% done.

Some people even report how much of their quota a game took. These two makers say 2% and 4%:

{{< post-lines "rain" >}}

{{< still "rain" 0 >}}*Black Rain: Requiem*. Token Gremlin used Astra and Binkg used Opus.{{< /still >}}

When a game costs that little of an allowance that is about to expire, it’s easy to see why someone would make one. And people keep making the same ones.

## The wall of clones

Apparently BananaOfMercy spent [a week in November](https://x.com/BananaOfMercy/status/2123037856398733438) telling fable 5.2 about the handling on a downhill mountain bike game called *Fall Line*. 9 days later, another game with the exact name pops up.

{{< comparison "bikes" >}}Both games are called *Fall Line* and pressing **R** moves you back.{{< /comparison >}}

Perhaps these people (or bots) spent a lot of time testing. But maybe not. I found it funny that these had
name collisions though. I wondered what the people making winter sports games had settled on.

{{< comparison "frostline" >}}To be fair, these games are a bit different, but again, the name is the same and the concept is the same.{{< /comparison >}}

But let's not forget zombie shooters!

{{< comparison "signal" >}}Yea bro you can have the homework just change it a little{{< /comparison >}}

In both games you’re looking down a pistol at a stretch of wet ground, with your health in the bottom left and your ammo in the bottom right.

Another great name collision is *Low Sun*. A sunset game where you move fast on 4 wheels!

{{< comparison "sun" >}}Well, they both have 4 wheels{{< /comparison >}}

NeonGameWall added [“Longboard”](https://neongamewall.com/game/low-sun-longboard) to resolve the name collision. The [car game](https://neongamewall.com/game/low-sun) won out! Odin’s [original racer](https://browsergaming.com/games/low-sun/) was already out earlier to be fair, and his post was just an update.

*Dusk Patrol*(s) is a great example of how even the controls and the displays are the same!

{{< comparison "dusk" >}}F to fire, Shift to boost. R is different though.{{< /comparison >}}

Both projects credit Claude Opus 5.5 in their histories. [Josh Hamilton’s](https://github.com/nearbycoder/dusk-patrol/commit/32110faef8702972404ae95527437ed0e9b70ad3) is just about flying. In [jeiel85’s](https://github.com/jeiel85/dusk-patrol/commit/a79b65bbf6a69b750af9c28a0ba38fc3f9d6d2ed), you’re fighting off waves of enemies.

Even a simple brick breaker gets the same name twice.

{{< comparison "breaker" >}}Two games called *Neon Breaker*, in two languages{{< /comparison >}}

I couldn’t establish whether either [Neon](https://github.com/guozihan851-sys/neon-breaker) [Breaker](https://github.com/pikachu-code-ai/neon-breaker) developer used AI, though.

It happened with the Paris Métro too, one day apart. On December 11, [Thomas Ricouard](https://x.com/Dimillian/status/2131480908460957867) posted his Paris Métro simulator. On December 12, [Nil Ni](https://x.com/_nilni/status/2131881125442420767) shared *Paris Metro Driver*. Both cover all 16 lines.

{{< still "paris" 0 >}}Ricouard’s *Métro Paris*{{< /still >}}

### How close are the matches?

But hey. Maybe these names are just common. What about something more strange though, how about *Emberdeep*?

{{< comparison "emberdeep" >}}They agree on the name, the gold lettering and the word *descent* in small type underneath.{{< /comparison >}}

[A-z-i-z-z](https://github.com/A-z-i-z-z/emberdeep#built-100-locally-with-qwen4-strata-studio) describes building the nine-floor version locally with Qwen. The [first commit](https://github.com/jeffrichards314/emberdeep/commit/48454e2dcaf331b6869658f8e8899180392eac1e) for the endless one credits Claude Sonnet 5.5. Some of these games go back to October.

Other names get you a much looser match.

| Name | One game | Another game | What they share |
| :---- | :---- | :---- | :---- |
| Afterlight | [Afterlight](https://vibegamer.io/game/afterlight) by Thomas Ricouard | [Afterlight FPS](https://neongamewall.com/game/afterlight-fps) by Andres Gonzalez | Shooting a rifle at a temple cannot be a coincidence |
| Emberwick | [Simon Willison’s game](https://simonwillison.net/2026/oct/28/vibe-game-development/) | [Shikhar’s game](https://neongamewall.com/game/emberwick) | Even the made-up word matches. |
| Meridian | [Meridian](https://vibegamer.io/game/meridian-drive) | [Meridian / Motorsport](https://meridian-futuristic-race.openai.chatgpt.site/) | In my own testing I see "meridian" a lot |
| Ash, bells and vows | [Ashen Bell III](https://neongamewall.com/game/ashen-bell-iii) and [Ashen Vow](https://evolink.ai/blog/gpt-6-3-astra-game) | [Ashes of the Bells](https://vibegamer.io/model/claude-opus-5-6-games) and [The Ember Vow](https://vibegamer.io/game/the-ember-vow) | This is just ridiculous |

### How often does this happen?

Anyway, this is just my feed. I looked a bit more into NeonGameWall since it hosts a lot. [NeonGameWall explains how it picks games](https://neongamewall.com/how-we-check), and anything based on what makes it into a social feed has already been through a round of selection.

{{< chart "titles" >}}

One wrinkle with counting words is that titles that are very similar *[Sunwind](https://neongamewall.com/game/sunwind)*, *[Sunward](https://vibegamer.io/game/sunward)* and *[Sunwake](https://vibegamer.io/game/sunwake)* give you three unique words. I'm not even counting *[Tidewind](https://www.reddit.com/r/ClaudeCode/comments/1yrtm5s/im_making_a_multiplayer_browser_game_where_you/)*.

The same scenes keep recurring too.

{{< chart "motifs" >}}

### Five recurring themes in the games

Once you start looking for lanterns you get a lot of moths. I found two games called *Mothlight*, though they are pretty different.

{{< comparison "mothlight" >}}One is a party game and the other is more of an arcade game{{< /comparison >}}

The [party game](https://github.com/arnavjhajharia/mothlight/commit/dd91b64d28d31f72895e60578cf803ccbd7f6973) credits Claude Opus 5.5. [*Lantern Leap*](https://qqueno.itch.io/mothlight) carries an AI assistance disclosure. Here's a few other light based ones:

<details class="examples">
<summary>Lamps, lanterns and lonely keepers</summary>

- [Blackwater: The Crossing](https://neongamewall.com/game/blackwater-the-crossing) (row a bow-lantern boat toward a lighthouse)
- [Dust Crown](https://neongamewall.com/game/dust-crown) (deliver lamp glass to a beacon in a dam city)
- [Qingmian](https://neongamewall.com/game/qingmian) (Eternal Lamps, Ash Cellar, Bell Chamber)
- [LAMPLIGHTER](https://www.aigameshare.com/games/lamplighter-pixel-platformer)
- [LAMP LIGHT](https://www.aigameshare.com/games/lamp-light-shadow-puzzle)
- [WICK: Lighthouse Escape Room](https://www.aigameshare.com/games/lighthouse-escape-room)
- [TALLOW: Lighthouse Keeper Night Watch](https://www.aigameshare.com/games/tallow)
- [TIDELESS](https://vibegamer.io/game/tideless)
- [KOMOREBI](https://vibegamer.io/game/komorebi)
- [Strada: Passo Sera](https://neongamewall.com/game/strada) (ending at Punta Stella lighthouse)
- [Lantern Cove: The Borrowed Light](https://lantern-cove.akartit.chatgpt.site/)
- [The Last Lantern](https://vibegamer.io/game/last-lantern)
- [Lantern Drift](https://vibegamer.io/game/lantern-drift-r2-astra)
- [What the Water Keeps](https://vibegamer.io/game/what-the-water-keeps)

</details>

<details class="examples">
<summary>Tides, wakes, boats and surfing</summary>

- [Tidetown](https://vibegamer.io/game/tidetown)
- [TIDELESS](https://vibegamer.io/game/tideless)
- [Tidewind](https://www.reddit.com/r/ClaudeCode/comments/1yrtm5s/im_making_a_multiplayer_browser_game_where_you/) (a terrain project)
- [Blacktide](https://blacktide.ododo1981.chatgpt.site)
- [Turbo Tides](https://vibegamer.io/blog/gpt-6-3-astra-vs-claude-fable-5-2)
- [Hollow Wake](https://neongamewall.com/game/hollow-wake) (aboard a spaceship)
- [Moonwake](https://tempura-code.github.io/moonwake/)
- [Sunwake](https://vibegamer.io/game/sunwake)
- [Wake Rush](https://neongamewall.com/game/wake-rush)
- [Second Reef](https://neongamewall.com/game/second-reef)
- [A 3D surfing demo](https://www.youtube.com/watch?v=dPuFGoOWGK4)
- [1-Hour Big-Wave Surfing](https://www.reddit.com/r/accelerate/comments/1yqlevu/i_asked_opus_56_to_build_me_a_big_wave_surfing/)
- [A jet ski demo](https://www.reddit.com/r/ClaudeAI/comments/1yrhel0/opus_56_blew_my_mind_i_built_a_jet_ski_game_with/)
- [Slopwater](https://neongamewall.com/game/slopwater-opus) (a second version of the Astra game, this time with Opus 5.6)
- [Undertow](https://neongamewall.com/game/undertow)

</details>

<details class="examples">
<summary>Low Sun, Afterlight and the sunset games</summary>

Apparently a lot of people grew up playing *Burnout*.

- [Afterlight](https://afterlight-piscine-des-ormes.openai.chatgpt.site/)
- [Afterlight FPS](https://neongamewall.com/game/afterlight-fps)
- [Shibuya Afterglow](https://sites.uravation.com/shibuya-afterglow)
- [Kowloon Afterimage](https://kowloon-afterimage.vercel.app/)
- [Aftershock](https://neongamewall.com/game/aftershock)
- [Low Sun 3.0](https://neongamewall.com/game/low-sun)
- [Low Sun Longboard](https://neongamewall.com/game/low-sun-longboard)
- [Sunwind](https://neongamewall.com/game/sunwind) & [Sunward](https://vibegamer.io/game/sunward)
- [Sunbreak GT](https://sunbreak-gt.vercel.app/)
- [Sunflower Drive](https://sepehr071.github.io/sunflower-drive)
- [HALFLIGHT](https://vibegamer.io/game/halflight)
- [Echo Bat](https://echo-bat-afterlight.kbanc.chatgpt.site/) (hosted literally at echo-bat-afterlight)

</details>

<details class="examples">
<summary>Ember and Amber</summary>

There’s [Emberfall: The Hollow Below](https://vibegamer.io/game/emberfall-hollow), [Emberwatch](https://github.com/dataelement/awesome-6.3astra), [The Ember Vow](https://vibegamer.io/game/the-ember-vow) and [Emberwick](https://neongamewall.com/game/emberwick).

- [INSTAR](https://neongamewall.com/game/instar) (*Amber Monument*)
- [Nocturne](https://neongamewall.com/game/nocturne) (keys lit amber)
- [Ligne Morte](https://neongamewall.com/game/ligne-morte) (amber ammo glow)
- [Sunwake](https://vibegamer.io/game/sunwake) (amber shards)
- [Light Up](https://www.aigameshare.com/games/light-up-puzzle) (amber lantern rows)
- [fal’s GPT-6 Astra tutorial](https://fal.ai/learn/tools/how-to-build-a-game-with-gpt-6-astra) explicitly asks for “a faint amber rim light in code.”

</details>

<details class="examples">
<summary>My hometown in Three.js</summary>

Some of the city builders explicitly credit [Bike Around NYC](https://neongamewall.com/game/bike-around-nyc).

- [Muterin Jakarta](https://neongamewall.com/game/jakarta-pusat-drive)
- [Bogotown](https://neongamewall.com/game/bogotown)
- [Boris Bikes](https://neongamewall.com/game/boris-bikes) (London)
- [Ruhrside](https://neongamewall.com/game/ruhrside) (Germany)
- [Off the Page](https://neongamewall.com/game/vancouver) (Vancouver)
- [Tel Aviv Tayelet Racer](https://neongamewall.com/game/tel-aviv-tayelet-racer)
- [Tashkent Drive](https://vibegamer.io/game/tashkent-drive)
- [Yatra: Kathmandu](https://neongamewall.com/game/yatra-kathmandu)
- [Fly Around SG](https://neongamewall.com/game/fly-around-sg) (Singapore)
- [Downhill SF](https://neongamewall.com/game/downhill-sf)
- [Ride Around SF](https://neongamewall.com/game/ride-around-sf)
- [Jozi Rush](https://jozi-rush-by-thami.thami.chatgpt.site) (Gauteng)
- [Kudowa-Zdrój](https://www.aigamer.gg/games/kudowa-zdroj) (Poland)
- [Grand Theft Allston](https://www.aigamer.gg/games/grand-theft-allston) (Boston)

</details>

## Why they all look the same

Quota helps explain why there are so many of these games. The models and their tools help explain why they look alike.

### Elias in the lighthouse

In May, Cornell researchers Sil Hamilton and David Mimno posted [*Elias in the Lighthouse, Again?*](https://arxiv.org/abs/2605.26492). They sampled 20,000 stories from four models using five prompts. **88.3%** contained at least one word from a list of eleven, including *Mara*, *Elias*, *lighthouse* and *clockmaker*. More than half featured a lighthouse.

Now go look at [*Lantern Cove: The Borrowed Light*](https://lantern-cove.akartit.chatgpt.site/). Its opening line is “The lighthouse has gone dark.” Sure enough, the protagonist is named **Mara.**

{{< lantern-cove >}}

The researchers found traces of this pattern in data used to teach models which answers people prefer. On a related note, a [separate study by Paech and colleagues](https://arxiv.org/html/2510.15061) found that *flickered* made the list of overrepresented words for 66 of 67 models.

An [earlier experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532) looked at what happens when people write with the model’s suggestions. Anil Doshi and Oliver Hauser had 293 people write eight-sentence stories, some of them with ideas from GPT-4. Readers rated the stories written with AI ideas as better written and more enjoyable. Those stories were also more similar to each other.

The prompt matters as well. [Fal’s own game tutorial](https://fal.ai/learn/tools/how-to-build-a-game-with-gpt-6-astra) tells the model what color to make the rim light. It’s amber.

The games also share a toolkit. [An analysis of 945 entries in Vibe Jam 2026](https://gamesbuiltwithai.com/blog/how-to-make-a-game-with-ai) found 618 that used Three.js.

## NO GAME ENGINE BRO!!!!!

The posts repeat themselves as much as the games do. One commonality you will often notice is the tendency to say something like "Free. In the browser. No game engine needed" or some crappy variation of that.

{{< post-lines "boats" >}}

{{< post-lines "surf" >}}

{{< still "surf" 1 >}}*Second Reef*. If you ever get lost in a browser surfing game, keep the mountains on your left and the wall of turquoise water on your right.{{< /still >}}

My favorite variation on this pitch comes from Leo himself. Here are the opening lines of two of his posts, three days apart.

<div class="post-lines" id="surfing-posts">
  <p><a href="https://x.com/Leo_Elory/status/2135137966590984366">Dec 21 ↗</a> <q><mark>I asked Opus 5.6 to build me a</mark> big wave <mark>surfing game</mark></q></p>
  <p><a href="https://x.com/Leo_Elory/status/2136176405067223504">Dec 24 ↗</a> <q><mark>I asked Opus 5.6 to build me a</mark> hyperrealistic subway <mark>surfing game</mark></q></p>
</div>

## Who posts the games?

Well, a lot of people. In a lot of countries! I mainly seem to see them on LinkedIn, and occasionally on X.

[Pangram](https://www.pangram.com/blog/ai-in-your-feed) estimated that 41% of the LinkedIn posts over 250 words in its sample were fully AI-generated.

On X, the payouts changed this fall. It [retired Creator Revenue Sharing](https://internationalfinance.com/technology/x-kills-revenue-sharing-to-start-paying-only-for-work-you-actually-made/) on September 7. The replacement, Original Content Rewards, excludes copied and lightly edited posts and pays for views from Premium subscribers on the home timeline.

Actually playing the game can be optional. One person made a [reported $4.62 attempt to imitate a racing game](https://tech.yahoo.com/ai/chatgpt/articles/person-used-chatgpt-clone-indie-101518008.html) that Rozz Games had spent five years developing. They said:

> I never even booted the game up to see how it plays

## Who plays them?

It’s hard to tell from a post. [Muhammad Hasham’s gallery](https://hasham.online/built-with-ai/gpt-6-3-astra) listed 2,896 Astra projects on December 27, games and otherwise. It had demo links for **98** of them.

[*Paris Metro Driver*](https://www.aigameshare.com/games/paris-metro-driver) does have a link, and AIGameShare publishes the numbers. On December 28 it showed 1,165 plays in 30 days and just under 38 hours of total playtime. That’s about **two minutes a play**.

This browser game boom also seems to exist completely separately from Steam. The games run in a browser tab and get announced in a feed.

It runs on quota instead. Anthropic’s holiday promotion ends on January 3. If quota is a big part of this boom, the posts should slow down after that.
