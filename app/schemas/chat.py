
from pydantic import BaseModel

class ChatRequest(BaseModel):
    """
    请求模型
    """
    message: str