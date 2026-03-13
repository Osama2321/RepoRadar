from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_code_with_groq(code):

    prompt = f"""
You are a senior software engineer.

Analyze this code and return ONLY in this format:

BUGS:
- item

SECURITY:
- item

CODE_SMELLS:
- item

IMPROVEMENTS:
- item

SUMMARY:
short explanation

Code:
{code[:3000]}
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq API error: {str(e)}"