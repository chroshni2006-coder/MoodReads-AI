from groq import Groq
from dotenv import load_dotenv
from .prompts import (
    BOOK_RECOMMENDATION_PROMPT,
    READING_BUDDY_PROMPT,
    MOOD_EXPLORER_PROMPT
)
import os


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)


def get_book_recommendations(mood):

    """
    Sends the selected mood to Groq
    and returns AI-generated book recommendations.
    """

    prompt = BOOK_RECOMMENDATION_PROMPT.format(mood=mood)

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