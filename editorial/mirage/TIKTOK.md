# What the Astrocade videos showed

*Draft insert for “Why is everyone making the same game?” after the paragraph about the 26 unclear captions. The methods below replace the caption-only caveat in the appendix.*

If you’re wondering how useful the captions are, try [“Actually horrible at this game?”](https://www.tiktok.com/@ray.arcade/video/7724492503071640863) At about 29 seconds he’s trying to guess how much a pack of Uno cards costs. Keep an eye on the word Astrocade at the bottom of the screen and two seconds later you’ll see it disappear, replaced by a little white star asking you to comment “ASTRO” to get the game.

He does [the same thing with a block puzzle at 30 seconds](https://www.tiktok.com/@ray.arcade/video/7724190680414735629). Then I found [Kevin doing it at 18 seconds](https://www.tiktok.com/@kevingamesit/video/7724507537474686260) and [another guy doing it at 22](https://www.tiktok.com/@chuddlercheese/video/7724530303980621057), right down to the little white star.

Of those 26 videos where I couldn’t tell much from the caption, [23 showed a game or quiz in progress](#tiktok-check). Twelve had somebody’s face above the game with Astrocade’s name on the screen. Mind you, nine of those were [the same guy playing the same word game](https://www.tiktok.com/@genee.lee/video/7716875219259968798).

I thought I’d find a lot more videos like [this one about paying rent](https://www.tiktok.com/@_virtue_of_wisdom_/video/7721252233387576589). In 36 seconds you see how to download Astrocade, prompt it to make you a game, test it and submit it for review. The part that surprised me was that the four videos that looked the most like they’d all been handed the same instructions were asking me to play.

<a id="tiktok-check"></a>

## How I checked the footage

I matched [Discover](../../hugo/content/posts/why-is-everyone-making-the-same-game/tiktok-discover.csv) and [the hashtag page](../../hugo/content/posts/why-is-everyone-making-the-same-game/tiktok-hashtag.csv) by video ID, took out the six clips about the Bally console and looked at [58 different videos from 32 accounts](../../hugo/content/posts/why-is-everyone-making-the-same-game/tiktok-videos.csv). I sampled nine frames from near the beginning to near the end of each video and went back for more frames on eight of them. I also ran a local speech recognizer on 16 clips as a spot check. I used what I could see on screen for the counts, so I could have missed a quick cut or a spoken pitch.

I counted a game or quiz in progress as *Game*, even if the person never told me to play. *Make* covers a walkthrough of how to create or submit a game, or an explicit invitation to do it. I used *Both* for videos that pitched playing and creating, and left things like skits with a random matchup filter in *Other*.

| Videos | Game | Make | Both | Other |
| :--- | ---: | ---: | ---: | ---: |
| All 58 | 37 | 6 | 2 | 13 |
| With #astrocade | 28 | 3 | 2 | 4 |
| Of those, unclear from the caption | 23 | 0 | 0 | 3 |

Each row is a subset of the one above it. Across the whole sample, 17 videos showed a person above the game with Astrocade branding, ten of them from @genee.lee. Four videos from three accounts asked for the same comment to get the game. I don’t know whether somebody sent them a template or they copied each other.

You can also miss the pitch if you only watch the first few seconds. In [this dating skit](https://www.tiktok.com/@nuju_08/video/7719403455856528653) I didn’t see the Astrocade logo until about 52 seconds into a 57-second video.

The player labeled [*Mermaid Lagoon*](https://www.tiktok.com/@vibecreai/video/7720935959059008774) “Promotional content.” [TikTok uses that label for self-promotion](https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/promoting-a-brand-product-or-service?lang=en) and a separate “Paid partnership” label for third-party branded content. I couldn’t verify which creators, if any, Astrocade paid for these videos.

[Recount the sample](../../hugo/content/posts/why-is-everyone-making-the-same-game/check-counts.py) · [How the public player works](https://developers.tiktok.com/docs/en/embed-player)
