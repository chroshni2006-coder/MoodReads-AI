import streamlit as st
from utils.groq_client import get_mood_explorer

st.set_page_config(
    page_title="Mood Explorer",
    page_icon="🧭"
)

st.title("🧭 Mood Explorer")

st.markdown("""
### Discover genres that perfectly match your current mood.

Select a mood and let AI suggest the best genres and books for you.
""")

st.divider()

moods = [
    "Personal Growth",
    "Motivated",
    "Productive",
    "Learning Mode",
    "Career Growth",
    "Happy",
    "Sad",
    "Stressed",
    "Lonely",
    "Overwhelmed",
    "Bored",
    "Adventure",
    "Mystery",
    "Fantasy",
    "Romance",
    "First Crush",
    "Heartbreak",
    "Cozy Reads",
    "BookTok Trending",
    "Fantasy Romance"
]

selected_mood = st.selectbox(
    "😊 Select Your Mood",
    moods
)

if st.button("🧭 Explore Genres"):

    with st.spinner("Exploring genres... 📚"):

        result = get_mood_explorer(selected_mood)

    st.success(f"Genres for **{selected_mood}**")

    with st.container():

        st.markdown("## 📚 AI Genre Suggestions")

        st.info(result)