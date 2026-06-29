# 📚 MoodReads AI

MoodReads AI is a book recommendation web application that suggests books based on a user's current mood. It is built using Python, Streamlit, and the Groq API.

The project was created to learn how to integrate Large Language Models (LLMs) into a web application using Streamlit.

---

## Features

- Get book recommendations based on your mood
- View genres that suit your mood
- Ask the AI Reading Buddy for book suggestions
- Multi-page Streamlit application
- Fast responses using the Groq API

---

## Technologies Used

- Python
- Streamlit
- Groq API
- Prompt Engineering
- python-dotenv

---

## Project Structure

```text
MoodReads-AI/
│
├── app.py
├── pages/
│   ├── About.py
│   ├── Mood_Explorer.py
│   └── Reading_Buddy.py
│
├── utils/
│   ├── groq_client.py
│   ├── prompts.py
│   └── recommendation_engine.py
│
├── assets/
├── .env
├── requirements.txt
└── README.md
```

---

## How to Run

1. Clone this repository

```bash
git clone <repository-link>
```

2. Install the required packages

```bash
pip install -r requirements.txt
```

3. Add your Groq API key in the `.env` file

```text
GROQ_API_KEY=your_api_key
```

4. Run the application

```bash
streamlit run app.py
```

---

## Screenshots

I'll add screenshots of the application after deployment.

---

## Future Improvements

- Display real book covers
- Improve the recommendation UI
- Add better match score visualization
- Improve the overall design

---

## Author

Roshni