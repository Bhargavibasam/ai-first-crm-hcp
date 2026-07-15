from pydantic import BaseModel
from datetime import date, time


class InteractionCreate(BaseModel):
    hcp_name: str
    interaction_type: str
    interaction_date: date
    interaction_time: time
    attendees: str
    topics: str
    materials_shared: str
    samples_distributed: str
    sentiment: str
    outcomes: str
    follow_up: str
    summary: str


class InteractionResponse(InteractionCreate):
    id: int

    class Config:
        from_attributes = True