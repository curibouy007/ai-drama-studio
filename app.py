import json
import sqlite3
from datetime import datetime, timedelta, time as dt_time
from zoneinfo import ZoneInfo

import streamlit as st
from google import genai

st.set_page_config(page_title="AI Drama Studio", page_icon="🎬", layout="wide")

DB_PATH = "drama_studio.db"
TZ = ZoneInfo("Africa/Harare")
PLATFORMS = ["YouTube", "TikTok", "Instagram", "Facebook", "Rumble", "Snapchat Spotlight", "Patreon"]
AI_MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

api_key = st.secrets.get("GEMINI_API_KEY", "")
client = genai.Client(api_key=api_key) if api_key else None


def db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT, script TEXT, format TEXT, setting TEXT,
            genre TEXT, created_at TEXT
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT, title TEXT, views INTEGER, likes INTEGER,
            comments INTEGER, shares INTEGER, avg_watch REAL,
            followers INTEGER, posted_at TEXT, recorded_at TEXT
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT, platform TEXT, scheduled_at TEXT,
            status TEXT DEFAULT 'Planned', notes TEXT,
            attempts INTEGER DEFAULT 0, external_post_id TEXT,
            last_error TEXT, updated_at TEXT
        )""")
        columns = {row[1] for row in conn.execute("PRAGMA table_info(queue)").fetchall()}
        migrations = {
            "attempts": "INTEGER DEFAULT 0",
            "external_post_id": "TEXT",
            "last_error": "TEXT",
            "updated_at": "TEXT",
        }
        for name, definition in migrations.items():
            if name not in columns:
                conn.execute(f"ALTER TABLE queue ADD COLUMN {name} {definition}")
        conn.commit()


init_db()


def ask_ai(prompt):
    if not client:
        st.error("GEMINI_API_KEY is missing. Add it in Streamlit Cloud → App settings → Secrets.")
        return None
    errors = []
    for model in AI_MODELS:
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            if response.text:
                return response.text
            errors.append(f"{model}: empty response")
        except Exception as exc:
            errors.append(f"{model}: {exc}")
    st.error("AI request failed: " + " | ".join(errors))
    return None


def get_stories():
    with db() as conn:
        return conn.execute("SELECT * FROM stories ORDER BY id DESC").fetchall()


def save_story(title, script, fmt, setting, genre):
    with db() as conn:
        conn.execute(
            "INSERT INTO stories (title, script, format, setting, genre, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (title, script, fmt, setting, genre, datetime.now(TZ).isoformat(timespec="seconds")),
        )
        conn.commit()


def get_analytics():
    with db() as conn:
        return conn.execute("SELECT * FROM analytics ORDER BY id DESC").fetchall()


def save_analytics(data):
    with db() as conn:
        conn.execute("""INSERT INTO analytics
            (platform, title, views, likes, comments, shares, avg_watch, followers, posted_at, recorded_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (
                data["platform"], data["title"], data["views"], data["likes"],
                data["comments"], data["shares"], data["avg_watch"],
                data["followers"], data["posted_at"], datetime.now(TZ).isoformat(timespec="seconds"),
            ))
        conn.commit()


def get_queue():
    with db() as conn:
        return conn.execute("SELECT * FROM queue ORDER BY scheduled_at").fetchall()


def save_queue(title, platform, when, notes):
    with db() as conn:
        conn.execute("""INSERT INTO queue
            (title, platform, scheduled_at, status, notes, updated_at)
            VALUES (?, ?, ?, 'Planned', ?, ?)""", (
                title, platform, when.isoformat(timespec="minutes"), notes,
                datetime.now(TZ).isoformat(timespec="seconds"),
            ))
        conn.commit()


def update_queue_status(queue_id, status, error=""):
    allowed = {"Planned", "Ready", "Publishing", "Published", "Failed", "Cancelled"}
    if status not in allowed:
        raise ValueError("Unsupported queue status")
    with db() as conn:
        conn.execute("""UPDATE queue SET status = ?, last_error = ?, updated_at = ? WHERE id = ?""", (
            status, error[:1000], datetime.now(TZ).isoformat(timespec="seconds"), int(queue_id),
        ))
        conn.commit()


