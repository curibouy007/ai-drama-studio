
import streamlit as st
import json
import time
import sqlite3
from datetime import datetime, timedelta, time as dt_time
from zoneinfo import ZoneInfo
from google import genai
from supabase import create_client
import social_skills

st.set_page_config(page_title="AI Drama Studio", page_icon="🎬", layout="wide")

# ---------- CONFIG ----------
DB_PATH = "drama_studio.db"
TZ = ZoneInfo("Africa/Harare")

PLATFORMS = [
    "YouTube", "TikTok", "Instagram", "Facebook",
    "Rumble", "Snapchat Spotlight", "Patreon"
]

PUBLISHING_PLATFORMS = [
    "YouTube", "TikTok", "Instagram", "Facebook",
    "Rumble", "Snapchat Spotlight"
]

AI_MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]
# ---------- AI CONNECTION ----------
api_key = st.secrets.get("GEMINI_API_KEY", "")
client = genai.Client(api_key=api_key) if api_key else None

# ---------- SUPABASE CONNECTION ----------
supabase = None
supabase_error = None

try:
    supabase_url = st.secrets.get("SUPABASE_URL", "")
    supabase_key = st.secrets.get("SUPABASE_KEY", "")

    if supabase_url and supabase_key:
        supabase = create_client(supabase_url, supabase_key)
    else:
        supabase_error = "Supabase credentials are missing from Streamlit Secrets."
except Exception as exc:
    supabase_error = str(exc)


def save_production_job(title, story, platforms, video_format, production_plan):
    """Save a production job to the permanent Supabase queue."""
    if not supabase:
        raise RuntimeError(supabase_error or "Supabase is not connected.")

    job = {
        "title": title,
        "story": story,
        "platforms": platforms,
        "video_format": video_format,
        "production_plan": {
            "content": production_plan,
            "created_by": "AI Drama Studio"
        },
        "status": "queued"
    }

    result = supabase.table("production_jobs").insert(job).execute()
    return result.data


def get_production_jobs():
    """Retrieve recent cloud production jobs."""
    if not supabase:
        return []

    result = (
        supabase.table("production_jobs")
        .select("*")
        .order("created_at", desc=True)
        .limit(50)
        .execute()
    )
    return result.data or []


# ---------- LOCAL DATABASE ----------
def db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            script TEXT,
            format TEXT,
            setting TEXT,
            genre TEXT,
            created_at TEXT
        )""")

        conn.execute("""CREATE TABLE IF NOT EXISTS analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT,
            title TEXT,
            views INTEGER,
            likes INTEGER,
            comments INTEGER,
            shares INTEGER,
            avg_watch REAL,
            followers INTEGER,
            posted_at TEXT,
            recorded_at TEXT
        )""")

        conn.execute("""CREATE TABLE IF NOT EXISTS queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            platform TEXT,
            scheduled_at TEXT,
            status TEXT DEFAULT 'Planned',
            notes TEXT,
            attempts INTEGER DEFAULT 0,
            external_post_id TEXT,
            last_error TEXT,
            updated_at TEXT
        )""")

        existing = {
            row[1] for row in conn.execute(
                "PRAGMA table_info(queue)"
            ).fetchall()
        }

        for column, definition in {
            "attempts": "INTEGER DEFAULT 0",
            "external_post_id": "TEXT",
            "last_error": "TEXT",
            "updated_at": "TEXT"
        }.items():
            if column not in existing:
                conn.execute(
                    f"ALTER TABLE queue ADD COLUMN {column} {definition}"
                )

        conn.commit()


init_db()


# ---------- AI FUNCTIONS ----------
def ask_ai(prompt):
    if not client:
        st.error(
            "GEMINI_API_KEY is missing. Add it in Streamlit Secrets."
        )
        return None

    errors = []

    for model in AI_MODELS:
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text:
                    return response.text

                errors.append(f"{model}: empty response")
                break

            except Exception as exc:
                msg = str(exc)
                busy = "503" in msg or "UNAVAILABLE" in msg or "429" in msg

                if busy and attempt < 2:
                    time.sleep(4 * (attempt + 1))
                    continue

                errors.append(f"{model}: {msg[:150]}")
                break

    st.error("AI request failed: " + " | ".join(errors))
    return None


# ---------- SOCIAL SKILLS (AUTOMATIC) ----------
def run_social_package(story, platforms):
    """Apply the crosspost skill to a finished script, for each platform."""
    prompt = social_skills.build_prompt(
        "crosspost",
        "Master script to adapt for every selected platform:\n\n" + story,
        st.session_state.get("ss_voice", ""),
        "",
        platforms
    )
    return ask_ai(prompt)


# ---------- STORY DATABASE ----------
def save_story(title, script, fmt, setting, genre):
    with db() as conn:
        conn.execute(
            """INSERT INTO stories
            (title, script, format, setting, genre, created_at)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (
                title,
                script,
                fmt,
                setting,
                genre,
                datetime.now(TZ).isoformat(timespec="seconds")
            )
        )
        conn.commit()


