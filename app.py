import streamlit as st
import json
import sqlite3
import hashlib
from datetime import datetime, timedelta, time as dt_time
from zoneinfo import ZoneInfo
from google import genai

st.set_page_config(page_title="AI Drama Studio", page_icon="ðŸŽ¬", layout="wide")

# ---------- CONFIG ----------
DB_PATH = "drama_studio.db"
TZ = ZoneInfo("Africa/Harare")
PLATFORMS = ["YouTube", "TikTok", "Instagram", "Facebook", "Rumble", "Snapchat Spotlight", "Patreon"]
AI_MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]

api_key = st.secrets.get("GEMINI_API_KEY", "")
client = genai.Client(api_key=api_key) if api_key else None


def db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS stories ( id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, script TEXT, format TEXT, setting TEXT, genre TEXT, created_at TEXT)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS analytics ( id INTEGER PRIMARY KEY AUTOINCREMENT, platform TEXT, title TEXT, views INTEGER, likes INTEGER, comments INTEGER, shares INTEGER, avg_watch REAL, followers INTEGER, posted_at TEXT, recorded_at TEXT)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS queue ( id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, platform TEXT, scheduled_at TEXT, status TEXT DEFAULT 'Planned', notes TEXT)""")
        conn.commit()


init_db()


def ask_ai(prompt):
    if not client:
        st.error("GEMINI_API_KEY is missing. Add it in Streamlit Secrets; never paste it into chat.")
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


def save_story(title, script, fmt, setting, genre):
    with db() as conn:
        conn.execute(
            "INSERT INTO stories(title,script,format,setting,genre,created_at) VALUES(?,?,?,?,?,?)",
            (title, script, fmt, setting, genre, datetime.now(TZ).isoformat(timespec="seconds"))
        )
        conn.commit()


def get_stories():
    with db() as conn:
        return conn.execute("SELECT * FROM stories ORDER BY id DESC").fetchall()


def get_analytics():
    with db() as conn:
        return conn.execute("SELECT * FROM analytics ORDER BY id DESC").fetchall()


def get_queue():
    with db() as conn:
        return conn.execute("SELECT * FROM queue ORDER BY scheduled_at").fetchall()


def save_queue(title, platform, when, notes):
    with db() as conn:
        conn.execute(
            "INSERT INTO queue(title,platform,scheduled_at,status,notes) VALUES(?,?,?,'Planned',?)",
            (title, platform, when.isoformat(timespec="minutes"), notes)
        )
        conn.commit()


def save_analytics(data):
    with db() as conn:
        conn.execute("""INSERT INTO analytics (platform,title,views,likes,comments,shares,avg_watch,followers,posted_at,recorded_at) VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (data["platform"], data["title"], data["views"], data["likes"],
             data["comments"], data["shares"], data["avg_watch"], data["followers"],
             data["posted_at"], datetime.now(TZ).isoformat(timespec="seconds")))
        conn.commit()


def choose_post_time(platform, records):
    # Learns from supplied post-time data when available; otherwise uses a sensible test slot.
    defaults = {
        "YouTube": (18, 0), "TikTok": (19, 0), "Instagram": (18, 30),
        "Facebook": (17, 30), "Rumble": (19, 30),
        "Snapchat Spotlight": (20, 0), "Patreon": (18, 0)
    }
    candidates = {}
    for row in records:
        if row["platform"] != platform or not row["posted_at"]:
            continue
        try:
            posted = datetime.fromisoformat(row["posted_at"])
            hour = posted.hour
            score = row["views"] + 3 * row["likes"] + 5 * row["comments"] + 4 * row["shares"]
            candidates[hour] = candidates.get(hour, 0) + score
        except Exception:
            pass
    if candidates:
        best_hour = max(candidates, key=candidates.get)
        return best_hour, 0, "Estimated from your recorded performance by posting hour."
    hour, minute = defaults[platform]
    return hour, minute, "Initial test time; the app has not yet collected enough posting-time data."


def next_slot(platform, records):
    hour, minute, reason = choose_post_time(platform, records)
    now = datetime.now(TZ)
    candidate = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if candidate <= now:
        candidate += timedelta(days=1)
    # Spread platform posts across different days to avoid stacking everything together.
    return candidate, reason


def make_handoff(story, production, aspect, style, voice):
    return {
        "project": "AI Drama Studio",
        "created_at": datetime.now(TZ).isoformat(timespec="seconds"),
        "aspect_ratio": aspect,
        "visual_style": style,
        "voice_direction": voice,
        "script": story,
        "scene_production_plan": production,
        "important": "This is a production brief, not a rendered video. It is not automatically sent to InVideo."
    }


# ---------- SESSION ----------
if "current_story" not in st.session_state:
    st.session_state.current_story = ""
if "video_package" not in st.session_state:
    st.session_state.video_package = ""

