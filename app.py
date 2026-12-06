
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="AI Drama Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI DRAMA STUDIO")
st.caption("Your personal AI drama production manager")

api_key = st.secrets.get("OPENAI_API_KEY", "")

genre = st.selectbox(
    "Choose your drama genre",
    ["Relationship Drama", "Family Secrets",
     "Betrayal and Revenge", "Mystery", "Moral Stories"]
)

duration = st.selectbox(
    "Video format",
    ["YouTube Shorts", "5-minute episode", "10-minute episode"]
)

idea = st.text_area(
    "Describe your story idea",
    placeholder="A poor girl discovers a shocking family secret..."
)

if st.button("Generate Drama Story"):
    if not api_key:
        st.error("AI connection is not configured yet.")
    elif not idea.strip():
        st.warning("Enter a story idea first.")
    else:
        with st.spinner("Creating your drama..."):
            try:
                client = OpenAI(api_key=api_key)
                response = client.responses.create(
                    model="gpt-5.6",
                    input=f"""
                    Create an original, engaging YouTube drama.
                    Genre: {genre}
                    Format: {duration}
                    Idea: {idea}

                    Include:
                    1. Catchy title
                    2. Opening hook
                    3. Characters
                    4. Scene-by-scene script
                    5. Emotional dialogue
                    6. Dramatic twist
                    7. YouTube description
                    8. Hashtags
                    """
                )
                st.markdown(response.output_text)
            except Exception as error:
                st.error(f"Generation failed: {error}")

st.divider()
st.caption("AI Drama Studio | Your creative production headquarters")
              
