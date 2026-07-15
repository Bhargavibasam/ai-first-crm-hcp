from fastapi import APIRouter 
from app.services.gemini_service import chat_with_gemini 
from app.schemas.chat import ChatRequest, ChatResponse
from app.ai.workflow import graph


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/", response_model=ChatResponse)
def chat(chat: ChatRequest):

    reply = chat_with_gemini(chat.message)

    return ChatResponse(
        reply=reply
    )


@router.post("/log-interaction")
def log_interaction(request: ChatRequest):

    result = graph.invoke(
        {
            "user_message": request.message,
            "extracted_data": {},
            "validation_status": False,
            "saved_record": {}
        }
    )


    return {
    "success": True,
    "message": "Interaction logged successfully.",
    "interaction_id": result["saved_record"]["id"],
    "data": result["extracted_data"]
}

@router.post("/agent")
def agent_chat(chat: ChatRequest):

    result = graph.invoke(

        {
            "user_message": chat.message,
            "intent": "",
            "extracted_data": {},
            "validation_status": False,
            "saved_record": {},
            "interaction_id":0,
            "edit_field":"",
            "edit_value":"",
            "tool_result":{}
        }

    )


    return result