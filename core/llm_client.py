"""
大模型客户端模块
LLM Client Module

封装对不同大模型服务的调用，提供统一接口。
"""

from typing import Optional, List
from langchain.llms.base import LLM
from langchain_community.chat_models import ChatOpenAI, ChatAnthropic
from langchain.schema import HumanMessage, SystemMessage
from core.config import LLMConfig


class LLMClient:
    """大模型客户端"""
    
    def __init__(self, config: LLMConfig):
        """
        初始化大模型客户端
        
        Args:
            config: 大模型配置
        """
        self.config = config
        self.client = self._create_client()
    
    def _create_client(self):
        """创建具体的模型客户端"""
        if self.config.provider == "openai":
            return ChatOpenAI(
                model_name=self.config.model_name,
                openai_api_key=self.config.api_key,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens
            )
        elif self.config.provider == "anthropic":
            return ChatAnthropic(
                model=self.config.model_name,
                anthropic_api_key=self.config.api_key,
                temperature=self.config.temperature,
                max_tokens_to_sample=self.config.max_tokens
            )
        else:
            raise ValueError(f"不支持的LLM提供商: {self.config.provider}")
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        生成回答
        
        Args:
            prompt: 用户提示
            system_prompt: 系统提示（可选）
        
        Returns:
            生成的回答
        """
        messages = []
        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))
        messages.append(HumanMessage(content=prompt))
        
        response = self.client.invoke(messages)
        return response.content
    
    def generate_with_context(
        self, 
        query: str, 
        context: List[str], 
        system_prompt: Optional[str] = None
    ) -> str:
        """
        基于上下文生成回答
        
        Args:
            query: 用户查询
            context: 上下文文档列表
            system_prompt: 系统提示
        
        Returns:
            生成的回答
        """
        # 构建包含上下文的提示
        context_text = "\n\n".join([f"参考文档 {i+1}:\n{doc}" for i, doc in enumerate(context)])
        
        prompt = f"""基于以下参考文档回答问题。

{context_text}

问题: {query}

请根据上述参考文档提供准确、详细的回答。如果参考文档中没有相关信息，请明确说明。"""
        
        return self.generate(prompt, system_prompt)
