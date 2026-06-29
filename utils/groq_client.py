from groq import Groq
from dotenv import load_dotenv
from .prompts import (
    BOOK_RECOMMENDATION_PROMPT,
    READING_BUDDY_PROMPT,
    MOOD_EXPLORER_PROMPT
)
import os


load_dotenv()


def _get_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Set the GROQ_API_KEY environment variable (or add it to Streamlit Secrets) before deploying. Do not commit your key to source control."
        )
    return Groq(api_key=api_key)


def get_book_recommendations(mood):

    """
    Sends the selected mood to Groq
    and returns AI-generated book recommendations.
    """

    prompt = BOOK_RECOMMENDATION_PROMPT.format(mood=mood)

    client = _get_client()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",   # Replace if your mentor specifies another model
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content