import json

from app.services.gemini_service import chat_with_gemini


def detect_intent(message):

    prompt = f"""

You are an AI CRM agent.

Decide what action the user wants.

Available actions:

LOG_INTERACTION
EDIT_INTERACTION
SEARCH_INTERACTION
SUMMARIZE_INTERACTION
FOLLOWUP_SUGGESTION


Return ONLY JSON.

Format:

{{
"intent":"",
"interaction_id":null,
"field":"",
"value":"",
"hcp_name":"",
"topic":""
}}


Examples:


User:
"Met Dr Rao today and discussed diabetes"

Output:

{{
"intent":"LOG_INTERACTION",
"interaction_id":null,
"field":"",
"value":"",
"hcp_name":"",
"topic":""
}}



User:
"Change interaction 3 sentiment to Positive"

Output:

{{
"intent":"EDIT_INTERACTION",
"interaction_id":3,
"field":"sentiment",
"value":"Positive",
"hcp_name":"",
"topic":""
}}



User:
"Show my meetings with Dr Rao"

Output:

{{
"intent":"SEARCH_INTERACTION",
"interaction_id":null,
"field":"",
"value":"",
"hcp_name":"Dr Rao",
"topic":""
}}



User:
"Find interactions about diabetes"

Output:

{{
"intent":"SEARCH_INTERACTION",
"interaction_id":null,
"field":"",
"value":"",
"hcp_name":"",
"topic":"diabetes"
}}
User:
"Summarize interaction 22"

Output:

{{
"intent":"SUMMARIZE_INTERACTION",
"interaction_id":22,
"field":"",
"value":"",
"hcp_name":"",
"topic":""
}}
User:
"What should I do after interaction 22?"

Output:

{{
"intent":"FOLLOWUP_SUGGESTION",
"interaction_id":22,
"field":"",
"value":"",
"hcp_name":"",
"topic":""
}}


User message:

{message}

"""


    response = chat_with_gemini(prompt)


    return json.loads(response)