def choose_post_time(platform, records):
    defaults = {
        "YouTube": (18, 0), "TikTok": (19, 0), "Instagram": (18, 30),
        "Facebook": (17, 30), "Rumble": (19, 30),
        "Snapchat Spotlight": (20, 0), "Patreon": (18, 0),
    }
    scores = {}
    for row in records:
        if row["platform"] != platform or not row["posted_at"]:
            continue
        try:
            posted = datetime.fromisoformat(row["posted_at"])
            score = row["views"] + 3 * row["likes"] + 5 * row["comments"] + 4 * row["shares"]
            scores[posted.hour] = scores.get(posted.hour, 0) + score
        except (ValueError, TypeError):
            continue
    if scores:
        return max(scores, key=scores.get), 0, "Estimated from your recorded performance by posting hour."
    hour, minute = defaults.get(platform, (18, 0))
    return hour, minute, "Initial test time; more performance data is needed."


def make_handoff(story, production, aspect, style, voice):
    return {
        "project": "AI Drama Studio",
        "created_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "aspect_ratio": aspect,
        "visual_style": style,
        "voice_direction": voice,
        "script": story,
        "scene_production_plan": production,
        "important": "Production brief only; not a rendered video or automatic InVideo upload.",
    }


if "current_story" not in st.session_state:
    st.session_state.current_story = ""
if "video_package" not in st.session_state:
    st.session_state.video_package = ""
if "improvement_report" not in st.session_state:
    st.session_state.improvement_report = ""

st.sidebar.title("🎬 AI DRAMA STUDIO")
st.sidebar.caption("Create • Produce • Plan • Learn")
page = st.sidebar.radio("WORKSPACE", [
    "Dashboard", "Story Factory", "Video Studio", "Publishing Planner", "Analytics", "AI Improvement"
])
st.sidebar.divider()
st.sidebar.caption("AI engine: Google Gemini")
st.sidebar.caption("Timezone: Africa/Harare")


if page == "Dashboard":
    st.title("🎬 AI Drama Studio")
    stories, analytics, queue = get_stories(), get_analytics(), get_queue()
    a, b, c, d = st.columns(4)
    a.metric("Stories", len(stories))
    b.metric("Analytics records", len(analytics))
    c.metric("Open queue items", sum(q["status"] in ("Planned", "Ready", "Publishing") for q in queue))
    d.metric("Publishing platforms", len(PLATFORMS) - 1)
    st.subheader("Production pipeline")
    st.markdown("""1. **Story Factory** — generate original drama scripts.
2. **Video Studio** — create scene-by-scene production plans.
3. **Publishing Planner** — choose times and save schedules.
4. **Analytics** — record video performance.
5. **AI Improvement** — analyse results and improve future stories.""")
    st.warning("Schedules are saved, but timed publishing requires authorised platform integrations and an always-on worker.")
    st.subheader("Recent stories")
    for story in stories[:5]:
        with st.expander(f'{story["title"]} — {story["created_at"][:16]}'):
            st.caption(f'{story["format"]} • {story["setting"]} • {story["genre"]}')
            st.markdown(story["script"])


elif page == "Story Factory":
    st.title("✍️ Story Factory")
    st.write("Generate original, believable drama for short-form and long-form videos.")
    with st.form("story_form"):
        setting = st.selectbox("Story setting", ["African", "International", "Mixed / Global"])
        genre = st.selectbox("Genre", [
            "Family secrets", "Love and betrayal", "Marriage and relationships", "Crime and mystery",
            "Revenge", "Rich and poor", "Inspirational human drama", "Social issues",
        ])
        fmt = st.selectbox("Format", ["YouTube Short (30–60 seconds)", "Long-form drama (8–15 minutes)"])
        style = st.selectbox("Visual style", ["Realistic cinematic human drama", "Documentary-style drama", "Cinematic television drama"])
        idea = st.text_area("Story idea or extra instructions", placeholder="Optional: describe the story you want.")
        generate = st.form_submit_button("✨ GENERATE DRAMA", type="primary")
    if generate:
        prompt = f"""Write a production-ready, original human drama.
Setting: {setting}. Genre: {genre}. Format: {fmt}. Visual style: {style}.
User idea: {idea or 'Invent a compelling original premise.'}
Rules: keep character names, ages, relationships, dates and locations consistent; use realistic behaviour and natural dialogue; for Shorts target 90–140 spoken words, 3–6 scenes and a strong first 2-second hook; for long-form create an 8–15 minute multi-scene story with escalating conflict and a satisfying resolution or intentional cliffhanger; avoid filler; make scene durations add up.
Return: title, hook, synopsis, character bible, timeline, full scene-by-scene script with action/dialogue/voiceover, sound cues, ending, thumbnail concept, platform description and hashtags."""
        with st.spinner("Writing your drama..."):
            result = ask_ai(prompt)
        if result:
            st.session_state.current_story = result
            st.session_state.video_package = ""
            title = "Drama " + datetime.now(TZ).strftime("%Y%m%d-%H%M%S")
            save_story(title, result, fmt, setting, genre)
            st.success("Story created and saved.")
    if st.session_state.current_story:
        st.divider()
        st.subheader("Current script")
        st.markdown(st.session_state.current_story)
        st.download_button("Download script (.txt)", st.session_state.current_story, file_name="drama_script.txt", mime="text/plain")


