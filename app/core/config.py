from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    """
    配置类
    """
    DEEPSEEK_API_KEY: str = os.getenv("DEEPSEEK_API_KEY")

settings = Settings()