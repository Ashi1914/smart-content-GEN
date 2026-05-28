# prompts.py

def get_prompt(content_type, tone, topic, keywords):
    
    base_instruction = f"""
You are an expert content writer.

Task: Write a {content_type}

Topic: {topic}
Tone: {tone}
SEO Keywords: {keywords}

Guidelines:
- Use engaging language
- Keep it clear and structured
- Naturally include keywords
- Avoid fluff
"""

    if content_type == "blog":
        format_guide = """
Structure:
- Title
- Introduction
- Headings (H2/H3)
- Conclusion
"""
    
    elif content_type == "email":
        format_guide = """
Structure:
- Subject line
- Greeting
- Body
- Call to action
"""
    
    elif content_type == "linkedin":
        format_guide = """
Structure:
- Hook (first 2 lines powerful)
- Main content
- Call to action
- Use short paragraphs
"""
    
    return base_instruction + format_guide