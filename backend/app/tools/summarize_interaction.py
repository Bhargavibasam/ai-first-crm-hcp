from app.database.database import SessionLocal
from app.models.interaction import Interaction
from app.services.gemini_service import chat_with_gemini



def summarize_interaction(interaction_id):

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

                "success": False,

                "message":
                "Interaction not found"

            }


        prompt = f"""

You are a CRM assistant.

Create a professional summary of this HCP interaction.

HCP Name:
{interaction.hcp_name}

Interaction Type:
{interaction.interaction_type}

Topics:
{interaction.topics}

Materials Shared:
{interaction.materials_shared}

Sentiment:
{interaction.sentiment}

Outcome:
{interaction.outcomes}

Follow Up:
{interaction.follow_up}


Create a professional CRM summary.

Important rules:

- Do not mention missing fields.
- Do not use placeholders like [insert].
- Do not ask the user for more information.
- Use only the available information.
- If information is unavailable, write "Not specified".

Format:

Interaction Summary:

HCP:
Discussion:
Key Information:
Sentiment:
Outcome:
Next Steps:

"""


        summary = chat_with_gemini(prompt)


        return {

            "success": True,

            "interaction_id": interaction.id,

            "summary": summary

        }


    finally:

        db.close()