def get_stories():
    with db() as conn:
        return conn.execute(
            "SELECT * FROM stories ORDER BY id DESC"
        ).fetchall()


# ---------- ANALYTICS DATABASE ----------
def get_analytics():
    with db() as conn:
        return conn.execute(
            "SELECT * FROM analytics ORDER BY id DESC"
        ).fetchall()


def save_analytics(data):
    with db() as conn:
        conn.execute(
            """INSERT INTO analytics
            (platform, title, views, likes, comments, shares,
             avg_watch, followers, posted_at, recorded_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                data["platform"],
                data["title"],
                data["views"],
                data["likes"],
                data["comments"],
                data["shares"],
                data["avg_watch"],
                data["followers"],
                data["posted_at"],
                datetime.now(TZ).isoformat(timespec="seconds")
            )
        )
        conn.commit()


# ---------- PUBLISHING QUEUE ----------
def get_queue():
    with db() as conn:
        return conn.execute(
            "SELECT * FROM queue ORDER BY scheduled_at"
        ).fetchall()


def save_queue(title, platform, when, notes):
    now = datetime.now(TZ).isoformat(timespec="seconds")

    with db() as conn:
        conn.execute(
            """INSERT INTO queue
            (title, platform, scheduled_at, status, notes, updated_at)
            VALUES (?, ?, ?, 'Planned', ?, ?)""",
            (
                title,
                platform,
                when.isoformat(timespec="minutes"),
                notes,
                now
            )
        )
        conn.commit()


def update_queue_status(queue_id, status, error=""):
    allowed = {
        "Planned", "Ready", "Publishing",
        "Published", "Failed", "Cancelled"
    }

    if status not in allowed:
        raise ValueError("Unsupported queue status")

    with db() as conn:
        conn.execute(
            """UPDATE queue
            SET status=?, last_error=?, updated_at=?
            WHERE id=?""",
            (
                status,
                error[:1000],
                datetime.now(TZ).isoformat(timespec="seconds"),
                int(queue_id)
            )
        )
        conn.commit()


# ---------- AUTOMATIC POST-TIME SELECTION ----------
def choose_post_time(platform, records):
    defaults = {
        "YouTube": (18, 0),
        "TikTok": (19, 0),
        "Instagram": (18, 30),
        "Facebook": (17, 30),
        "Rumble": (19, 30),
        "Snapchat Spotlight": (20, 0),
        "Patreon": (18, 0)
    }

    candidates = {}

    for row in records:
        if row["platform"] != platform or not row["posted_at"]:
            continue

        try:
            posted = datetime.fromisoformat(row["posted_at"])
            hour = posted.hour

            score = (
                row["views"]
                + 3 * row["likes"]
                + 5 * row["comments"]
                + 4 * row["shares"]
            )

            candidates[hour] = candidates.get(hour, 0) + score

        except Exception:
            pass

    if candidates:
        best_hour = max(candidates, key=candidates.get)
        return (
            best_hour,
            0,
            "Estimated from recorded performance by posting hour."
        )

    hour, minute = defaults[platform]

    return (
        hour,
        minute,
        "Initial test time; more performance data is needed."
    )


def next_slot(platform, records):
    hour, minute, reason = choose_post_time(platform, records)
    now = datetime.now(TZ)

    candidate = now.replace(
        hour=hour,
        minute=minute,
        second=0,
        microsecond=0
    )

    if candidate <= now:
        candidate += timedelta(days=1)

    return candidate, reason


# ---------- INVIDEO HANDOFF ----------
def make_handoff(story, production, aspect, style, voice):
    return {
        "project": "AI Drama Studio",
        "created_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "aspect_ratio": aspect,
        "visual_style": style,
        "voice_direction": voice,
        "script": story,
        "scene_production_plan": production,
        "important": (
            "This is a production brief, not a rendered video."
        )
    }


# ---------- SESSION ----------
if "current_story" not in st.session_state:
    st.session_state.current_story = ""

if "video_package" not in st.session_state:
    st.session_state.video_package = ""

if "social_package" not in st.session_state:
    st.session_state.social_package = ""

if "video_social" not in st.session_state:
    st.session_state.video_social = ""


def open_in_social_skills(text):
    st.session_state.ss_request = text
    st.session_state.page_nav = "Social Skills"


# ---------- NAVIGATION ----------
st.sidebar.title("🎬 AI DRAMA STUDIO")
st.sidebar.caption("Create • Produce • Plan • Learn")

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Dashboard",
        "Story Factory",
        "Video Studio",
        "Cloud Production Queue",
        "Publishing Planner",
        "Analytics",
        "AI Improvement",
        "Social Skills"
    ],
    key="page_nav"
)

st.sidebar.divider()
st.sidebar.caption("AI engine: Google Gemini")
st.sidebar.caption("Times: Africa/Harare")

if supabase:
    st.sidebar.success("Supabase connected")
else:
    st.sidebar.error("Supabase not connected")
    if supabase_error:
        st.sidebar.caption(supabase_error[:200])


# ---------- DASHBOARD ----------
if page == "Dashboard":
    st.title("🎬 AI Drama Studio")

    stories = get_stories()
    analytics = get_analytics()
    queue = get_queue()

    cloud_jobs = []
    if supabase:
        try:
            cloud_jobs = get_production_jobs()
        except Exception as exc:
            st.warning(f"Could not retrieve cloud jobs: {exc}")

    a, b, c, d = st.columns(4)

    a.metric("Stories", len(stories))
    b.metric("Analytics records", len(analytics))
    c.metric(
        "Open schedule items",
        sum(
            1 for q in queue
            if q["status"] in ("Planned", "Ready", "Publishing")
        )
    )
    d.metric("Cloud production jobs", len(cloud_jobs))

    st.subheader("Production pipeline")

    st.markdown("""
    1. **Story Factory** — generate original drama scripts.
    2. **Video Studio** — create detailed scene production plans.
    3. **Cloud Production Queue** — save jobs permanently in Supabase.
    4. **Publishing Planner** — automatically choose posting times.
    5. **Analytics** — record platform performance.
    6. **AI Improvement** — use results to improve future dramas.
    """)

    st.info(
        "Cloud production jobs are now stored in Supabase. "
        "An external worker still needs to connect the queue to InVideo "
        "before videos can be rendered automatically."
    )

    st.subheader("Recent stories")

    for s in stories[:5]:
        with st.expander(
            f'{s["title"]} — {s["created_at"][:16]}'
        ):
            st.write(
                s["format"],
                "•",
                s["setting"],
                "•",
                s["genre"]
            )
            st.markdown(s["script"])


# ---------- STORY FACTORY ----------
elif page == "Story Factory":
    st.title("✍️ Story Factory")

    st.write(
        "Generate original, believable drama for short-form "
        "or long-form video."
    )

    with st.form("story_form"):
        setting = st.selectbox(
            "Story setting",
            ["African", "International", "Mixed / Global"]
        )

        genre = st.selectbox(
            "Genre",
            [
                "Family secrets",
                "Love and betrayal",
                "Marriage and relationships",
                "Crime and mystery",
                "Revenge",
                "Rich and poor",
                "Inspirational human drama",
                "Social issues"
            ]
        )

        fmt = st.selectbox(
            "Format",
            [
                "YouTube Short (30–60 seconds)",
                "Long-form drama (8–15 minutes)"
            ]
        )

        style = st.selectbox(
            "Visual style",
            [
                "Realistic cinematic human drama",
                "Documentary-style drama",
                "Cinematic television drama"
            ]
        )

        idea = st.text_area(
            "Story idea or extra instructions",
            placeholder="Optional: describe the story you want."
        )

        auto_social = st.checkbox(
            "Also write the posts for each platform automatically",
            value=True
        )

        social_platforms = st.multiselect(
            "Platforms for the posts",
            social_skills.platform_names(),
            default=["YouTube", "TikTok", "Instagram", "Facebook", "Rumble"]
        )

        go = st.form_submit_button(
            "✨ GENERATE DRAMA",
            type="primary"
        )

    if go:
        prompt = f"""
Write a production-ready, original human drama.

Setting: {setting}.
Genre: {genre}.
Format: {fmt}.
Visual style: {style}.

User idea: {idea or "Invent a compelling original premise."}

STRICT QUALITY RULES:
- Check every character's age against the timeline.
- Keep names, ages, relationships, locations and dates consistent.
- Use realistic human behaviour and natural dialogue.
- For a 30–60 second Short, target 90–140 spoken words,
  3–6 scenes, and a strong first 2-second hook.
- For 8–15 minutes, create a complete multi-scene story.
- Avoid long exposition, repeated dialogue and filler.
- Give clear scene durations that add up to the runtime.

Return:
Title, hook, synopsis, character bible, timeline,
full scene-by-scene script, action, dialogue, voiceover,
sound cues, ending, thumbnail concept, description and hashtags.
"""

        with st.spinner("Writing and checking story consistency..."):
            result = ask_ai(prompt)

        if result:
            st.session_state.current_story = result
            st.session_state.video_package = ""

            title = "Drama " + datetime.now(TZ).strftime(
                "%Y%m%d-%H%M%S"
            )

            save_story(title, result, fmt, setting, genre)
            st.success("Story created and saved.")

            st.session_state.social_package = ""
            if auto_social and social_platforms:
                with st.spinner("Applying social skills for each platform..."):
                    package = run_social_package(result, social_platforms)
                if package:
                    st.session_state.social_package = package

    if st.session_state.current_story:
        st.divider()
        st.subheader("Current script")
        st.markdown(st.session_state.current_story)

        st.download_button(
            "Download script (.txt)",
            st.session_state.current_story,
            file_name="drama_script.txt",
            mime="text/plain"
        )

        st.button(
            "📣 Open this script in Social Skills",
            on_click=open_in_social_skills,
            args=(st.session_state.current_story,)
        )

        if st.session_state.social_package:
            st.divider()
            st.subheader("Posts for each platform")
            st.caption(
                "Written automatically by the Social Skills. "
                "Nothing is posted; copy what you want."
            )
            st.markdown(st.session_state.social_package)

            st.download_button(
                "Download platform posts (.txt)",
                st.session_state.social_package,
                file_name="platform_posts.txt",
                mime="text/plain"
            )


# ---------- VIDEO STUDIO ----------
elif page == "Video Studio":
    st.title("🎥 Video Studio")

    story = st.session_state.current_story

    if not story:
        st.info("Generate a story in Story Factory first.")

    else:
        style = st.selectbox(
            "Visual treatment",
            [
                "Realistic cinematic",
                "Natural documentary",
                "Television drama"
            ]
        )

        aspect = st.selectbox(
            "Format",
            ["9:16 vertical", "16:9 widescreen"]
        )

        voice = st.selectbox(
            "Voice direction",
            [
                "Natural African English",
                "International English",
                "Neutral English",
                "Multiple character voices"
            ]
        )

        if st.button(
            "BUILD VIDEO PRODUCTION PACKAGE",
            type="primary"
        ):
            prompt = f"""
Turn this script into a detailed AI-video production plan:

{story}

Format: {aspect}.
Visual style: {style}.
Voice direction: {voice}.

Provide:
- Numbered scenes with exact duration.
- One visual-generation prompt per scene.
- Consistent character appearance references.
- Action and dialogue/voiceover by speaker.
- Subtitle text.
- Camera movement and lighting.
- Sound effects and music cues.
- Transitions and final edit order.

Keep total runtime aligned with the script.
Do not claim a video has been rendered.
"""

            with st.spinner(
                "Building scene prompts and production plan..."
            ):
                result = ask_ai(prompt)

            if result:
                st.session_state.video_package = result
                st.session_state.video_social = ""

                with st.spinner("Writing titles, cover text and captions..."):
                    st.session_state.video_social = ask_ai(
                        social_skills.build_prompt(
                            "package",
                            "Script and production plan for the video:\n\n"
                            + story + "\n\n" + result,
                            st.session_state.get("ss_voice", ""),
                            "",
                            ["YouTube", "TikTok", "Instagram",
                             "Facebook", "Rumble"]
                        )
                    ) or ""

        if st.session_state.video_package:
            st.markdown(st.session_state.video_package)

            if st.session_state.video_social:
                st.divider()
                st.subheader("Titles, cover text and captions")
                st.markdown(st.session_state.video_social)
                st.download_button(
                    "Download titles and captions (.txt)",
                    st.session_state.video_social,
                    file_name="titles_and_captions.txt",
                    mime="text/plain"
                )

            handoff = make_handoff(
                story,
                st.session_state.video_package,
                aspect,
                style,
                voice
            )

            c1, c2 = st.columns(2)

            c1.download_button(
                "Download InVideo handoff (.txt)",
                "AI DRAMA STUDIO — INVIDEO HANDOFF\n\n"
                + story
                + "\n\nPRODUCTION PLAN\n"
                + st.session_state.video_package,
                file_name="invideo_handoff.txt",
                mime="text/plain",
                use_container_width=True
            )

            c2.download_button(
                "Download structured handoff (.json)",
                json.dumps(
                    handoff,
                    ensure_ascii=False,
                    indent=2
                ),
                file_name="invideo_handoff.json",
                mime="application/json",
                use_container_width=True
            )

            st.divider()
            st.subheader("Send to cloud production queue")

            job_title = st.text_input(
                "Episode title",
                value="New AI Drama Episode"
            )

            job_platforms = st.multiselect(
                "Target platforms",
                PUBLISHING_PLATFORMS,
                default=PUBLISHING_PLATFORMS
            )

            if st.button(
                "☁️ SEND PRODUCTION JOB TO SUPABASE",
                type="primary",
                disabled=not supabase or not job_title.strip() or not job_platforms
            ):
                try:
                    with st.spinner("Saving production job to cloud..."):
                        saved = save_production_job(
                            job_title.strip(),
                            story,
                            job_platforms,
                            aspect,
                            st.session_state.video_package
                        )

                    if saved:
                        st.success(
                            "Production job saved to Supabase successfully."
                        )
                        st.info(
                            "The job is queued. It has not yet been sent "
                            "to InVideo or rendered."
                        )
                    else:
                        st.warning(
                            "No job record was returned. Check Supabase."
                        )

                except Exception as exc:
                    st.error(f"Could not save production job: {exc}")

            if not supabase:
                st.warning(
                    "Connect Supabase in Streamlit Secrets before "
                    "sending cloud production jobs."
                )


# ---------- CLOUD PRODUCTION QUEUE ----------
elif page == "Cloud Production Queue":
    st.title("☁️ Cloud Production Queue")

    if not supabase:
        st.warning(
            "Supabase is not connected. Add SUPABASE_URL and "
            "SUPABASE_KEY in Streamlit Secrets."
        )
    else:
        try:
            jobs = get_production_jobs()
        except Exception as exc:
            jobs = []
            st.error(f"Could not retrieve cloud jobs: {exc}")

        st.metric("Jobs in cloud queue", len(jobs))

        if not jobs:
            st.info("No production jobs yet. Send one from Video Studio.")

        for job in jobs:
            label = (
                f'{job.get("title", "Untitled")} — '
                f'{job.get("status", "queued")}'
            )
            with st.expander(label):
                st.write("Platforms:", ", ".join(job.get("platforms") or []))
                st.write("Format:", job.get("video_format", ""))
                st.write("Created:", str(job.get("created_at", ""))[:16])
                plan = job.get("production_plan") or {}
                st.markdown(plan.get("content", ""))


# ---------- PUBLISHING PLANNER ----------
elif page == "Publishing Planner":
    st.title("🗓️ Publishing Planner")
    st.caption(
        "Plans posting times. Nothing is posted from here; "
        "mark items Published after you post them."
    )

    records = get_analytics()

    with st.form("plan_form"):
        plan_title = st.text_input("Video title")
        plan_platforms = st.multiselect(
            "Platforms",
            PUBLISHING_PLATFORMS,
            default=PUBLISHING_PLATFORMS
        )
        plan_notes = st.text_area("Notes (optional)")
        add = st.form_submit_button("Plan posting times", type="primary")

    if add:
        if not plan_title.strip() or not plan_platforms:
            st.warning("Enter a title and choose at least one platform.")
        else:
            for p in plan_platforms:
                when, reason = next_slot(p, records)
                save_queue(plan_title.strip(), p, when, f"{plan_notes} {reason}".strip())
            st.success("Posting times planned.")

    st.subheader("Schedule")
    queue = get_queue()

    if not queue:
        st.info("Nothing planned yet.")

    for q in queue:
        c1, c2, c3 = st.columns([4, 2, 2])
        c1.write(f'**{q["title"]}** — {q["platform"]}')
        c2.write(f'{q["scheduled_at"]} · {q["status"]}')
        new_status = c3.selectbox(
            "Status",
            ["Planned", "Ready", "Publishing", "Published", "Failed", "Cancelled"],
            index=["Planned", "Ready", "Publishing", "Published", "Failed", "Cancelled"].index(q["status"]),
            key=f'status_{q["id"]}',
            label_visibility="collapsed"
        )
        if new_status != q["status"]:
            update_queue_status(q["id"], new_status)
            st.rerun()


# ---------- ANALYTICS ----------
elif page == "Analytics":
    st.title("📊 Analytics")

    with st.form("analytics_form"):
        a_platform = st.selectbox("Platform", PLATFORMS)
        a_title = st.text_input("Video title")
        c1, c2, c3, c4 = st.columns(4)
        a_views = c1.number_input("Views", min_value=0, step=1)
        a_likes = c2.number_input("Likes", min_value=0, step=1)
        a_comments = c3.number_input("Comments", min_value=0, step=1)
        a_shares = c4.number_input("Shares", min_value=0, step=1)
        c5, c6 = st.columns(2)
        a_watch = c5.number_input("Average watch time (seconds)", min_value=0.0, step=1.0)
        a_followers = c6.number_input("Followers gained", min_value=0, step=1)
        a_posted = st.date_input("Posted on")
        a_hour = st.time_input("Posted at", value=dt_time(18, 0))
        save = st.form_submit_button("Save results", type="primary")

    if save:
        if not a_title.strip():
            st.warning("Enter a video title.")
        else:
            posted = datetime.combine(a_posted, a_hour).isoformat(timespec="minutes")
            save_analytics({
                "platform": a_platform,
                "title": a_title.strip(),
                "views": int(a_views),
                "likes": int(a_likes),
                "comments": int(a_comments),
                "shares": int(a_shares),
                "avg_watch": float(a_watch),
                "followers": int(a_followers),
                "posted_at": posted
            })
            st.success("Saved.")

    rows = get_analytics()
    st.subheader("Recorded results")

    if not rows:
        st.info("No results recorded yet.")
    else:
        st.dataframe(
            [dict(r) for r in rows],
            use_container_width=True
        )


# ---------- AI IMPROVEMENT ----------
elif page == "AI Improvement":
    st.title("🧠 AI Improvement")
    st.write(
        "Use your recorded results to get ideas for better dramas."
    )

    rows = get_analytics()

    if not rows:
        st.info("Record some results in Analytics first.")
    else:
        if st.button("Analyse my results", type="primary"):
            lines = "\n".join(
                f'{r["platform"]} | {r["title"]} | views {r["views"]} | '
                f'likes {r["likes"]} | comments {r["comments"]} | '
                f'shares {r["shares"]} | avg watch {r["avg_watch"]}s | '
                f'posted {r["posted_at"]}'
                for r in rows[:50]
            )
            prompt = f"""
Here are the recorded results of short drama videos:

{lines}

Say what is working and what is not, using only these numbers.
Do not invent numbers. Suggest five concrete changes for the next
episodes (hook, length, platform, posting time, story type).
If there is too little data to conclude something, say so.
"""
            with st.spinner("Analysing..."):
                result = ask_ai(prompt)
            if result:
                st.markdown(result)


# ---------- SOCIAL SKILLS ----------
elif page == "Social Skills":
    st.title("📣 Social Skills")
    st.caption(
        "Twelve skills for YouTube, TikTok, Instagram, Facebook, Rumble and Snapchat Spotlight. "
        "Adapted from youtube-agent-skill (MIT, by Jake Schincariol). "
        "They draft and analyse only. Nothing is posted from this page."
    )

    platforms = st.multiselect(
        "Platforms",
        social_skills.platform_names(),
        default=["YouTube", "TikTok", "Instagram", "Facebook", "Rumble"],
        key="ss_platforms"
    )
    skill = st.selectbox(
        "Skill",
        social_skills.skill_names(),
        format_func=social_skills.skill_label
    )
    st.caption(social_skills.skill_description(skill))

    if platforms:
        with st.expander("Platform notes used by the skills"):
            for name in platforms:
                st.markdown(f"**{name}** — {social_skills.PLATFORMS[name]}")

    voice = st.text_area(
        "Your voice profile (optional, improves every result)",
        height=140,
        key="ss_voice",
        placeholder="How you talk on camera, words you never use, who you talk to..."
    )
    with st.expander("Voice profile template"):
        st.code(social_skills.VOICE_TEMPLATE, language="markdown")

    cfg = social_skills.TOOLS.get(skill)
    tool_out = ""

    if cfg:
        st.subheader("Checker tool")
        if cfg["kind"] == "lines":
            tool_text = st.text_area(cfg["label"], height=120, key="ss_tool_text")
            thumb = ""
            if cfg.get("thumb"):
                thumb = st.text_input("Cover / thumbnail text (optional)", key="ss_thumb")
            if tool_text.strip():
                tool_out = social_skills.run_tool(
                    skill,
                    text=tool_text,
                    thumb=thumb or None,
                    platforms=platforms
                )
        else:
            up = st.file_uploader(cfg["label"], type=cfg["types"], key="ss_tool_file")
            tr = None
            if skill == "retention":
                tr_up = st.file_uploader(
                    "Transcript (optional)", type=["srt", "vtt"], key="ss_tool_tr"
                )
                tr = tr_up.getvalue() if tr_up else None
            if up:
                suffix = "." + up.name.rsplit(".", 1)[-1].lower()
                tool_out = social_skills.run_tool(
                    skill, data=up.getvalue(), suffix=suffix, transcript=tr
                )
        if tool_out:
            with st.expander("Tool output", expanded=True):
                st.code(tool_out)

    request = st.text_area(
        "What do you want?",
        height=140,
        key="ss_request",
        placeholder="Your idea, topic, script, notes or the question for this skill"
    )

    if st.button("Run skill", type="primary"):
        prompt = social_skills.build_prompt(skill, request, voice, tool_out, platforms)
        with st.spinner("Working..."):
            result = ask_ai(prompt)
        if result:
            st.markdown(result)
            st.download_button(
                "Download as text",
                result,
                file_name=f"{skill}.txt"
            )
