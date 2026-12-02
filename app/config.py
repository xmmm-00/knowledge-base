from pydantic_settings import BaseSettings
class Settings(BaseSettings):
 llm_api_key: str = ""
 llm_base_url: str = "https://api.deepseek.com/v1"
 llm_model: str = "deepseek-chat"
 top_k: int = 8
 min_score: float = 0.35
 class Config:
 env_file = ".env"
settings = Settings()