from app.database.database import SessionLocal
from app.models.interaction import Interaction


def edit_interaction(
    interaction_id: int,
    field: str,
    value: str
):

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
                "message": "Interaction not found"
            }


        allowed_fields = [

            "hcp_name",
            "interaction_type",
            "interaction_date",
            "interaction_time",
            "attendees",
            "topics",
            "materials_shared",
            "samples_distributed",
            "sentiment",
            "outcomes",
            "follow_up",
            "summary"

        ]


        if field not in allowed_fields:

            return {
                "success": False,
                "message": "Invalid field"
            }


        setattr(
            interaction,
            field,
            value
        )


        db.commit()

        db.refresh(interaction)


        return {

            "success": True,

            "message":
            f"{field} updated successfully",

            "interaction_id":
            interaction.id

        }


    finally:

        db.close()