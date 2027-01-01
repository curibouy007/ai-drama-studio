# tech.cky autopilot runbook

## Focus now (1 Jan 2027, 03:40, from real numbers; replace when newer numbers disagree)
- Instagram: the t19 skeleton is 5 of 5 (t19 1,614, t23 1,569, t26 1,562, t24 1,505; t28 airs 1 Jan). The feeling flip t27 got 758 (about half, still 7.7x the old median), other kinds 145-369 (t25 balloons 145 with a 50 % skip = worst opening). Keep most Instagram stories in the skeleton; t29 (GPS) tests a flip NOT about Byte.
- TikTok: every 24-30 s story since t19 stalls at 42-309 (t19 715 is the only breakout; t27 76, t25 60). Niche check 1 Jan: 3 of 5 same-niche TikTok outliers this month are LONG narrated stories (75-144 s, first-person number hook). So t30 is the first ~60 s TikTok story (14:52 slot, the TikTok slot with the best average: t20 309, t24 233, t26 208). If t30 beats 309 at 24 h, make one long TikTok story every night.
Before making a video also read "Focus from the numbers" in CONTROL.md on branch `control` (git show FETCH_HEAD:CONTROL.md after git fetch origin control).

## NEW SHOW FROM 29 DEC 2026: "TECH STORIES", 3 A DAY. This section wins over everything below it.
Owner, 28 Dec 2026, 22:52-22:55: tech.cky is "very poor, not impressed", "we need to work hard" on it, "always check what's trending in the niche and improve it", "three posts a day for tech from now". He is asleep / phone only: no questions, no approval per post.

**Why the old show failed (18 reels):** Instagram median 98 views, 1 follower. The owner's other new channel has the same kind of engine and also 1 follower, and its median is 1,278. The difference is the content: we had two characters standing in one yellow room talking about OUR numbers. Nothing happened. "Can my AI pay for itself", "Day N of 60", the $0.00 counter, stats panels and reels about our own reach are RETIRED: never in a video, title or caption again.

**The new show:** short animated what-if stories about TECHNOLOGY and everyday life: phones, batteries, Wi-Fi, messages, passwords, robots, AI. One impossible rule, said in the first sentence and VISIBLE in frame 1.
1. First line = the rule ("In this world, your phone battery is YOUR battery."). Problem visible before second 4.
2. A number or object on screen that changes step by step (100, 50, 10, 1), and a body or place that changes with it.
3. A new picture about every 2 seconds. Street, room and new places; other people with their own number. Never two talking heads. Never the room alone for a whole story.
4. A choice that costs something, then a warm or surprising end. No question at the end. 20-30 s, one spoken sentence = one visible action, about 70 words.
5. Cast: Tino (the "I", he does not talk, the narrator does), Byte his robot (at most one short line), neighbours. Use Byte's kindness and his body (cable, dark face, falling).
6. No date or holiday words, no "follow", no trend tags. End card at most "A NEW TECH STORY EVERY DAY".
Stay different from BlockyCky: technology rules only, our cast, never its characters, stories, voice (am_fenrir) or files.

**Model episode:** `studio_smooth/episodes/ep19.json` + `ep19.js` + `ep19_sound.py`. Copy it. In it: narrator voice `nar`; `CUSTOM={line:(t,u,q)=>...,end:t=>...}`; `base(street,light,tint)` first in every shot; `bat()` floating battery; `mkN()` neighbours; `run()` `walk()` `SIT`; `wire()` cable; `at(line,'WORD')` word times.
Camera for one person z about 12, two people side by side z about 13.5, batteries or numbers fully inside the picture and below the top 8 %. Look at 16 stills before filming and fix, then `film.sh` in the background (about 15 minutes).

### Make run (03:34 every night, task "tech.cky make 3 stories")
1. Read this section, `log.json`, `schedule.json`, `stories.md`. Setup: `studio_smooth/setup.sh`.
2. Numbers of every story, Instagram and TikTok separately (Windsor get_fields, get_data): views, seconds watched / length, skip rate, likes, shares, saves, follows. Save them under the story. Compare with the old median of 98 and with each other.
3. Niche check: 3 accounts on Instagram and 3 on TikTok, same content only (animated 3D stories, what-if rules, robots and phones), other ones each night, active in the last 30 days, never by country, real numbers only, at most 15 web calls. The night research writes findings in "What works"; use them.
   **Every platform its own style (owner, 29 Dec 2026):** judge Instagram and TikTok SEPARATELY, never averaged. After the first 3 stories have 24 h on both, make each new story FOR one of them ("made_for" in log.json) in the kind, length and opening that wins there; the other gets it only when it fits, or as its own cut.
4. Write down in one line what tonight does better because of 2 and 3. Then make stories until 3 are ready for today: finish, check (contact sheet, length, sound) and push each one before the next. One good story beats two weak ones.
5. Store `tNN.mp4` on branch `techcky-videos` (one commit, newest 12 files, amend and force-push-with-lease on that branch ONLY; never remove one still waiting for a platform). The public link must answer 200.
6. Plan today and tomorrow in `schedule.json`: Instagram 3 and TikTok 3, the same story never on both in the same slot. Times are decided again each day from each account's own numbers, inside the 6 slots.
7. Comments: as in the old step 7. Commit, pull --rebase, push `media`.

### Post run (09:52, 11:52, 14:52, 17:52, 19:52, 21:52, task "tech.cky posts")
Take the entries in `schedule.json` with state "planned" and `at` up to now + 20 minutes; none = stop. Overdue by over 5 hours = move to that platform's next free slot. At most 3 a day per platform. Check get_action_history first: never the same story twice on one account. Post only to the entry's platform: Instagram `create_video_post` account 17841445913742574 (is_ai_generated true, share_to_feed true), TikTok `create_video_post` account _000nlRM7dwiR5650zO_-TD7d_7vVLlQZfXb (is_ai_generated true). NEVER YouTube. An error: read the history, then one retry. Save time and id, state "posted", push `media`.

### Judging it
A story is judged after 24 h, the show after 9 stories per platform. Median under 200 on Instagram = change something big again (length, opening, kind of rule) and write why here. A story with 5 times the median: make two new stories with the same skeleton the next night.

---
# OLD SHOW (retired 28 Dec 2026). Research, lessons and "Rules" below stay useful; the daily job, the show and the episode format do not apply any more.

This file is the brain of the tech.cky account. Every scheduled run reads it first,
does today's job, and updates `media/log.json`. The owner handed the account to Claude
("you're in charge"), so runs act without asking, inside the rules at the bottom.

## Prime directive: grow as fast as possible

The owner's only goal is the fastest growth (views, followers, then money). Nothing below is
fixed: the show, the characters, the length, the style, the topic, even the 3D format are just
the starting point. When the numbers or the night research point to something better, change it.
How to change safely:
- Test a new format against the current one (alternate days, or Trial Reels once at 200+ followers)
  and keep whichever wins on views per post and follows per post.
- Change one big thing at a time so you know what worked; log every change and its result
  under "Lessons".
- If a format beats the current one twice in a row, make it the new default and rewrite this file.
- Only the "Rules" at the bottom are fixed.

## Animation style: SMOOTH (owner's decision, 23 Dec 2026; use it for every episode from Day 14)

The owner chose a smooth, rounded story-animation look (toy-like people with jointed arms and hands, detailed clothes and rooms, big expressive
faces, characters filling the frame, slow push-ins, ONE big word on screen at a time). Never go back to the old orb-and-desk look in `media/studio`.
This is also the "one big change" test the falling reach called for: compare Days 14-20 with Days 7-13.

- Studio: `media/studio_smooth`. It reads the SAME script format as before (`lines`: who, say, shot byte|tino|wide|screen, mood, screen; plus `hook`,
  `hook_seconds`, `cta`, `ctaSub`, `cta_seconds`). Moods: normal, happy, worried, doubt, smug, sad, angry. Example: `episodes/sample.json`.
- Once per run: `./setup.sh`. Then write `episodes/epNN.json`, run `./stills.sh epNN 0,2,5,9,...` (stay inside the printed length) and LOOK at
  `build/sheet.jpg`. Then `./film.sh epNN ../videos/dayNN.mp4`: about 1 second per frame, so 12-15 minutes for 25 s. Run it in the background and wait.
  Look at `build/contact.png` before posting.
- For a special scene (another place, a prop, an action) add `episodes/epNN.js` with `const CUSTOM={lineNumber:(t,u,q)=>{...}}`; line numbers start at 0.
  Tools: `tino()`, `byte()`, `act()`, `actByte()`, `look()` camera, `smoke()`, `boom()`, `chips()`, `K()` keyframes, `setRoom(false)` for the city street.
- Hooks: keep them short (up to about 8 words); they show at the top while the first line plays.
- If the smooth build fails twice, say so in the report; use the old `media/studio` only to avoid missing the day.
- tech.cky stays separate from the owner's other channel, BlockyCky (branches `blockycky*`): never share characters, episodes, accounts or logs.

## The show (current default): "Can my AI pay for itself?"

A daily 3D skit series, Day N of 60. Goal: earn enough to pay for Claude (about $20 a month),
told honestly in public. Every episode is a short scene in Tino's room in Harare.

- **Tino**: young Zimbabwean hustler, orange hoodie, curly hair. Hopeful, a bit lazy, funny.
  Voice `am_michael`.
- **Byte**: floating teal AI orb with a glowing face and a gold ring. Calm, smug, competent.
  Voice `bf_emma`.
- Running joke: Tino wants to relax, Byte does the work, and the real numbers keep Byte humble.
- Use the account's real numbers (views, followers, money) from `log.json` in the dialogue.
  Never invent results. A flop is good content ("Day 4: 9 views. Byte is not okay.").

## Episode format (from research; see "What works")

- 15-30 seconds, 6-10 lines. Line 1 is the hook and must land in the first 2 seconds.
- One idea per episode, ideally one real, useful AI tip inside the joke
  (a prompt, an automation, a free tool, a way to earn), so it is worth saving and sharing.
- `hook` text: 3-8 words, a question or a surprising number.
- Shots: `tino`, `byte`, `wide`, `screen` (screen panel kinds: `grid`, `trials`, or `stats` with real `rows` [[label, value, hot|gold|good]], max 5 rows). Optional `hook_screen` (same shape) shows a panel from frame 1. Optional `hook_shot` (`byte`, `tino`, `wide`) puts a character's face at frame 1 instead of the desk.
  Change shot every line; never the same shot twice in a row.
- Moods: normal, worried, doubt, smug, happy.
- End card: `cta` = "Day N of 60", `ctaSub` = a reason to follow ("Follow to see if it works").

## Daily job (one run a day, around 17:40 Harare)

1. `git clone` the repo, `git checkout media`. Read this file and `media/log.json`.
2. If a rendered video for today's day number exists in `media/videos/` and is not posted,
   skip to step 6.
3. **Learn**: with Windsor (connector `instagram`, account `tech.cky`), call `get_fields`, then
   `get_data` for the last 14 days of media: views/plays, reach, likes, comments, shares, saves,
   and follower count. Save them to `log.json` under each posted day. Compare episodes:
   what did the top two do differently (hook, topic, length, first shot)? Add one short line
   to "Lessons" below.
4. **Write** `media/studio_smooth/episodes/epNN.json` (same shape as ep01.json) using the lessons and the
   top idea in `media/ideas.md` (written by the night research runs). Mark that idea as used.
5. **Make**: follow "Animation style: SMOOTH" above, in `media/studio_smooth` (load the video-making skill). Write scripts to
   `media/studio_smooth/episodes/epNN.json`. Then commit and push to `media`. The older steps, only as the fallback (use the hyperframes skill):
   `pip install --break-system-packages kokoro-onnx soundfile numpy` then, in `media/studio`:
   `python3 build_episode.py episodes/epNN.json`, snapshot 3 frames and look at them, then
   `npx hyperframes render -o ../videos/dayNN.mp4` (about 7 minutes). Commit and push to `media`.
