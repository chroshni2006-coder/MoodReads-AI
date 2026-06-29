import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️"
)

st.title("ℹ️ About MoodReads AI")

st.markdown("""
## 📚 Project Overview

MoodReads AI is an AI-powered book recommendation platform that suggests books based on your current mood.

It uses Large Language Models (LLMs) through the Groq API to generate personalized recommendations and reading suggestions.

---

## ✨ Features

- 📖 Mood-Based Book Recommendations
- 🎯 Book Match Score
- 🧭 Mood-to-Genre Explorer
- 🤖 AI Reading Buddy
- ⚡ Fast AI responses using Groq
- 💻 Simple and interactive Streamlit interface

---

## 🛠 Technology Stack

- Python
- Streamlit
- Groq API
- Prompt Engineering

---

## 🚀 Deployment

- GitHub Repository
- Streamlit Cloud

---

Made with ❤️ using Python and Generative AI.
""")