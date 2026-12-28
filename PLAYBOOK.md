# Thump Town (animated boxing tournament)
Brand new project of the owner (28 Dec 2026), YouTube + Facebook. Fully separate from BlockyCky, tech.cky, Boxbux and storytime007: no shared characters, accounts or schedules.
- Name chosen by Claude: Thump Town ("Bam" dropped: nickname of a real boxer). Facebook Page "Thump town" = facebook_organic 1525531440645825 (connected 28 Dec 2026, 19:47). YouTube: channel not created yet, Google is checking the owner's identity video. Videos: branch thumptown-videos.
- Format: 16 own fighters, bracket 16 > 8 > 4 > final (15 fights), one fight per video, 25-35 s: entrance, big slapstick hits, surprise, knockout. All ages: no blood, no injuries, no real boxers, clips, belts or brands.
- Fans pick their fighter in the comments; the favourite gets a small, openly explained boost next round. Never invent votes: count only real comments, and say so when there are none.
- Start: 1 fight a day. YouTube audience setting: not made for kids.
- Fighters so far (studio/ring.js): Granny Thunder, Big Biscuit, Tiny Rex, Mr. Monday. 12 to make.
- Pictures: SZ=1080,1080 ./stills.sh brand 0

## Tournament rules (owner, 28 Dec 2026)
- 16 fighters per season, knockout bracket, the winner always moves on until there is one champion (8 + 4 + 2 + 1 = 15 fights).
- Then a new season with 16 NEW fighters. The new champion fights the reigning champion in a SUPER FIGHT (video 16 of every season from season 2). The winner holds the Golden Glove, and so on for ever.
- **The fighters talk** (owner). Every fighter has a fixed voice and a fixed way of talking; mouths move with the sound (studio/talk.py, ENV).
- Results are written here before a fight is made and never changed afterwards.
## Season 1, round of 16
1 Granny Thunder - Big Biscuit | 2 Tiny Rex - Mr. Monday | 3 Professor Boom - Queen Bee | 4 Captain Nap - Sir Clank | 5 Robo Rusty - Doctor Ouch | 6 Chilli Charlie - Snowball | 7 Sister Sparkle - Coach Whistle | 8 DJ Bubbles - The Janitor
Quarter finals: winner 1 - winner 2, 3 - 4, 5 - 6, 7 - 8.
Results: fight 1 Granny Thunder (posted on Facebook 28 Dec 19:57, video 2238264013567696, OLD blocky look, 18.9 s).
## Making a fight
episodes/fNN_talk.json (cast + lines) > fNN.js (shots) > fNN_sound.py; ./stills.sh fNN times; python3 sheet.py build/sheet.jpg build/s_*.jpg; ./film.sh fNN (about 5 minutes for 19 s). Model: f01.
Voices: announcer am_michael, Big Biscuit am_onyx (lower), Granny bf_emma (higher).

## HOLD: new look waits for the owner's yes (28 Dec 2026, 20:04)
- Owner about fight 1: not satisfied. Wants better characters and effects, mouths that really move, more realistic, more cinematic, and a picture to judge BEFORE anything is made. Nothing is made or posted until he says yes. Both scheduled tasks are switched off until then.
- New look = studio3d/ (hero.js sculpts heads, bodies and gloves; fighters.js; arena.js; talkface.js moves lips and jaw with the voice). studio/ is the old look: do not use it for new fights.
- **Every fight has 3 rounds** (owner, 20:07), so videos get longer: about 45-60 s.
- Plan of the owner: 4 fights a day in the round of 16, then 2 a day down to the final. Dates move with the start.
- Filming costs about 3.6 s per frame per core at 1080x1920: about 45 minutes for a 50 s fight on 2 cores.
- 28 Dec 20:26: the owner sent a character sheet (polished studio-film cartoon teens, AI drawn) as the look he wants. STYLE reference only: never copy those characters, names or designs. The code-drawn 3D cannot reach that; he has to choose the route.

## THE LOOK (28 Dec 20:30, owner: "Exactly like these")
- The approved look is an AI-drawn studio-film cartoon picture of two fighters in the ring, brought to life by film/ (prep.py cuts the picture in layers with isnet-general-use.onnx, anim.py moves heads, jaws, lips, eyelids, gloves, camera). studio/ and studio3d/ are no longer used.
- One picture costs 12 vidIQ credits (vidiq_image_generate with a reference picture). 103 left on 28 Dec, 150 a month from 27 Jan. No free vidIQ video.
- Filming is fast: about 1.5 s a frame per core.
- Open: who drew the owner's original sheet (ask before posting those two), names (idea: Viper, Big Teal), the other 14 fighters, his yes on the test. The picture itself is not in this public repo.

## LINE-UP (owner's own Meta AI pictures, names approved 28 Dec 21:16)
Tournament 1, round one: 1 Viper - Big Ginger | 2 Mischief - Big Blink | 3 Triple Vision - Mane Event | 4 Lil Twig - Tusk | 5 Uno - Sugar Wings | 6 Stormy - Mossy | 7 Cherry Bomb - Tangerine Tank | 8 Scales - Goggles. Quarter finals: winners 1-2, 3-4, 5-6, 7-8.
Tournament 2: Half Horn - Miss Stampede | Plum Crazy - Ram Jam | Third Eye - Blue Monday | Firecracker - Grins | Captain Worry - Stinger | Sour Apple - Daisy Doom | Hoofbeat - Lady Riot | Lunchbox - Queen Claw. Before using: Blue Monday, Grins, Captain Worry need other colours (too close to a film character); paint out the drink logo on Firecracker and Lady Riot.
The old line-up (Granny Thunder and so on) is dropped. **NOTHING is posted until the owner writes "post".** Result fight 1: Big Ginger wins in round 3.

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
