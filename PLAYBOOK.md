# Thump Town (animated boxing tournament)
Project of the owner (Curio, Zimbabwe, phone only), 28 Dec 2026. Separate from BlockyCky, tech.cky, Boxbux and storytime007: no shared characters, accounts or schedules.
**The owner wrote "post" on 28 Dec 2026, 21:34: daily fights are on, without asking him each time. 21:44: "From now on you do all this automatically": make, check, post, learn, no questions.**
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
## Make run
1. `film/setup.sh` once. Pictures: film/art (1152x2048, left fighter A, right fighter B).
2. **Rig a pair** (EP=n02 and so on). `EP=n02 python3 prep.py art/02_...jpg` cuts the picture in layers; first change in a COPY of prep.py (prep_n02.py) the glove outlines `P`, the glove colour test `col`, and the lines for `A2`/`B1` (where a glove sticks out of the body); drop the repair of the half see-through glove if not needed. Look at build/prep.jpg: clean fighters without gloves, 4 clean gloves, an empty arena.
   Copy rigs/n01.py to rigs/n02.py and measure on enlarged face crops with a grid (4x, line every 20 px): lip line `mx,my`, mouth centre and width, eye outlines (top and bottom), lid colours, brows, neck pivot, sleeve and bar colours, names, next fight. One-eyed or three-eyed fighters: one or three entries in `eyes`. The snakes in engine.py body() belong to Viper only: make them depend on EP. Contact points of punches (`px,py` in fight.py) go on the cheek.
   Quarter finals and later: combine layers of two different pictures; the arena of either one is fine. Flip a fighter who stands on the wrong side.
3. **Write** episodes/n02_talk.json: names, talk, round 1, round 2, round 3, count, last word (15 short lines, 26-40 s). Copy fight.py to fight_n02.py and change the shot list `SH` and the story: another trick, another order of hits, sometimes a comeback, sometimes a clear win. Never the same script twice.
4. Look at about 30 stills (`python3 fight.py still 0.6,1.6,...`, small contact sheet) and fix: faces covered by text or gloves, cut edges, broken mouths, the fall. Then `film.sh` in the background (about 16 minutes for 30 s, two halves at once).
5. Check the finished film (picture sheet, length, sound level), copy it to branch thumptown-videos as t1-02.mp4, set state "ready" in log.json, push. Then the next fight.
## Effects (improved 28 Dec 22:40 after the owner asked for it; fight.py and engine.py have them, use them in EVERY fight from fight 2)
- Pain: `hurt` 0-1 bends the smile down (strength per fighter `hurtk` in the rig, look at stills until it is no smile any more), `shut=1` squeezes the eyes > <, `sleep=1` calm closed eyes. Fear: hurt .95, brow 1.3, ang -1.2. Never a smiling face on a hit or on "no".
- Hit: about 3 frames frozen at contact, camera punch-in, `sweat()`, shake, sound with a spray.
- Arms: `sleeve()` takes real cloth from the picture (`CLOTH_` in the rig: a flat piece without glove, pocket or print) with an elbow.
- Legs: `knee`, `hip`, `turn` in every wide shot; nobody stands still for more than a second.
- Fall: wobble, topple, bounce, dust ring, shaking ropes, 1.3 s. The name is big in the very first frame.
- One-eyed and three-eyed fighters: `shut` and lids work per entry in `eyes`; check them on stills first.
Next to improve: a crowd that reacts, footwork between punches, a new knockout for every fight, a stronger winner pose. If the owner sends hurt / knocked out / winner pictures, use those.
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
5. **Fully automatic, no manual work and no questions** once the owner has said "post". Never late or missed on purpose; a failed post gets one retry after reading the history.
6. No question as the ending of a video. No bought views, no follow-for-follow, no copied material, no deleting or replying without the owner.
7. Write one dated lesson a day under "Lessons", only when real numbers show it.
## Lessons
(none yet)
