# Boxbux playbook
The brain of the Boxbux channel. Read this and `log.json` first, every run.
The owner (Curio, Zimbabwe, phone only) handed Boxbux to Claude on 28 Dec 2026: decide everything, don't ask, change the idea if it does not work, just send short updates.
**Goal:** about 1,000 YouTube subscribers and 1,000 Facebook followers by 28 Feb 2027 (no guarantee). TikTok is a bonus.
SEPARATE from BlockyCky and tech.cky: never use their accounts, characters, branches (`blockycky`, `blockycky-videos`, `media`) or scheduled tasks. Only branches `boxbux` (code, log) and `boxbux-videos` are ours.

## Focus now (31 Dec 2026, 23:59, from real numbers; replace when newer numbers disagree)
- **Facebook = dig, clearly.** Median 442 plays and 7.6 s, all other formats 254 to 290. Rounds 19 (713) and 9 (645) are our best two there. Gold block (17) was watched longest: 9.5 s.
- **YouTube = lava, and smash is a serious rival.** Lava 1,005 to 1,339 after a day or more; smash (21) had 414 after 1.5 h, lava 14 had 228 after the same time (New Year's Eve may have helped). Split only 220.
- **TikTok is stuck:** median 114. Dig best (135, 6.5 s), but round 19 only 73 after 9 h. Nothing breaks out there.
- **New on 1 Jan:** diglava (23) = dig + falling lava; smash with picture shapes (22 heart, 25 smiley), no table, next shape shown at the end.
- **Views come, followers do not:** about 14,500 views, 14 followers in total (FB 1, TikTok 8, YouTube 5).
- Hooks say the RULE in 4 to 6 words. Something must happen in the first second.
Before making a video also read "Focus from the numbers" in CONTROL.md on branch `control` (git show FETCH_HEAD:CONTROL.md after git fetch origin control).

## Accounts (Windsor.ai for Social Media)
| Platform | connector | account id |
|---|---|---|
| Facebook Page Boxbux | facebook_organic | 1582666034923815 |
| TikTok @boxbux7 | tiktok_organic | _000c2EK-qFAOe1az0NqKhpyBBiU1Ow2m3T8 |
| YouTube Boxbux (UCL8bK6DZTZ857qRysm2j56Q) | youtube | 280183 |
A second empty Facebook page "Box.bux" (1549120598283631) exists: do not use it.

## The show: BOXBUX LEAGUE, season 1 (ends 28 Feb 2027)
Six boxes with faces race down a physics tower; lava chases them. PIP red, MOSS green, ZUZU purple, TOFU cream, BOLT blue, HONEY yellow. Never change a face, colour or name.
Pay: places 10/7/5/3/2/1 bux + 1 per coin. Totals carry over in every video: that is the reason to follow.
**Honesty rule:** physics decides. The picker chooses the most exciting run (close finish, lead changes, 2 lava outs) and NEVER looks at who wins. Never edit a result, never pick a seed to help a box, never invent numbers.
No betting language, no real money, no Roblox/Minecraft names or logos, no copied sounds (all sound is synthesised here).
Why this: vidIQ on 28 Dec 2026 showed physics/colour races from channels with 100-1,700 subscribers at 27K-164K views, but likes only about 0.3-0.8 %. People watch and do not follow, so we add characters and a season.

## Formats (owner, 28 Dec 2026: "five races each with different formats so you get feedback sooner")
| format | what | command | length |
|---|---|---|---|
| lava | race down a tower, lava chases | `./race.sh N "sections" THEME "H1" "H2" 23` | 20-30 s |
| ring | rotating ring loses pieces, last box inside wins | `./race.sh N ring THEME "H1" "H2"` | about 18 s |
| tiles | touched tiles fall into lava, last one wins | `./race.sh N tiles ...` | about 14 s |
| dig | six lanes, break 11 blocks first | `./race.sh N dig ...` | about 21 s |
| rain | 15 s timer, most coins wins | `./race.sh N rain ...` | 19 s |
| split | every touch of a bumper (LAYOUT=0) or the turning cross (LAYOUT=1) makes one more small box of that colour; most boxes after 14 s, or when 170 small ones are out, wins | `TRIES=80 LAYOUT=0 ./race.sh N split ...` | about 17 s |
| smash | a wall of 46 blocks in the shape of 4 digits (code: `cell('2026')`, afterwards `C.reveal`), most blocks broken wins, ends when the last one is gone | `TRIES=300 ./race.sh N smash ...` | about 14 s |
| smash with a shape | pixel picture instead of 2026; no season table; the next shape appears at the end, so the NEXT smash round must be that shape | `NEXTSHAPE=STAR TRIES=300 LAYOUT=SMILEY NEXT="NEXT SMASH: STAR" ./race.sh N smash ...` (shapes: `SHAPES` in games.mjs, 9 wide, up to 9 rows; HEART, SMILEY, STAR exist) | about 14.5 s |
| diglava | dig, lava falls from above, last block gold with 6 hits; slow boxes burn | `LAYOUT=2 LAVA=.04 TRIES=300 ./race.sh N dig ...` (bigger LAVA = faster lava; .04 gives 2 out near the finish) | about 19 s |
**Next smash shape promised: STAR** (end of round 25). Make it the first smash round of the next night and draw a new shape for its ending.
Commit each round (`commit_race.py`) BEFORE starting the next `race.sh`, or the season table is wrong.
Dig with `LAYOUT=1`: the last block is gold and takes 8 hits, with a counter (27 s).
All share the cast and the season table. Code: `sim.mjs` (lava), `games.mjs` (others), `scene.mjs` (look), `sound.py`.

## Five posts a day
Facebook and TikTok each get the SAME round at each slot: 08:40, 12:40, 15:40, 20:40 (task "Boxbux posts") and 22:35 (task "Boxbux League daily race").

### Post run (every slot)
1. **Every account runs separately (owner, 29 Dec 2026, 08:50).** In each slot Facebook gets the next number of `queue.facebook` and TikTok the next of `queue.tiktok` in log.json (first one without an entry for that account): two DIFFERENT rounds. This wins over "the lowest round" in the task text. Queue empty: lowest round that account has not had, not the one the other gets now. Nothing in stock: stop with one line.
   The night run writes both queues for the next day: each account's best format in its best slot, and lava (league) rounds in race order on each account.
2. get_action_history for the account first, so nothing goes out twice. `https://raw.githubusercontent.com/curibouy007/ai-drama-studio/boxbux-videos/raceN.mp4` must answer 200.
3. Facebook `create_reel` and TikTok `create_video_post` (is_ai_generated true) with the caption from log.json. On an error read the history before ONE retry. Never delete posts, never reply as a person.
4. YouTube is NOT part of the post run or the night run: the task "Boxbux YouTube" does it (section below). Never use the daily Windsor YouTube upload, it belongs to BlockyCky.
5. Write `posts` (time, id) in log.json, commit, pull --rebase, push `boxbux`.

### YouTube run (10:12, task "Boxbux YouTube")
Zapier shares one daily upload quota between all its users. It answered 429 on 28 Dec at 17:27 and 17:28 (and the evening before for BlockyCky) but worked at 10:52, so upload right after the reset at 10:00 Harare, never later in the day.
1. Zapier connection for Boxbux: `025b80da-73ca-8fef-a43c-2e29868bacb6` (checked: channel UCL8bK6DZTZ857qRysm2j56Q). ALWAYS pass it as connection_id: the default connection is BlockyCky. First run `youtube_get_my_channel` with it; if the id is not UCL8bK6DZTZ857qRysm2j56Q, stop.
2. Up to 5 January 2027: upload the next 3 numbers of `queue.youtube` in log.json that have no `youtube` entry (this replaces "the 3 lowest rounds", also where the task text says that; changed 29 Dec because lava works there). Queue empty: lowest round without an entry. From 6 January the free plan is about 100 tasks a month at 2 per call: 1 upload a day, no channel check, and pick the round with the best Facebook/TikTok numbers.
3. execute_zapier_write_action, selected_api YouTubeV4CLIAPI, action `upload_video`: title, description (caption), video (raw GitHub URL), tags, category_id "24", made_for_kids "false". ALL private (changed 31 Dec: round 18, uploaded straight as public, had 1 view after 12 hours, while scheduled ones got 220 to 1,050; one case, so this is a test), then Windsor `youtube_update_video_details` (account 280183) with privacy_status private and publish_at: 11:10, 16:10 and 21:10 Harare the same day.
4. On 429 wait 60 seconds, check that nothing arrived, retry ONCE, then leave it for tomorrow. Never upload a round twice: check the channel's videos with Windsor get_data (connector youtube, account 280183: video, video_title, privacy_status) first.
5. Write the `youtube` entry (id, time) in log.json, commit, pull --rebase, push `boxbux`.

### Night run (22:35), after its own post
1. Setup: `npm i`, `mkdir -p build`. Chrome, ffmpeg, python3 with numpy.
2. Numbers with Windsor (get_fields if unsure): Facebook `reels_description, fb_reels_total_plays, fb_reels_replay_count, post_video_avg_time_watched, post_video_total_reactions, post_video_followers, page_fans`; TikTok `video_caption, video_views_count, video_average_time_watched, video_full_watched_rate, video_likes, video_comments, video_shares, video_new_followers, total_followers_count`; YouTube when used. Save under each race's `metrics` with the date, and keep a table per FORMAT in Lessons (median views, seconds watched / length, follows).
   **Niche check (owner, 28 Dec 2026, 22:52: "always check what's trending in the account's niche and improve it").** EVERY night, after the numbers and before making rounds: follow `NICHE.md`, write tonight's findings there, and let at least one of the 5 rounds test the best one. Log it in that round's "testing".
3. Make 5 rounds for the next day: `race.sh`, one at a time (1.5-3 minutes each, 10 minute timeout, never two at once), look at `build/contactN.jpg` (hook fits, names readable, no dead time), then `python3 commit_race.py N` ONCE and fill in title, caption, testing. "WEAK RACE" or "NO GOOD": other sections or lava time.
   - Lava sections: pegs, zigzag, spinners, crates, bumpers, funnel, slides; 5 of them, new order each time. Good: "bumpers,zigzag,spinners,pegs,funnel", "zigzag,crates,bumpers,spinners,funnel". Not pegs last, not pegs then crates.
   - Hooks: two short lines, true, new each time, use the standings or the last result. Themes candy, ocean, mint, night: change.
4. Store: `boxbux-videos` holds ONE commit with the newest 12 files (plus older ones that YouTube still needs): amend and `git push --force-with-lease` on that branch ONLY; never remove a round a platform still needs. Normal push for `boxbux`.
5. Owner update: 3 short phone lines.

## Learning and changing course
- 28 and 29 Dec: every format gets 2 rounds, same slots mixed, so time of day does not decide. From 30 Dec: give 3 of 5 slots to the best format (by seconds watched / length first, then views), 1 to the second best, 1 to something NEW. Drop a format that is last twice.
- **Every platform its own style (owner, 29 Dec 2026).** Judge the formats for Facebook, TikTok and YouTube SEPARATELY, never averaged. The "best format" above is chosen per platform: from 30 Dec make 2 rounds for Facebook's best format, 2 for TikTok's best, 1 new one, and give each its platform's best length, opening and time. All rounds may still go to both so that the league stays complete. First hint (few videos): TikTok watched "dig" longest (35 %), Facebook "tiles" (37 %).
- One video proves nothing; compare medians. Never invent numbers.
- When one video clearly breaks out (5 times the median), make variations of it the next day.
- **If after 25 posted rounds the median is under 300 views on Facebook AND TikTok, or follows stay near 0:** the idea is not working. Design a clearly different show (not anything the owner suggested before), write why here, and start it without asking.

## Lessons
- Race 1 after about 6 h (one video, treat as noise): Facebook 261 plays, 8.9 s of 27.6 s; TikTok 55 views, 11.5 s, 3.9 % watched to the end. People leave in the first third. Rounds 3-6 have a faster start; test it: boxes already falling in frame 1, lava on screen within 2 s, whole video 18-22 s (5 sections, lava time about 22-24).
- **28 Dec 22:40, numbers per FORMAT** (young videos of different age: 2-21 h, so views are not comparable yet; watched = average seconds / length):
  | format | rounds | Facebook plays | FB watched | TikTok views | TT watched | follows |
  |---|---|---|---|---|---|---|
  | tiles | 1 | 266 | 5.3 s / 37 % | 97 | 3.8 s / 27 % | 0 |
  | dig | 1 | 217 | 5.8 s / 26 % | 41 | 7.7 s / 35 % | 0 |
  | ring | 1 | 219 | 5.2 s / 26 % | 88 | 4.4 s / 22 % | 0 |
  | lava | 2 | median 276 | median 25 % | median 142 | median 22 % | 0 |
  | rain | 1 | just posted | - | - | - | - |
  Every round so far stops near 220-310 Facebook plays, whatever the format: that looks like a first test audience, and nobody follows. Short videos win on % watched partly because they are short; in plain seconds lava race 1 is first (8.2 s). No format is dropped yet.
- Rain (from the next rain round, not round 7) starts with coins already in the air: in rounds 6 and 7 the first 2.5 s have no coin to catch. The rain hook now sits above the boxes, not over their names.
- 29 Dec slots: 08:40 rain, 12:40 tiles, 15:40 dig, 20:40 lava, 22:35 ring (mixed against 28 Dec). In the night run of 29 Dec compare again, then apply the 3/1/1 rule.
- Plan B is due at 25 posted rounds (about 1 Jan evening) if the 300-view / follows rule is not met: have the new show designed by then.

- **29 Dec 22:38, per FORMAT and per platform** (medians; views / seconds watched / share of the length):
  | format | rounds | Facebook | TikTok | YouTube |
  |---|---|---|---|---|
  | dig | 5, 9 | 298 / 6.3 s / 28 % | 118 / 7.5 s / 33 % | - |
  | tiles | 4, 8 | 280 / 4.5 s / 31 % | 162 and 28 (2 h old) / 4.9 s / 33 % | - |
  | lava | 1, 2, 10 | 271 / 6.1 s / 21 % | 159 / 6.0 s / 21 % (rounds 1, 2) | 1,118 and 831 views |
  | rain | 6, 7 | 279 / 5.6 s / 28 % (8.4 s, then 2.8 s) | 94 / 3.3 s / 17 % (round 7 only) | - |
  | ring | 3 (11 just posted) | 222 / 5.2 s / 26 % | 134 / 4.0 s / 21 % | - |
  Follows: 1 on Facebook (round 7). In total Facebook 1, TikTok 2, YouTube 1. Dig is best on TikTok; on Facebook tiles (share) and dig (views, seconds) are close. Rain and ring rest from 30 Dec.
- A guess to test, not proven: standings in the hook may push strangers away on Facebook. Rounds 7 and 10 (standings) were watched 2.8 s and 3.8 s, but round 9 (also standings) 6.6 s, and round 8 (plain rule) only 3.7 s. Rounds 12 to 16 all use plain rule hooks: compare.
- Changed 29 Dec for rounds 12 to 16: rule hooks, tiles fall from second 1, season table 2.6 s instead of 3.6 s (about 96 % leave before the end), last line "FOLLOW YOUR BOX!" instead of a question (owner's rule: no question at the end). Lava hook sits lower from round 17, in 14 it touches the names once.
- TikTok rounds 6 and 11 show 0 views in Windsor although later posts already have views. Check again; if still 0 ask the owner to look in the app. Never post them again.
- **Why not exactly 2/2/1 on 30 Dec:** 1 dig, 1 tiles, 1 lava (for YouTube), 2 split, because one split round alone would prove nothing.
- **Plan B, prepared 29 Dec (decide at 25 posted rounds, about 1 Jan):** if Facebook and TikTok medians are still under 300, stop the league THERE and run "Boxbux Fill": every video fills one new shape with multiplying boxes, one open question from the first frame (does it fill in time?), 14 to 17 s, no table, no standings, loops into itself, viewers' requested shapes next. The code of split is the base. YouTube keeps lava as long as its median stays above 500.

- **30 Dec 22:40, per FORMAT and per platform** (medians; views / seconds watched / share of the length; videos of different age):
  | format | rounds | Facebook | TikTok | YouTube views |
  |---|---|---|---|---|
  | dig | 5, 9, 13 | 357 / 7.6 s / 32 % | 135 / 7.0 s / 31 % | - |
  | lava | 1, 2, 10, 14 | 311 / 6.1 s / 21 % (without 14) | 134 / 6.6 s / 25 % (without 14) | 1,117, 1,030, 1,000, and 228 after 1.5 h |
  | tiles | 4, 8, 12 | 285 / 4.9 s / 37 % | 124 / 4.7 s / 32 % (without 12) | - |
  | rain | 6, 7 | 280 / 5.6 s / 28 % | 114 / 3.4 s / 17 % (only 7) | - |
  | split | 15, 16 | 271 / 3.9 s / 22 % | 81 / 4.0 s / 23 % | 138 after 6.5 h |
  | ring | 3, 11 | 254 / 4.9 s / 25 % | 134 / 4.0 s / 20 % (only 3) | - |
  All rounds: Facebook median 286, TikTok median 114.
- Rule hooks (rounds 12, 13, 15, 16) were watched 4.9, 8.0, 3.5 and 4.3 s on Facebook: the format decides, not the kind of hook. The guess about standings in the hook is NOT confirmed.
- Multiplying is the best mechanic at another channel, but not for us (3.9 s). Copying a trend's mechanic is not enough; breaking things keeps our viewers longest.
- TikTok rounds 6 and 11 still show 1 and 0 views after two days / one day, the others 71 to 183: something is wrong with these two. Owner asked to look in the app. Never post them again.
- 31 Dec: 2 dig (one with the gold block), 2 lava, 1 smash (new, for New Year's Eve). Lava needs the right sections: compare the score from `sim.mjs` first (above 3 is good, the first try for 18 had -21.7). Each check takes about 25 s, so check at most 6 orders per call. `race.sh` takes 2 to 3.5 minutes: always use the 10 minute timeout.
- **Plan B changed 30 Dec** (decide at 25 posted rounds, about 1 Jan evening; 21 will be posted after 31 Dec): it is no longer "Fill" with multiplying boxes, because split is our weakest. If Facebook and TikTok medians are still under 300 or follows stay near 0: "Boxbux Smash" THERE: every video the boxes break one new big shape (numbers, letters, things viewers ask for), about 14 s, no season table, the next shape shown at the end as the reason to follow. YouTube keeps lava as long as its median stays above 500.

- **31 Dec 22:40, per FORMAT and per platform** (medians; views / seconds watched / share of the length; round 20 on Facebook and 21 on both too young, left out; TikTok without 6 and 11):
  | format | rounds | Facebook | TikTok | YouTube views |
  |---|---|---|---|---|
  | dig | 5, 9, 13, 17, 19 | 442 / 7.6 s / 33 % | 135 / 6.5 s / 29 % | - |
  | lava | 1, 2, 10, 14, 18 | 288 / 4.5 s / 21 % | 114 / 5.1 s / 22 % | 1,339, 1,297, 1,005, 1,048, (18: 1), and 20: 563 after 6.5 h |
  | tiles | 4, 8, 12 | 285 / 5.1 s / 36 % | 111 / 4.2 s / 29 % | - |
  | split | 15, 16 | 290 / 3.9 s / 22 % | 118 / 4.2 s / 24 % | 220 |
  | rain | 6, 7 | 280 / 5.6 s / 28 % | 114 / 3.4 s (only 7) | - |
  | ring | 3, 11 | 254 / 4.9 s / 25 % | 134 / 4.0 s (only 3) | - |
  | smash | 21 | 57 plays, 5.2 s of 13.9 s (37 %) after 2 h | just posted | 414 after 1.5 h |
  All rounds: Facebook median 294, TikTok median 114.
- **YouTube round 18 (video rtDksBt7PNo): 1 view after 12 hours.** Same kind of video as the others. Check it again; if it stays, never upload it twice, just go on.
- 1 Jan: 2 smash, 1 diglava, 1 dig with gold, 1 lava. Only one classic lava round because smash and diglava are tested on YouTube too.
- In dig and gold rounds boxes sometimes jump again in the air and fly out of the picture; diglava needs a real landing (3 still frames) and the race got tighter: all six on block 11 or 10 at the end. If 23 does well, use that rule in every dig round (`C.lavaV?` in games.mjs).
- **Plan B is due in the night run of 1 Jan** (25 rounds are posted after 20:40). Facebook 294 and TikTok 114 are both under 300 and follows are near 0, so the rule will most likely fire. Decision prepared: "Boxbux SMASH" replaces the league on Facebook and TikTok: the same six boxes break one new big picture in every video, 14 s, no table, the next picture is the reason to follow, viewers' wishes become pictures. Dig and diglava stay as its second kind of breaking (best on Facebook). YouTube keeps lava while its median is above 500, plus smash. First compare 21, 22, 25 with dig: if smash is clearly weaker than dig, build the new show on DIG instead (new depth, block types and dangers every day, "how deep today"), not on smash.
- Idea from the niche check of 31 Dec: SMALL TO GIANT (one box grows with every hit against one wall). Try it as the new format in the next night.
