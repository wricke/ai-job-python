from dataclasses import dataclass
import os


def env_value(key: str, default: str | None = None) -> str | None:
    value = os.getenv(key)
    if value is None or value.strip() == "":
        return default
    return value


@dataclass(frozen=True)
class Settings:
    app_name: str = "职途雷达 · AI 岗位匹配助手（Python 版）"
    database_url: str = env_value("DATABASE_URL", "sqlite:///./ai_job_agent_py.db") or "sqlite:///./ai_job_agent_py.db"
    redis_url: str | None = env_value("REDIS_URL")
    jwt_secret_key: str = env_value("JWT_SECRET_KEY", "change-me-in-production") or "change-me-in-production"
    jwt_expire_hours: int = int(env_value("JWT_EXPIRE_HOURS", "24") or "24")
    deepseek_base_url: str = env_value("DEEPSEEK_BASE_URL", "https://api.deepseek.com") or "https://api.deepseek.com"
    deepseek_model: str = env_value("DEEPSEEK_MODEL", "deepseek-chat") or "deepseek-chat"
    deepseek_api_key: str | None = env_value("DEEPSEEK_API_KEY")


settings = Settings()