elif page == "Video Studio":
    st.title("🎥 Video Studio")
    story = st.session_state.current_story
    if not story:
        st.info("Generate a story in Story Factory first.")
    else:
        style = st.selectbox("Visual treatment", ["Realistic cinematic", "Natural documentary", "Television drama"])
        aspect = st.selectbox("Format", ["9:16 vertical", "16:9 widescreen"])
        voice = st.selectbox("Voice direction", ["Natural African English", "International English", "Neutral English", "Multiple character voices"])
        if st.button("BUILD VIDEO PRODUCTION PACKAGE", type="primary"):
            prompt = f"""Turn this script into a detailed AI-video production plan:
{story}
Format: {aspect}. Visual style: {style}. Voice: {voice}.
Provide numbered scenes with durations, visual-generation prompts, consistent character references, action and dialogue by speaker, subtitles, camera movement, lighting, sound effects, music cues, transitions and final edit order. Keep total runtime aligned with the script. Do not claim a video has been rendered."""
            with st.spinner("Building production package..."):
                result = ask_ai(prompt)
            if result:
                st.session_state.video_package = result
        if st.session_state.video_package:
            st.markdown(st.session_state.video_package)
            handoff = make_handoff(story, st.session_state.video_package, aspect, style, voice)
            col1, col2 = st.columns(2)
            col1.download_button("Download InVideo handoff (.txt)", "AI DRAMA STUDIO — INVIDEO HANDOFF\n\n" + story + "\n\nPRODUCTION PLAN\n" + st.session_state.video_package, file_name="invideo_handoff.txt", mime="text/plain", use_container_width=True)
            col2.download_button("Download structured handoff (.json)", json.dumps(handoff, ensure_ascii=False, indent=2), file_name="invideo_handoff.json", mime="application/json", use_container_width=True)
            st.warning("This creates a production brief only. It does not send the brief to InVideo, render a video or export an MP4.")


