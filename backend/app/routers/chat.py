from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.models.chat import ChatRequest
from app.services.agent_service import agent_service

router = APIRouter(tags=["chat"])


@router.post("/chat")
async def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        raise HTTPException(status_code=422, detail="Message cannot be empty")

    if not request.session_id.strip():
        raise HTTPException(status_code=422, detail="Session ID cannot be empty")

    async def event_generator():
        async for event_json in agent_service.stream_chat(
            session_id=request.session_id,
            message=message,
        ):
            yield f"data: {event_json}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