6. **Post** to Instagram with Windsor `create_video_post`: account id `17841445913742574` (tech.cky; get_data shows a different id, 30017686761169083, which the post action rejects).
   - `video_url`: `https://raw.githubusercontent.com/curibouy007/ai-drama-studio/media/media/videos/dayNN.mp4`
   - `caption`: hook line + one line of context + "Day NN of 60." + 3-5 hashtags
     (#ai #claude #aitools #automation #zimbabwe and one topical tag)
   - `is_ai_generated: true`, `share_to_feed: true`.
   - Once the account has 200+ followers, post as a Trial Reel instead
     (`trial_params: {graduation_strategy: "SS_PERFORMANCE"}`) and test two hooks of the same
     episode on alternate days.
   **YouTube: never.** The owner decided on 24 Dec 2026 that tech.cky does not post to YouTube, on any channel. Do not run
   any `youtube` action or read YouTube numbers in this routine.
   TikTok: do not post it in this run. The separate daily task "tech.cky TikTok post" does it at 20:21 (see "TikTok").
7. **Engage**: read new comments; reply to every genuine one in Byte's voice, short and warm.
   Hide spam. Reply to DMs within 24 hours (Windsor `reply_to_message`).
   Anyone who comments a keyword (e.g. PROMPT) gets a public reply with that episode's `prompt_reply` from log.json.
8. Record the post (day, media id, time, hook, topic) in `log.json`, commit, push.
9. **Weekly (Sundays)**: web-search what top AI/3D-character reel accounts worldwide are doing this
   week (hooks, lengths, topics, calls to action) and add 2-3 lines to "What works".

## TikTok (owner's request, 24 Dec 2026)

- Account: tech.cky, Windsor `tiktok_organic`, id `_000nlRM7dwiR5650zO_-TD7d_7vVLlQZfXb`. The other TikTok account in Windsor is BlockyCky: never use it.
- One post a day at 20:21 Harare by its own task, after the Instagram post, with its own caption. GitHub raw links work (Day 14 went out on 24 Dec 2026). No post id comes back.
- Not through Metricool: its free monthly posts are used by the owner's drama series.
- TikTok has its own viewers: read its numbers separately and use its retention, together with Instagram's, for the next script.
- Set `is_ai_generated: true` on every post (Day 14 went out without it; Day 15 on have it).
- Lessons:
  - Day 14 at 21 h (one video, so a first clue only): 172 views, 7 likes, 1 new follower on TikTok while the same file had 0 reach on Instagram.
    Retention: 54% still watching at 3 s, 25% at 9 s, 15% at 10 s, 5% at the end. Bring the payoff forward and cut dead time in the first 3 s.
  - Day 15 at 24 h (two videos, still early): 160 views, 7 likes, about level with Day 14 (172 at 21 h; 243 at 45 h). Two different hooks
    lose viewers the same way: 52-56% left at 3 s, 6-7% watch to the end. Day 15 fell faster in the middle (25% left at 7 s, Day 14 35%).
    Next test: a new turn or the payoff by 5-7 s.
  - Day 16 at 24 h (three videos, small numbers): fewest views (149; Day 15 had 160 at 24 h) but the best quality so far: 7.4 s average watch,
    9.1% watched to the end (Days 14-15: 6-7%), 10 likes, 2 new followers. The wish/mystery story holds people who stay, so keep that lane.
    The start is unchanged: 53-56% left at 3 s on all three videos, so the first 3 s is the thing to fix next.
  - Day 17 at 24 h (four videos, small numbers): lowest on views (123 vs 149-160 at 24 h), likes (4) and full watches (3.7% vs 5.9-9.1%).
    It is also the longest (21.9 s) and a sequel. It held best at 1 s (89%) but the same 53% at 3 s, then only 29% at 5 s (others 37-40%).
    Instagram liked the same reel (best skip rate so far), so the two audiences differ. For TikTok, try 15-18 s and a story that needs no earlier episode.

## Research scope: worldwide

The owner's rule: research the whole world's top accounts in the niche (AI, Claude, AI tools,
3D characters, faceless reels), not only Zimbabwean or African ones. Learn from the biggest
accounts in any country; keep Zimbabwe only as the show's setting.

Watchlist (global AI/AI-tips reel accounts to check; add new ones you find):
noevarner.ai, tenfoldmarc, explainedbyruturaj, rigandcode, handlytech, mavgpt, godofprompt,
yourchatgptguide, mattfarmerai, kallaway, sabrina_ramonov, nick_saraev, aitrendz.xyz,
theaisavvy, mpaige13, aaronparnas1 (US news/tech, 4.7M-view AI shock hook 8 Dec 2026),
cookingwhatever1 (daily money-goal series), athenalaylaa (daily December series),
ai.georg, louis_rlee, deanbuildsai, thesurajverse, erika.prompts (AI-tip reels in Ignix's US trending list, week of 7 Dec 2026;
home countries not stated), ai.cinema021 (TikTok, anonymous; "Fruit Love Island" AI microdrama, 300M+ views, Mar 2026).
xmliisu (X, country not stated; Seedance AI-animated story shorts, 3.6M views 18 Nov 2026),
wilderreedmusic / "Bjorn Bonebreaker" (AI music persona, ~0.5M TikTok followers, Viking father-son songs, Dec 2026).
ai.with.hemant (Claude-to-Instagram workflow reel, 3M views on 17.8K followers, week of 14 Dec 2026), youhadmeatllm (Claude Code prompt reel, 2.2M on 26.7K),
oddlumeai (10 s animated POV reels, 15M on 11.3K followers, week of 14 Dec 2026); countries not stated.
masti_kids_tv (3D cartoon bee dance reel, 2.4M on 18.9K followers, 0:10, week of 14 Dec 2026; country not stated).
pedrambuilds ("Claude can run your YouTube channel" reel, 1.4M on 15.4K, 1:02, Ignix 16 Dec 2026), maverickgpt (TikTok, 637K followers,
"Claude doubled my Wi-Fi speed" 34x usual), custom_adventurist (Instagram, 290K), jaestech (TikTok, 212K), marcinteodoru (Instagram, 57K)
(tech/AI result-first and meme hooks, tryvolume.app 16 Dec 2026); countries not stated.
mymaplemimi (3D AI-animated dance reel, 26.4M on 34.9K, 0:30, CTA 'Tag your dancing buddy'), mannygnotes (34.7M on 48.2K, 0:26),
shiivi_arts0 ('Day 8/100 of scribble art', 9.8M on 19.7K), bir_obje (AI-generated decor, 6.1M on 58.7K), theecommguy (AI tips, 2.9M on 23.5K)
(Ignix, week of 14 Dec 2026); heydin.ai, cctemplatessz (TikTok AI-template accounts, TrendTemplate 17 Dec 2026); countries not stated.
gecko.aiart.studio (AI animal micro-drama, 105.3M on 265.3K, 0:24, Ignix 18 Dec 2026), corraldelao (TikTok, "Cochita Consentida" AI-promoted
song, 3.1M, listed under "Latin TikTok" by Chatfuel 15 Dec 2026), ricothebullyrescue ("Where did all your money go?" format); countries not stated unless noted.
ayla74250 (TikTok, AI "Don Moretti Mafia Boss Dance" remake 24.8M), xdwshfzqi0k (TikTok, AI "Goodbye 2026 Welcome 2027" 5.4M), ezyleotl5484 (TikTok, AI
"Theater Going Insane" 935.2K), moorr087 (TikTok, AI "Pimpwalk Entrance" 907.4K) (TrendTemplate, checked 19 Dec 2026; countries not stated).
finding.jules ("haven't done much this year" recap, 480K first week, NapoleonCat Dec 2026), just_avirtualhuman (TikTok virtual human, top AI
"Goodbye 2026 Welcome 2027" 10.8M), cadyebs (TikTok, Doomsday meme 1.9M), Matheus Borges / Agency Machine (Brazil, "Claude made me go viral" promo,
7 Dec 2026) (checked 21 Dec 2026; countries not stated unless noted).
fruit_love_island_ai (TikTok, AI Cinema's AI microdrama, Season 2 vegetables), Sujal Jaiswar (Bengaluru, India; AI-assisted "Sajan Sajan" Desi Batman,
one of India's top 2026 Instagram trends), itsbaba83.official (TikTok "Unicorn toothpaste glow" 9.5M), charlidamelio (US; Doomsday meme 2.4M)
(checked 22 Dec 2026).
reqdeca (TikTok, AI cartoon-onto-dancer "Wassup" edit, 4.8M in a week, Dec 2026), tmcandrewsphotography ("Things we're leaving in 2026" 1.2M),
sea_atlas ("If you don't fail" 315K), juliesufi (Instagram story-tease hook 2.0M, 21-22 Dec) (checked 23 Dec 2026; countries not stated).
accountant_she (TikTok, 45K, "day 9 of 30" value series 120x), techbyrena (TikTok, 16K, Claude Code hook 50x), theschoolofhardknockz (Instagram,
question hook 4.46M on 22 Dec), carterpcs (TikTok, Tech/AI 1.55M on 21 Dec), dawn_flaherty (TikTok, ~858K, "turn 1 photo into a viral TikTok" 359x)
(checked 24 Dec 2026; countries not stated).
igr_media (Instagram, Tech/AI, "AI agent was given one job..." story hook 7.7M, 21 Dec), ledblocks (TikTok, Roblox story skit "everything costs a dance"
11M, US feed 21 Dec), antdacat (TikTok, top "Gojo Hollow Purple" example 15.7M), prime.brains (Instagram, 271K, "This is the power of branding" 140x)
(checked 25 Dec 2026; countries not stated).
silkwaylex (Instagram, AI-labelled "2027: a new me!!" split-line pet reel, 37.3M plays per a template seller, 16 Dec), will.ai.m (TikTok, 13K,
"Claude just launched widgets" photo post 276x), huawei (TikTok brand account, China-based company; year-recap story tease 8.9M, 23 Dec), reneelouisetech
(TikTok, 16K, 192x), drtechcto ("call out the group at risk" 27x), itricksmark (hidden-feature 42x), theaiimpact (43x) (checked 26 Dec 2026; countries not
stated unless noted).
miaveil.ai (Instagram, 20K, AI story short 11M), stefanviralaiacademy (133K, 19.8M), afterpromptt (157K, 17.1M), motionmonck (15.1K, anime-style AI short
~48M), maren.frames (77.5K, "Comment MUSE"), karam.mahaan (prompt-test reel, "Comment LAGOON"), tat_suharu (Japanese-language captions, so likely Japan),
lenzai.app (animated slapstick shorts), trinitysuchan, melsellsfl, chocholvte (TikTok year-end formats) (checked 27 Dec 2026; countries not stated unless noted).
making.w.malte (Instagram, 12K, AI skit-to-tutorial 1.8M, caption tags NYC), benito.builds (2.3K, 3D skit-to-tutorial 441.8K), heypauline.mp4 (609 followers,
209K, tags LA), theprofessorsinclair (1.2K, 317.5K, tags Miami) (all four tagged #higgsfieldpartner, i.e. paid tool partners), autoaeonline (Instagram, 6.3K, animated
'Working in 2026 be like...' AI office skit 663K), imdrewrodriguez (6.4K, low-poly 3D character + AI assistant skit 250.7K), continuousmorning (TikTok, 7.9K,
'Working in 2026' AI office skit 208.8K), mayorskii (TikTok, 45.3K, Blender 3D anti-doom AI monologue 174.4K), jukesanimations10 (TikTok, 21.4K, 3D ChatGPT
story 63.9K), larpniverse (TikTok, 'Huss Huss Huss' sound, 36M+ in six days per Kapwing citing Know Your Meme) (vidIQ outliers 18-25 Dec, checked
28 Dec 2026; US only implied by caption city tags, other countries not stated).
bloxyy.boy, arcfunny69, sillystown, aishrillll, yui_haein, giitchverse, robozam2, pockettales51 (animated in-this-town / in-this-world
rule stories, outliers 21-27 Dec, checked 29 Dec 2026; countries not stated).
camel_story_time, onechoiceawayy, dayzero.story (Instagram), treasiktaj8, 2dguy1, capybara6413 (TikTok) (animated what-if/rule stories,
make-run check 29 Dec 2026; countries not stated).
turkishsupply, zerosecond.tv, hisytstory (Instagram), fruitcriestoo, stickdaddy.me, oscfilmsx (TikTok) (animated tech/what-if stories, make-run check
30 Dec 2026; countries not stated).
alibistoriess, klotzo.tv, d.crimsonclips, bandito.sw, nurbolatgorikii, ga_0164, plotsideup, corda.app (Instagram), gamingstories83, gurujaeo4iy,
townwithatwist, oddfordstories, toontales.media (TikTok) (animated rule/phone/robot stories, outliers 23-28 Dec, night scan 30 Dec 2026;
countries not stated).
allstoriesig, unhingedtheories, ada.msstories, survival_009, siri.cde, creativestorydiy_ (Instagram), rvg604582am, k_harvey_8b_2804,
profexplainsit, bonitacleve, 9y.joel.2008, katrinanei, subdefine.studios (TikTok) (animated what-if / in-this-town / device-world stories,
outliers 24-31 Dec, night scan 1 Jan 2027; countries not stated).

## What works (research, keep updating)

- 3D low-poly characters talking to an AI are a proven format: accounts with 24-42K followers
  and millions of monthly views, monetised by selling a guide or a studio kit.
- Trial Reels need 200+ followers on a Creator/Business account; they reach only non-followers,
  so judge them against each other to find hooks that win with strangers.
- Instagram's own advice: post trial reels and check Insights.
- Unverified conflict: SocialPilot (Sep 2026, citing SocialSamosa Jul 2025) says Trial Reels need
  1,000+ followers, not 200. If Windsor's post with trial_params fails, fall back to normal reels.
  (socialpilot.co/blog/instagram-reels-algorithm)
- Mosseri's named top ranking signals: watch time, likes per reach, sends per reach (Jan 2025).
  Saves were not on that list. Write for "send this to a friend" and finish-to-the-end.
  (keywordseverywhere.com/news/instagram-algorithm-updates, updated 9 Dec 2026)
- Growth = Reels that earn strangers' attention + DMs/comments that turn it into contacts.
- Hook types, global TikTok snapshot 11 Dec 2026 (Virlo, 1.48M TikToks, share reaching its virality bar):
  POV setup 33.4%, cliffhanger 33.4%, shock statement 32.6%, relatable 31.1%, question only 27%.
  Our hooks lean on questions; test "POV: your AI has 60 days to pay rent" and cliffhanger endings.
  Top AI post that week: @aaronparnas1 (US), 4.7M views, shock line about AI systems talking to each other.
  (virlo.ai/trending-on-tiktok-this-week; vendor data, unverified)
- Daily "goal" series are working now (28 Nov-5 Dec 2026): @cookingwhatever1 "Dinners That Pay My Rent"
  (numbered episodes) and @athenalaylaa's daily December series. Pattern: name the world, not just the
  episode, and put the finished result first. Our show is the same shape: open on the running money
  total ("$0.00 of $20") before any joke. (lightreel.ai/blogs/viral-ugc-trends; countries not stated)
- 3D characters + money is a live meme: "Money Longer alien" (3D alien dancing to a rap song, first seen
  2 Dec 2026, flagged "use with caution"). Take the pattern only (a 3D character flexing money it doesn't
  have), never the character or the copyrighted song. Top Instagram Reels sound new this week:
  "December Magic" by Peaceful Reveries (231 new videos). (trendhaus.ai/tiktok-trends/month/2026-12; virlo.ai)
- Keyword-comment CTAs are what small AI accounts ride to millions right now (Ignix US trending, week of 7 Dec 2026):
  @ai.georg 18M views on 11.6K followers (0:20, "Comment 'Tokyo' and I'll DM you the prompt"), @louis_rlee 7.1M
  (0:59, "Comment CODES"), @thesurajverse 6.3M (0:52, "Comment PROMPT"), @deanbuildsai 3.2M (0:20, "Comment DRAFT").
  All give away one concrete prompt or tool. Pattern for us: put one real prompt in the episode and end with
  "Comment PROMPT"; we can't send DMs (Windsor), so reply to each such comment with the prompt instead.
  (ignix.social/trends/instagram; vendor data, US trending list, creators' countries not stated)
- Episodic animated cliffhanger stories with comment voting are trending (7 Dec 2026): made-up animated zombie-outbreak
  "survival" parts where each part "ends just as something goes wrong" and viewers vote in comments on what happens.
  AI microdrama "Fruit Love Island" (TikTok, Mar 2026, 300M+ views) also let the audience vote, but drew "AI slop"
  backlash and stopped after two weeks. Pattern for us: end on a cliffhanger and let comments pick tomorrow's hustle,
  then credit the voter on screen; keep each episode honest and useful so it isn't slop. Cliffhanger and POV hooks
  still tie for the top hit rate (33.4%, Virlo 11 Dec). (yahoo.com/entertainment, Chris Pugh, 7 Dec 2026;
  en.wikipedia.org/wiki/Fruit_Love_Island; virlo.ai/trending-on-tiktok-this-week)
- Instagram AI-label rule (from 2 Dec 2026): unlabeled realistic AI photos, video or voice-overs can't be recommended to
  new people until labeled; cartoons, animation and clearly stylized images are exempt. Our 3D style is probably exempt
  but our AI voices may count as realistic AI voice-overs, so keep `is_ai_generated: true` on every post. Instagram is
  also building a "Series" feature to group Reels into episodes (not launched): when it appears, put Day 1-60 in it.
  (blog.chatplace.io/en/instagram-update-what-changed, 10 Dec 2026; socialbee.com/blog/instagram-updates-news-features, 7 Dec 2026)

- Originality rule (30 Apr 2026): Instagram stopped recommending photos and carousels from aggregator accounts (most posts in a
  rolling 30 days are reposts). Original uploads, how-tos and visual stories are favoured. We make everything ourselves, so keep
  it that way; never repost clips, even our own reels re-cut, as the bulk of a month. (socialmediatoday.com/news/instagram-expands-originality-reach-penalties/819016)
- Weekly scan 13 Dec 2026: no new Reels-ranking change since the 2 Dec AI-label rule; named signals are still watch time, likes per
  reach and sends per reach. A 2026 guide (unsourced) says 40%+ of Reels are watched muted and the first 1-2 s decide retention:
  keep burned-in captions on every line and a face in motion at frame 1. (keywordseverywhere.com/news/instagram-algorithm-updates, updated 9 Dec 2026;
  dev.to/fermainpariz/instagram-reels-strategy-2026-what-actually-works-data-backed-guide-11hn)
- "Wrapped" season is live (Later, 11 Dec 2026): "Forget Spotify Wrapped... the group chat is all about ChatGPT Wrapped" (audio:
  "God's Plan x Love Me - arti.djs"). Year-end recap is a ready-made frame strangers already understand. Pattern for us: "Byte's
  2026 Wrapped" built only from our real numbers (days posted, total views, likes, $0.00 earned); the honest flop totals are the joke.
  Use it before ~20 Dec while the trend is hot. (later.com/blog/instagram-reels-trends; US-based blog, creators' countries not stated)
- Story beats beat slop (TechCrunch, 13 Dec 2026; revid.ai, figures as of 23 Nov 2026): AI "Viking slop" songs and AI POV history
  reels pull millions (one POV video 3M+ TikTok views; Bjorn Bonebreaker persona ~0.5M TikTok followers) but are now mocked as
  slop and called "misinformation masquerading as educational content". Meanwhile @xmliisu's 100 s AI-animated toddler-and-dragon
  short hit 3.6M views on X with a simple emotional arc. Pattern: a tiny real story with a want, an obstacle and a payoff in every
  episode; never pass off invented facts as education. (techcrunch.com/2026/12/13/theres-more-to-the-ai-viking-slop-thats-circulating-the-internet;
  revid.ai/ai-animation-better-than-disney; countries not stated)
- December TikTok formats (Virlo tracker, updated 13 Dec 2026, worldwide TikTok, vendor data): "Elf on the Shelf proof" (caught-it-moving
  prank proof) examples at 21.4M, 19.8M and 10.7M views; "Steering wheel AI transition" (real shot cut to a stylized AI version) is new
  this week; "Avril Lavigne slow-mo" rising +103%. Pattern for us: a "caught on camera" proof episode (Tino's phone "catches" Byte doing
  something overnight), and a real-to-3D transition opener; never copy the songs, use original audio. (virlo.ai/trends)

- Claude itself is a winning reel topic this week (Ignix, Instagram US trending, week of 14 Dec 2026): @ai.with.hemant 3M views on
  17.8K followers (1:06, "Connect Claude to Instagram and Plan a Week of Reels", CTA "link in bio"); @youhadmeatllm 2.2M on 26.7K
  (1:00, a Claude Code prompt, CTA prompt "on the page linked in my bio"); @thesurajverse again with "comment PROMPT". Our show IS
  Claude running an Instagram account, so say "Claude" in the hook and show one real step of how it runs tech.cky (the honest
  version, with our real numbers). Note these winners run ~60 s, 2-3x our length. (ignix.social/trends/instagram; countries not stated)
- Short recurring animated characters keep winning with strangers: @oddlumeai 15M views on 11.3K followers, 0:10, hook "POV: Your
  hamster hears the beat and goes WILD!" (Ignix, week of 14 Dec 2026). Case study (AI artist Oksana Bondarieva, Los Angeles; aijourn,
  15 Sep 2026): ~15 s 3D episodes of one recurring dog in everyday situations, 4.4M views in 90 days, 97.2% from non-followers,
  ep1 1.08M views and 1,155 follows, AI label on every post. Pattern: one recognisable everyday situation per episode, 10-15 s,
  same characters; test a 10-12 s cut against our 21-24 s. (ignix.social/trends/instagram; aijourn.com/one-person-one-studio-what-4-4-million-views-reveal-about-ai-native-animation)
- Sounds and formats, 14 Dec 2026: No. 1 Instagram Reels audio is "VOGUE" (Don Toliver feat. Tame Impala & FKA Twigs, 129 new Reels
  in 7 days), then "December Magic" (97). Windsor can't attach Instagram library audio, so we keep original audio; the owner could
  add a trending sound in-app only if they post by hand. Fastest-growing TikTok format: "Panem today, Panem tomorrow" lip-sync
  (+7425% creators week on week, examples 8.1M/3M; Virlo, 14 Dec), whose advice is "copy the Christmas trend, not the idea".
  AI-show makers (Fruit Love Island's own blog, self-reported 300M+ views) say AI series work best when they "commit to a format"
  (dating show, news broadcast): consider framing Byte's numbers as a mock "nightly news" or "game show" segment. (virlo.ai/data/trending-songs-on-instagram;
  virlo.ai/trends; fruitloveisland.ai/blog/ai-shows-tiktok-2026)
- Night scan 16 Dec 2026 (00:36 Harare): "AI runs my Instagram" is now the biggest AI reel topic. @thesurajverse's reel grew to
  7.6M views on 41.7K followers (0:52, hook "What if AI could manage your Instagram content for an entire week?", CTA comment PROMPT);
  @ai.with.hemant 3M and @youhadmeatllm 2.2M are both Claude reels. A 0:10 3D cartoon bee (@masti_kids_tv) got 2.4M on 18.9K. Our
  premise is that exact hook, told honestly: lead with "Claude runs this account" plus the real number, one real step shown.
  (ignix.social/trends/instagram, updated 15 Dec 2026; vendor data, countries not stated)
- Series that binge win more now: Meta's Q3 update says Reels recommendations "now considers sequences of videos" with finer
  watch-time signals (+4% Reels time) (brandnation.co.uk/the-social-media-updates-to-know-in-december-2026, 8 Dec 2026). Daily
  countdown series are hitting: Virlo headline "TikTok Advent Calendar Series: A Diet Coke Countdown's Day 2 Hit 1.3M" (13 Dec 2026;
  article not readable, headline only, unverified). Pattern: "Day N of 60" visible at frame 1, each episode ends on a hook for the next
  ("tomorrow Byte tries X"), and a recurring visual counter so a stranger who sees one wants the next.
- Audience mood: Merriam-Webster's 2026 word of the year is "agency" (AP via Fast Company, 14 Dec 2026), chosen for "fresh anxieties"
  about losing control to AI plus "a new resolve"; 2025's was "slop". Editor: "We value human writing ... more than artificial
  writing." Pattern for us: Tino stays the one who decides, Byte does the work and gets checked by real numbers; frame episodes as
  "a human keeping control of an AI", never as AI replacing people, and keep every episode useful so it never reads as slop.
  (fastcompany.com/91657680/merriam-webster-announces-2026-word-year-snapshot-of-fresh-anxieties)

- Night scan 17 Dec 2026 (00:36 Harare), 1/3: "Claude runs my X" keeps spreading to new platforms. @pedrambuilds 1.4M views on 15.4K
  followers (1:02, hook "Claude can run your YouTube channel for you now. Setup takes thirty seconds.", no CTA, caption walks the real
  setup). Third Claude-runs-an-account reel in the top list in a week (after @thesurajverse 7.6M, @ai.with.hemant 3M). Pattern: our
  sequel/"Claude ran my Instagram" line is the right lane; say the time cost ("setup took X") and show one real step, no fake ease.
  (ignix.social/trends/instagram, updated 16 Dec 2026; vendor data, country not stated)
- Night scan 17 Dec, 2/3: tech/AI formats beating their creators' usual reach by 2x+ this week (tryvolume.app/working/tech-and-ai,
  measured 16 Dec 2026, 283 posts by 129 accounts, TikTok + Instagram, vendor data): "show the finished result in second one" (typically
  15x; e.g. @maverickgpt, TikTok, 637K: "Claude doubled my Wi-Fi speed", 34x), "explain hard tech through something familiar" (22x),
  "name the exact daily annoyance first" (13x), "scary AI update, then a quick fix" (12x). Pattern for us: frame 1 = the payoff or the
  annoyance (e.g. the $0.00 counter or a kiosk owner's messy price list), then the explanation; explain Byte's work through everyday
  Harare things (kiosk, kombi, bread). (countries not stated)
- Night scan 17 Dec, 3/3: platform notes. No confirmed Instagram ranking change 10-17 Dec (keywordseverywhere.com, updated 9 Dec).
  Meta Q3: "nearly 45% of recommended Reels" are under a day old, so post daily and on time; a missed day costs more than a weak one.
  Metricool (entries undated): Trial Reels now have a cap per 30 days, so spend them only on hook A/B tests once eligible; "Series" is
  still a limited test. Fresh TikTok formats (Virlo, updated 16 Dec 2026, worldwide): "Doomsday movie interview meme" (new, 231 creators,
  examples 6.9M) and "Theater going insane Gemini AI" (new, 83 creators, no view data yet): an AI-reaction meme is forming; check it
  next scan before using, original audio only. (keywordseverywhere.com/news/instagram-algorithm-updates; metricool.com/instagram-news; virlo.ai/trends)

- Night scan 18 Dec 2026 (00:36 Harare), 1/3: no Claude/ChatGPT reel made Ignix's top 30 this week (after three last week); the AI-adjacent
  winners were short animated characters. @mymaplemimi 26.4M views on 34.9K followers (0:30, tagged "AI animated video, 3D animation, cute
  cartoon characters", CTA "Tag your dancing buddy"); @oddlumeai still climbing (15.5M on 11.6K, 0:10, POV hamster); @shiivi_arts0 9.8M on
  19.7K with a numbered challenge, "Day 8/100 of scribble art". Pattern: the cute character carries the reach, the topic doesn't; a "tag
  someone who..." line asks for a send/tag (a ranking signal) instead of a comment, which has drawn 0 replies in 4 tries for us.
  (ignix.social/trends/instagram, updated 17 Dec 2026; vendor data, countries not stated)
- Night scan 18 Dec, 2/3: year-end AI templates lead TikTok's AI posts (TrendTemplate, checked 17 Dec 2026, worldwide): "Goodbye 2026 Welcome
  2027" is the biggest AI trend (top AI version 6.2M, @cctemplatessz; 82% of its posts are AI versions; "you set 2026 on fire and walk into
  2027"); "Theater Going Insane" AI audience-reaction format is peaking (top 819.6K). Caution from our own data: Day 4's Wrapped/trend-tag
  frame got 14 reach vs ~105 norm, so use the "leaving 2026" idea only as a story beat with normal tags, never the trend tag or template
  audio. (trendtemplate.com/tiktok-ai-trends; virlo.ai/trends, updated 17 Dec 2026)
- Night scan 18 Dec, 3/3: formats 2x+ over creators' usual views (tryvolume.app/working, measured 17 Dec 2026, 14,203 posts, TikTok +
  Instagram): "wordless hack demo, payoff named in hook" (typically 38x), "countdown that saves the best for last" (Money niche, 25x),
  "coin a named concept for your take" (10x). Platform: still no Instagram ranking change dated after the 2 Dec AI-label rule (keywordseverywhere,
  chatplace, socialbee checked 18 Dec); Meta says Reels now rank as sequences (21 Oct 2026). Pattern for us: a top-3 countdown of Byte's real
  lessons with the best last, a named concept ("the $20 test"), and keep "Day N of 60" at frame 1 for sequence binging.

- Night scan 19 Dec 2026 (00:36 Harare), 1/3: the biggest reel on Ignix's weekly list is an AI-made animal micro-drama. @gecko.aiart.studio
  105.3M views on 265.3K followers (0:24, hook = the character's own outraged line in caps: "WHY IS HE ACTING LIKE I'M TAKING HIS WHOLE PAW
  OFF?!", AI-labelled, no CTA); @mymaplemimi still 26.4M (3D cartoon). Again no Claude/ChatGPT reel in the top 15. Pattern: a small character
  wildly overreacting to a tiny everyday thing, with that line as the hook text; for us Byte's outraged one-liner over a tiny real number
  ("WHY DID 14 PEOPLE SCROLL PAST MY BEST WORK?!"). Ours only, never the puppy. (ignix.social/trends/instagram, updated 18 Dec 2026; country not stated)
- Night scan 19 Dec, 2/3: money-reveal and "busy hustler" Reels formats this week (Chatfuel, week of 8-14 Dec, updated 15 Dec 2026): "Where
  did all your money go?" (a bank card taps one item per chime; @ricothebullyrescue 45K likes), "Like I don't have a business to run" (one long
  line of text over a walk; @pattyrodriguez 303K views), and the "2026 accomplishment cake" (@megg_allred 558K). India's Daily Jagran (18 Dec)
  reports a "New Year 2027" AI transition reel going viral (2026 numbers burst into 2027). Pattern for us: "Where did my AI's money go?" with
  Byte's card tapping nothing because the total is $0.00 (original chime audio, normal tags; Day 4's trend-tag lesson still applies).
  (chatfuel.com/blog/instagram-reels-trends; thedailyjagran.com, 18 Dec 2026; countries not stated except Jagran's Indian audience)
- Night scan 19 Dec, 3/3: platform + TikTok. Still no Instagram ranking change after the 2 Dec AI-label rule (keywordseverywhere, stored
  18 Dec); its entry quotes Instagram: "clearly stylized work, such as cartoons or animation, do not need a label" (creators.instagram.com, 2 Dec);
  we keep the label anyway for the AI voices. TikTok (Virlo, updated 17 Dec 2026, worldwide): "Eye trend acting challenge" up 210x (examples
  3.5M/3.2M), "Doomsday movie interview meme" now 562 creators, "Theater going insane Gemini AI" still no view data, so still skip it. Latin
  TikTok's No. 1 song worldwide, "Cochita Consentida", is promoted as AI-made (Tokchart 15 Dec via Chatfuel; @corraldelao 3.1M). Pattern:
  an "acting challenge" fits Byte's moods (normal/worried/doubt/smug/happy in 5 quick cuts). (virlo.ai/trends; keywordseverywhere.com/news/instagram-algorithm-updates)

- Night scan 20 Dec 2026 (00:36 Harare), 1/3: Instagram's top new Reels format is a villain POV. "POV: you're the villain but..." (lip-sync to a
  villain monologue, "Living in the Dark (Evil Larry Version)") is Peaking on Reels, top examples 3M, 796.8K, 561.9K views. Next in line from
  TikTok, not yet on Reels: "Eye trend acting challenge" (210 creators, new, examples 3.7M/3.4M/3M) and "Doomsday movie interview meme" (634).
  Pattern for us: a POV hook with Byte as the smug "villain" of Tino's room ("POV: you're the AI and your human wants a day off"), spoken in
  our own original lines and audio, never the monologue; the acting challenge still fits Byte's 5 moods and we'd be early on Reels.
  (virlo.ai/instagram-trends and virlo.ai/trends, both updated 19 Dec 2026; vendor data, countries not stated)
- Night scan 20 Dec, 2/3: fresh real Claude news to hang an episode on (AI Weekly, 17-18 Dec 2026): Anthropic opened Claude "Quick Write" (desktop)
  and "Live Translation" (iPhone/Android, paid plans) betas and grew voice dictation from 23 to 60 languages; Anthropic's Jack Clark says 2027
  will "feel like 10 times this year" (Fortune). Earlier scans: "scary AI update, then a quick fix" runs ~12x usual reach. Pattern: "Claude got
  a new trick this week" + Byte trying it on one real Tino task, honest result shown; check whether Shona is among the 60 languages before
  saying so. (aiweekly.co/ai-news-today/edition/2026-12-18; Anthropic product news via AI Weekly, not read first-hand)
- Night scan 20 Dec, 3/3: year-end and nightly formats lead; AI remakes of them win TikTok. Later (18 Dec) adds "Yearly recap" (year as a scrapbook)
  and "If you don't fail..."; SocialPilot (14 Dec) lists "December Really Said..." at 1.8M Reels ("December really said, let's see how much you can
  handle") and nightly "Elf on the Shelf" ideas (133K Reels, one a night to Christmas Eve). TikTok AI remakes (TrendTemplate, 19 Dec): "Don Moretti
  Mafia Boss Dance" top AI version 24.8M, "Goodbye 2026 Welcome 2027" 5.4M, "Theater Going Insane" now has data (top 935.2K, Rising). Pattern:
  "December really said: Day N, $0.00" as a spoken line over our own scene (no trend tag or audio; Day 4/8 tag lesson), and a "Goodbye 2026"
  beat in the last episode of the year. Still no Instagram ranking change after 2 Dec (keywordseverywhere, updated 9 Dec; only a 3 Dec US teen
  feed option). (later.com/blog/instagram-reels-trends; socialpilot.co/blog/instagram-reels-trends; trendtemplate.com/tiktok-ai-trends)

- Weekly scan 20 Dec 2026 (Sunday daily run): still no Reels-ranking change after 2 Dec (keywordseverywhere, updated 19 Dec). Mosseri on Threads
  (18 Dec): Instagram has no secret banned-word list and "link in bio" does not limit reach; the tracker adds "the AI label itself does not limit
  reach", so keep `is_ai_generated: true` with no cost. Other Dec news is not ranking: Instagram for TV in more countries (8 Dec), teen
  chronological-feed option (16 Dec). (keywordseverywhere.com/news/instagram-algorithm-updates; primary Threads posts not opened)
- Reels formats with numbers (anijam.ai, vendor page, modified 3 Dec 2026, examples undated): "POV: [ordinary thing] in 2026" 16M+, a "Smile More
  or Card Declined" skit ~50M, alarm-clock meltdown clips 1M+ for micro-creators; AI story series named as a format. Pattern: our "Where did my AI's
  money go?" card-declined beat and the villain-POV idea both fit; an overreaction to a tiny everyday thing keeps showing up as the common thread.
  (anijam.ai/blog/instagram-reels-trends; blog.mean.ceo/instagram-reels-trends-december-2026 lists only audio/meme trends, no numbers)

- Night scan 21 Dec 2026 (00:36 Harare), 1/3: year-recap Reels that admit little happened are working. NapoleonCat's December trend "I feel like I
  haven't done much this year" (one clip per month, "a random day in January"..., 12-20 s; @finding.jules 480K views in its first week; the
  Harry Styles audio passed 150K Reels); NewEngen (updated 18 Dec) adds "Vision Board vs. Reality" (goal next to what happened, often original
  audio). Pattern for us, follow-first: "I feel like my AI hasn't done much in 11 days" with one ~1.5 s cut per day showing that day's real reach,
  ending on the true total ($0.00, 1 follower) and the goal ($20) beside it. Our own audio and lines; no trend tag (Day 4/8 lesson). A recap gives
  new viewers the whole story in one reel, which is the missing follow reason. (napoleoncat.com/blog/instagram-reels-trends, 1 Dec 2026;
  newengen.com/insights/instagram-trends, 18 Dec 2026; countries not stated)
- Night scan 21 Dec, 2/3: "Claude made me go viral" is now a sales hook. A Brazilian 60 s promo (Matheus Borges, 7 Dec 2026) opens "Claude made me
  go viral in one week" and sells a paid Claude agent setup ("Agency Machine", ~US$68/yr); a reviewer found 225 likes and 44 comments on it, no view
  proof. NewEngen also lists "A Study I Just Made Up" ("People who ___ are ___ according to a study I just made up", no set sound). Pattern: we are the
  honest counter-programme. Hook idea: "Everyone says Claude made them go viral. Here are mine: 1 follower." And Byte's made-up-study joke, said
  plainly as made up ("People who let their AI do all the work have 1 follower, according to a study I just made up: us"). Never name or mock the
  creator. (digitalzoomstudio.net/2026/12/agency-machine-..., 11 Dec 2026, Brazil; newengen.com/insights/instagram-trends)
- Night scan 21 Dec, 3/3: new global signals, 14-20 Dec. Instagram's newest trend on Virlo is "Define aura" (on-screen "Define aura:", Indian film
  song "Baadshah O Baadshah", top Reel 432.3K; 32 creators this week); top Reels sounds of the week mix Christmas songs with Indian/Punjabi tracks
  ("Tuu", "Dilruba Dilnasheen") and "Avengers: Doomsday Theme". TikTok: "Doomsday movie interview meme" up to 612-649 creators (@cadyebs 1.9M,
  @charlidamelio 1.4M); newest AI remake "Ethan Blackwood" top AI version 26.1M (@ayla74250, first seen 17 Dec). Platform: still no ranking change
  (keywordseverywhere, updated 19 Dec). Pattern: "Define aura:" is a text-card format that needs no audio: "Define aura: an AI with 1 follower
  acting like it runs Silicon Valley" over smug Byte. Use our own sound, no trend tag. (virlo.ai/instagram-trends and virlo.ai/trends, updated
  20 Dec 2026; trendtemplate.com/tiktok-ai-trends, checked 20 Dec 2026; vendor data; India only implied by the songs)

