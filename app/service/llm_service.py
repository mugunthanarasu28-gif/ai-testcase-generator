from groq import Groq

from app.utils.settings import settings
import json

from app.utils.prompt_builder import build_testcase_prompt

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
def generate_test_cases(requirements: list):
    """
    Generate structured test cases using Groq.
    """

    prompt = build_testcase_prompt(requirements)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are an expert software QA engineer."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)

    except json.JSONDecodeError:
        return {
            "error": "LLM did not return valid JSON.",
            "raw_response": content
        }
    