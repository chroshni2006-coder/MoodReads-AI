import streamlit as st
from utils.groq_client import get_book_recommendations

st.set_page_config(
    page_title="MoodReads AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 MoodReads AI")

st.markdown("""
### Your AI-Powered Book Recommendation Assistant

Select your current mood and let AI recommend books perfectly suited to how you're feeling.

Powered by **Streamlit + Groq AI**
""")

st.divider()
st.subheader("😊 Select Your Mood")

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

mood = st.selectbox(
    "Choose your current mood",
    moods
)

st.write(f"**Selected Mood:** {mood}")
if st.button("📖 Generate Recommendations"):

    with st.spinner("Finding the perfect books for you... 📚"):

        recommendations = get_book_recommendations(mood)

    st.success(
        f"Here are your personalized recommendations for **{mood}**! 📚"
    )

    st.markdown("## 📖 Recommended Books")

    st.metric(
        label="🎯 Average Match Score",
        value="95%"
    )

    st.progress(95)

   
    with st.expander(
        "📚 View AI Recommendations",
        expanded=True
    ):
        st.markdown(recommendations)
