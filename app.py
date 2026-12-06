
import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI Drama Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI DRAMA STUDIO")
st.caption("Your AI-powered drama production headquarters")

# Connect to Gemini
api_key = st.secrets.get("GEMINI_API_KEY", "")

if not api_key:
    st.error("Gemini API key is missing. Check Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

# Sidebar
st.sidebar.title("🎥 Production Studio")
page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "Story Factory",
        "Production Planner"
    ]
)

if "productions" not in st.session_state:
    st.session_state.productions = []

# Dashboard
if page == "Dashboard":
    st.title("Production Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Stories Created", len(st.session_state.productions))
    col2.metric("Production Status", "Ready")
    col3.metric("AI Engine", "Gemini")

    st.divider()

    st.subheader("Your Production Library")

    if st.session_state.productions:
        for item in reversed(st.session_state.productions):
            with st.expander(item["title"]):
                st.markdown(item["script"])
    else:
        st.info("Your production library is empty. Create your first drama!")

# Story Factory
elif page == "Story Factory":

    st.header("🎭 AI Story Factory")

    genre = st.selectbox(
        "Drama genre",
        [
            "Relationship Drama",
            "Family Secrets",
            "Betrayal and Revenge",
            "Billionaire Romance",
            "Mystery and Suspense",
            "Moral Stories",
            "Forbidden Love",
            "Inheritance Disputes"
        ]
    )

    setting = st.selectbox(
        "Story setting",
        [
            "African",
            "American",
            "European",
            "International / Mixed"
        ]
    )

    format_choice = st.selectbox(
        "Video format",
        [
            "YouTube Shorts (30–60 seconds)",
            "Long-form drama (8–15 minutes)"
        ]
    )

    language = st.selectbox(
        "Language",
        ["English", "Simple English"]
    )

    characters = st.text_area(
        "Character preferences (optional)",
        placeholder="Example: A wealthy businessman, a poor woman and a jealous sister..."
    )

    idea = st.text_area(
        "Your story idea",
        placeholder="A woman discovers that her husband has been hiding a family secret..."
    )

    if st.button("✨ Generate Drama", use_container_width=True):

        if not idea.strip():
            st.warning("Please enter a story idea.")
        else:

            if "Shorts" in format_choice:
                length = "30–60 seconds"
                scene_count = "5–7 short scenes"
            else:
                length = "8–15 minutes"
                scene_count = "10–15 scenes"

            prompt = f"""
You are a professional cinematic drama writer.

Create an original, emotionally engaging YouTube drama.

GENRE: {genre}
SETTING: {setting}
FORMAT: {format_choice}
LENGTH: {length}
LANGUAGE: {language}
CHARACTER PREFERENCES: {characters}
STORY IDEA: {idea}

Write a production-ready drama package.

Include:

1. An attractive YouTube title.
2. A powerful opening hook.
3. A short story summary.
4. Detailed character profiles including age,
   appearance, personality and clothing.
5. A scene-by-scene script with {scene_count}.
6. Natural emotional dialogue.
7. Cinematic camera and visual directions.
8. Realistic locations and environments.
9. An emotional climax and surprising twist.
10. A satisfying ending or cliffhanger.
11. YouTube description.
12. Relevant hashtags.
13. A thumbnail concept.

IMPORTANT:
Keep character appearances and clothing consistent
throughout all scenes.
Make the story original.
Avoid summarising scenes that should be written
as dialogue and action.
"""

            with st.spinner("Gemini is writing your drama..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=prompt
                    )

                    result = response.text

                    if not result:
                        st.error("Gemini returned an empty response.")
                    else:
                        st.session_state.productions.append({
                            "title": idea[:60],
                            "script": result
                        })

                        st.success("Your drama has been created!")
                        st.markdown(result)

                        st.download_button(
                            "Download Drama Script",
                            data=result,
                            file_name="ai_drama_script.txt",
                            mime="text/plain"
                        )

                except Exception as error:
                    st.error(f"Generation failed: {error}")

# Production Planner
elif page == "Production Planner":

    st.header("🎬 Production Planner")

    st.write(
        "Plan the scenes, characters and video production "
        "for your next drama."
    )

    title = st.text_input("Drama title")

    scenes = st.number_input(
        "Number of scenes",
        min_value=1,
        max_value=30,
        value=8
    )

    if st.button("Create Production Checklist"):

        st.subheader(title if title else "New Production")

        for number in range(1, int(scenes) + 1):
            st.checkbox(
                f"Scene {number}: Generate and review video",
                key=f"scene_{title}_{number}"
            )

        st.info(
            "This is a planning checklist. Video generation "
            "and YouTube publishing will be added in later stages."
        )

st.divider()

st.caption(
    "AI Drama Studio | Powered by Google Gemini"
)
