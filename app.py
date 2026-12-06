
import streamlit as st
import json
from datetime import datetime
import time
from google import genai

st.set_page_config(
    page_title="AI Drama Studio",
    page_icon="🎬",
    layout="wide"
)

# ---------- AI CONNECTION ----------
api_key = st.secrets.get("GEMINI_API_KEY", "")
client = genai.Client(api_key=api_key) if api_key else None
# Try the lighter model first, then fall back to the original model.
AI_MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]

def ask_ai(prompt):
    if not client:
        st.error("GEMINI_API_KEY is missing from Streamlit Secrets.")
        return None

    last_error = None
    for model in AI_MODELS:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )
                if response.text:
                    if model != AI_MODELS[0]:
                        st.info(f"The backup AI model ({model}) handled this request.")
                    return response.text
                last_error = RuntimeError(f"{model} returned an empty response.")
            except Exception as e:
                last_error = e

            # Brief exponential backoff before retrying a failed request.
            if attempt == 0:
                time.sleep(2)

        # If the first model remains unavailable, automatically try the backup.
        if model != AI_MODELS[-1]:
            st.warning(f"{model} is temporarily unavailable. Trying the backup model...")

    st.error(f"AI request failed on both models. Last error: {last_error}")
    return None


def build_invideo_handoff(story, production_package, video_format, visual_style, voice_direction):
    """Build a portable production brief for use in InVideo or another editor."""
    return {
        "project": "AI Drama Studio production handoff",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "video_format": video_format,
        "visual_style": visual_style,
        "voice_direction": voice_direction,
        "story_script": story,
        "scene_by_scene_production_instructions": production_package,
        "handoff_note": (
            "This is a production brief, not a rendered video. Import or paste its contents "
            "into InVideo and review the generated scenes, voices, captions and edits. "
            "This app does not directly upload the brief to InVideo."
        )
    }

# ---------- SESSION DATA ----------
if "productions" not in st.session_state:
    st.session_state.productions = []

if "current_story" not in st.session_state:
    st.session_state.current_story = ""

if "video_package" not in st.session_state:
    st.session_state.video_package = ""

if "analytics" not in st.session_state:
    st.session_state.analytics = []

if "production_status" not in st.session_state:
    st.session_state.production_status = {}

PLATFORMS = [
    "YouTube",
    "TikTok",
    "Instagram",
    "Facebook",
    "Rumble",
    "Snapchat Spotlight",
    "Patreon"
]

# ---------- SIDEBAR ----------
st.sidebar.title("🎬 AI DRAMA STUDIO")
st.sidebar.caption("Automated drama production system")

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Dashboard",
        "Story Factory",
        "Video Studio",
        "Publishing Centre",
        "Analytics",
        "AI Improvement"
    ]
)

st.sidebar.divider()
st.sidebar.info("AI engine: Google Gemini")
st.sidebar.caption("Production and publishing integrations are being built in stages.")

# ---------- DASHBOARD ----------
if page == "Dashboard":
    st.title("🎬 AI Drama Studio")
    st.subheader("Your automated drama production headquarters")

    a, b, c = st.columns(3)
    a.metric("Stories created", len(st.session_state.productions))
    b.metric("Video packages", 1 if st.session_state.video_package else 0)
    c.metric("Analytics records", len(st.session_state.analytics))

    st.divider()
    st.subheader("Production pipeline")

    stages = [
        ("1. Story creation", "Generate original drama scripts"),
        ("2. Video production", "Prepare scenes, visuals and voiceovers"),
        ("3. Publishing", "Connect and schedule platform uploads"),
        ("4. Analytics", "Measure performance on each platform"),
        ("5. AI improvement", "Use results to improve future dramas")
    ]

    for title, description in stages:
        st.markdown(f"**{title}** — {description}")

    st.divider()
    st.subheader("Production tracker")
    if not st.session_state.productions:
        st.caption("Your created dramas will appear here.")
    else:
        for index, production in enumerate(reversed(st.session_state.productions)):
            production_title = production.get("title", f"Drama {index + 1}")
            current_status = st.session_state.production_status.get(production_title, "Script created")
            col_a, col_b = st.columns([2, 1])
            col_a.write(f"**{production_title}**")
            new_status = col_b.selectbox(
                "Stage", 
                ["Script created", "Production brief ready", "Video editing", "Ready to publish", "Published"],
                index=["Script created", "Production brief ready", "Video editing", "Ready to publish", "Published"].index(current_status),
                key=f"stage_{production_title}_{index}",
                label_visibility="collapsed"
            )
            st.session_state.production_status[production_title] = new_status

    st.info("Start by creating your first drama in Story Factory.")

# ---------- STORY FACTORY ----------
elif page == "Story Factory":
    st.title("✍️ Story Factory")
    st.write("Create original, engaging human drama stories.")

    region = st.selectbox(
        "Story setting",
        ["African", "International", "Mixed / Global"]
    )

    genre = st.selectbox(
        "Drama genre",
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

    format_type = st.selectbox(
        "Video format",
        ["YouTube Short (30–60 seconds)",
         "Long-form drama (8–15 minutes)"]
    )

    style = st.selectbox(
        "Visual style",
        ["Realistic cinematic human drama",
         "Documentary-style drama",
         "Cinematic television drama"]
    )

    extra = st.text_area(
        "Additional story instructions",
        placeholder="Example: A poor young woman discovers that her wealthy employer is her biological father."
    )

    if st.button("✨ GENERATE DRAMA", type="primary"):
        prompt = f""" Create a complete original human drama for video production. Setting: {region} Genre: {genre} Format: {format_type} Visual style: {style} Extra instructions: {extra} Requirements: 1. Create a powerful opening hook. 2. Use believable human characters and natural dialogue. 3. Include emotional conflict and suspense. 4. Give characters consistent names, ages and appearances. 5. Divide the script into clearly numbered scenes. 6. Include dialogue and visual directions. 7. Include a satisfying ending or powerful cliffhanger. 8. Avoid unnecessary dialogue and filler. 9. Make the story original and suitable for a broad audience. Return: - Title - Short summary - Character profiles - Full scene-by-scene script - Camera and visual directions - Voiceover and dialogue - Sound and music suggestions - Thumbnail concept - YouTube description - Hashtags - Suggested audience """
        with st.spinner("Creating your drama..."):
            result = ask_ai(prompt)

        if result:
            st.session_state.current_story = result
            st.session_state.productions.append({
                "title": "Drama " + datetime.now().strftime("%Y%m%d-%H%M%S"),
                "story": result,
                "date": datetime.now().strftime("%Y-%m-%d")
            })

    if st.session_state.current_story:
        st.divider()
        st.subheader("Generated drama")
        st.markdown(st.session_state.current_story)
        st.download_button(
            "Download script",
            st.session_state.current_story,
            file_name="drama_script.txt"
        )

# ---------- VIDEO STUDIO ----------
elif page == "Video Studio":
    st.title("🎥 Video Studio")
    st.write("Turn your generated drama into a complete video production package.")

    if not st.session_state.current_story:
        st.warning("Generate a story first in Story Factory.")
    else:
        st.success("A drama script is available.")

        video_style = st.selectbox(
            "Video generation style",
            ["Realistic cinematic", "Natural documentary", "Television drama"]
        )

        aspect = st.selectbox(
            "Video format",
            ["9:16 vertical", "16:9 widescreen"]
        )

        voice = st.selectbox(
            "Voice direction",
            ["Natural African English",
             "International English",
             "Neutral English",
             "Multiple character voices"]
        )

        if st.button("BUILD VIDEO PRODUCTION PACKAGE", type="primary"):
            prompt = f""" Based on this drama script: {st.session_state.current_story} Create a detailed video production package. Visual style: {video_style} Aspect ratio: {aspect} Voice direction: {voice} Provide: 1. Scene-by-scene video generation prompts. 2. Character appearance reference descriptions to maintain consistency. 3. Dialogue and voiceover separated by character. 4. Subtitle text. 5. Camera movement and lighting directions. 6. Sound effects and music cues. 7. Scene durations. 8. Editing and transition instructions. 9. A final assembly sequence. Make the instructions practical for AI video generation. """
            with st.spinner("Preparing video production instructions..."):
                result = ask_ai(prompt)

            if result:
                st.session_state.video_package = result

        if st.session_state.video_package:
            st.divider()
            st.markdown(st.session_state.video_package)
            st.download_button(
                "Download production package",
                st.session_state.video_package,
                file_name="video_production_package.txt"
            )

            handoff = build_invideo_handoff(
                st.session_state.current_story,
                st.session_state.video_package,
                aspect,
                video_style,
                voice
            )
            handoff_json = json.dumps(handoff, indent=2, ensure_ascii=False)
            handoff_text = f"""AI DRAMA STUDIO — INVIDEO PRODUCTION HANDOFF VIDEO FORMAT: {aspect} VISUAL STYLE: {video_style} VOICE DIRECTION: {voice} ==================== STORY SCRIPT ==================== {st.session_state.current_story} ==================== SCENE-BY-SCENE PRODUCTION PACKAGE ==================== {st.session_state.video_package} ==================== HANDOFF NOTE ==================== This file is a production brief, not a rendered video. Use it as the creative brief when creating the project in InVideo. Review the generated scenes, character consistency, voices, captions and final edit before export. """
            st.success("Your InVideo-ready handoff is prepared.")
            c1, c2 = st.columns(2)
            c1.download_button(
                "Download InVideo handoff (.txt)",
                handoff_text,
                file_name="invideo_production_handoff.txt",
                mime="text/plain",
                use_container_width=True
            )
            c2.download_button(
                "Download structured handoff (.json)",
                handoff_json,
                file_name="invideo_production_handoff.json",
                mime="application/json",
                use_container_width=True
            )
            st.caption("The handoff is downloaded to your device. It is not automatically sent to InVideo.")

        st.info(
            "This stage prepares a complete production brief for InVideo. Actual video rendering, "
            "voice generation and automatic editing still happen in the connected video editor, "
            "not directly inside this Streamlit app."
        )

# ---------- PUBLISHING CENTRE ----------
elif page == "Publishing Centre":
    st.title("🚀 Publishing Centre")
    st.write("Manage the destinations for your drama content.")

    for platform in PLATFORMS:
        st.checkbox(platform, value=True, key=f"platform_{platform}")

    st.divider()
    st.subheader("Publishing settings")

    schedule = st.selectbox(
        "Publishing mode",
        ["Manual publishing", "Scheduled publishing", "Automatic publishing"]
    )

    st.info(
        "Platform accounts, authorization and publishing APIs have not yet "
        "been connected. Selecting a platform here does not publish anything."
    )

    st.write("Selected destinations:")
    selected = [
        p for p in PLATFORMS
        if st.session_state.get(f"platform_{p}", True)
    ]
    st.write(", ".join(selected) if selected else "No destinations selected")

    st.write("Preferred publishing mode:", schedule)

    st.caption(
        "Patreon will be used for exclusive paid episodes and memberships, "
        "rather than ordinary cross-posting."
    )

# ---------- ANALYTICS ----------
elif page == "Analytics":
    st.title("📊 Performance Analytics")
    st.write("Record performance separately for each platform.")

    with st.form("analytics_form"):
        platform = st.selectbox("Platform", PLATFORMS)
        title = st.text_input("Video or episode title")
        views = st.number_input("Views", min_value=0, step=1)
        likes = st.number_input("Likes", min_value=0, step=1)
        comments = st.number_input("Comments", min_value=0, step=1)
        shares = st.number_input("Shares", min_value=0, step=1)
        watch_time = st.number_input(
            "Average watch time (seconds)", min_value=0.0
        )
        followers = st.number_input(
            "Followers gained", min_value=0, step=1
        )

        submitted = st.form_submit_button("SAVE PERFORMANCE DATA")

        if submitted:
            st.session_state.analytics.append({
                "platform": platform,
                "title": title,
                "views": views,
                "likes": likes,
                "comments": comments,
                "shares": shares,
                "watch_time": watch_time,
                "followers": followers
            })
            st.success("Performance record added.")

    if st.session_state.analytics:
        st.divider()
        st.subheader("Recorded performance")
        st.dataframe(st.session_state.analytics, use_container_width=True)

        totals = {}
        for item in st.session_state.analytics:
            p = item["platform"]
            totals[p] = totals.get(p, 0) + item["views"]

        st.subheader("Views by platform")
        st.bar_chart(totals)

        st.download_button(
            "Download analytics data",
            json.dumps(st.session_state.analytics, indent=2),
            file_name="drama_analytics.json"
        )

# ---------- AI IMPROVEMENT ----------
elif page == "AI Improvement":
    st.title("🧠 AI Improvement Centre")
    st.write("Use performance data to plan better future dramas.")

    if not st.session_state.analytics:
        st.warning("Add performance records in Analytics first.")
    else:
        if st.button("ANALYSE PERFORMANCE", type="primary"):
            prompt = f""" Analyse these drama platform performance records: {json.dumps(st.session_state.analytics, indent=2)} Identify: 1. Which platforms are performing best based on available data. 2. Which videos have the strongest results. 3. Possible reasons for weak performance. 4. Patterns in audience engagement. 5. Improvements to story hooks, pacing and endings. 6. Recommendations for future drama topics. 7. A practical plan for the next five videos. Do not invent missing information. Explain limitations in the data. """
            with st.spinner("Analysing your performance..."):
                result = ask_ai(prompt)

            if result:
                st.markdown(result)
                st.session_state.last_analysis = result

    if st.session_state.get("last_analysis"):
        st.download_button(
            "Download AI improvement report",
            st.session_state.last_analysis,
            file_name="improvement_report.txt"
        )

st.sidebar.divider()
st.sidebar.caption("AI Drama Studio | Development Edition")
    
