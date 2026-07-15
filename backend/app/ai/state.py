from typing import TypedDict


class InteractionState(TypedDict):

    user_message: str

    intent: str

    extracted_data: dict

    validation_status: bool

    saved_record: dict

    interaction_id: int

    edit_field: str

    edit_value: str

    tool_result: dict
    search_hcp: str

search_topic: str
