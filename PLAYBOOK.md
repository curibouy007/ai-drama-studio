# Why It Failed: playbook
YouTube channel UCbr0qPvAuDCmZWTKN4_vcCw ("why it failed", @whyitfailedstories-w3i). Owner: Curio (Zimbabwe, phone only). On 29 Dec 2026 he put Claude in charge of topics, scripts, thumbnails, times and posting, without asking him, and asked for 4 posts a day.
Separate from BlockyCky, Boxbux, Thump Town and tech.cky: never touch those channels or their branches. Only branch `why-it-failed` of this repo.

## What we post
4 a day (owner changed the mix on 29 Dec 2026): 2 long videos (10 minutes or more, 16:9; see Length) + 2 Shorts (30 to 55 seconds, 1080x1920), each Short a complete true story or one surprising fact of its own, not a trailer. At most 1 of the 2 comes from one of that day's long videos; the other is a different failure. The 2 long videos of a day are about different industries.
Topics: failed companies, inventions, products and engineering disasters. Mix eras, countries and industries. log.json lists what is done: never repeat one.
Length (owner, 29 Dec 2026): after Kodak every long video is at least 10 minutes, going up towards 20 if it is going well. Going well means the last 3 long videos with at least 500 views each hold about 40% or more average percentage viewed: then add 2 to 3 minutes. If they hold less, stay at 10 to 11 and fix the opening first. Fill the time with more story, people, turning points and evidence, never with repetition. About 150 spoken words a minute at this voice: 10 minutes is about 1,550 words. Over 15 minutes needs a phone-verified channel: keep to 14:50 at most until set_thumbnail works.
Quality comes first. YouTube does not pay for near-identical template videos: every long video needs its own argument (a twist on the version people know), its own drawings and its own scene order. If a long video cannot be good that day, finish it the next night, post Shorts meanwhile and say so. Never pad.

## Owner requests (these come before any other topic; mark each DONE with the video id)
- For Thursday 31 Dec 2026, long video, 19:30 Harare: the Mars Climate Orbiter (NASA, lost September 1999). The owner asked for it on 29 Dec after seeing the Short's title. This is the one allowed exception to "never repeat a topic": the Short OQt83pLhfwU (30 Dec 16:40) covers only the outline. The long video is one of that day's 2 long videos and needs its own argument, beyond "someone mixed up units": the warning signs during the months of flight, how the navigators' worry got lost, the pressure of "faster, better, cheaper", the last hours, what the investigation board really blamed, and what it did to Mars Polar Lander weeks later. Start from the three sources in log.json (mars-climate-orbiter), read them again and add more. New drawings, not the Short's scenes. The other long video that day must be a different industry (not space). None of that day's Shorts is about it. STATUS: to do.
- Format test (owner, 30 Dec 2026): the finished Short in videos/marshall is one of the 2 Shorts for Friday 1 Jan 2027, 12:20 Harare. Upload it FIRST in the next run, once, with every field of videos/marshall/upload.json (check list_videos before). Make only the other 3 posts of that day. Then write its id in log.json and mark this DONE. STATUS: to do.
  What is tested: the true-story pattern the owner liked (seen in one Ricks Clips Short with 38M views): an odd action in the first second, "You see," plus the stakes, authority sure he is wrong, trouble builds, payoff at the end; a new shot about every 2 to 3 seconds, hard cuts, faces with expressions (this replaces "faceless" for this test only). Original characters only: never copy that channel's characters, scripts or pictures. Compare its average percentage viewed with the other Shorts once each has about 500 views; keep the format only if it holds viewers better. Tools: maker/marshall, maker/render-cuts.js (render.js with hard cuts), optional fx.json read by mix.py.

