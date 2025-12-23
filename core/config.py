"""
配置管理模块
Configuration Management Module

管理项目的配置参数，包括模型配置、知识库配置等。
"""

import os
from typing import Optional
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class LLMConfig(BaseModel):
    """大模型配置"""
    provider: str = Field(default="openai", description="LLM提供商: openai, anthropic等")
    model_name: str = Field(default="gpt-3.5-turbo", description="模型名称")
    api_key: Optional[str] = Field(default=None, description="API密钥")
    temperature: float = Field(default=0.7, description="温度参数")
    max_tokens: int = Field(default=2000, description="最大token数")
    
    def __init__(self, **data):
        super().__init__(**data)
        # 从环境变量获取API密钥
        if self.api_key is None:
            if self.provider == "openai":
                self.api_key = os.getenv("OPENAI_API_KEY")
            elif self.provider == "anthropic":
                self.api_key = os.getenv("ANTHROPIC_API_KEY")


class KnowledgeBaseConfig(BaseModel):
    """知识库配置"""
    persist_directory: str = Field(default="./chroma_db", description="ChromaDB持久化目录")
    collection_name: str = Field(default="wind_power_knowledge", description="集合名称")
    chunk_size: int = Field(default=500, description="文本分块大小")
    chunk_overlap: int = Field(default=50, description="分块重叠大小")
    embedding_model: str = Field(default="text-embedding-ada-002", description="嵌入模型")


class AgentConfig(BaseModel):
    """智能体配置"""
    name: str = Field(description="智能体名称")
    description: str = Field(description="智能体描述")
    llm_config: LLMConfig = Field(default_factory=LLMConfig)
    knowledge_base_config: KnowledgeBaseConfig = Field(default_factory=KnowledgeBaseConfig)


def get_default_config() -> dict:
    """获取默认配置"""
    return {
        "llm": LLMConfig().dict(),
        "knowledge_base": KnowledgeBaseConfig().dict(),
    }
