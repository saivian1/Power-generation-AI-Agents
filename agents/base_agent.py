"""
基础智能体类
Base Agent Class

所有智能体的基类，定义通用接口和方法。
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from core.config import AgentConfig
from core.llm_client import LLMClient
from core.knowledge_base import KnowledgeBase


class BaseAgent(ABC):
    """智能体基类"""
    
    def __init__(self, config: AgentConfig):
        """
        初始化智能体
        
        Args:
            config: 智能体配置
        """
        self.config = config
        self.llm_client = LLMClient(config.llm_config)
        self.knowledge_base = KnowledgeBase(config.knowledge_base_config)
        self.system_prompt = self._get_system_prompt()
    
    @abstractmethod
    def _get_system_prompt(self) -> str:
        """
        获取智能体的系统提示
        
        Returns:
            系统提示文本
        """
        pass
    
    @abstractmethod
    def process(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        处理用户查询
        
        Args:
            query: 用户查询
            **kwargs: 其他参数
        
        Returns:
            处理结果字典
        """
        pass
    
    def _retrieve_context(self, query: str, k: int = 5) -> list:
        """
        从知识库检索相关上下文
        
        Args:
            query: 查询文本
            k: 返回结果数量
        
        Returns:
            相关文档列表
        """
        docs = self.knowledge_base.search(query, k=k)
        return [doc.page_content for doc in docs]
