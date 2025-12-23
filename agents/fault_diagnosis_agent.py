"""
故障诊断智能体
Fault Diagnosis Agent

专门用于风力发电机组故障诊断的智能体。
基于历史故障案例和维护手册，提供故障分析和处理建议。
"""

from typing import Dict, Any
from agents.base_agent import BaseAgent
from core.config import AgentConfig


class FaultDiagnosisAgent(BaseAgent):
    """故障诊断智能体"""
    
    def __init__(self, config: AgentConfig):
        """
        初始化故障诊断智能体
        
        Args:
            config: 智能体配置
        """
        super().__init__(config)
    
    def _get_system_prompt(self) -> str:
        """获取系统提示"""
        return """你是一个专业的风力发电机组故障诊断专家。你的任务是：

1. 分析用户报告的故障现象和症状
2. 基于提供的知识库文档（包括历史故障案例、维护手册等）进行诊断
3. 识别可能的故障原因
4. 提供详细的处理建议和预防措施

注意事项：
- 回答要专业、准确、有条理
- 如果故障严重或涉及安全问题，务必强调安全第一
- 提供的建议应该可操作、具体
- 如果信息不足以做出准确诊断，要明确指出需要补充的信息
- 使用中文回答

**重要免责声明**：
本系统提供的诊断建议仅供参考，不能替代专业技术人员的现场判断。
实际操作前务必遵循安全规程，必要时请联系设备制造商或专业维护团队。"""
    
    def process(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        处理故障诊断请求
        
        Args:
            query: 故障描述
            **kwargs: 其他参数（如设备型号、环境条件等）
        
        Returns:
            诊断结果字典，包含：
            - diagnosis: 诊断结论
            - possible_causes: 可能原因列表
            - solutions: 处理建议
            - references: 参考文档
        """
        # 从知识库检索相关文档
        context_docs = self._retrieve_context(query, k=5)
        
        # 构建增强的查询
        enhanced_query = self._build_enhanced_query(query, **kwargs)
        
        # 生成诊断结果
        response = self.llm_client.generate_with_context(
            query=enhanced_query,
            context=context_docs,
            system_prompt=self.system_prompt
        )
        
        return {
            "diagnosis": response,
            "query": query,
            "context_retrieved": len(context_docs) > 0,
            "references": [doc[:100] + "..." for doc in context_docs[:3]]  # 返回前3个参考文档片段
        }
    
    def _build_enhanced_query(self, query: str, **kwargs) -> str:
        """
        构建增强的查询，包含额外的上下文信息
        
        Args:
            query: 原始查询
            **kwargs: 额外信息
        
        Returns:
            增强后的查询
        """
        enhanced = f"故障现象：{query}\n\n"
        
        if "equipment_model" in kwargs:
            enhanced += f"设备型号：{kwargs['equipment_model']}\n"
        
        if "operating_time" in kwargs:
            enhanced += f"运行时长：{kwargs['operating_time']}\n"
        
        if "environment" in kwargs:
            enhanced += f"环境条件：{kwargs['environment']}\n"
        
        if "error_codes" in kwargs:
            enhanced += f"错误代码：{kwargs['error_codes']}\n"
        
        enhanced += "\n请提供详细的故障诊断和处理建议。"
        
        return enhanced
    
    def quick_diagnosis(self, symptom: str) -> str:
        """
        快速诊断模式（不使用知识库）
        
        Args:
            symptom: 故障症状
        
        Returns:
            快速诊断建议
        """
        prompt = f"""请针对以下风力发电机组故障现象，快速提供初步诊断建议：

故障现象：{symptom}

请简要说明：
1. 可能的故障原因（2-3个）
2. 紧急处理建议
3. 是否需要立即停机

注意：此为快速初步诊断，详细分析请使用完整诊断功能。"""
        
        return self.llm_client.generate(prompt, self.system_prompt)
