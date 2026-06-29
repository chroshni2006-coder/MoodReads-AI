import streamlit as st
from utils.groq_client import get_reading_buddy_response

st.set_page_config(
    page_title="AI Reading Buddy",
    page_icon="📖"
)

st.title("📖 AI Reading Buddy")

st.markdown("""
### Your Personal AI Book Assistant

Ask anything about books and get personalized recommendations powered by Groq AI.
""")

st.divider()

question = st.text_area(
    "💬 Ask your reading question",
    placeholder="Example: I liked Harry Potter. What should I read next?"
)

if st.button("🤖 Ask AI"):

    if question:

        with st.spinner("Thinking... 📚"):

            answer = get_reading_buddy_response(question)

        st.success("Response Generated!")

        with st.container():

            st.markdown("## 🤖 AI Response")

            st.info(answer)

    else:

        st.warning("⚠ Please enter a question.")