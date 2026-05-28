# generator.py

from groq import Groq
from prompts import get_prompt
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_content(content_type, tone, topic, keywords):

    prompt = get_prompt(content_type, tone, topic, keywords)

    few_shot_examples = """
Example 1 (LinkedIn):
Topic: AI in healthcare

Output:
AI is transforming healthcare faster than ever.

From early diagnosis to personalized treatment, the impact is massive.

The future? Smarter, faster, more accessible care.

What do you think?

---

Example 2 (Email):
Topic: Product launch

Output:
Subject: Introducing our new product

Hi there,

We’re excited to launch our latest innovation...

Try it today!
"""

    final_prompt = few_shot_examples + "\n\n" + prompt

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a professional content writer."},
            {"role": "user", "content": final_prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content