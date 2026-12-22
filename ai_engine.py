
from google import genai


MODEL_NAME = "gemini-3.8-flash"


def generate_ai_response(task, user_input, api_key):

    client = genai.Client(api_key=api_key)

    instructions = {
        "Generate Code": """
        Generate clean, correct and beginner-friendly code.
        Include useful explanations and example output.
        Mention assumptions and dependencies.
        """,

        "Explain Code": """
        Explain the supplied code step by step.
        Explain important variables, functions and logic.
        Use simple language and an example where useful.
        """,

        "Debug Code": """
        Examine the supplied code.
        Identify possible errors.
        Explain why they occur.
        Provide corrected code and explain the changes.
        """,

        "Improve Code": """
        Improve the supplied code.
        Focus on readability, efficiency and good practices.
        Provide the improved code and explain the changes.
        """
    }

    prompt = f"""
You are an experienced Python programming assistant.

Task:
{task}

Instructions:
{instructions[task]}

User input:
{user_input}

Important:
- Do not claim code has been executed or tested.
- Do not invent execution results.
- Clearly identify assumptions.
- Warn about potentially unsafe code.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("The AI returned an empty response.")

    return response.text
