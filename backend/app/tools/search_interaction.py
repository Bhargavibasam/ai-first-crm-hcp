from app.database.database import SessionLocal
from app.models.interaction import Interaction


def search_interaction(
    hcp_name=None,
    topic=None
):

    db = SessionLocal()

    try:

        query = db.query(Interaction)


        if hcp_name:

            query = query.filter(
                Interaction.hcp_name.ilike(
                    f"%{hcp_name}%"
                )
            )


        if topic:

            query = query.filter(
                Interaction.topics.ilike(
                    f"%{topic}%"
                )
            )


        results = query.all()


        interactions = []


        for item in results:

            interactions.append({

                "id": item.id,

                "hcp_name": item.hcp_name,

                "interaction_type":
                item.interaction_type,

                "topics":
                item.topics,

                "summary":
                item.summary,

                "sentiment":
                item.sentiment

            })


        return {

            "success": True,

            "count": len(interactions),

            "results": interactions

        }


    finally:

        db.close()