## Facts
Every date, number and quote needs a page read that day; two sources for anything surprising or damaging. No source, no claim. Living people: only what reliable sources state; no accusations beyond court or official findings. Disasters with deaths: respectful, no jokes, no graphic pictures. Sources go in the long video's description. No web links in descriptions until the owner's phone is verified (he asked on 29 Dec 2026; set_thumbnail working is the sign): name each source by publisher and article title instead, and keep the links in log.json. Say in the description that AI helped, including the voice.
Drawings of people are generic, faceless figures. No logos, no real footage, no copied pictures or characters, no copyrighted music.

## How videos are made (free, no credits)
`maker/` has the tools used for Kodak:
- `tts.py`: narration with Kokoro (pip: kokoro-onnx soundfile). Model files: github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0 (`kokoro-v1.0.onnx` saved as k.onnx, `voices-v1.0.bin` as v.bin). Voice bm_george. It reads script.py and writes voice.wav and tl.json (start time of every line). An 8 minute script takes about 7 minutes: run it in the foreground with a long timeout.
- `lib.js`: drawing helpers (@napi-rs/canvas): people, cameras, buildings, money, charts, tags. Add new helpers for each story.
- `kodak/scenes.js`: example of scenes timed to the lines. `render.js`: `still out.jpg id@sec ...` for checks, `go 0 1 2` for scene files; run two processes at once.
- `mix.py`: soft music and effects, voice always on top. Final sound: loudnorm I=-14 TP=-1.5.
They expect: a work folder with script.py, tts.py, mix.py, tl.json, and a subfolder `r` with lib.js, scenes.js, render.js and the two .ttf files.
For Shorts use a 1080x1920 canvas, text of at least 80 px, nothing important in the bottom 350 px or the right 130 px, hook in the first 2 seconds, burnt-in short captions.
Look: yellow F4B81C, ink 15130F, red D6311F, cream F4EAD3, teal 1F6F78; thick black outlines; Anton for headlines.
Before rendering look at stills of every scene: no overlaps, no cut-off words, nothing invisible. After rendering check length, sound and a contact sheet.
Thumbnail (1280x720 JPG): 2 or 3 huge words + one drawing, readable at phone size.

## Publishing
Lead time (owner, 29 Dec 2026): every video is uploaded and scheduled about 24 hours or more before it goes public, so YouTube can finish its checks and HD processing first. Each run therefore makes the 4 posts for the TARGET DAY: the first day from tomorrow (Harare date) that does not yet have its 4 posts scheduled. Look at list_videos and log.json to find it. If the target day is more than 2 days ahead, make nothing and say so. If it already has some of its 4, make only the missing ones. If a run was missed and today has no posts left, do not rush: carry on with the target day.
At the start of each run also check the videos already waiting: if one shows a rejection, a failed upload or the wrong time, fix it or report it.
Connector "My YouTube" only, always with channel_id UCbr0qPvAuDCmZWTKN4_vcCw. Files go in `videos/<slug>/` on this branch; use raw.githubusercontent.com links with the commit hash. A file must stay under 95 MB. When the branch passes 1 GB, delete video files older than 14 days that are already on YouTube.
Upload with publish_at, spread over the target day, from the channel's own best hours once there is data (start: Shorts 12:20 and 23:10, long videos 16:40 and 19:30, Harare time). Check list_videos first and after: nothing twice, all scheduled. made_for_kids false. contains_synthetic_media false for drawn cartoons, true for anything realistic.
Try set_thumbnail on the long video. A 403 means the owner has not verified his phone number yet (youtube.com/verify): say it once in the report and go on.
Playlists: long videos about companies go in "Why Big Companies Failed" (PLPlRGwlWlBEI) with add_to_playlist; make a new playlist when 3 or more videos share another theme.
Never delete videos. Never reply to comments. Never buy views or subscribers.

## Learning
Each night read list_videos and get_analytics. Compare topics, titles, hooks, lengths. Under about 500 views on a video is too little to judge. Change one thing at a time and write it in the "lessons" list of log.json with the numbers. Targets: 1,000 subscribers and 4,000 long-form watch hours in a year.
