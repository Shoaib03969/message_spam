from fastapi import APIRouter

from app.messaging.schemas import MessageRequest

from app.messaging.pipeline import run_message_pipeline


router = APIRouter(tags=["Messages"])


@router.post("/messages/check")
def check_message(payload: MessageRequest):

    result = run_message_pipeline(
        sender_id=payload.sender_id,
        receiver_id=payload.receiver_id,
        message=payload.message
    )

    return result