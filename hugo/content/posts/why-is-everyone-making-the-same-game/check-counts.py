"""Recount the December 2026 article tables. Python 3, standard library only.

Save screened.csv, posts.csv, prompts.csv and paris-activity.csv next to this file.
For the other sections add game-titles.csv, platforms.csv, aigameshare-growth.csv
and aigameshare-listings.csv. For social posts add social-posts.csv and
social-accounts.csv. For TikTok add tiktok-discover.csv and tiktok-hashtag.csv.
For the frame review include tiktok-videos.csv as well.
Run python check-counts.py. This checks snapshot
arithmetic offline. It doesn't retrieve posts or score prompts.
"""
import csv
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = ("WhatPeopleMade", "GameLists", "FrontierGames", "NeonGameWall", "Player1AI")


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def accounts(rows):
    return {r["handle"].casefold() for r in rows}


def summary(rows):
    overlap = Counter(sum(bool(r[key]) for key in SOURCES) for r in rows)
    check(0 not in overlap, "Missing source")
    print(len(rows), "posts,", len(accounts(rows)), "handles,", overlap[1], "in only one source")


def count_sources(rows):
    # Keep a post shared by Frontier Games and any of the other four.
    others = [key for key in SOURCES if key != "FrontierGames"]
    return (len(rows), sum(any(r[key] for key in others) for r in rows),
            sum(bool(r["NeonGameWall"]) for r in rows))


def december(start, end):
    return [r for r in posts if f"2026-12-{start:02}" <= r["date_utc"] <= f"2026-12-{end:02}"]


posts = read("screened.csv")
seen = set()
for row in posts:
    url = row["post"]
    status = url.split("/")[-1]
    check(url == f'https://x.com/{row["handle"]}/status/{status}', url)
    check(status.isdigit() and len(status) == 19 and status not in seen, url)
    seen.add(status)
    # X Snowflake timestamp in milliseconds since the Unix epoch.
    ms = (int(status) >> 22) + 1288834974657
    check(datetime.fromtimestamp(ms / 1000, timezone.utc).date().isoformat() == row["date_utc"], url)
    check(not row["extra_NeonGameWall"] or row["NeonGameWall"], url)

by_source = {key: sum(bool(r[key]) for r in posts) for key in SOURCES}
print("Each directory gets one credit per post", by_source, "total", sum(by_source.values()))
print("Full file", min(r["date_utc"] for r in posts), "to", max(r["date_utc"] for r in posts))
summary(posts)
print("December 11-26")
summary(december(11, 26))
print("Latest Frontier post", max(r["date_utc"] for r in posts if r["FrontierGames"]))

subsample = december(12, 12) + december(22, 22)
flags = [{"date_utc": r["date_utc"], "post": r["post"],
          **{key: str(int(bool(r[key]))) for key in SOURCES}} for r in subsample]
check(sorted(flags, key=lambda r: r["post"]) ==
      sorted(read("posts.csv"), key=lambda r: r["post"]), "Two-day extract disagrees")
print("December 12 and 22")
summary(subsample)
print("Handles on both days", len(accounts(december(12, 12)) & accounts(december(22, 22))))
print("Dates / All / Without Frontier / NeonGameWall only")
for a, b in [(12, 12), (22, 22), (11, 16), (21, 26)]:
    print(f"Dec {a}-{b}", *count_sources(december(a, b)))

prompts = read("prompts.csv")
records = {r["record"] for r in prompts}
matches = set()
for row in prompts:
    other = row["matching_record_at_10_words_or_more"]
    if other:
        check(other in records and other != row["record"], other)
        matches.add(tuple(sorted((row["record"], other))) + (int(row["consecutive_words"]),))
print(len(records), "prompt records,", len(records) * (len(records) - 1) // 2,
      "possible pairs, recorded matching run lengths", sorted(m[2] for m in matches))

activity = read("paris-activity.csv")
plays = sum(int(r["plays"]) for r in activity)
minutes = sum(int(r["minutes_shown"]) for r in activity)
print("Paris Metro Driver", plays, "plays,", minutes, "minutes from the daily labels")
# AIGameShare displays a separate total for the last 30 days. Daily labels lose precision.
total = 42 * 60 + 27
print("30-day display", total, "minutes,", round(60 * total / plays, 1), "seconds per play")
for row in activity:
    if row["date_as_shown"] in ("2026-12-17", "2026-12-27"):
        seconds = 60 * int(row["minutes_shown"]) / int(row["plays"])
        print(row["date_as_shown"], row["plays"], "plays,", round(seconds), "seconds per play")

# Monthly totals in millions from Astrocade's December 9 announcement.
print("May, about", 140 / 5, "plays per monthly player")
print("October, below", round(350 / 15, 3), "(rounded) plays per monthly player, using 15 million as a floor")

