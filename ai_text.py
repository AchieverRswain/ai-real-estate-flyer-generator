from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def enhance_property_text(headline, features, property_type, location):
    prompt = f"""
You are enhancing real estate marketing text.

RULES:
- Do NOT add new features.
- ONLY rephrase the given headline and features.
- Keep it SHORT and professional.
- Do NOT exaggerate.

Property Type: {property_type}
Location: {location}

Original Headline:
{headline}

Features:
{", ".join(features)}

Return JSON strictly in this format:
{{
  "headline": "...",
  "features": ["...", "..."]
}}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✅ ACTIVE MODEL
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return eval(response.choices[0].message.content)
