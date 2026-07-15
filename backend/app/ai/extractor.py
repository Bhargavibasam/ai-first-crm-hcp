import json
from datetime import date

from app.services.gemini_service import chat_with_gemini


def extract_interaction(message: str):

    today = date.today().isoformat()

    prompt = f"""
You are an AI assistant for a Healthcare CRM.

Today's date is {today}.

Extract the interaction details from the user's message.

Rules:

1. Return ONLY valid JSON.
2. Do NOT include markdown.
3. Do NOT include explanation.
4. If the user says "today", convert it to today's date.
5. If the user says "yesterday", convert it to yesterday's date.
6. Convert times like "2 PM" into 24-hour format (HH:MM:SS).
7. If interaction_date or interaction_time is unknown, return null.
8. For missing text fields, return an empty string.

Return this exact JSON structure:

{{
    "hcp_name": "",
    "interaction_type": "",
    "interaction_date": null,
    "interaction_time": null,
    "attendees": "",
    "topics": "",
    "materials_shared": "",
    "samples_distributed": "",
    "sentiment": "",
    "outcomes": "",
    "follow_up": "",
    "summary": ""
}}

User message:

{message}
"""

    response = chat_with_gemini(prompt)

    try:
        return json.loads(response)

    except json.JSONDecodeError:
        print("Gemini returned invalid JSON:")
        print(response)

        return {
            "hcp_name": "",
            "interaction_type": "",
            "interaction_date": None,
            "interaction_time": None,
            "attendees": "",
            "topics": "",
            "materials_shared": "",
            "samples_distributed": "",
            "sentiment": "",
            "outcomes": "",
            "follow_up": "",
            "summary": ""
        }