# The following files can be checked separately from the original four.
def available(*names):
    return all((HERE / name).is_file() for name in names)


if available("game-titles.csv"):
    games = read("game-titles.csv")
    check(len({g["catalogue_entry"] for g in games}) == len(games), "Duplicate catalogue entry")
    print(len(games), "Frontier Games entries", dict(Counter(g["listing_type"] for g in games)))
    print("Term / Whole word / Part of longer word / Total")
    for term in ("rain", "neon", "ember", "tide", "lantern", "wave", "solar"):
        titles = [g["title"] for g in games if term in g["title"].lower()]
        exact = sum(bool(re.search(r"\b" + term + r"\b", t, re.I)) for t in titles)
        print(term, exact, len(titles) - exact, len(titles), " / ".join(titles))

if available("platforms.csv"):
    # These are judgments recorded in the CSV. Recount them without visiting the sites.
    pages = read("platforms.csv")
    for key in ("site", "homepage", "creator_page"):
        check(len({r[key] for r in pages if r[key]}) == len(pages), "Missing or duplicate " + key)
    pitches = Counter(r["primary_pitch"] for r in pages)
    check(set(pitches) <= {"Play", "Make", "Both"}, "Unknown homepage category")
    check(all(r["reason"] and r["visible_creator_label"] and r["page_title"] for r in pages),
          "Missing homepage evidence")
    desktop = [r for r in pages if r["evidence"] == "Desktop"]
    players = [r for r in desktop if r["primary_pitch"] == "Play"]
    labels = [r for r in players if r["visible_creator_label"] != "None visible"]
    print("Homepages:", len(pages), dict(pitches))
    print("Desktop only:", len(desktop), dict(Counter(r["primary_pitch"] for r in desktop)))
    print("Visible creator label on play-first pages:", len(labels), "of", len(players))
    # Compare the title shortcut with the independent judgment of the main pitch.
    play = {r["site"] for r in pages if re.search(r"\bplay\b", r["page_title"], re.I)}
    make = {r["site"] for r in pages if re.search(r"\b(make|share|create)\b", r["page_title"], re.I)}
    first = {r["site"] for r in pages if r["primary_pitch"] == "Play"}
    print("Title words: play", len(play), "make/share/create", len(make), "both", len(play & make))
    print("Play in title and play first:", len(play & first), "Different calls:", sorted(play ^ first))

if available("social-posts.csv", "social-accounts.csv"):
    # Count the manually coded captions, without depending on a live social feed.
    social = read("social-posts.csv")
    coverage = read("social-accounts.csv")
    sites = {r["site"] for r in coverage}
    check(len(sites) == len(coverage), "Duplicate site in coverage")
    if available("platforms.csv"):
        pitch = {r["site"]: r["primary_pitch"] for r in read("platforms.csv")}
        check(sites == pitch.keys(), "Homepage and social samples differ")
    networks = {"X": "x", "LinkedIn": "linkedin"}
    counts = Counter((r["network"], r["site"]) for r in social)
    check(len({r["post_url"] for r in social}) == len(social), "Duplicate social post")
    for r in social:
        check(r["site"] in sites and r["network"] in networks, "Unknown account")
        check("2026-11-01" <= r["date_utc"] <= "2026-12-28", "Outside social sample window")
        check(all(r[k] in {"0", "1"} for k in ("play", "creator", "submit", "fund")), "Bad flag")
        check(int(r["creator"]) >= max(int(r["submit"]), int(r["fund"])), "Missing creator flag")
    for r in coverage:
        for network, key in networks.items():
            n = counts[network, r["site"]]
            check(n == int(r[key + "_sampled"]) <= 10, "Account count mismatch")
            check(not n or r[key + "_account"], "Missing account link")

    shared = {s for s in sites if all(counts[n, s] for n in networks)}
    print("Social sample:", len({r["site"] for r in social}), "of", len(sites), "sites")
    for network in ("X", "LinkedIn", "Total"):
        subset = [r for r in social if network in ("Total", r["network"])]
        flags = Counter((int(r["play"]), int(r["creator"])) for r in subset)
        print(network, len(subset), "play only, creators only, both, neither:",
              flags[1, 0], flags[0, 1], flags[1, 1], flags[0, 0])
        print("Including overlap:", {k: sum(int(r[k]) for r in subset)
                                     for k in ("play", "creator", "submit", "fund")})
        matched = [r for r in subset if r["site"] in shared]
        print("Same sites on both networks:", len(shared), "sites,",
              sum(int(r["play"]) for r in matched), "play posts of", len(matched))
    asks = Counter(r["site"] for r in social if r["submit"] == "1")
    print("Submission posts:", dict(asks))
    if available("platforms.csv"):
        print("Homepage pitches for those sites:", {s: pitch[s] for s in asks})


