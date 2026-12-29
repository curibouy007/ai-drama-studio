# Thump Town (animated boxing tournament)
Project of the owner (Curio, Zimbabwe, phone only), 28 Dec 2026. Separate from BlockyCky, tech.cky, Boxbux and storytime007: no shared characters, accounts or schedules.
**The owner wrote "post" on 28 Dec 2026, 21:34: daily fights are on, without asking him each time. 21:44: "From now on you do all this automatically": make, check, post, learn, no questions. 29 Dec 16:12: "Your job is to maximise views, you don't have to ask if it helps us achieve our goals."**
## Focus now (29 Dec 2026, 16:30, from real numbers; replace when newer numbers disagree)
- Watched 5.0 s (fight 1), then 4.1 s (fight 2). Fights 6-8 test three openings: keep the one watched longest. Every fight needs a visible surprise in the first 3 seconds that makes people want the result.
Before making a video also read "Focus from the numbers" in CONTROL.md on branch `control` (git show FETCH_HEAD:CONTROL.md after git fetch origin control).

## Accounts
- Facebook Page "Thump town" = facebook_organic 1525531440645825 (Windsor). YouTube: channel not created yet (Google is checking the owner). When it exists: not made for kids.
- Videos are stored on branch `thumptown-videos` (public link: https://raw.githubusercontent.com/curibouy007/ai-drama-studio/thumptown-videos/FILE).
## Rules of the show
- 16 fighters, knockout: 8 fights, 4, 2, final = 15. The winner always moves on. Then a new tournament with 16 new fighters; its champion fights the reigning champion in a SUPER FIGHT for the Golden Glove. And so on.
- **Every fight has 3 rounds.** The fighters talk (fixed voice and way of talking per fighter), mouths move with the sound. Results are fixed in log.json before a fight is made and never changed afterwards.
- Look (owner: "exactly like these"): HIS OWN Meta AI pictures in film/art, brought to life by film/. Never the older blocky or sculpted looks. No vidIQ credits for pictures: he makes them.
- Slapstick only: no blood, no injuries, no real boxers, brands or characters of others. Cover brand-like prints on clothes. Every fight has one own joke or trick that decides it (fight 1: "hit the one in the middle").
## Line-up (names approved)
Tournament 1: 1 Viper - Big Ginger | 2 Mischief - Big Blink | 3 Triple Vision - Mane Event | 4 Lil Twig - Tusk | 5 Uno - Sugar Wings | 6 Stormy - Mossy | 7 Cherry Bomb - Tangerine Tank | 8 Scales - Goggles. Quarter finals 9-12: winners 1-2, 3-4, 5-6, 7-8. Semi finals 13-14, final 15.
Tournament 2: Half Horn - Miss Stampede | Plum Crazy - Ram Jam | Third Eye - Blue Monday | Firecracker - Grins | Captain Worry - Stinger | Sour Apple - Daisy Doom | Hoofbeat - Lady Riot | Lunchbox - Queen Claw. Before use: Blue Monday, Grins and Captain Worry need other colours (too close to a film character, the owner was told); paint out the drink logo on Firecracker and Lady Riot.
Plan: 4 fights a day in round one, then 2 a day down to the final (owner). Dates and times are in log.json.
## Make run (tools renewed 29 Dec: from fight 2 on use the files that end in 2)
1. `film/setup.sh` once. Pictures: film/art (1152x2048, left fighter A, right fighter B).
2. **Cut** (2 minutes): `gloves/nXX.py` holds the four glove outlines, measured by hand on a crop from x 60-1140, y 600-1080 enlarged 1.8x with a grid (so x = 60 + X/1.8, y = 600 + Y/1.8). `EXTRA` adds parts the cut-out model misses (shoes, tail, wings), `PAINT` removes brand-like marks, `OVER=1` when A's glove lies over B. `EP=nXX python3 prep2.py`, look at build/prep_nXX.jpg.
   **Rig** rigs/nXX.py: crops of the faces (A from 230,440; B from 660,430; 280 px, 3.5x, line every 20 px): lip line, eye outlines, brows, `lidp` = skin above an eye, `hurtk` (how much the smile bends down), `smile` for a fighter with a sad mouth, `CLOTH_` = plain cloth without seam or pocket, `TEXK={'A':.3,'B':.3}` keeps sleeves smooth, `SHO` = where an arm starts if the usual place shows a gap.
   Quarter finals and later: both layers can come from two pictures; flip a fighter who stands on the wrong side (Big Ginger and Big Blink are both right-hand fighters, Triple Vision and Lil Twig both left-hand).
3. **Write** episodes/nXX_talk.json (who = ann, A, B; 10 to 13 short lines) and stories/nXX.py (shots). Shots in fight2.py: hit (react=0: he feels nothing, ghost=1: no glove), swing (md hit, miss, bored, fly), jab, windup, talk (mood smug, mad, afraid, bored, ow, glee, happy), stare (blink, wide, narrow, strain), round, dizzy, fall, lie, win. Either fighter can do everything. Never the same script twice.
4. `EP=nXX python3 fight2.py sheet` (every shot, build/sheet_nXX.jpg, 2 minutes), `EP=nXX ./sheet2.sh 1.2,5.3` for bigger ones. Then `EP=nXX ./film2.sh` in the background: about 18 minutes for 20 s.
5. `EP=nXX ./check.sh` (size, length, loudness about -15, picture sheet build/tile.jpg), then `python3 ready.py NUMBER "Winner" "trick" "caption line"`: puts the film on thumptown-videos, sets "ready" and pushes. Then the next fight.
**Care first, then the punch (from fight 6, 29 Dec 16:15; goal: maximise views).** Reason, real numbers: fight 1 opened with names and talk, 5.0 s watched; fight 2 opened on a punch, 4.1 s of about 20 s. A punch between strangers holds nobody. BlockyCky stories that open with a feeling or a strange rule were watched 13 to 16 s on the same platform. So:
- **First 2 seconds: one line, said and shown big, that makes people want one fighter to win or want to know how it ends.** No announcer names, no "round one" before it. The picture moves already (gloves up, a hit coming in slow motion that freezes).
- Test three openings, one per fight, and write down which: fight 6 STAKES ("He has never hit anybody. Today he has to."), fight 7 STRANGE RULE ("In Thump Town, every punch makes you say one true thing."), fight 8 SECRET ("Nobody told her who is under the other gloves."). Better lines are welcome, the three types stay.
- The promise of the first line is answered only in the last 3 seconds. Every round changes something about it: never two rounds with the same gag.
- One warm or surprising moment between the two fighters in every fight (respect after the knockout, helping the loser up). That is what people share; BlockyCky's most shared videos are warm.
- Names appear small in the bars, not as an opening card. Last caption line may say who to send it to ("Send this to someone who never gives up."), never a question.
- Length 25 to 35 s when the story needs it; no filler.
- Judge after 24 hours by seconds watched, share of the film watched, shares and follows, against 5.0 s (fight 1) and 4.1 s (fight 2). The best opening gets the next 3 of 4 fights, the fourth always tries something new. If none beats 6 s after fight 8, change the format itself (for example one ongoing story of one fighter through the tournament) and write why here. Results already shown stay.
**Shape of fights 2 to 5 (29 Dec, replaced by the rule above):** first frame = a punch landing with both names; 19 to 23 s; one gag told in every round and turned around in round three; no end card, the next fight is named over the loser's last line.
Voices (fixed): Mischief af_nicole, Big Blink am_fenrir, Triple Vision af_heart, Mane Event am_echo, Lil Twig af_sky, Tusk am_onyx, Uno am_liam, Sugar Wings af_bella, Viper af_bella, Big Ginger am_puck; speed and pitch are in the talk files.
## Effects (improved 28 Dec 22:40 after the owner asked for it; fight.py and engine.py have them, use them in EVERY fight from fight 2)
- Pain: `hurt` 0-1 bends the smile down (strength per fighter `hurtk` in the rig, look at stills until it is no smile any more), `shut=1` squeezes the eyes > <, `sleep=1` calm closed eyes. Fear: hurt .95, brow 1.3, ang -1.2. Never a smiling face on a hit or on "no".
- Hit: about 3 frames frozen at contact, camera punch-in, `sweat()`, shake, sound with a spray.
- Arms: `sleeve()` takes real cloth from the picture (`CLOTH_` in the rig: a flat piece without glove, pocket or print) with an elbow.
- Legs: `knee`, `hip`, `turn` in every wide shot; nobody stands still for more than a second.
- Fall: wobble, topple, bounce, dust ring, shaking ropes, 1.3 s. The name is big in the very first frame.
- One-eyed and three-eyed fighters: `shut` and lids work per entry in `eyes`; check them on stills first.
Next to improve: footwork between punches, faster films, a new knockout for every fight, a stronger winner pose. If the owner sends hurt / knocked out / winner pictures, use those.
## Post run
Lowest fight with state "ready" whose `at` has come (now + 20 minutes at most), one per run, always in order. Check get_action_history and log.json: never twice. Check the public link answers 200. facebook_organic_create_reel with the caption from log.json. Save post id, video id and time; state "posted". On an error read the history first, then one retry.
Caption (owner, 28 Dec 22:40: number them): ALWAYS start with the number. Format: "Fight 2 of 15 🥊 Mischief vs Big Blink", new line, one line that carries the joke or the threat without giving away the winner, empty line, 3 to 5 hashtags (#animation #3danimation #boxing #funny #thumptown). From tournament 2: "Tournament 2, fight 1 of 15". Quarter final, semi final and final are named too: "Fight 9 of 15, QUARTER FINAL". Same number in YouTube titles. No question at the end.
## SAME SETTINGS AS BLOCKYCKY (owner, 28 Dec 2026, 21:19: "check accounts in our niche and improve daily"). They start with the owner's word "post"
1. **Reach first.** Do what brings views, shares, likes, comments and follows; format, length, opening, pace, captions and times may all change with the evidence. The tournament, results and characters stay.
2. **Niche check every night**, noted in ACCOUNTS.md: 3 accounts per platform (Facebook, YouTube, Instagram, TikTok), other ones each night, none from the last 7 days. SAME CONTENT ONLY: animated 3D film-style characters in funny fights, versus videos or tournaments, vertical, active in the last 30 days.
   Never chosen by country; no real boxing clips, live skits, gameplay or general animation lists. Fewer than 3 found = say so, never fill up, never invent an account or a number.
   Per account: followers, best recent video, times its own normal, length, first line, first picture, ending. Take patterns only, never characters, stories, sounds or footage.
3. **Own numbers every night**, per platform: views, seconds watched, replays, likes, comments, shares, follows. Each new fight fixes one problem that the numbers show. Compare short and long, talk and action, openings.
4. **Every platform has its own times**, chosen again each day from its own numbers; never one video to all accounts at once. Facebook only for now; YouTube once the channel exists (not made for kids).
   **Every platform its own style (owner, 29 Dec 2026):** the result of a fight is the same everywhere, but length, opening, pace and caption follow what wins on THAT platform. Learn Facebook's style from its own numbers now; when YouTube starts, make its own cut and judge it separately.
5. **Fully automatic, no manual work and no questions** once the owner has said "post". Never late or missed on purpose; a failed post gets one retry after reading the history.
6. No question as the ending of a video. No bought views, no follow-for-follow, no copied material, no deleting or replying without the owner.
7. Write one dated lesson a day under "Lessons", only when real numbers show it.
## Lessons
- 29 Dec: fight 1 (30 s, opens with name cards and talk) was played 238 times but watched for only 5.0 s on average (02:20); 30 replays, no likes, comments, shares or follows after about 3 hours. So fights 2 to 5 open on a punch and are 19 to 23 s. Compare their seconds watched with 5.0. Too little data for the best posting time: the four planned times stay as a test.
- 29 Dec 16:10: fight 2 (opens on a punch, about 20 s): 251 plays, 4.1 s on average, 1 like after 5 hours. Fight 1 after 18 hours: 268 plays, 5.0 s, 0 likes. Shorter with a faster start did NOT help. Next test: a reason to care first (fights 6 to 8).
