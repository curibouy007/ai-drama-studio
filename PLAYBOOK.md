# Boxbux playbook
The brain of the Boxbux channel. Read this and `log.json` first, every run.
The owner (Curio, Zimbabwe, phone only) handed Boxbux to Claude on 28 Dec 2026: decide everything, don't ask, change the idea if it does not work, just send short updates.
**Goal:** about 1,000 YouTube subscribers and 1,000 Facebook followers by 28 Feb 2027 (no guarantee). TikTok is a bonus.
SEPARATE from BlockyCky and tech.cky: never use their accounts, characters, branches (`blockycky`, `blockycky-videos`, `media`) or scheduled tasks. Only branches `boxbux` (code, log) and `boxbux-videos` are ours.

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

## Daily run
1. Setup (fresh machine): `npm i`, `mkdir -p build`. Google Chrome, ffmpeg and python3 with numpy are needed.
2. **Numbers.** Windsor get_data per account (get_fields first when unsure): Facebook `reels_description, fb_reels_total_plays, fb_reels_replay_count, post_video_avg_time_watched, post_video_total_reactions, post_video_followers, page_fans`; TikTok `video_caption, video_views_count, video_average_time_watched, video_full_watched_rate, video_likes, video_comments, video_shares, video_new_followers, total_followers_count`; YouTube `video_title, video_view_count, video_like_count, video_comment_count, average_view_percentage, subscriber_count`. Save in log.json under each race's `metrics` with the date.
3. **Post** the oldest race that a platform has not had, one race per platform per run, races always in order. Check get_action_history first so nothing goes out twice. URL `https://raw.githubusercontent.com/curibouy007/ai-drama-studio/boxbux-videos/raceN.mp4` must answer 200.
   - Facebook `create_reel`; TikTok `create_video_post` with is_ai_generated true; YouTube `upload_video` public, category_id "24", made_for_kids false, title under 100 characters ending in #shorts.
   - On an error read the action history before ONE retry. Never delete posts, never reply as a person.
   - **YouTube limit:** the Windsor trial gives 1 upload a day for ALL channels together, and BlockyCky uses it. Use it for Boxbux only when `schedule.json` on branch `blockycky` (read only) has no YouTube entry with state "planned" for that day and none was uploaded since 10:00 Harare. Otherwise leave YouTube waiting. If Windsor becomes a paid plan, post one race a day there and catch up in order. If the owner writes that Boxbux may take the slot, add it here.
4. **Make** the next race so that one is always in stock: `./race.sh N "sections" THEME "HOOK 1" "HOOK 2" LAVA` (about 4 minutes, 10 minute timeout, never two at once). Look at `build/contactN.jpg`: names readable, lava seen, no dead time, hook fits. "WEAK RACE" or "NO GOOD RACE" printed: try other sections or lava time. Then `python3 commit_race.py N` ONCE and fill in title and caption in log.json.
   - Sections: pegs, zigzag, spinners, crates, bumpers, funnel, slides. Use 5-7, a different order every time. Start with pegs, zigzag or bumpers so the pack mixes; end with funnel or spinners. Not pegs last (too slow). crates right before funnel jams for about 6 seconds: tense, but not every time. Lava time 27-31.
   - Themes: candy, ocean, mint, night (change daily). Hook: two short lines, new each time, true to the standings ("ZUZU LEADS BY 1.", "CAN PIP TAKE IT BACK?").
   - Build something new at least every 4th race (new section, twist, final, revenge race, giant tower). Same-looking videos every day get ignored, and YouTube does not pay for templated channels.
5. **Store.** `boxbux-videos` holds ONE commit with the newest 10 files: amend and `git push --force-with-lease` on that branch ONLY; never remove a race a platform still needs. Commit and normal push for `boxbux`.
6. Update for the owner: 3 short phone lines (what went where, best real number, anything only he can fix).

## Learning and changing course
- Judge after 8-10 races, not after one. Change one thing at a time and write it in the race's `testing` field.
- Watch: seconds watched / length, full-watch rate, follows per 1,000 views.
- **If after 10 posted races the median is under 300 views on Facebook AND on TikTok, or follows stay at 0:** the idea is not working. Design a clearly different show (new concept, not anything the owner suggested before), write why here, and start it. No need to ask.
- If races do well, try 2 a day.

## Lessons
- Race 1 after about 6 h (one video, treat as noise): Facebook 261 plays, 8.9 s of 27.6 s; TikTok 55 views, 11.5 s, 3.9 % watched to the end. People leave in the first third. From Race 3 test a faster start: boxes already falling in frame 1, lava on screen within 2 s, whole video 18-22 s (5 sections, lava time about 22-24).
- YouTube Boxbux had nothing by 28 Dec 07:10: waiting for an upload slot.