if available("social-posts.csv"):
    from statistics import median

    # Each thread has one set of counters, taken from the opening post.
    measured = read("social-posts.csv")
    groups = ("Play", "Make", "Publish", "Other creator", "Both", "Neither")
    for row in measured:
        play, creator = row["play"] == "1", row["creator"] == "1"
        if play:
            allowed = {"Both" if creator else "Play"}
        elif row["submit"] == "1":
            allowed = {"Publish"}
        else:
            allowed = {"Make", "Other creator"} if creator else {"Neither"}
        check(row["focus"] in allowed, "Check focus for " + row["post_url"])
        if row["network"] == "X":
            check(row["x_views"].isdigit() and not row["linkedin_reactions"], "Check X views")
            check(row["x_blank_heart"] == ("0" if row["x_likes"] else "1"), "Check blank likes")
            check(bool(row["thread_followups"]) == row["x_reply_views"].isdigit(), "Check X reply")
        else:
            check(row["network"] == "LinkedIn" and row["linkedin_reactions"].isdigit()
                  and not row["x_views"] and not row["x_likes"], "Check LinkedIn counters")

    def engagement(label, sample):
        if not sample:
            return
        if sample[0]["network"] == "LinkedIn":
            print(label, len(sample), "median reactions", median(int(r["linkedin_reactions"]) for r in sample))
            return
        views = [int(r["x_views"]) for r in sample]
        likes = [int(r["x_likes"] or 0) for r in sample]
        shown = [int(r["x_likes"]) for r in sample if r["x_likes"]]
        print(label, len(sample), "median views / likes", median(views), median(likes),
              "blank hearts", len(likes) - len(shown), "median if omitted", median(shown) if shown else "-")

    for network in ("X", "LinkedIn"):
        for group in groups:
            engagement(network + " " + group, [r for r in measured
                       if r["network"] == network and r["focus"] == group])

    xp = [r for r in measured if r["network"] == "X"]
    games = [r for r in xp if r["focus"] == "Play"]
    builds = [r for r in xp if r["focus"] == "Make"]
    engagement("X creators including publishing and other tools", [r for r in xp
               if r["creator"] == "1" and r["play"] == "0"])
    engagement("Game picks without PlayDrop", [r for r in games if r["site"] != "PlayDrop"])
    for label, sample in (("Play", games), ("Make", builds)):
        engagement(label + " through Dec 25", [r for r in sample if r["date_utc"] < "2026-12-26"])
    shared = {r["site"] for r in games} & {r["site"] for r in builds}
    wins = Counter()
    for name in sorted(shared):
        a, b = [[int(r["x_views"]) for r in sample if r["site"] == name] for sample in (games, builds)]
        print(name, "Play vs Make (count, median views)", (len(a), median(a)), (len(b), median(b)))
        wins["Play" if median(a) > median(b) else "Make" if median(a) < median(b) else "Tie"] += 1
    print("Higher median views by account:", dict(wins))
    print("Astrocade on X: opening post and reply with game link (views)")
    threads = [r for r in games if r["site"] == "Astrocade"]
    urls = set()
    for r in sorted(threads, key=lambda row: row["date_utc"], reverse=True):
        print(r["date_utc"], r["reason"])
        for key, counter in (("post_url", "x_views"), ("thread_followups", "x_reply_views")):
            url = r[key]
            check(re.fullmatch(r"https://x\.com/PlayAstrocade/status/[0-9]+", url)
                  and url not in urls and r[counter].isdigit(), "Check Astrocade post " + url)
            urls.add(url)
            print(" ", counter, r[counter], url)

    li_games = [r for r in measured if r["network"] == "LinkedIn" and r["focus"] == "Play"]
    print("LinkedIn game recommendations by site:", dict(Counter(r["site"] for r in li_games)))

if available("tiktok-discover.csv"):
    clips = read("tiktok-discover.csv")
    check(len({c["url"] for c in clips}) == len(clips), "Repeated TikTok URL")
    handles = Counter(c["account"] for c in clips)
    print("TikTok results:", len(clips), "accounts:", len(handles), "outside the official handle:",
          len(clips) - handles["playastrocade"], "top two:", handles.most_common(2))