# ---------- NAV ----------
st.sidebar.title("ðŸŽ¬ AI DRAMA STUDIO")
st.sidebar.caption("Create â€¢ Produce â€¢ Plan â€¢ Learn")
page = st.sidebar.radio("WORKSPACE", [
    "Dashboard", "Story Factory", "Video Studio",
    "Publishing Planner", "Analytics", "AI Improvement"
])
st.sidebar.divider()
st.sidebar.caption("AI engine: Google Gemini")
st.sidebar.caption("Times shown in Africa/Harare (Zimbabwe).")

# ---------- DASHBOARD ----------
if page == "Dashboard":
    st.title("ðŸŽ¬ AI Drama Studio")
    stories = get_stories()
    analytics = get_analytics()
    queue = get_queue()
    a, b, c, d = st.columns(4)
    a.metric("Stories", len(stories))
    b.metric("Analytics records", len(analytics))
    c.metric("Planned posts", sum(1 for q in queue if q["status"] == "Planned"))
    d.metric("Platforms", len(PLATFORMS))
    st.subheader("Production pipeline")
    st.markdown("1. **Story Factory** â€” generate original drama scripts.\n2. **Video Studio** â€” create scene-by-scene video prompts and InVideo handoff files.\n3. **Publishing Planner** â€” let the app recommend posting times and prepare a schedule.\n4. **Analytics** â€” record platform results.\n5. **AI Improvement** â€” use results to improve future stories.")
    st.warning("Automatic video rendering and direct social publishing still require separate authorised integrations. A planned post is not a published post.")
    st.subheader("Recent stories")
    for s in stories[:5]:
        with st.expander(f'{s["title"]} â€” {s["created_at"][:16]}'):
            st.write(s["format"], "â€¢", s["setting"], "â€¢", s["genre"])
            st.markdown(s["script"])


# ---------- STORY FACTORY ----------
elif page == "Story Factory":
    st.title("âœï¸ Story Factory")
    st.write("Generate original, believable drama for short-form or long-form video.")
    with st.form("story_form"):
        setting = st.selectbox("Story setting", ["African", "International", "Mixed / Global"])
        genre = st.selectbox("Genre", [
            "Family secrets", "Love and betrayal", "Marriage and relationships",
            "Crime and mystery", "Revenge", "Rich and poor",
            "Inspirational human drama", "Social issues"
        ])
        fmt = st.selectbox("Format", ["YouTube Short (30â€“60 seconds)", "Long-form drama (8â€“15 minutes)"])
        style = st.selectbox("Visual style", [
            "Realistic cinematic human drama", "Documentary-style drama", "Cinematic television drama"
        ])
        idea = st.text_area("Story idea or extra instructions", placeholder="Optional: describe the story you want.")
        go = st.form_submit_button("âœ¨ GENERATE DRAMA", type="primary")
    if go:
        prompt = f""" Write a production-ready, original human drama. Setting: {setting}. Genre: {genre}. Format: {fmt}. Visual style: {style}. User idea: {idea or "Invent a compelling original premise."} STRICT QUALITY RULES: - Check every character's age against the timeline. Never show a character as an adult before their birth. - Keep names, ages, relationships, locations and dates consistent in every scene. - Use realistic human behaviour and natural dialogue; avoid melodrama that feels impossible. - For a 30â€“60 second Short, target 90â€“140 spoken words, 3â€“6 scenes, and a strong first 2-second hook. - For 8â€“15 minutes, create a complete multi-scene story with escalating conflict and a satisfying resolution or intentional cliffhanger. - Avoid long exposition, repeated dialogue and filler. - Give clear scene durations that add up to the requested runtime. Return: title, one-sentence hook, short synopsis, character bible (names/ages/relationships/appearance), timeline, full scene-by-scene script with action/dialogue/voiceover, sound cues, ending, thumbnail concept, platform description and relevant hashtags. """
        with st.spinner("Writing and checking story consistency..."):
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
        st.download_button("Download script (.txt)", st.session_state.current_story,
                           file_name="drama_script.txt", mime="text/plain")