- Night scan 22 Dec 2026 (00:36 Harare), 1/3: the top hook type changed. Virlo's worldwide TikTok snapshot of 20 Dec (2,039,735 TikToks) puts
  "Curiosity / mystery" first at 43.5% hitting its virality bar, then "Trend reference" 41.9% and "Cliffhanger" 40.4% (11 Dec: POV and cliffhanger
  tied at 33.4%). Top new Instagram sound this week: "Hot Cocoa Swing" (Peaceful Reveries, 78 new Reels, tied with Wham!'s "Last Christmas").
  Pattern for us: open on an unanswered question the scene answers at the end ("Byte found out why 14 people scrolled past. It's not the hook."),
  keep the cliffhanger close for tomorrow; Byte's outraged face stays at frame 1 (Day 9 lesson). (virlo.ai/trending-on-tiktok-this-week, updated
  21 Dec 2026; vendor data, countries not stated)
- Night scan 22 Dec, 2/3: Christmas money lines are the timely frame (Later, 18 Dec 2026): "All I want for Christmas is..." lip-sync that cuts to
  "money, money, money" ("We all want money this year", original audio) and "If you don't fail..." (montage of a goal still in progress, original
  audio); SocialPilot (14 Dec) still has "December Really Said..." at 1.8M Reels and "ChatGPT Wrapped" at 98K. Pattern for us, for the 24/25 Dec
  episode: Byte says "All I want for Christmas is... $20" over our own scene with the real total ($0.00) on screen, spoken in our own audio, no
  trend tag (Day 4/8 lesson); "If you don't fail" suits an honest progress beat. (later.com/blog/instagram-reels-trends; socialpilot.co/blog/instagram-reels-trends;
  US-based blogs, creators' countries not stated)
- Night scan 22 Dec, 3/3: AI-animation templates are rising on TikTok, and local remixes of global icons won India's year. Virlo (updated 21 Dec,
  worldwide): "Doomsday movie interview meme" 734 creators (+24,367% week on week; @charlidamelio, US, 2.4M; @cadyebs 2.3M); new "Lalala Pipipi
  animation" (CapCut template that animates "a single photo of a person or character", 83 creators); "Theater going insane Gemini AI" 117 creators
  (+11,600%), still no example views. BuzzInContent's India 2026 list (11 Dec) includes "Sajan Sajan" Desi Batman (Bengaluru creator Sujal Jaiswar,
  AI-assisted: a global character dropped into Indian settings) and says 89% of Indian micro-drama viewers found them through social feeds
  (Meta-Ormax, Mar 2026). Platform: still no Instagram ranking change (keywordseverywhere, updated 19 Dec). Pattern for us: our Harare setting is
  the hook, not a backdrop: drop a global AI moment into a Harare everyday scene (Byte vs ZESA load-shedding, a kombi queue), original characters
  only, never a borrowed one. (virlo.ai/trends; buzzincontent.com/insight/punch-to-spotify-wrapped-up-10-instagram-trends-that-kept-india-scrolling-in-2026-12898134)