if available("tiktok-hashtag.csv"):
    grid = read("tiktok-hashtag.csv")
    urls = {v["url"] for v in grid}
    check(len(urls) == len(grid), "Repeated hashtag result")
    check(all(v["caption_invitation"] in {"Make", "Play", "Other", "Bally"}
              and v["exact_hashtag"] in {"0", "1"} for v in grid), "Check hashtag coding")
    print("TikTok hashtag grid:", len(grid), "results from", len({v["account"] for v in grid}), "accounts")
    for label, group in (("Grid", grid), ("Exact tag", [v for v in grid if v["exact_hashtag"] == "1"])):
        by_pitch = Counter(v["caption_invitation"] for v in group)
        print(label, len(group), dict(by_pitch), "excluding Bally", len(group) - by_pitch["Bally"])
        print("Creation invitations:", dict(Counter(v["account"] for v in group
                                                    if v["caption_invitation"] == "Make")))
    if available("tiktok-discover.csv"):
        positions = {c["url"]: c["position"] for c in clips}
        check(all(v["discover_position"] == positions.get(v["url"], "") for v in grid),
              "Check overlap with Discover")
        print("Videos on both pages:", len(urls & positions.keys()))


if available("tiktok-videos.csv"):
    videos = read("tiktok-videos.csv")
    by_url = {v["url"]: v for v in videos}
    check(len(by_url) == len(videos), "Repeated video in frame review")
    for v in videos:
        moments = [float(t) for t in v["sample_seconds"].split()]
        check(len(moments) >= 9 and moments == sorted(moments)
              and 0 <= moments[0] < moments[-1] <= float(v["duration_seconds"]),
              "Check sample times for " + v["url"])
        check(min(abs(t - float(v["example_seconds"])) for t in moments) <= 1.1,
              "Example outside sample " + v["url"])
        check(v["visual_focus"] in {"Game", "Make", "Both", "Other"}, "Unknown video category")
        check(all(v[k] in {"0", "1"} for k in ("face_above_game_with_brand",
                  "comment_astro_for_game", "speech_check_attempted")), "Unknown video flag")
    if available("tiktok-discover.csv", "tiktok-hashtag.csv"):
        bally = {v["url"] for v in grid if v["caption_invitation"] == "Bally"}
        check(set(by_url) == (urls | positions.keys()) - bally, "Review misses or adds a video")
        for row in grid:
            if row["url"] in bally:
                continue
            saved = by_url[row["url"]]
            check((saved["exact_hashtag"], saved["grid_caption_invitation"], saved["grid_position"])
                  == (row["exact_hashtag"], row["caption_invitation"], row["position"]),
                  "Hashtag classification or position changed")
        check(all(v["discover_position"] == positions.get(v["url"], "") for v in videos),
              "Discover positions changed")
    tagged = [v for v in videos if v["exact_hashtag"] == "1"]
    unclear = [v for v in tagged if v["grid_caption_invitation"] == "Other"]
    for label, sample in (("All", videos), ("Tagged", tagged), ("Unclear caption", unclear)):
        print(label, len(sample), "videos from", len({v["account"] for v in sample}), "accounts",
              dict(Counter(v["visual_focus"] for v in sample)))
        for flag in ("face_above_game_with_brand", "comment_astro_for_game"):
            who = Counter(v["account"] for v in sample if v[flag] == "1")
            print(flag, sum(who.values()), dict(who))
    print("Sampled frames:", sum(len(v["sample_seconds"].split()) for v in videos),
          "speech checks attempted:", sum(int(v["speech_check_attempted"]) for v in videos))


if available("aigameshare-growth.csv", "aigameshare-listings.csv"):
    from bisect import bisect_left
    days = read("aigameshare-growth.csv")
    totals = [int(r["cumulative_games_still_listed"]) for r in days]
    check(totals == sorted(totals), "Cumulative counts out of order")
    listings = read("aigameshare-listings.csv")
    check(len({r["game"] for r in listings}) == len(listings), "Duplicate listing")
    verified = 0
    for rank, r in enumerate(listings, 1):
        check(int(r["rank_newest_first"]) == rank, "Unexpected catalogue order")
        # Convert newest-first rank into oldest-first position. Look up the
        # first day whose cumulative games count reaches that position.
        day = days[bisect_left(totals, totals[-1] + 1 - rank)]["date_utc"]
        check(day == r["utc_day_from_catalogue_order"], r["game"])
        if r["datePublished_utc_checked"]:
            check(day == r["datePublished_utc_checked"][:10], r["game"])
            verified += 1
    print(verified, "saved timestamps checked against inferred dates")
    owner = "https://www.aigameshare.com/profile/nil"
    print("Period / All games / Founder / Other games / Other accounts")
    for first, last in (("11-02", "11-29"), ("11-30", "12-27"), ("12-26", "12-26")):
        profiles = [r["credited_profile"] for r in listings
                    if "2026-" + first <= r["utc_day_from_catalogue_order"] <= "2026-" + last]
        n = profiles.count(owner)
        print(first, last, len(profiles), n, len(profiles) - n, len(set(profiles) - {owner}))
