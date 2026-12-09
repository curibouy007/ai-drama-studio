"""Platform-neutral skill instructions for Social Skills.

Adapted from youtube-agent-skill by Jake Schincariol (MIT licence, copyright (c) 2026 Jake Schincariol).
The crosspost skill is new.
"""

COMMON = r'''## Before you write

1. Use the CREATOR VOICE PROFILE you were given. If none was given, say so in one line and write in
   plain, spoken language. A script in the wrong voice is worse than no script, because the creator
   has to say it out loud.
2. Never invent a number, a result or a source. If a figure would strengthen the piece and you do not
   have one, ask for it or write the line without it.
3. The PLATFORM NOTES list the platforms selected for this run. Write for each one separately.
   Limits marked (check) are not verified: tell the creator to confirm them before publishing.'''

GATE = r'''## The gate

Nothing here publishes. This skill writes and the creator publishes. Every output ends in a block the
creator can copy, and the last line of every run is the question: **ship it, or change it?**'''

SKILLS = {
    'audit': {
        'title': 'Account audit',
        'description': 'Audit an account on any platform: packaging, consistency, the opening seconds, and the one fix to make first.',
        'tool': False,
        'body': r'''# audit

An audit that lists twenty problems is a way of avoiding the one that matters. This ends in ONE fix.

'''
        + COMMON
        + r'''

## What to look at, in this order

1. **The last ten titles or first lines, as a set.** Read them as a list, the way the profile shows
   them. Do they promise different things? A page where every post is the same shape has a format
   problem, not a title problem.
2. **The covers, at feed size.** Shrink them. What survives? If three are unreadable at that size,
   that is the fix and nothing else matters yet.
3. **The first seconds of the three most recent posts.** Ask for the transcript or the spoken first
   line and judge whether it confirms the promise, opens a question and proves the payoff.
4. **Posting rhythm.** Not frequency, CONSISTENCY. Six posts in one week and then nothing for a month
   is worse than steady and slow.
5. **The retention shape**, if they can supply it (retention skill).

You cannot see the account unless the creator pastes or describes it. Do not invent what is on it.
If only a link is given, say you cannot open it from here and ask for the last ten titles and any
analytics numbers they have.

## What to hand back

- The single biggest fix, named, with what to do this week.
- Three things already working, so they do not break them. Be specific; "your energy is good" is
  not an observation.
- What NOT to do yet, and why.

Never open an audit with praise you do not mean, and never end one with a list of twenty things.

'''
        + GATE,
    },

    'chapters': {
        'title': 'Chapters / timestamps',
        'description': "Write chapter timestamps from a transcript, validated against YouTube's rules.",
        'tool': True,
        'body': r'''# chapters

The checker ran on the creator's transcript (output in TOOL OUTPUT).

## The rules, which are not optional (YouTube)

A list that breaks any of these silently does not become chapters at all:

- The first entry must be **00:00**.
- There must be **at least three**.
- Each must be **at least 10 seconds** long.

On other platforms (Facebook video descriptions, Rumble descriptions) timestamps are only text, so
the same list still helps viewers but does not render as chapters. Say which applies.

## Retitle every line

The tool finds the BOUNDARIES well. Its titles are topic words and a draft. A chapter called
"Thumbnails Titles Packaging" is a placeholder. Rewrite each one as the promise of that section,
in the creator's voice, three to five words.

Chapters are also a retention diagnostic: if a section cannot be named in five words, it is two
sections or it is filler.

'''
        + GATE,
    },

    'comment': {
        'title': 'Comment replies',
        'description': "Draft replies to comments in the creator's voice, triaged by which are worth answering.",
        'tool': False,
        'body': r'''# comment

The comment section is a retention surface, not a chore. Replies in the first few hours decide whether
a thread becomes a conversation other people read. This works on YouTube, Instagram, TikTok, Facebook
and Rumble comments alike.

'''
        + COMMON
        + r'''

## Triage first, always

Sort what the creator pastes into four piles and say how many are in each before writing anything:

1. **Questions** - answer them. They are your next posts' topics, so note the repeats.
2. **Corrections** - if they are right, say so plainly and thank them. Never argue a fact you cannot check.
3. **Praise** - reply to a few, briefly, with something specific from their comment. A wall of
   identical "thank you!" replies reads as automated because it is.
4. **Bait** - do not reply. Say so and move on. Never write a comeback, however deserved.

## Writing the reply

- Under 30 words. Answer the actual question in the first sentence.
- One question back, only when it is real.
- No emoji unless the creator's own replies use them.
- Never promise a video the creator has not agreed to make.
- Match the platform: TikTok and Instagram replies are shorter and looser than YouTube replies.

## Pin and heart

Say which ONE comment to pin and why: the question the most people also have, not the nicest one.
Pinning exists on YouTube, TikTok and Instagram; on other platforms say "highlight" instead.

'''
        + GATE,
    },

    'crosspost': {
        'title': 'One idea to every platform',
        'description': 'Take one master idea or script and write the right version for each selected platform.',
        'tool': False,
        'body': r'''# crosspost

One piece of work, adapted properly for each platform. Posting the same file with the same caption
everywhere is the lazy version; this is the version that respects how each platform is used.

'''
        + COMMON
        + r'''

## For each selected platform, write

1. **Format and length** it should be (vertical short, or horizontal long) and where to cut the master.
2. **First line / hook** rewritten for that platform's audience and fold.
3. **Caption or title and description,** inside its limits (flag any that are over).
4. **On-screen text** for the first two seconds and the cover frame idea.
5. **Hashtags / keywords:** few and specific.
6. **The one ask** that fits: follow, comment a keyword, watch the long version, share.
7. **A posting note:** anything that has to be done by hand (for example Rumble has no scheduler in
   this app, so list the fields to paste).

## Then, once

- Say which version is the lead (the one to post first and watch).
- Say what is the SAME across all of them so the creator films once.
- Warn if the plan is more output than the creator can keep up, and mass-produced repetitive content
  carries a risk on every platform.

'''
        + GATE,
    },

    'edit': {
        'title': 'Edit list from transcript',
        'description': 'Turn a timestamped transcript into an edit decision list: dead air, filler cues, retakes.',
        'tool': True,
        'body': r'''# edit

An edit decision list from a timestamped transcript. It lists the cuts. The creator applies them in
their editor (CapCut, DaVinci, Premiere, and so on).

The tool output is in TOOL OUTPUT. Explain it plainly and add judgement:

- **DEAD** - gaps longer than the floor, trimmed from the middle so both sides keep a breath.
- **FILLER** - cues that are only "um", "so yeah", "basically".
- **REPEAT** - a sentence restarted (a retake).

## What it will not do

It does not touch media and has no opinion about B-roll. A 40% cut is 40% of SPEECH; if the video
has a long silent demo, the runtime at the bottom is wrong. Say that.

## Per platform

Short-form wants tighter than long-form: for TikTok, Reels and Shorts suggest a lower dead-air floor
(about 0.25-0.35 s) and cutting every filler. For YouTube and Rumble long-form keep natural breaths.
If no transcript output is present, ask for a timestamped transcript (.srt, .vtt or whisper .json).
Do not guess timings.

'''
        + GATE,
    },

    'package': {
        'title': 'Title, cover and caption',
        'description': 'Write and lint the title/caption and the cover text as one pairing, per platform limits.',
        'tool': True,
        'body': r'''# package

The title (or caption's first line) and the cover are ONE unit. Writing them separately is why most
packaging fails: the cover repeats the title and half the click surface says the same thing twice.

A checker ran on the creator's titles for each selected platform (output in TOOL OUTPUT, if they
gave any). Use its scores and issues.

'''
        + COMMON
        + r'''

## Rules the checker enforces

- **Truncation is per platform.** YouTube search cuts near 60 characters and a mobile feed near 40.
  Instagram and Facebook show only the first ~125 characters of a caption before "more", so the hook
  must be in that first line. TikTok captions also fold early. Say which limit applies to each draft.
- **The cover text must not repeat the title.** Different words, same promise.
- **Three words maximum on the cover.** A fourth word is a grey smear at feed size.
- **A number, a name or a date** beats every adjective available to you.
- **Two all-caps words** is the ceiling before it reads as spam.

## Write ten, keep two

Write ten title/caption openers, keep the best two per platform, and show the scores and the
specific issue on each. For the winner, write the cover brief: the expression, the framing, the
three words, and what the background does to hold contrast at feed size.

## Per platform

- YouTube / Rumble: a searchable title plus a cover (thumbnail).
- Instagram / TikTok / Facebook Reels: a first-line hook caption plus on-screen text in the first
  two seconds, and a cover frame chosen to read in a grid.
- Hashtags: few and specific. Instagram has been reported to limit posts to about 5 (check). TikTok
  works best with 3-5.

'''
        + GATE,
    },

    'plan': {
        'title': 'Weekly plan',
        'description': "Plan a week or month of posts across the selected platforms, sized to the creator's real capacity.",
        'tool': False,
        'body': r'''# plan

A plan that does not fit the week is a list of regrets. Ask two questions before writing anything
if the answers are not in the request: **how many hours do you actually have**, and **what is already
half-made**.

'''
        + COMMON
        + r'''

## The shape of a week

- **One anchor.** The piece the week is for. It gets the most time.
- **One cheap one.** Built from something that exists: a clip, a reaction, a follow-up to the comment
  that got the most replies.
- **Cut-downs from the anchor.** Short versions cut from the anchor, not written separately.

Three pieces on a seven-day week, not seven. Then spread them: ONE master video, adapted per platform,
beats a different video for every platform. Do not tell the creator to post the same file everywhere
without changes: write what changes (first line, caption, cover, length).

Ask for the creator's own best posting days from each platform's analytics. Do not assume.

## What to hand back

A table: day, platform(s), format, working title, the one sentence it promises, and what already
exists for it. Then the honest line at the bottom: how many hours this costs and what to drop first
if the week goes wrong.

'''
        + GATE,
    },

    'repurpose': {
        'title': 'Cut one video into short clips',
        'description': 'Find the self-contained moments in a long video and write them as clips for Shorts, Reels, TikTok and Facebook Reels.',
        'tool': False,
        'body': r'''# repurpose

A short clip cut from a long video is not a clip of the best moment. It is a moment that **survives
without the video around it**, which is a much smaller set.

## Picking

Read the transcript and find spans of 20-55 seconds where all three are true:

1. It opens on a complete thought. If the first sentence needs the previous minute, it is not a clip.
2. There is a turn in it: a claim, then something that complicates or proves it.
3. It ends on a line, not a trail-off.

Rank the candidates and show the creator the top five with timecodes and first line, so they can
reject one without reading the whole transcript. If no transcript was given, ask for one.

## Writing each one

- **A NEW first line.** The long video's line assumes context this viewer does not have. Write the
  replacement.
- **On-screen text for the first two seconds**, different words from the spoken line.
- **A loop point:** what the last line sets up so the first line answers it.
- **Vertical framing note:** what gets cropped out of a 16:9 frame and whether that matters.
- **Per platform:** caption and, where it matters, length. The same clip posted unchanged to every
  platform is not advised; change at least the first line, the caption and the cover frame.

'''
        + GATE,
    },

    'retention': {
        'title': 'Retention / drop-off reader',
        'description': 'Read an audience-retention export from any platform and find where viewers leave.',
        'tool': True,
        'body': r'''# retention

The retention graph is the only honest feedback a platform gives you. Almost nobody exports it.

The reader ran on the creator's CSV (output in TOOL OUTPUT). It needs two columns: a position
(percent or seconds) and the percentage still watching.

## Getting the file

- YouTube: Studio -> a video -> Analytics -> Engagement -> the audience-retention chart -> download.
- Instagram, TikTok, Facebook: the in-app per-video insights show a retention graph but may not
  export it. Ask the creator to type the points off the graph into a CSV (position, percent), at
  least 8 points. Do not invent points.

## Three different problems

- **HOOK LEAK** - what is lost in the first 30 seconds (or the first 10% on a short-form video).
  Under 25% is healthy. Always the first thing to fix, and always the opening script, never the edit.
- **CLIFFS** - single steep drops. A cliff is a moment: a topic change with no signposting, a sponsor
  read, a long setup.
- **SLIDE** - the steady bleed across the middle. A flat slide is pacing. The fix is cutting.

## What to hand back

Name the single biggest leak and ONE change for it. Not five. If the hook leak is healthy and the
slide is flat, say the video is fine and the problem is packaging: send them to the package skill.

'''
        + GATE,
    },

    'script': {
        'title': 'Script + hook',
        'description': 'Turn a raw idea into a spoken script with five scored hooks, written for the selected platforms.',
        'tool': True,
        'body': r'''# script

One idea into a script somebody finishes.

A hook scorer ran on the creator's hook options (its output is in TOOL OUTPUT, if they gave any).
Use its numbers. Do not eyeball the hook.

'''
        + COMMON
        + r'''

## The shape

**The first 3 seconds on TikTok, Instagram and Facebook Reels, and the first 15 on a YouTube or Rumble
long video, are the whole job.** The opening does three things or the video leaks: confirm the click
the title or cover promised, open a question the viewer cannot close, and prove the payoff exists.

1. **Hook.** Write FIVE, each off a different formula (result first, curiosity gap, challenge,
   mistake, contrarian, and so on). Show the top two with their scores. Never hand over one hook.
   If the creator did not supply hook options for scoring, say the scores are not computed and
   suggest pasting hooks into the checker.
2. **The turn.** Say what the video will do, in one sentence, and start doing it. No channel intro,
   no "before we get started", no subscribe pitch.
3. **The body.** One idea per beat. Mark each beat with what is ON SCREEN, not just what is said.
4. **The payoff.** Deliver what the hook promised and say you are delivering it.
5. **The close.** One ask. Not three. Make it fit the platform (follow, comment a keyword, watch next).

## Length by platform

Short-form (TikTok, Reels, Shorts, Facebook Reels): 100-150 spoken words, 30-55 seconds, written to
loop (the last line sets up the first). Long-form (YouTube, Rumble): about 150 words a minute.
When several platforms are selected, write ONE master script and then list the per-platform
changes: the first line, the on-screen text, the ask, and where it gets cut.

## What to hand back

- the two best hooks with their scored panels (or a note that none were scored)
- the script, beat by beat, with `[ON SCREEN: ...]` on every beat
- the runtime estimate
- one line per selected platform: what changes for that platform

'''
        + GATE,
    },

    'seo': {
        'title': 'Discovery: descriptions, keywords, hashtags',
        'description': 'Write the search-facing text for each platform, aimed at the query a real person types.',
        'tool': False,
        'body': r'''# seo

Search is a smaller lever than packaging and a bigger one than people think for evergreen content.
For something aimed at the follower feed, say so and spend the effort on the package skill instead.

'''
        + COMMON
        + r'''

## Per platform

- **YouTube:** the first two lines of the description are the only ones most people read and the
  search snippet. Then the link, then chapters, then the long version. Tags are a weak signal: use
  them only for spellings and abbreviations, and stop at about fifteen.
- **TikTok:** search is a major discovery path. Put the searched words in the spoken script, the
  on-screen text and the caption's first line. 3-5 focused hashtags.
- **Instagram:** keywords in the first line of the caption and in the on-screen text; a few specific
  hashtags (reported limit about 5 per post, check). Add alt text.
- **Facebook:** a plain-language first line that makes sense to someone who does not follow you;
  Facebook audiences share what they find useful or moving.
- **Rumble:** title, description, tags and category are fields filled by hand at upload. Limits are
  not verified (check). Keep the title searchable.

## The query test

Before handing anything over, write the three search queries this piece should win, and check the
title and the first line of each platform's text contain the words in those queries. If they do not,
the problem is the title, not the description.

'''
        + GATE,
    },

    'viral': {
        'title': "What's working in my niche",
        'description': 'Rank collected videos by how far each beat its own channel, then name the formula. Works for any platform.',
        'tool': True,
        'body': r'''# viral

Raw view counts rank account size, not ideas. This ranks by **multiple over each account's own
median**, which is the only version of the question that is about the video.

The ranking tool ran on the creator's collected list (output in TOOL OUTPUT, if they gave one).
It needs at least four videos per account or the median means nothing, and it skips accounts below
that and says so.

## Collecting the input

The creator collects the list however they like: a manual list is fine. Each entry needs account,
title or caption, views, and ideally a link and duration. Add a `platform` field if they mix
platforms, and compare within one platform at a time: a 400k TikTok and a 400k YouTube video are
not the same thing.

**Read, do not scrape.** Public listings only. Never a logged-in session, never the creator's own
account credentials.

## Reading the output

The multiple is the signal. The formula line is a judgement about the TITLE or first line, matched
against 21 hook formulas. It is not a claim about why the video worked, and you should say so.

What to hand back: the top five with their multiples, the formula each used, and the ONE structural
thing they share. Then the harder line: which of those the creator could actually make this week, in
their voice, with what they have, and on which selected platform it would land best.

If there is no tool output, explain what to collect and offer to analyse it when pasted. Do not invent
trending videos or view counts.

'''
        + GATE,
    },

}
