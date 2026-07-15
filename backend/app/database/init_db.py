from app.database.database import engine
from app.models.interaction import Interaction
from app.database.database import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully.")