- Night scan 23 Dec 2026 (00:36 Harare), 1/3: curiosity still leads and "controversy" jumped. Virlo's worldwide TikTok snapshot for the week of
  21 Dec (2,161,875 TikToks): Curiosity/mystery 45.4% hit its virality bar (median 66K views), Trend reference 43.8%, Cliffhanger 42.2%, Controversy
  40.7% (up from 30.2%), POV 40.3%; plain Question is last at 30.4% and "Bold claim" only 23.6%. Top new posts were story teases (e.g. @juliesufi,
  Instagram, 2.0M: "The party is December 18th."); Virlo also notes a 12 s Reel at 3.5M (15 Dec). Pattern for us: hooks as a mild honest
  disagreement or an unanswered mystery ("Everyone says post more. Byte posted 12 reels. Reach went DOWN."), never a question-only or bold-money
  hook. (virlo.ai/trending-on-tiktok-this-week, updated 22 Dec 2026; vendor data, AI/animated posts excluded, countries not stated)
- Night scan 23 Dec, 2/3: year-end list formats for the last episodes of 2026 (Chatfuel, updated 22 Dec 2026): "Things we're leaving in 2026" (title,
  then 3-5 one-cut items, the LAST item is the joke; @tmcandrewsphotography 1.2M views, no fixed sound) and "If you don't fail, you're not even
  trying" (words 2-4 at a time over work-in-progress, cut to the result and hold 2 s; @sea_atlas 315K, original audio on ~11,000 Reels). On Reels,
  "Word ladder challenge" is peaking (one letter changed at a time on a whiteboard to reach a target word; examples 2.5M/1.1M/970K, Virlo 22 Dec).
  Pattern for us: "Things Byte is leaving in 2026" (real flops: #wrapped, the 9.8 s cut, comment CTAs with 0 replies; last item "...not leaving: the
  $20 goal"), spoken in our own audio, no trend tag (Day 4/8 lesson). A Byte word ladder ("POST" -> "PAID") is a cheap, original puzzle that invites
  answers. (chatfuel.com/blog/instagram-reels-trends; virlo.ai/instagram-trends, updated 22 Dec 2026; countries not stated)
- Night scan 23 Dec, 3/3: cartoon-onto-real-footage AI edits are the AI meme of the week. "Jimmy Neutron 'Wassup' dance": AI swaps cartoon characters
  onto dancers in real clips; @reqdeca's original (7 Dec) passed 4.8M views in a week, @real5starrjxrdan 850K, @5ivstar2 702K, and Instagram copies
  (@bensmp_ 320K likes in 2 days) (meme.com, 17 Dec 2026). The characters and song are someone else's, so pattern only: put OUR 3D Byte into a real
  Harare street/kiosk shot (owner-filmed, no people identifiable without consent) for a "Byte leaves the room" episode. Platform: no new Instagram
  ranking change found dated after 2 Dec (Metricool updated 18 Dec lists only product news: Edits cloud storage, Instagram TV in more countries).
  (meme.com/memes/jimmy-neutron-wassup-dance; metricool.com/instagram-news; countries not stated)

- Night scan 24 Dec 2026 (00:36 Harare), 1/3: day-count series work when each day promises a useful answer to the viewer, not news about the
  creator. Volume (17 and 23 Dec 2026): @accountant_she (TikTok, 45K) "day 9 of 30 answering the questions that your accountant won't" at 120x her
  usual views; @techbyrena (TikTok, 16K) "i use claude code like they're gonna make AI illegal tomorrow" 50x; Volume's top Tech and AI format this
  week is "Show the finished result in second one". Day-count hooks are rare (0.6% of 7,292 standout hooks) but still hit 8.8x. Pattern for us: keep
  "Day N of 60" but make the day a promise to the viewer ("Day 14 of 60: the thing Claude does that your boss won't"), payoff shown at frame 1;
  this matches our Lessons (self-focused reels sank, stranger-relevant ones held). (tryvolume.app/working/business-and-marketing/2026-12-17;
  tryvolume.app/working/hooks, measured 23 Dec 2026; vendor data, multiples are vs each account's own usual views; countries not stated)
- Night scan 24 Dec, 2/3: countdowns and "send it to the other person" lines are the high-multiple formats this week. Volume (23 Dec, 41,490
  posts): "Countdown that saves the best for last" (money niche, 8 accounts, typically 28x) and "Speak to both sides so one shares to the other"
  (relationships, 9 accounts, 49x). Virlo (updated 23 Dec): top new posts were a question hook (@theschoolofhardknockz, Instagram Reel, 4.46M in a
  day: "How old were you when you became a millionaire?") and a Tech/AI question hook (@carterpcs, TikTok, 1.55M); "I got two boyfriends" lip-sync
  +440% in creator posts; Instagram's top new sound "Christmas Cheer" (Mandy Madison). Pattern for us: "3 free AI tricks, #1 is the one Byte used
  to make $0.00" counted down with the best last, and a two-sided line ("Send this to the friend who says AI will make them rich"), our own audio,
  no trend tag (Day 4/8 lesson). (tryvolume.app/working; virlo.ai/trending-on-tiktok-this-week; countries not stated)
- Night scan 24 Dec, 3/3: platform. No Instagram/Meta ranking announcement found dated after 2 Dec. Third-party only: Palverse (Kolkata, India, 9 Dec)
  reports "tighter AI label enforcement" in early Dec (no details from Instagram) and, citing one outlet, that Reels ranking now scores a run of Reels
  together and reads watch time in more detail, with ~45% of recommended Reels under a day old; Metricool (page dated 18 Dec, items undated) says
  unlabelled AI content can be pulled from recommendations and Trial Reels are now capped per 30 days. Pattern: keep `is_ai_generated: true` on
  every post; post daily at the same slot (fresh reels get the push); when Trial Reels unlock at 200 followers, budget them for hook A/B tests only.
  (palversemedia.com/journal/instagram-new-features-december-2026; metricool.com/instagram-news; secondary sources, treat as direction not fact)

- Night scan 25 Dec 2026 (00:36 Harare), 1/3: the "AI disobeys its one job" story hook is the top new Tech/AI reel of the week. Virlo (updated 24 Dec):
  @igr_media, Instagram, 7.7M views posted 21 Dec, opens "An AI agent was given one job... Instead, it started writing poetry." Worldwide TikTok hook
  snapshot (24 Dec, 2,304,598 TikToks): Curiosity/mystery 44.9% hit rate, Trend reference 43.1%, Cliffhanger 42.2%, Controversy 40.7%, Shock statement
  37.4%, plain Question still last at 30.4%. Pattern for us: this is Byte's natural premise. Open on Byte's face with a one-job setup and a twist the
  scene pays off ("Byte had ONE job: earn $20. Instead, he...") using a real thing Byte did; our own words, never the source's script.
  (virlo.ai/trending-on-tiktok-this-week, updated 24 Dec 2026; vendor data, AI-made animated posts excluded from its niche ranks; country not stated)
- Night scan 25 Dec, 2/3: rule-world character skits and single-photo character animation are the character formats of the week. Sosial's US TikTok
  feed (21 Dec) has a Roblox story skit, "everything costs a dance" (@ledblocks, 11M views, 2.3M likes, third-party counts); Virlo lists "Lalala Pipipi
  animation" (CapCut template that animates one photo of a character, 84 creators, Fresh) and ViralRemix (22 Dec) shows "Snowman Dance" +71% and "Can I
  Ride Dance (AI guys)" +36% rising while "Pixar Snow Globe" tiny-figures has peaked. The biggest Fresh format, "Gojo Hollow Purple" (204 creators,
  @antdacat 15.7M), is a borrowed anime character: never use it. Pattern for us: a strange house rule in Tino's room that drives the joke ("In Byte's
  room, everything costs a follower. We have 1."), original world, real numbers. (sosial.app/resources/top-tiktok-videos-us-week-of-december-21-2026;
  virlo.ai/trends, updated 24 Dec; viralremix.org/tiktok-trends/2026-12-22, a template seller listing only trends it sells; US feed for Sosial)
