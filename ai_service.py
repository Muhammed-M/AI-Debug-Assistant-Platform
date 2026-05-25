import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_issue(language: str, issue_description: str) -> dict:
    prompt = f"""
    You are an expert programming assistant. Analyze this issue and respond in this exact format:
    
    CATEGORY: <one short category, e.g. Syntax Error, Logic Error, Runtime Error>
    DIFFICULTY: <one of: Beginner, Intermediate, Advanced>
    RECOMMENDATION: <one concise learning tip or resource>

    Language: {language}
    Issue: {issue_description}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
    )

    text = response.choices[0].message.content

    result = {"ai_category": None, "ai_difficulty": None, "ai_recommendation": None}

    for line in text.strip().splitlines():
        if line.startswith("CATEGORY:"):
            result["ai_category"] = line.replace("CATEGORY:", "").strip()
        elif line.startswith("DIFFICULTY:"):
            result["ai_difficulty"] = line.replace("DIFFICULTY:", "").strip()
        elif line.startswith("RECOMMENDATION:"):
            result["ai_recommendation"] = line.replace("RECOMMENDATION:", "").strip()

    return result