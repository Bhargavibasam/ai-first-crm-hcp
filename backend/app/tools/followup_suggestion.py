from app.database.database import SessionLocal
from app.models.interaction import Interaction
from app.services.gemini_service import chat_with_gemini



def followup_suggestion(interaction_id):

    db = SessionLocal()

    try:

        interaction = (
            db.query(Interaction)
            .filter(
                Interaction.id == interaction_id
            )
            .first()
        )


        if not interaction:

            return {

                "success":False,

                "message":"Interaction not found"

            }



        prompt = f"""

You are an AI assistant for a Healthcare CRM.

Based on this HCP interaction, suggest professional follow-up actions.

HCP:
{interaction.hcp_name}

Topics:
{interaction.topics}

Summary:
{interaction.summary}

Outcome:
{interaction.outcomes}

Previous Follow-up:
{interaction.follow_up}


Generate exactly 3 concise follow-up actions.

Rules:
- Each point should be one sentence.
- Keep it practical for a medical representative.
- Do not add explanations.

Return only bullet points.

"""


        suggestions = chat_with_gemini(prompt)


        return {

            "success":True,

            "interaction_id":interaction.id,

            "suggestions":suggestions

        }


    finally:

        db.close()