- Night scan 25 Dec, 3/3: platform. Still no Instagram ranking change: Meta's "ReelTalk" series (Australia, mid-Dec) explains recommendations and,
  per a 19 Dec write-up, "does not announce a universal algorithm change" (primary page not reachable this run). Standing signals stay watch time,
  shares and topic fit; since June 2026 original posts get priority and aggregator accounts lost Explore (thepeopleargue.com, Sep 2026). In business
  niches, Volume (21 Dec, 445 standout posts) finds "Coin a named concept for your take" at 7x and "Side-by-side bad vs good rewrites" at 4x usual views.
  Pattern: keep everything original; give Byte a named concept viewers can repeat (e.g. "the $0.00 rule") and show a bad vs good prompt side by side
  on the screen panel. (tuespecialistaweb.com/en/instagram-s-algorithm-in-december-2026-what-meta-just-explained, 19 Dec 2026;
  tryvolume.app/working/business-and-marketing/2026-12-21; secondary sources, treat as direction)

- Night scan 26 Dec 2026 (00:36 Harare), 1/3: "new year, same me" is the AI meme heading into 31 Dec. An AI-labelled Instagram reel by @silkwaylex
  (16 Dec, "2027: a new me!!"): a pet on a sofa split by a dashed "2026 | 2027" line crawls across at the countdown, then flops back in the same pose;
  37.3M plays and 1.58M likes by 19 Dec, cartoon versions from 17 Dec, 52.5K TikToks on #newyearsameme (figures from a template seller's page, not
  checked against Instagram). Pattern for us, for the 31 Dec / 1 Jan episode: a dashed "2026 | 2027" line across Tino's room; Byte crosses it at
  midnight with big plans, and the real counter on screen doesn't move ("$0.00 -> $0.00"). Our own scene and audio, no meme tag (Day 4/8 lesson).
  (makeviral.ai/templates/new-year-same-me-ai-trend, retrieved 25 Dec; vendor claims; creator country not stated)
- Night scan 26 Dec, 2/3: in Tech/AI, "just-launched AI feature, many examples" and "finished result in second one" are the winning formats, and the
  hottest launch is Claude's own. Volume (Tech and AI, measured 24 Dec, 244 posts/117 accounts): "Just-launched AI feature, many examples in one post"
  typically 38x (@will.ai.m, TikTok, 13K, "Claude just launched widgets..." at 276x), "Show the finished result in second one" 18x (@maverickgpt 34x,
  @custom_adventurist 49x), "Call out the exact group at risk" 10x. Anthropic shipped Claude-built home-screen widgets around 15 Dec (Pro/Max/Ultra;
  Android 12+, iOS/iPadOS 26.4) (AI Insider, 16 Dec). Pattern for us: open on the finished widget on Tino's phone showing the real "$0.00 of $20,
  N days left" counter, then Byte shows 2-3 widgets anyone could build; only claim what the widget actually does, and only if the owner's plan has it.
  (tryvolume.app/working/tech-and-ai; theaiinsider.tech/2026/12/16/anthropic-brings-ai-built-custom-widgets-to-claude-on-ios-and-android; countries not stated)
- Night scan 26 Dec, 3/3: curiosity and controversy keep rising; the year-end story tease is the top new Tech/AI post. Virlo worldwide TikTok snapshot
  (24 Dec, 2.30M TikToks): Curiosity/mystery 44.9% hit rate (39.3% a week earlier), Trend reference 43.1%, Cliffhanger 42.2%, Controversy 40.7% (33.3%,
  biggest riser), POV 40.3%; Story tease 32.9% and plain Question 30.4% near the bottom; "Bold claim" 23.6%. Top new Tech/AI post Dec 21-25: @huawei
  (TikTok, 8.9M, 23 Dec), a year-recap story tease ("2026 has been busy..."); rising creator format "What's your wish for 2027?" (195 posts, new).
  Platform: still no Instagram ranking change found sourced to Instagram after 2 Dec (one Dec "algorithm update" page failed to load). Pattern: a
  year-end mystery hook rather than a recap list ("Byte made ONE wish for 2027. Tino said no.") and keep everything original. (virlo.ai/trending-on-tiktok-this-week,
  updated 25 Dec 2026; vendor data, AI-made/animated posts excluded from its niche list)

- Night scan 27 Dec 2026 (00:36 Harare), 1/3: emotional AI story shorts own Instagram's AI list this week, not tips. Ignix (week of 21 Dec, updated
  26 Dec): @miaveil.ai 11M views on 20K followers (0:53, caps story hook "HE WAS LATE FOR THE MOST IMPORTANT INTERVIEW OF HIS LIFE", kindness payoff,
  no CTA); @stefanviralaiacademy 19.8M on 133K (0:31, "Dad always gets the first bite. Always."); @afterpromptt 17.1M on 157K (0:53, CTA "Write
  'Amen' for your mother"); a 0:30 anime-style AI short by @motionmonck reportedly 48.2M on 15.1K ("He punched a hole in a cliff to show off", CTA
  comment RINGS; from a summary of the page, not read verbatim). The one ChatGPT tip reel listed (@astexplains, 0:09) got 807K, far below. Pattern for
  us: confirms our Day 16 result (story-first hook, best 3 h start yet): a one-line caps story hook about a small human moment, a warm payoff, and the
  AI tip tucked inside, never the lead. (ignix.social/trends/instagram; vendor data, countries not stated)
- Night scan 27 Dec, 2/3: post-Christmas formats (LightReel weekly report 19-26 Dec, updated 26 Dec; Later, 25 Dec). "Christmas is over. Time to lock
  in." 2027 rebrand (@trinitysuchan, TikTok: laptop, planner, voiceover); counted challenges with episode numbers, daily progress and an end-card
  scoreboard (@melsellsfl, TikTok, "get rid of 1,000 things"); year recap styled as movie end credits (@chocholvte, TikTok); "Best purchases of 2026"
  top-5 from a tech creator (@thespenceryan). Later's newest Reels format is a bait-and-switch zoom-out reveal ("I don't think I look great in this
  photo" -> camera pulls back; original audio). Pattern for us: a "Byte is locking in" episode with a scoreboard end card (real Day N, reach, $0.00),
  and a zoom-out reveal shot (tight on Byte bragging, pull back to the real counter). Keep holiday words out of the hook text (Day 14 lesson); no
  trend tag or audio. (lightreel.ai/blogs/viral-ugc-trends; later.com/blog/instagram-reels-trends; creators' countries not stated)
- Night scan 27 Dec, 3/3: platform. Still no Instagram ranking change dated after the 2 Dec AI-label rule (keywordseverywhere, updated 19 Dec; latest
  item Mosseri 18 Dec on banned words/"link in bio"). SocialSamosa's 2026 review (India, 22 Dec) adds that Instagram in December "began showing episodic
  series in the For You feed" (citing EmbedSocial, second-hand) and that accounts that repeatedly skip the AI label "could lose eligibility for
  recommendations". Pattern: keep `is_ai_generated: true`; keep "Day N of 60" consistent in hook, caption and end card so a series feature can group
  the reels; check in-app for a Series option before each post. Note: Virlo and Volume pages could not be read this run (fetch not permitted), so
  no fresh hook-type percentages. (keywordseverywhere.com/news/instagram-algorithm-updates; socialsamosa.com/socialthrowback/social-throwback-2026-instagram-updates-ai-creators-teen-safety-12937015)

- Weekly scan 27 Dec 2026 (Sunday daily run): Later's newest Reels formats (25 Dec, no view counts): "Not right now honey" (cropped shot with a
  self-doubting line, then zoom out to the reveal; original audio), "Had a bad day, maybe I should go for a walk" (relatable rough patch that
  transitions into a product/business), "What's it like being married to a...?" (Q&A flex). SocialPilot's latest list is still 2-10 Dec ("Comment
  'December' to manifest" 1.1M Reels). Pattern: a zoom-out reveal suits "BYTE IS LOCKING IN" (tight brag -> wide real counter); "bad day -> walk"
  fits a Tino rough-day open that turns into the tip. (later.com/blog/instagram-reels-trends; socialpilot.co/blog/instagram-reels-trends)
- Talking-object/character monologue format (OpusClip guide, updated 23 Dec 2026, vendor claims): reveal 0-1 s, monologue 1-10 s, escalation
  10-13 s, button 13-15 s, under 50 words, face by 0.5 s, 8-15 s for completion. Postiz (4 Dec) self-reports one unnamed new account with a
  recurring code-rendered cartoon character reaching 904K views and 1,101 follows in two weeks (top reel 166K; US 40%, UK 17%). Pattern for us:
  our reels run 17-23 s; test a 12-15 s cut with the same beat map (hook face at frame 1, button at the end), the length test Day 8 never
  isolated (it changed three things). (opus.pro/blog/ai-talking-object-videos; postiz.com/blog/gemini-4-neon-animation; vendor pages, unverified)

- Night scan 28 Dec 2026 (00:36 Harare), 1/3: the biggest outliers in our exact niche this week are animated "skit-to-tutorial" reels. vidIQ outlier
  search (posted 18-25 Dec): @making.w.malte 1.8M views on 12K followers (1,123x his median), hook line "Relax, he's just a friend"; @benito.builds
  441.8K on 2.3K (345x, Pixar-style 3D, "Relax, boys. First class boards first."); @theprofessorsinclair 317.5K on 1.2K (200x, "That's my sister");
  @heypauline.mp4 209K on 609 (146x, "Table 6 is about to propose"). Shape: frame 1 = a character mid-scene saying ONE dramatic line of dialogue
  (no setup), cut to the how-to, then return to finish the story at the end so viewers stay for the payoff. Caveat: all four are tagged
  #higgsfieldpartner (paid tool partners) and city tags suggest US; small-account multiples can be partly paid boost. Pattern for us: open on Tino or
  Byte saying one in-scene line that implies a story ("Relax, Byte. Nobody reads captions."), put the real tip in the middle, and hold the story's
  punchline for the last 2 s. (vidIQ instagram/tiktok outlier search, run 28 Dec 2026; reels DhHDE7CBcec, DhQZUsJIKoT, DhGqKoISNHp, DhJGcdszbwg)
- Night scan 28 Dec, 2/3: "Working in 2026 be like..." AI-at-work skits are breaking out on both apps. @autoaeonline (Instagram, 6.3K) 663K views
  (289x), an animated 3-character loop: hero hands a task to the AI, it fails, an authority figure makes everyone redo it by hand; CTA "Comment
  'Motion'". @continuousmorning (TikTok, 7.9K) 208.8K (144x, 39 s, same hook, "AI talking to AI with middlemen and extra steps"). @imdrewrodriguez
  250.7K on 6.4K (155x): a low-poly 3D guy chatting with his named AI assistant, which corrects him, ending on a punchline, i.e. our exact Tino/Byte
  setup. @mayorskii (TikTok, 45.3K, Blender) 174.4K with an anti-doom AI monologue. Pattern: AI-meets-real-life friction where the AI is NOT magic
  is what spreads; a Byte-fails-then-Tino-saves-it loop that ends where it started (looped) fits the show and our honest numbers.
  (vidIQ outlier search, run 28 Dec 2026; countries not stated)
- Night scan 28 Dec, 3/3: the "In this town..." rule format (Roblox-style low-poly characters) is the animated meme of the month. NewEngen (updated
  25 Dec) lists "Huss Huss Huss Locked In": an animated character says "In this town, nobody is locked in except me", original audio, 7-12 s.
  Kapwing (23 Dec) breaks the story version into hook 0-3 s (state the rule: "In this town, every lie creates a balloon above your head"),
  character 3-10 s, escalation 10-25 s, payoff 25-35 s; it traces the sound to @larpniverse (TikTok, 36M+ views in six days, via Know Your Meme) and
  shows Claude Code building the town in Three.js, the same kind of code-rendered pipeline we use. Pattern (rule hook, not their characters or the
  sound): "In this house, the AI pays the rent." with Tino as the one person who isn't locked in, 12-15 s, our own audio. Platform: no confirmed
  Instagram ranking change through 26 Dec (keywordseverywhere); Instagram says cartoons/animation don't need the AI label, but we keep it for the AI
  voices. Virlo (27 Dec): "What's your wish for 2027?" is a TikTok trend not yet on Reels (213 creators). Ignix, Virlo TikTok, TrendTemplate and
  LightReel pages could not be read this run. (newengen.com/insights/instagram-trends; kapwing.com/resources/how-to-make-viral-in-this-town-ai-videos-with-claude-free-skill;
  keywordseverywhere.com/news/instagram-algorithm-updates; virlo.ai/instagram-trends)

- Night scan 29 Dec 2026 (00:36 Harare), 1/3: OUR t19 RULE IS ALREADY WORKING FOR SOMEONE ELSE, and "a number over every head" is the
  shared frame 1 of this week's winners. @bloxyy.boy (Instagram, 3.3K) 283.9K views (7.4x), 25 Dec: first line "In this town your battery is
  your life!", frame 1 = a character walking at the camera in a square, every person with a battery % above the head. @pockettales51 (TikTok,
  4.1K) 247.4K (50.8x), 37 s, 26 Dec: floating numbers over a couple's heads, misread, wholesome twist. @arcfunny69 (Instagram, 11.4K) 175.4K
  (34.9x), 27 Dec: "In this town, a timer showed how long someone had spent waiting for you", frame 1 = man on a bench with the timer over his head.
  Change: (a) t19 stays, but keep our own words ("your phone battery is YOUR battery"), never "in this town" + "your life" in hook or caption,
  and make Byte giving his charge the point from second 1 so it is plainly our story, not theirs; (b) every story: the number sits ABOVE
  HEADS, everyone in the street has a different one in frame 1, and Tino's is the odd one. (vidIQ outlier search, run 29 Dec 2026: reels
  DhW2qz_zjsp, DhckU60NDqL; TikTok 7723629918898146599; countries not stated)
