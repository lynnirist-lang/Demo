
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.schemas.chat import ChatRequest

from app.services.dp_service import DeepSeekService

router = APIRouter()

deepseek_service = DeepSeekService()

@router.post("/chat")
async def chat(req: ChatRequest):
    """
    聊天接口
    """
    async def event_generator():
        async for chunk in deepseek_service.stream_chat(req.message):
            yield chunk
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )