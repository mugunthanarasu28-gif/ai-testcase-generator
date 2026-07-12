from typing import List


def build_testcase_prompt(requirements: List[dict]) -> str:
    """
    Build a prompt for generating structured software test cases.
    """

    formatted_requirements = ""

    for req in requirements:
        formatted_requirements += (
            f"Requirement ID: {req['id']}\n"
            f"Category: {req['category']}\n"
            f"Priority: {req['priority']}\n"
            f"Description: {req['text']}\n\n"
        )

    prompt = f"""
You are an experienced QA Automation Engineer.

Generate professional software test cases for the following requirements.

Return ONLY valid JSON.

The JSON must be an array.

Each object must have:

- requirement_id
- test_case_id
- title
- preconditions
- steps (array)
- expected_result
- priority

Requirements:

{formatted_requirements}

Do not include explanations.
Do not use markdown.
Return only JSON.
"""

    return prompt