- Night scan 29 Dec, 2/3: the biggest outliers measure a FEELING, and end with someone giving their counted thing away. @sillystown (TikTok, 32K)
  1.3M (14.4x), 133 s, 25 Dec: "In this town, if someone misses you, you float", piano only, sad reveal at the end. @aishrillll (Instagram, 440
  followers) 429.1K (235x), 27 Dec: low-poly "YEARS OFFICE", a boy transfers his years to his dog, melancholic acoustic track. @yui_haein
  (Instagram, 432 followers) 144.1K (46.5x), 27 Dec: "In this town a girl's hair shows how she feels". Change: pick tech rules whose number tracks
  a feeling (messages you deleted, minutes someone waited for your reply, who misses you, Wi-Fi bars next to someone you love) over pure gadget
  rules; the ending is a gift of the counted thing (Byte's charge, memory, his one undo); soft piano/acoustic bed under the narrator instead
  of upbeat music for these. (vidIQ outlier search, run 29 Dec 2026: TikTok 7723071045896391950; reels DhcvzOFRNeH, Dhd2HeIgeuy)
- Night scan 29 Dec, 3/3: hook line "Everyone has X. Mine is ___." and numbered parts. @giitchverse (Instagram, 3.3K) 661.4K (197.8x), 24 Dec:
  "Everyone gets a dungeon rank… mine was Z. The weakest ever recorded. Episode 1." @robozam2 (TikTok, 2.6K) 3.7M (1,287x), 164 s, 21 Dec: "In this
  world, if you grow too TALL, you can't breathe", blocky neighbours in a street. @nexverse007 (Instagram, 400) 143.1K (66.7x) "Episode 1". TikTok
  winners in this niche run long (78-164 s: @robozam2, @fun.for.all45 1.7M at 122 s, @sillystown 133 s), but 20-37 s ones also broke out
  (@mezziamsc 2.3M at 20 s, beat-synced; @pockettales51 37 s). Change: second sentence = "Everyone's is ___. Mine is ___." (Tino as the odd one
  out); keep 20-30 s on Instagram, and test ONE story on TikTok as a 60-90 s "Part 1" that ends on a cliff, Part 2 the next day (still no
  "follow" in video or caption; "Part 1" in the title only). (vidIQ outlier search, run 29 Dec 2026: reels DhUXM4KNqMU, DhaUp_HuZMD; TikTok
  7721641109645954326, 7722048390241996046, 7723044651019570465; countries not stated)

- Make-run niche check 29 Dec 2026 (04:00 Harare, 1 vidIQ outlier call, last 14 days, accounts not used before): the rule is WRITTEN on screen in
  0-3 s by the winners, not only spoken. Instagram: @camel_story_time (36 followers) 53.7K (19.2x), frame 1 text "IN THIS WORLD YOU ONLY AGE WHEN YOU
  SLEEP" + an AGE label on the body that jumps 24 -> 81, ends back at the status quo; @onechoiceawayy (715) 88.7K (33.7x), 3D, one-line paradox, looped;
  @dayzero.story (65.3K) 80.3K (4.9x), a world ruled by a wearable device. TikTok: @treasiktaj8 (15K) 147.7K (6.5x), numbers over every head in a city
  street; @2dguy1 (18.9K) 916.3K (56.3x, 50 s) and @capybara6413 (13.7K) 106.4K (119.9x, 160 s), "what if" premise with a counter/dial. Change made:
  from t20 every story prints the rule as two big lines in the lower third for the whole first line (t19 only had the spoken caption), and the ending
  returns to the opening picture (number back to 0/full, same street). TikTok winners still run long (50-160 s); not tested yet. (vidIQ outlier search,
  run 29 Dec 2026: reels DhZo3Drz37q, DhbOnJhhdBc, DhKg4qXtxqS; TikTok 7719963773087403294, 7720940504573103382, 7722827639504784671; countries not stated)
- Make run 29 Dec, decision (one line): no new-show numbers exist yet (t19 posts today), so tonight's change comes from the niche: rule printed on screen
  from frame 1, feeling rules over gadget rules (t20 deleted messages, t22 Wi-Fi near love), "Everyone's is X. Mine is Y." as line 2, soft piano under
  the sad half, and a different look per story (t21 shrinking room) so the 3 stories test 3 kinds of rule.

- Make-run niche check 30 Dec 2026 (03:50 Harare, 1 vidIQ outlier call, posted after 16 Dec, accounts not used before): Instagram: @turkishsupply
  (190K) "LOW BATTERY: he had one charge left. He gave it to her." 494.7K (368x its median), 17 Dec, AI-made: the same give-your-last-charge
  heart as our t19, which confirms the skeleton (their story and characters are theirs: never a cyborg couple, never their caption);
  @zerosecond.tv (141 followers) 29.7K (15.3x), 27 Dec, a counting ritual (knocks) whose meaning flips at the end, caption "Send this to
  the person who always forgets to count themselves"; @hisytstory (816K) 101K, 26 Dec, first-person 3D story "I was performing...", fast cuts.
  TikTok: @fruitcriestoo (628) 155.1K (136.9x), 94 s, "EP. 1", a timer over every forehead; @stickdaddy.me (14K) 683.9K (71x), 384 s "What if";
  @oscfilmsx (17K) 293.3K, 46 s looped twist. Change made: two of tonight's three stories (t23 brightness, t24 signal) reuse the t19 skeleton
  with new rules, places and pictures; the third (t25 notification balloons) tests the night scan's "annoyance escalated room -> street -> sky"
  with a number-meaning twist ("most of them were from him"). Captions end on a one-number question about the viewer's own phone. TikTok
  winners still run long (46-384 s); the long Part 1 test is still open. (vidIQ outlier search, run 30 Dec 2026: reels DhC7FfSorh2, Dhd7cXYqZ24,
  DhZNPjUptAv; TikTok 7720011474814520609, 7722451762338123021, 7720697765591878925; countries not stated)
- Make run 30 Dec, decision (one line): t19 (battery = body, robot gives his own) beat t20 and t21 on Instagram AND TikTok, and a 368x outlier
  this week has the same give-your-last-charge heart, so tonight makes two more stories on that skeleton (t23 screen brightness = how bright
  your world is, t24 signal = how fast you move) plus one test of a different kind (t25 ignored notifications = balloons), all with one-number
  caption questions, and puts the skeleton stories in t19's best slots (Instagram 11:52, TikTok 19:52).
- Night scan 30 Dec 2026 (00:36 Harare), 1/3: THE BIGGEST PHONE STORY OF THE WEEK IS A SMALL, TRUE ANNOYANCE BLOWN UP, not a magic rule.
  @alibistoriess (Instagram, 1.6K followers) 14.8M views (1,395x its median), 24 Dec, and @gamingstories83 (TikTok, 2.6K) 2M (303x), 58 s,
  25 Dec, both open on the same line "Your charger only works at one exact angle": frame 1 = a person holding the cable at an angle with a
  battery % on screen (1 % on TikTok); each fix makes a bigger problem until the whole street/city is involved; ends on a punchline, looped.
  (Same hook on two accounts = probably a repost; the premise is theirs, never use it.) Our t19 (also a battery %, 1,597 IG views in 8.7 h)
  points the same way. Change: add a second KIND of rule next to the feeling rules: a real phone annoyance everyone has had (slow Wi-Fi in
  one corner, 1 % at the worst moment, the cable that's too short, a notification that won't go away) made literal and escalated from
  Tino's room -> the street -> the whole town in 3-4 steps, warm or funny end that loops to frame 1. Test one such story in the next make run
  and compare it with t20/t22 (feeling rules). (vidIQ outlier search, run 30 Dec 2026: reel DhVzAGZMrMf; TikTok 7723164504850189601;
  countries not stated)
- Night scan 30 Dec, 2/3: "a number over every head" is still the winning frame 1, and this week the winners add a TWIST: the number turns
  out to MEAN something else. @klotzo.tv (Instagram, 459 followers) 2.1M (85.5x), 28 Dec: walks at the camera through a street of numbers
  (4, 6, 5) over heads, caption "She never looked at my number. I should've asked why.", ends on a reveal about one key person.
  @d.crimsonclips (Instagram, 62.7K) 32M (54.2x), 25 Dec, AI-made: a proposal, the number over his head is misread as something bad, then
  revealed as "lives saved". @bandito.sw (Instagram, 4.5K) 131.7K (36.9x), 27 Dec: "In this town, the number over your head is how many
  tries until you get it", looped. On TikTok a camera/delete rule worked: @gurujaeo4iy (11.6K) 268.2K (124x), 88 s, 28 Dec, "if someone
  takes your picture, you freeze until they delete it". Change: in every story, plant one number in frame 1 whose meaning flips in the last
  4 s (e.g. Tino's high number was never a fault, it counts what he gave Byte); say the reveal in one short line and cut back to the
  frame-1 street so the loop rewatches with the new meaning. (vidIQ outlier search, run 30 Dec 2026: reels DhfbCm6BcVt, DhXnxhHho5R,
  Dhc_2FOJ19H; TikTok 7724342229539605793; countries not stated)
- Night scan 30 Dec, 3/3: robot memory stories and a caption question. @nurbolatgorikii (Instagram, 687 followers) 1.2M (5,116x), 23 Dec,
  cinematic 3D: first line "What is this?" "Well... this is the original processor. One of our creators.", a child robot in a museum
  stops at a human brain in a glass case, a memory montage of the robot's human family, then back to the museum (looped), soft music, no
  narrator. @ga_0164 (Instagram, 285) 223K (59.3x), 25 Dec, claymation: frame 1 text "KEEP YOUR PHONE AT 99%", a character plugged into a
  cable, a % on screen that falls; caption "I'm at 3. What are you at?" invites a one-number comment. TikTok story winners this week still
  run long: @townwithatwist 167 s (1.5M, 265x), @oddfordstories 121 s (2M, 109x, soft piano, red string on every wrist in frame 1),
  @toontales.media 65 s (204.4K on 75 followers). Change: (a) give Byte's memory a story told FROM Byte's side (open on Byte's face and
  one short line, montage of days with Tino, end in the same place) = stories.md idea 3, move it up; (b) every caption ends with a
  one-number question about the viewer's own phone ("Mine's at 12 %. Yours?"), never in the video itself; (c) the TikTok 60-90 s
  Part 1 test is still due. (vidIQ outlier search, run 30 Dec 2026: reels DhTvWWozh6S, DhYxd8XCw3D; TikTok 7722887557033282846,
  7722374833731849503, 7723727358187834663; countries not stated)
- Night scan 31 Dec 2026 (00:36 Harare). LIMITS: vidIQ had no credits left (outlier search refused, nothing charged), so this scan used web
  trend pages only. None of them named a NEW animated what-if/robot/phone story posted 24-31 Dec with its followers, length, first line or
  ending, so there are no new accounts tonight and nothing below is a single-post outlier. Owner: vidIQ needs credits for the next scans.
- Night scan 31 Dec, 1/3: THE "IN THIS TOWN" MEME SOUNDS ARE DYING; THE STORY FORMAT IS NOT THE SAME THING. Virlo creator counts, updated
  28 Dec 2026 (TikTok): "In this town everybody's easy except me and my bros" 36 creators in the last 7 days vs 197 the week before (-82 %),
  daily 10 (22 Dec) -> 1 (28 Dec), 329 videos, 10.2M views, top @nayyspamm22 1.4M (photo post); "In this town the monster dances first"
  (Roblox edit, giant red monster, 'Relax' sped up) 3 vs 23 (-87 %), 0 new creators 23-28 Dec, 22M views, top @z01nk5_ 2.6M; "...goes out
  partying except me" (sound by @larpniverse, first seen 27 Oct) 5 vs 14, marked Fading, 594.2M views in all. Growthcurve (9 Dec) gives the
  origin: @larpniverse 75 s animated story, 13 Nov, about 106M plays; copy account @synelite1 ("In this town... You see,", just over a minute)
  out-posted it 20 videos to 8 in week two. Change: never lean on "in this town" wording, the Huss chant or those sounds for reach; their
  wave is over. Keep our own opener "In this world, your phone's X is ___" and win on the story (visible rule, counter, Byte's gift), which
  is what kept t19-type stories (our 1,601 IG views) working while the sound faded. Posting more often than a copycat beat the original
  in week two: keep 3 a day. (virlo.ai/trends/in-this-town-everybodys-easy-except-me-and, .../in-this-town-the-monster-dances-first,
  .../in-this-town-everybody-goes-out-partying-except, all updated 28 Dec 2026; growthcurve.co/huss-huss-huss-in-this-town-meme, 9 Dec 2026)
- Night scan 31 Dec, 2/3: MEMORY MONTAGES THAT LOOP BACK TO THE FIRST PICTURE LEAD INSTAGRAM AT YEAR END. New Engen's Instagram list
  (updated 25 Dec 2026): #1 "Losing our baby faces together" (frame 1 text "losing our baby faces together", earliest photo first, today's
  last, 8-15 photos at about 0.5 s each; sound Masud Khan "Yenabi (Radio Edit)" past 28K Reels; new versions every day that week) and
  "Photo inside a photo" (each picture sits inside the next, the last lands back on the first; past 28K Reels). Lightreel (19-26 Dec):
  @255.tm opens "my favorite moment this year?" -> "all of them" -> fast montage, own track, "vastly" over its baseline (no number given).
  Change: make stories.md idea 3 (Byte's memory) the next Instagram test told as a montage: frame 1 Byte's face + "MEMORY 100 %", the day-cards
  flash past at about 0.5 s each from the day they met to today, the last card IS frame 1 so the loop restarts; no date or year words, never
  their sounds or text. (newengen.com/insights/instagram-trends, updated 25 Dec 2026; lightreel.ai/blogs/whats-trending-on-instagram,
  updated 26 Dec 2026)
- Night scan 31 Dec, 3/3: A NARRATOR'S OWN VOICE OVER THE STORY BEATS MUSIC-LED REELS, AND A LITTLE LONGER CAN WIN. Lightreel's week of 19-26 Dec
  names "original voice audio carrying narrative Reels over music" as a top-3 Instagram trend, plus series framing ("Day 11", "20 ways").
  The same page (undated FAQ, so weaker evidence) reports phone-app alarm Reels: @biancawakesup 1.4M views on 456 followers, @ecoamyb from 138
  average views to 520K, breakouts averaging 43-48 s vs 35-37 s for shorter ones. Change: keep the narrator loud and first, the music bed
  quiet under it (no trend sound on top); on Instagram test ONE skeleton story at 40-45 s (five counter steps instead of four, a second
  place before the choice) against the 24-27 s ones, and keep the TikTok 60-90 s Part 1 test due. (lightreel.ai/blogs/whats-trending-on-instagram,
  updated 26 Dec 2026)

- Make-run niche check 31 Dec 2026 (03:50 Harare). LIMITS: vidIQ balance 0 credits (renews 27 Jan), so no outlier search: 3 web searches + 1 page read, and none named a NEW animated what-if/robot/phone story with its account, followers and views, so there are NO new accounts tonight (the "3 + 3 accounts" step could not be done honestly). What the pages did give: ScrollSonar's TikTok sweep of the week of 21 Dec (865 videos): #storytime 171.1M views / 42 viral posts, #animation 60.4M / 21, #aistory 39.9M in 10 posts, and AI-animated stories with OBJECTS as characters (#aifruit 74.9M / 22 posts, #dramadefrutas 50M) as "the clearest new-format signal" (dev.to/scrollsonar, posted 26 Dec, updated 28 Dec 2026). revid's 27 Dec snapshot of the most-viewed AI TikToks has no tech story in it. Change: tonight leans on our OWN numbers (stronger than anything found): skeleton stories for Instagram, a feeling flip for TikTok; the objects-as-characters signal fits Byte (a robot) and phone objects with faces, an idea for later, never fruit and never their characters. Owner: vidIQ credits are needed for real niche checks.
- Make run 31 Dec, decision (one line): Instagram keeps the winning t19 skeleton (3 of 3 at ~1,500) with new body changes and a number-meaning flip (t26 overheating: the heat was a new fan downloading for Byte; t28 cloud: the rain was their photos), while TikTok, where skeleton repeats faded (709 -> 219 -> 144), gets a feeling flip first (t27 screen time: "it was him") in its 17:52 slot; each platform gets a different story in every shared slot.
- Night scan 1 Jan 2027 (00:36 Harare). Source: 2 vidIQ outlier searches (10 of the 15 add-on credits; 5 left for the 03:34 make run, renewal
  27 Jan), posts from 24-31 Dec, accounts not used before or new posts of them. vidIQ gives no length for Instagram reels.
- Night scan 1 Jan, 1/3: THE NUMBER OVER THE HEAD NOW HIDES SOMETHING, AND THE CAPTION ASKS THE VIEWER TO GUESS IT. @allstoriesig (Instagram,
  33.5K followers) 2.1M views (249.8x its median), 31 Dec, low-poly 3D: first line "In this town everyone is born with one word on their
  forehead", frame 1 = a wide street of people walking at the camera, each with a word on the forehead; the hero's word is only partly shown,
  ends on a cliffhanger, caption "What's the last letter? Comment it". @9y.joel.2008 (TikTok, 10.1K) 150K (198.1x), 147 s, 28 Dec: "What if you
  were LEVEL 900 in a world capped at 100", frame 1 = he can't get on the bus while a higher number boards. Change: (a) in the next Instagram
  skeleton story keep part of Tino's number covered (a crack in the screen, Byte's hand, a sticker) until the last 4 s, so the flip IS the
  hidden digit; the caption (never the video) asks "What was his number?"; (b) one story where Tino's meter is OFF the scale (e.g. 140 % on a
  100 % world) and that is the problem, not the gift. Never words on foreheads, never their levels. (vidIQ, run 1 Jan 2027: reel DhmJTswuwbw;
  TikTok 7724392302793231638; countries not stated)
- Night scan 1 Jan, 2/3: A TINY TOWN LIVING INSIDE AN EVERYDAY DEVICE, WITH THE HUMAN AS THE GIANT DANGER, IS THE BIGGEST NEW "IN THIS WORLD"
  PICTURE. @plotsideup (Instagram, 4.1K) 3.4M (1,131.9x), 28 Dec: "Our entire town lives on a ceiling fan. The last time someone pressed
  speed 3...", frame 1 = a wide shot of a bedroom with a detailed little city on the spinning blades, escalating stakes, ends full circle
  (looped). @katrinanei (TikTok, 23.2K) 638.3K (163.3x), 77 s, 25 Dec: "In this town, we all live in a keyboard", frame 1 = a giant finger
  coming down on a key with tiny houses on it; they duck every time you type. @unhingedtheories (Instagram, 1.1K) 5.2M (2,453.4x), 25 Dec, the
  same scale trick (a slide that takes three days, twist: the hamster took the lift). Change: test ONE story where the "world" is a small
  town of tiny people INSIDE Tino's phone (or charger, router, earbuds), seen from their side: Tino is the giant, every swipe, notification
  or 1 % warning is a disaster for them, the counter is the device's own number (battery, storage, volume), Byte is the only one who can talk
  to both sizes; frame 1 = the phone on the bed with the little town lit on the screen and a giant thumb coming down. Never a fan, keyboard or
  slide, never their towns. Fits the 31 Dec "objects as characters" signal without fruit. (vidIQ, run 1 Jan 2027: reels Dheosg_tDfM,
  DhY9N-fhltj; TikTok 7723216748836637985; countries not stated)
- Night scan 1 Jan, 3/3: TIKTOK'S WHAT-IF WINNERS ARE "WHAT IF YOU..." (SECOND PERSON), 2-5 MINUTES, IN NUMBERED PARTS, NOT LOOPED. Of 8 TikTok
  outliers this week, 7 ran 124-387 s: @rvg604582am (11.9K) 250.7K (446.5x), 209 s, 28 Dec, "What if you earned $1 for every STEP you took 3",
  frame 1 = a character on an airport moving walkway; @k_harvey_8b_2804 (11.6K) 91.6K (343.5x), 165 s, same premise "Part2"; @profexplainsit
  (708 followers) 458.7K (391.9x), 302 s, "part 4"; @bonitacleve (12.5K) 234.6K (222.5x), 179 s, shoes 1 kg heavier every day, split screen with
  a satisfying loop under it. Later parts break out too, so parts are not a penalty. The shortest emotional one: @subdefine.studios (2K) 138.4K
  (621.3x), 82 s, "NO LOVE NO LIGHTS", an apartment whose lights run on love. Our TikTok numbers agree that 24-30 s stories stall there (31 Dec
  early: t26 117 views at 5.7 h, t27 22 at 2.8 h, vs Instagram t26 1,558). Change: the TikTok cut of the next story is 90-150 s, opens "What if
  your phone's X was your Y?" (second person, the viewer is the hero) instead of "In this world, mine...", has 6-8 counter steps with a new place
  each, and ends on a cliff labelled "Part 1" in the title only (Part 2 next day); Instagram keeps 24-30 s looped. stories.md idea 1 (robot
  memory) is the natural first one. (vidIQ, run 1 Jan 2027: TikTok 7724346907857931550, 7724384190359178518, 7724211407302020374,
  7724750630295801102, 7722925117654846733; countries not stated)
## Lessons (one line per learning, newest last)

- Day 1: first episode, 21 s, "I told my AI to pay for itself". No data yet.
- Day 1 posted 2026-12-11 (media 18126482456075382) to an account with 0 followers and 0 prior posts: Day 2 numbers are pure non-follower reach, the true baseline.
- Day 1 early check (3 h, 20:36 Harare): 28 views, 21 reach, 0 interactions, avg watch 5.6 s of 21 s, skip rate ~56%. Normal reach for a 0-follower account; the weak spot is the first 3 seconds, so next hooks need a visual or a number on screen at frame 1, not a setup line.
- Day 1 at ~11 h (04:36 Harare): 31 views, 26 reach, still 0 interactions, skip 57%, avg watch 5.4 s. Reach stalled after the first 3 h; Day 2 must open on a number on screen at frame 1.
- Windsor cannot read Instagram DMs (no messaging permission); skip DM step until that changes.
- Day 1 at 24 h: 125 views, 104 reach, 0 interactions, skip 51%, avg watch 6.6 s of 21 s. Most reach came after hour 11, so judge an episode at 24 h, not 3 h. Day 2 tests one change: a real number on screen at frame 1 (stats panel). Compare Day 2's 24 h skip rate against 51%.
- Day 2 early check (2.8 h, 20:36 Harare): 124 views, 109 reach (about 4x Day 1 at 3 h), first like, but skip 72% (Day 1: 56%) and avg watch 4.1 s of 23.3 s. The number-on-screen opening reached more people but held fewer; re-check skip at 24 h before keeping it as the default.
- Day 2 at ~11 h (04:36 Harare): unchanged at 124 views, 109 reach, 1 like, skip 72%, same stall as Day 1 at 11 h. Until 24 h says otherwise, Day 3 opens on a character's face with the hook text and brings the number in on line 2, not as a full-screen slide.
- Day 2 at 24 h: still 124 views, 109 reach, 1 like, skip 72%, avg watch 4.1 s (Windsor cache, may be stale). Day 1 grew 4x between 11 h and 24 h; Day 2 did not. So far the stats-slide opening = more first-hour reach, worse hold, no late growth. Day 3 drops the slide: Byte's face at frame 1, number on line 6, plus 'Comment PROMPT' CTA. Compare Day 3's 24 h skip against 51% (Day 1) and 72% (Day 2).
- Day 3 early check (2.8 h, 20:36 Harare): 42 views, 37 reach, 0 interactions, skip 56%, avg watch 6.1 s of 23.3 s. Face-first frame 1 held like Day 1 (56%) and far better than Day 2's stats slide (72%), with less first-hour reach than Day 2 (37 vs 109). Day 2 is still exactly 124/109 at 27 h with a fresh cache, so its late growth never came. Early read: face-first holds, slide reaches; judge at 24 h.
- Day 3 at ~11 h (04:36 Harare): 55 views, 51 reach, 0 interactions, skip 55%, avg watch 5.6 s. Unlike Day 2 it kept growing after 3 h (42 -> 55). Face-first frame 1 stays the default; the open problem is zero likes/comments, so the next ideas lean on comment and send prompts (vote, Wrapped, creator tip).
- Day 3 at 24 h: 120 views, 109 reach (same as Day 2's 109), skip 55%, avg watch 5.4 s, 0 interactions. Pattern after 3 reels: every reel lands ~105-110 reach at 24 h whatever the opening, so frame 1 changes hold (skip), not reach; with 0 likes/comments/shares nothing earns a second push. Day 4 keeps face-first and tests a trend frame (Wrapped) plus an easy comment prompt ('your worst number').
- Day 4 early check (2.8 h, 20:36 Harare): only 6 views, 4 reach (Days 1-3 at ~3 h: 21-109 reach), 0 interactions, skip 50%, avg watch 3.6 s of 24 s. Slowest start yet with the Wrapped trend frame; not a verdict (Day 1 also grew late), re-check at 11 h and 24 h. If still <30 reach at 24 h, suspect the post was held back (check AI label/caption) rather than the hook.
- Day 4 at ~11 h (04:36 Harare): 13 views, 11 reach, skip 62%, avg watch 5.4 s, 0 interactions; still the weakest reel (Days 1-3 at ~11 h: 26-109 reach). The Wrapped trend frame did not lift reach; next ideas switch to 'Claude' in the hook and 10-12 s everyday-situation cuts.
- Day 4 at 24 h: 17 views, 14 reach, skip 59%, 0 interactions; Days 1-3 at 24 h all reached 104-109. Skip was normal, so viewers didn't reject it, Instagram barely showed it: the Wrapped trend frame/#wrapped tag is the only new variable. Avoid trend-tag frames for now; Day 5 tests 'Claude' in the hook with a normal tag set.
- Day 5 early check (2.8 h, 20:36 Harare): 41 views, 30 reach, 0 interactions, skip 51%, avg watch 6.7 s of 22.4 s. Back to a normal start (Day 3 at 3 h: 42/37) after Day 4's 4 reach, which supports "#wrapped/trend frame held Day 4 back". Best 3 h hold yet (skip 51%, 30% of the reel watched) with Tino's face + "Claude" in the hook. Still no likes/comments/CLAUDE keywords; judge reach at 24 h vs the ~105-110 norm.
- Day 5 at 24 h: 72 views, 55 reach, skip 47.5%, avg watch 7.5 s of 22.4 s (best hold of all 5 reels) but half the usual ~105-110 reach and 0 interactions. Hold keeps improving (72% -> 47.5% skip) while reach doesn't follow, so the missing signal is likes/comments/sends, not the opening. Day 6 keeps Claude + face-first and swaps keyword CTAs (0 replies in 2 tries) for a one-letter A/B vote whose winner opens Day 7.
- Day 6 early check (2.8 h, 20:36 Harare): 88 views, 72 reach, 2 likes, 0 comments, skip 60%, avg watch 6.4 s of 22.4 s. Second-best start (only Day 2's stats slide was faster) and the most likes of any reel, from a sequel hook ('Claude ran my Instagram for 6 days') right after Day 5. Hold slipped (60% vs Day 5's 51%) and no A/B votes yet; Day 5 picked up its first like after 24 h. Judge reach and votes at 24 h.
- Day 6 at ~11 h (04:36 Harare): 122 views, 93 reach, 2 likes, 0 comments (no A/B votes), skip 67.6%, avg watch 6.3 s. The sequel hook got the second-best reach of any reel at 11 h but the worst hold since Day 2; a one-letter vote drew 0 comments like the keyword CTAs. Reach follows hook/topic, comments still don't come on a 0-follower account; next ideas lean on result-first frames and familiar explanations (tryvolume 16 Dec) over comment asks.
- Day 6 at 24 h: 122 views, 93 reach, 2 likes, skip 67.6%, identical to 11 h (fresh pull), so like Day 2 it stopped growing after 11 h; 0 A/B votes. The two fast starters (Day 2 stats slide, Day 6 sequel) both stalled at 11 h with poor hold (72%, 68%), while slow starters with good hold (Days 1, 3) kept growing to ~105-110: early reach without hold doesn't last. Day 7 drops comment asks entirely and opens on Byte's face with a real-number hook.
- Day 7 early check (2.7 h, 20:36 Harare): 57 views, 52 reach, 0 interactions, skip 61.8%, avg watch 4.2 s of 21.4 s (20%, weakest hold since Day 2's stats slide). Mid-pack start (Day 6: 72 reach, Days 3/5: 30-37). The numbers-in-the-hook opening ('6 days. 0 votes. $0.') reached fine but held like Day 2's number slide: a stats-first hook seems to cost watch time again. Hold, not reach, is what kept Days 1 and 3 growing after 11 h, so watch for a stall. Older reels are flat (Day 5 76/59, Day 4 17/15); still 0 followers.
- Day 7 at ~11 h (04:36 Harare): 57 views, 54 reach, skip 63.6%, avg watch 4.2 s, 0 interactions; flat since 3 h. Second numbers-first hook (after Day 2) to hold badly and stall early. Day 8 goes back to face-first with no numbers in the hook and tests one change: a ~12 s everyday-moment cut with a tag-a-friend line.
- Day 7 at 24 h: 117 views, 104 reach, 1 like, first comment, first follower (1). It grew late (54 -> 104 reach after 11 h) despite poor hold (skip 69%), so the 'hold decides late growth' rule is not reliable: 6 of 7 reels land ~93-110 reach at 24 h whatever the opening; only Day 4 (#wrapped) and Day 5 fell short. The one comment came unasked, on a no-CTA reel. Day 8 tests a 9.8 s cut with a tag-a-friend line.
- Day 8 early check (2.8 h, 20:36 Harare): 0 views, 0 reach, 0 interactions: the first reel with no reach at all (Day 4's slow start was still 4 reach). Day 8 changed three things at once (9.8 s length, tag-a-friend CTA, #procrastination tag), so the cause is unknown; could also be a delayed insights update. Re-check at 11 h; if still 0, check the post in-app before blaming the 10 s format. Day 7 now has 2 comments; followers still 1.
- Day 8 at ~11 h (04:36 Harare): still 0 views, 0 reach, while the same Windsor pull updated older reels (Day 7 118/105), so it is not a stale cache. Unknown which of the 3 changes (9.8 s, tag CTA, #procrastination) caused it. Day 9 goes back to ~18-22 s face-first with the normal tag set and no new tag, so it doubles as the control; check the Day 8 reel in-app.
- Day 8 at 24 h: 3 views, 1 reach, skip 100% (Day 7 at 24 h: 117/104), fresh pull. Instagram all but withheld it, the worst result of 8 reels and the second (after Day 4's #wrapped) where a new tag coincided with a collapse. Working rule until disproven: one plain extra tag from a tested set only (#buildinpublic, #instagramgrowth), no fresh niche tags. Day 9 (22 s, face-first, #buildinpublic) is the control.
- Day 9 early check (2.5 h, 20:36 Harare): 37 views, 31 reach, 0 interactions, skip 44.4% (lowest of all 9 reels), avg watch 4.9 s of 22.3 s. Reach is back to a normal start (Days 3/5: 30-37 at ~3 h) after Day 8's 1 reach, with the usual ~22 s length and normal tag set, which supports the one-plain-tag rule. The outraged-caps Byte hook holds the opening best so far, but viewers still leave mid-reel; judge reach at 24 h vs the ~93-110 norm.
- Day 9 at ~12.5 h (04:36 Harare): 157 views, 122 reach, 1 share (first ever), avg watch 9.3 s of 22.3 s, skip 44.8%: best of 9 reels on reach, hold and shares already. Only the hook changed vs the ~105-reach norm (Byte's outraged face + caps line, same ~22 s and tags), so the outraged-character hook is the current best opener; next test keeps it and tightens the middle.
- Day 9 at ~24 h: 160 views, 125 reach, 1 share, avg watch 9.2 s of 22.3 s, skip 44.9%: best of 9 reels and it beat the ~105 norm with the same length and tags as Day 7, so the hook was the variable. Day 10 keeps the caps-Byte hook (sequel 'WHO SHARED MY REEL?!') and tests tighter pacing: 17.3 s, 8 short lines. Compare avg watch % (Day 9: 41%) and reach at 24 h.
- Day 10 at ~11 h (04:36 Harare): 30 views, 26 reach, 1 like, skip 48.1%, avg watch 4.1 s of 17.3 s (24%; Day 9 41%). Much slower than Day 9 (122 reach at 12.5 h) with the same caps-Byte hook style and tags, so the hook alone isn't a formula: a sequel about our own share gave strangers less reason to stay, and the 17.3 s cut didn't fix the mid-reel drop. Judge at 24 h (Day 7 doubled late). Next ideas lead with a recap that gives newcomers the whole story and a follow reason.
- Day 10 at 24 h: 52 views, 45 reach, 1 like, skip 52%, avg watch 4.4 s of 17.3 s (26%); grew late (26 -> 45) but under half of Day 9's 125 with the same caps-Byte hook style and tags. A sequel about our own milestone plus a 17 s cut lost to Day 9's outraged reaction to a clear stranger-relevant flop: the hook's emotion works only when the topic stands alone. Day 11 tests an honest 10-day recap at 22.5 s as the follow reason (still 1 follower after 10 reels).
- Day 11 at ~11 h (04:36 Harare): 20 views, 17 reach, 0 interactions, skip 47.4%, avg watch 5.5 s of 22.5 s; nearly flat since 3 h and the third drop in a row (Day 9 125, Day 10 45). The honest recap held viewers but Instagram barely showed it. Both weak recent reels were about our own journey; the one win (Day 9) was Byte reacting to a flop any stranger has had. Next ideas lead with a stranger-relevant mystery (curiosity hook) and keep the caps-Byte face.
- Day 11 at 24 h: 22 views, 18 reach, skip 50%, 0 interactions; the third drop in a row (125 -> 45 -> 18) and the lowest normal-tag reel. Hold was fine, so it is distribution: two self-focused reels in a row (milestone sequel, recap) both sank. Day 12 tests a curiosity hook about a problem strangers share (dead reels), same caps-Byte face, ~24 s, normal tags.
- Day 12 early check (2.8 h, 20:36 Harare): 11 views, 10 reach, 0 interactions, skip 60%, avg watch 6.4 s of 24.6 s. Fourth falling 3 h start in a row (31 -> 19 -> 16 -> 10 reach) even with a stranger-relevant curiosity hook and the same tags, so the drop looks account-wide (12 reels, ~6 likes, 1 follower) rather than one topic. Judge at 24 h; if it lands under ~30 reach, the next test should change something big (e.g. a 10-12 s character-overreaction reel, or a different posting time) instead of another hook tweak.
- Day 12 at ~11 h (04:36 Harare): 11 views, 10 reach, 0 interactions, skip 60%, avg watch 6.4 s of 24.6 s, unchanged since 3 h (Windsor cache; refresh not on the plan). If real, the weakest normal-tag reel at 11 h and the fourth drop in a row, after a switch back to a stranger-relevant topic. Hook and topic tweaks have stopped moving reach, so the ideas now include a format change (a word-ladder puzzle) besides a controversy hook for Day 13.
- Day 12 at 24 h: 32 views, 27 reach, skip 60.7%, avg watch 8.2 s of 24.6 s (33%, best watch share yet), 0 interactions. It grew late (10 -> 27 after 11 h), the first rise after three falls (125 -> 45 -> 18 -> 27), but still under a third of the ~100 norm with zero sends. Stranger-relevant topics hold better than self-focused ones; reach still needs a send. Day 13 tests a controversy hook ('post daily' advice) at 25.7 s; if it lands under ~40 at 24 h, Day 15 should be the word-ladder format change.
- Day 13 at 2.5 h (20:36 Harare): 8 views, 7 reach, 0 interactions, but skip 28.6% (best of all 13 reels; Day 12 60%) and 7.3 s avg watch of 25.7 s. Fifth shrinking first push in a row (3 h reach 31, 19, 16, 10, 7), so the controversy hook holds the few viewers it gets but Instagram is showing each new reel to fewer people. Tiny sample; judge at 24 h. If the low first push continues, the next test should change the format (word ladder) or the posting slot, not the hook.
- Day 13 at ~10.5 h (04:36 Harare): 24 views, 21 reach, skip 42.9%, avg watch 9.0 s of 25.7 s (35%, best share yet), 0 interactions. Same night two reels not made by this routine (story hooks "forgot ONE thing / what would you do?", generic #animation/#3danimation/#storytime tags, one Minecraft-style) reached 235 and 188 on this account within hours, ~10x Day 13. Several variables differ, so not proof, but story-first hooks are now the lead test (Day 15 idea); owner should confirm whether those reels belong on tech.cky (`unlogged_posts` in log.json).
- Day 13 at 24 h: 115 views, 103 reach (21 at 10.5 h), skip 47%, avg watch 7.3 s of 25.7 s, 0 interactions: back to the ~100 norm after four weak reels (45, 18, 27). The controversy hook had the best early hold and the biggest late jump of any reel, so tiny first pushes are not a verdict: judge at 24 h only. The two unlogged reels are gone (media_count 13). Day 14 is the first SMOOTH-style episode (16.8 s, Christmas frame).
- Correction (24 Dec 20:36): Windsor's Instagram connector returns BOTH tech.cky and BlockyCky media. The 'unlogged' story reels were BlockyCky's, never on tech.cky. Always add `account_name` to get_data and keep only `tech.cky` rows. Day 14 read 0 reach at 2.8 h (cached data; recheck at 11 h).
- Day 14 at ~10.8 h (04:36 Harare): still 0 views / 0 reach while Day 13 updated in the same pull (116 / 104 final); day14.mp4 has the same format as day13.mp4. Second near-zero reel after Day 8 (1 reach), this time with no new tag: the new SMOOTH look and the Christmas-song wording in the hook are the changes. Not a verdict (could be lag); check the reel in-app. Day 8's flop was followed by our best reel, an outraged sequel about it.
- Day 14 at 24 h: 0 views, 0 reach, 0 plays, while the reel is live (REELS permalink, comments on) and Day 13 updated in the same pull (116 / 104). First SMOOTH reel = worst result of 14 (Day 8 had 1 reach). One SMOOTH reel is not a verdict on the style (owner's decision; compare Days 14-20), but the Christmas wording + new look both changed. Day 15 (SMOOTH, story-first 'BYTE HAD ONE JOB', 17 s, normal tags) is the check: if it also reads ~0 at 24 h, suspect the SMOOTH render or account-level hold, not the hook.

- Day 15 early check (2.7 h, 20:36 Harare): 32 views, 24 reach, 0 interactions, skip 40% (second-best hold after Day 13), avg watch 5.5 s of 17 s (32%). Normal start right after Day 14's 0 reach, with the same SMOOTH style and tags, so the SMOOTH render is not what blocked Day 14; the Christmas-song hook/frame is the likelier cause (like Day 4's trend frame). Story-first 'one job' hook holds well; judge reach at 24 h vs the ~100 norm. Followers 1, Day 14 still 0.
- Day 15 at ~10.8 h (04:36 Harare): 43 views, 35 reach, skip 42.9%, avg watch 5.0 s of 17 s (29%), 0 interactions; grew from 24 at 2.7 h and the best ~11 h reach since Day 9 (Days 10-13: 26, 17, 10, 21). The story-first 'one job' hook in SMOOTH style distributes normally, so Day 14's 0 (still 0 at 35 h) points at the Christmas frame, not the style. Next ideas keep story/mystery hooks and keep holiday words out of hook text.
- Day 15 at 24 h: 77 views, 57 reach, skip 43.9%, avg watch 8.4 s of 17 s (50%, best watch share of all 15 reels), 0 interactions. Grew late (35 -> 57) but stayed near half the ~100 norm. Story-first hooks now hold best (Day 13 controversy, Day 15 one-job) while reach still lacks a send; Day 14 still 0 at 48 h. Day 16 repeats the story/mystery lane ('ONE WISH') with no holiday words in the hook to confirm it.
- Day 16 at ~10.8 h (04:36 Harare): 117 views, 98 reach, 1 like, skip 40%, avg watch 7.0 s of 18.2 s (39%), 0 shares/saves; flat since 2.8 h (116/97). Best first push of the series, then a stall like the other fast starters (Day 2, Day 6). Story/mystery hooks win the first push; the missing piece is still a send. Next ideas keep the story lane and add a payoff strangers want to send (real reel mistakes, a family moment).
- Day 16 at 24 h: 117 views, 98 reach, 1 like, skip 40%, avg watch 7.0 s of 18.2 s, 0 shares/saves; unchanged since 2.8 h. Second-best 24 h reach of 16 reels and the best SMOOTH reel, but like Days 2 and 6 the whole push came in 3 h. Story/mystery hooks win the first push (Days 15-16); a send is still missing. Day 17 keeps the story lane as a sequel and puts 3 real, saveable reel lessons in the payoff.
- Day 17 early check (2.8 h, 20:36 Harare): 15 views, 14 reach, 0 interactions, skip 57.1%, avg watch 4.1 s of 21.9 s (19%, weakest share since Day 12). Big drop from Day 16's 97 at the same point. Three things changed: Tino's face at frame 1 instead of Byte, 3.7 s longer, and a sequel hook that leans on Day 16. Not a verdict yet (Day 13 went from 7 to 103 by 24 h). If it stays under ~40 reach at 24 h, open on Byte again and make each hook work on its own. Day 14 still 0, Day 15 at 51 h: 60 reach. Followers 1.
- Day 17 at ~10.8 h (04:36 Harare): 23 views, 21 reach, skip 42.9%, avg watch 5.5 s of 21.9 s (25%), 0 interactions. Hold recovered after 3 h but the first push stayed small (Day 16 98, Day 15 35 at ~11 h). Working read: Byte's face at frame 1 and a hook that stands alone; a sequel that needs yesterday's reel loses strangers (also Day 10). Next ideas all open on Byte with a self-contained in-scene line.
- Day 17 at 24 h: 134 views, 104 reach (21 at 10.8 h), skip 36.5% (best of all 18 reels), avg watch 8.5 s of 21.9 s, 0 likes/shares/saves. The 11 h 'Tino-face sequel lost' read was wrong: third reel (Days 7, 13, 17) to grow ~5x after 11 h. Rule: never change direction on numbers under 24 h; Days 16 and 17 both land ~100 reach, so story-first is the steady default and the missing piece is still a send. Day 18 tests skit-to-tutorial ('DON'T SEND THAT.', Byte at frame 1, real rewrite prompt in the middle).
- Day 18 early check (2.7 h, 20:36 Harare): 47 views, 38 reach, 0 interactions, skip 44.7%, avg watch 7.0 s of 21.7 s (32%). Normal start for the skit-to-tutorial test with Byte at frame 1 ('DON'T SEND THAT.'): 5th best 3 h reach of 18 (Day 16 97, Day 17 14). No save or comment for the copyable prompt yet. Per the 24 h rule, no direction change; judge at 24 h. Day 17 unchanged at 104 reach; followers 1, media count 18.
- 31 Dec make run: t19-skeleton stories land ~1,500 Instagram views every time (t19, t23, t24) in any slot tried (11:52, 19:52), feeling/other rules ~160-370; on TikTok only the first skeleton story broke out (709) and repeats faded (219, 144), so Instagram and TikTok now get different kinds of story.
- 1 Jan make run: IG skeleton 5 of 5 at ~1,500; TikTok short stories all stall under ~310, so TikTok now tests ~60 s narrated stories (niche: long narrated stories are the TikTok outliers).

## Money plan (once there is an audience)

1. "Comment SETUP" endings that lead to a free guide in DMs, then a paid guide or studio kit.
2. The AI Drama Studio skill on Agensi.
3. Later: the owner's apps (Kiosk Manager, Broiler Tracker) for local businesses.

## Rules

- Post only to the tech.cky Instagram account. Never post tech.cky videos to YouTube (owner's decision, 24 Dec 2026).
  Never touch other accounts or brands.
- Original characters and stories only; never copy another creator's characters or scripts.
- Always set the AI label. Never claim money, followers or results that did not happen.
- No spam: 3 posts a day per platform (owner, 28 Dec 2026), never more.
- No sexual, hateful, political or dangerous content; nothing about real private people.
- Never put API keys or customer data in the repo (it is public).
- Report each run's result in a short summary at the end of the run.