elif page == "Publishing Planner":
    st.title("🗓️ Publishing Planner")
    st.write("The studio selects posting times using your recorded performance and saves a publishing plan.")
    analytics = get_analytics()
    stories = get_stories()
    default_title = stories[0]["title"] if stories else "New AI Drama Episode"
    title = st.text_input("Episode / video title", value=default_title)
    selected = st.multiselect("Platforms to schedule", [p for p in PLATFORMS if p != "Patreon"], default=["YouTube", "TikTok", "Instagram", "Facebook", "Rumble", "Snapchat Spotlight"])
    st.caption("Patreon is reserved for exclusive paid episodes.")
    if st.button("🤖 AUTO-CHOOSE TIMES AND SAVE SCHEDULE", type="primary", disabled=not selected or not title.strip()):
        existing = get_queue()
        occupied = {(q["platform"], q["scheduled_at"]) for q in existing}
        proposed = []
        now = datetime.now(TZ)
        for index, platform in enumerate(selected):
            hour, minute, reason = choose_post_time(platform, analytics)
            candidate = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if candidate <= now:
                candidate += timedelta(days=1)
            candidate += timedelta(days=index // 3)
            while (platform, candidate.isoformat(timespec="minutes")) in occupied:
                candidate += timedelta(days=1)
            proposed.append((platform, candidate, reason))
            occupied.add((platform, candidate.isoformat(timespec="minutes")))
        for platform, when, reason in proposed:
            save_queue(title.strip(), platform, when, reason)
        st.success(f"Saved {len(proposed)} platform schedule(s). The studio selected the times automatically.")
        st.rerun()
    st.divider()
    st.subheader("Publishing queue")
    queue = get_queue()
    if queue:
        st.dataframe([{
            "ID": q["id"], "Title": q["title"], "Platform": q["platform"],
            "Scheduled (Zimbabwe)": q["scheduled_at"], "Status": q["status"],
            "Attempts": q["attempts"] or 0, "Last error": q["last_error"] or "",
        } for q in queue], use_container_width=True, hide_index=True)
        st.caption("Queue controls track status. Marking a post Published does not upload it.")
        editable = [q for q in queue if q["status"] not in ("Published", "Cancelled")]
        if editable:
            with st.form("queue_status_form"):
                ids = [q["id"] for q in editable]
                chosen_id = st.selectbox("Queue item ID", ids)
                new_status = st.selectbox("Update status", ["Planned", "Ready", "Publishing", "Published", "Failed", "Cancelled"])
                error_note = st.text_input("Error / note (optional)")
                update = st.form_submit_button("UPDATE QUEUE STATUS")
            if update:
                update_queue_status(chosen_id, new_status, error_note)
                st.success("Queue status updated.")
                st.rerun()
        st.download_button("Download queue (.json)", json.dumps([dict(q) for q in queue], ensure_ascii=False, indent=2), file_name="drama_publishing_queue.json", mime="application/json")
    else:
        st.info("No posts scheduled yet. Generate a story, then create your schedule.")
    st.warning("Scheduling and queue tracking are active. Actual uploads, timed background execution and live publishing updates are not active yet. They require authorised platform connections and a separate always-on worker. Your Metricool ChatGPT connection does not automatically connect this app to Metricool.")


elif page == "Analytics":
    st.title("📊 Analytics")
    st.write("Enter results from each platform, including the original posting time.")
    with st.form("analytics_entry"):
        platform = st.selectbox("Platform", PLATFORMS)
        title = st.text_input("Video / episode title")
        views = st.number_input("Views", min_value=0, step=1)
        likes = st.number_input("Likes", min_value=0, step=1)
        comments = st.number_input("Comments", min_value=0, step=1)
        shares = st.number_input("Shares", min_value=0, step=1)
        avg_watch = st.number_input("Average watch time (seconds)", min_value=0.0, step=0.5)
        followers = st.number_input("Followers gained", min_value=0, step=1)
        posted_date = st.date_input("Date posted", value=datetime.now(TZ).date())
        posted_time = st.time_input("Time posted", value=dt_time(18, 0))
        submitted = st.form_submit_button("SAVE ANALYTICS")
    if submitted:
        save_analytics({
            "platform": platform, "title": title, "views": int(views),
            "likes": int(likes), "comments": int(comments), "shares": int(shares),
            "avg_watch": float(avg_watch), "followers": int(followers),
            "posted_at": datetime.combine(posted_date, posted_time, TZ).isoformat(),
        })
        st.success("Analytics saved.")
    records = get_analytics()
    if records:
        st.dataframe([dict(row) for row in records], use_container_width=True)
        st.download_button("Download analytics (.json)", json.dumps([dict(row) for row in records], indent=2), file_name="drama_analytics.json", mime="application/json")


elif page == "AI Improvement":
    st.title("🧠 AI Improvement Centre")
    records = get_analytics()
    if not records:
        st.info("Add platform analytics first. The AI needs real results to learn from.")
    else:
        if st.button("ANALYSE MY CHANNELS AND IMPROVE FUTURE DRAMAS", type="primary"):
            prompt = f"""Analyse these user-entered platform records. Do not invent missing data:
{json.dumps([dict(row) for row in records], ensure_ascii=False, indent=2)}
Identify strongest platforms and videos, engagement patterns, best observed posting hours, retention weaknesses, improvements to hooks and pacing, story themes and endings to improve, and future publishing times. State sample-size limitations and give a practical plan for the next five episodes."""
            with st.spinner("Analysing your performance..."):
                result = ask_ai(prompt)
            if result:
                st.session_state.improvement_report = result
        if st.session_state.improvement_report:
            st.markdown(st.session_state.improvement_report)
            st.download_button("Download improvement report", st.session_state.improvement_report, file_name="improvement_report.txt")

st.sidebar.divider()
st.sidebar.caption("AI Drama Studio")
st.sidebar.caption("Local database. Reliable permanent storage and background publishing require a hosted database and authorised platform APIs.")
