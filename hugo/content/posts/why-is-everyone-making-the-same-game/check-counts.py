"""Recount the December 2026 article tables. Python 3, standard library only.

Save screened.csv, posts.csv, prompts.csv and paris-activity.csv next to this file.
For the other sections add game-titles.csv, platforms.csv, aigameshare-growth.csv
and aigameshare-listings.csv. Run python check-counts.py. This checks snapshot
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
