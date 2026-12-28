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
Results: fight 1 Granny Thunder (made, not posted: build/f01.mp4, 18.9 s).
## Making a fight
episodes/fNN_talk.json (cast + lines) > fNN.js (shots) > fNN_sound.py; ./stills.sh fNN times; python3 sheet.py build/sheet.jpg build/s_*.jpg; ./film.sh fNN (about 5 minutes for 19 s). Model: f01.
Voices: announcer am_michael, Big Biscuit am_onyx (lower), Granny bf_emma (higher).
