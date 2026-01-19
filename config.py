from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    # OpenAI配置
    openai_api_key: str
    
    # 应用配置
    app_name: str = "Daily-Work Assistant"
    default_summary_template: str = "default"
    
    # 邮件配置（可选）
    email_smtp_server: Optional[str] = None
    email_port: Optional[int] = None
    email_username: Optional[str] = None
    email_password: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()
