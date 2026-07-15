from app.database.database import SessionLocal
from app.models.interaction import Interaction


def log_interaction(data):

    db = SessionLocal()

    try:

        interaction = Interaction(

            hcp_name=data["hcp_name"],
            interaction_type=data["interaction_type"],
            interaction_date=data.get("interaction_date") or None,
            interaction_time=data.get("interaction_time") or None,
            attendees=data.get("attendees", ""),
            topics=data.get("topics", ""),
            materials_shared=data.get("materials_shared", ""),
            samples_distributed=data.get("samples_distributed", ""),
            sentiment=data.get("sentiment", ""),
            outcomes=data.get("outcomes", ""),
            follow_up=data.get("follow_up", ""),
            summary=data.get("summary", "")

        )

        db.add(interaction)

        db.commit()

        db.refresh(interaction)

        return {

            "id": interaction.id,
            "hcp_name": interaction.hcp_name

        }

    finally:

        db.close()