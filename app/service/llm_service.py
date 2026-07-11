from groq import Groq

from app.utils.settings import settings


client = Groq(
    api_key=settings.GROQ_API_KEY
)
def test_connection():

    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[

            {
                "role": "user",
                "content": "Reply with exactly: Connection Successful"
            }

        ],

        temperature=0,
    )

    return response.choices[0].message.content
