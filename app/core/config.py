import os
import certifi

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    app_name: str = "Agentic RAG"
    app_env: str = "development"
    openai_api_key: str = ""
    tavily_api_key: str = ""
    pinecone_api_key: str = ""
    pinecone_index_name: str = "industry-agentic-rag-kb"
    pinecone_namespace: str = "langgraph-agentic-rag"
    embedding_model: str = "text-embedding-3-small"
    openai_model: str = "gpt-4o-mini"
    groq_api_key: str = ""
    # groq_model: str = "llama-3.3-70b-versatile"
    groq_model: str = "openai/gpt-oss-20b"


    top_k: int = 4
    max_retries: int = 1
    admin_api_key: str = "chnage-me"
    audit_db_path: str = str(BASE_DIR / "audit.db")
    upload_dir: str = str(BASE_DIR / "uploads")
    sample_kb_dir: str = str(BASE_DIR /"data"/ "sample_kb")
    model_config = SettingsConfigDict(env_file=str(BASE_DIR / ".env"), extra="ignore")

@lru_cache()
def get_settings() -> Settings:
    return Settings()