# ---------- VIDEO STUDIO ----------
elif page == "Video Studio":
    st.title("ðŸŽ¥ Video Studio")
    story = st.session_state.current_story
    if not story:
        st.info("Generate a story in Story Factory first.")
    else:
        style = st.selectbox("Visual treatment", ["Realistic cinematic", "Natural documentary", "Television drama"])
        aspect = st.selectbox("Format", ["9:16 vertical", "16:9 widescreen"])
        voice = st.selectbox("Voice direction", ["Natural African English", "International English", "Neutral English", "Multiple character voices"])
        if st.button("BUILD VIDEO PRODUCTION PACKAGE", type="primary"):
            prompt = f""" Turn this script into a detailed AI-video production plan: {story} Format: {aspect}. Visual style: {style}. Voice direction: {voice}. Provide: numbered scenes with exact duration, one visual-generation prompt per scene, consistent character appearance references, action, dialogue/voiceover by speaker, subtitle text, camera movement, lighting, sound effects, music cues, transitions, and final edit order. Keep total runtime aligned with the script. Do not claim a video has been rendered. """
            with st.spinner("Building scene prompts and production plan..."):
                result = ask_ai(prompt)
            if result:
                st.session_state.video_package = result
        if st.session_state.video_package:
            st.markdown(st.session_state.video_package)
            handoff = make_handoff(story, st.session_state.video_package, aspect, style, voice)
            c1, c2 = st.columns(2)
            c1.download_button("Download InVideo handoff (.txt)",
                "AI DRAMA STUDIO â€” INVIDEO HANDOFF\n\n" + story + "\n\nPRODUCTION PLAN\n" + st.session_state.video_package,
                file_name="invideo_handoff.txt", mime="text/plain", use_container_width=True)
            c2.download_button("Download structured handoff (.json)",
                json.dumps(handoff, ensure_ascii=False, indent=2),
                file_name="invideo_handoff.json", mime="application/json", use_container_width=True)
            st.warning("This creates the InVideo brief only. It does not send it to InVideo, render a video, or export a finished MP4.")


# ---------- PUBLISHING PLANNER ----------
elif page == "Publishing Planner":
    st.title("ðŸ—“ï¸ Publishing Planner")
    st.write("The app chooses a recommended time using your recorded results. Until enough data exists, it uses test times and learns as you add analytics.")
    analytics = get_analytics()
    selected = st.multiselect("Platforms to plan", PLATFORMS, default=["YouTube", "TikTok", "Instagram", "Facebook", "Rumble", "Snapchat Spotlight"])
    title = st.text_input("Video title", value="New AI Drama Episode")
    if st.button("ANALYSE AND BUILD MY SCHEDULE", type="primary", disabled=not selected):
        st.session_state.proposed_schedule = []
        for platform in selected:
            when, reason = next_slot(platform, analytics)
            st.session_state.proposed_schedule.append({"platform": platform, "when": when, "reason": reason})
    proposed = st.session_state.get("proposed_schedule", [])
    if proposed:
        st.subheader("Recommended schedule")
        for item in proposed:
            st.write(f'**{item["platform"]}** â€” {item["when"].strftime("%a %d %b %Y, %H:%M")} (Zimbabwe time)')
            st.caption(item["reason"])
        if st.button("SAVE THIS SCHEDULE", type="primary"):
            for item in proposed:
                save_queue(title, item["platform"], item["when"], item["reason"])
            st.success("Schedule saved in the app's queue.")
            st.session_state.proposed_schedule = []
    st.divider()
    st.subheader("Upcoming planned posts")
    queue = get_queue()
    if queue:
        st.dataframe([dict(q) for q in queue], use_container_width=True)
    else:
        st.caption("No posts planned yet.")
    st.error("Important: this is a planning queue, not an automatic publisher. It will not upload or publish at the displayed time until platform accounts and publishing APIs are connected. Patreon is reserved for exclusive paid episodes, not ordinary cross-posting.")


# ---------- ANALYTICS ----------
elif page == "Analytics":
    st.title("ðŸ“Š Analytics")
    st.write("Enter results from each platform. Include the original posting time so the scheduler can learn which hours work best.")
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
            "posted_at": datetime.combine(posted_date, posted_time, TZ).isoformat()
        })
        st.success("Analytics saved.")
    records = get_analytics()
    if records:
        st.dataframe([dict(r) for r in records], use_container_width=True)
        st.download_button("Download analytics (.json)", json.dumps([dict(r) for r in records], indent=2),
                           file_name="drama_analytics.json", mime="application/json")


# ---------- AI IMPROVEMENT ----------
elif page == "AI Improvement":
    st.title("ðŸ§  AI Improvement Centre")
    records = get_analytics()
    if not records:
        st.info("Add platform analytics first. The AI needs real results to learn from.")
    else:
        if st.button("ANALYSE MY CHANNELS AND IMPROVE FUTURE DRAMAS", type="primary"):
            prompt = f""" Analyse these real user-entered platform records. Do not invent missing data: {json.dumps([dict(r) for r in records], ensure_ascii=False, indent=2)} Identify strongest platforms and videos, engagement patterns, best observed posting hours, weaknesses in retention, and specific improvements to hooks, pacing, story themes, endings and future publishing times. State sample-size limitations. Give a practical plan for the next five episodes. """
            with st.spinner("Analysing your performance..."):
                result = ask_ai(prompt)
            if result:
                st.session_state.improvement_report = result
        if st.session_state.get("improvement_report"):
            st.markdown(st.session_state.improvement_report)
            st.download_button("Download improvement report", st.session_state.improvement_report,
                               file_name="improvement_report.txt")

st.sidebar.divider()
st.sidebar.caption("AI Drama Studio â€¢ Upgrade build")
st.sidebar.caption("Database is local to this app deployment. For reliable permanent cloud storage and background publishing, connect a hosted database and authorised platform APIs.")
