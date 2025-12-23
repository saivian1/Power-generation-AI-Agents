"""
故障诊断智能体简单使用示例
Simple Usage Example for Fault Diagnosis Agent
"""

import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from agents.fault_diagnosis_agent import FaultDiagnosisAgent
from core.config import AgentConfig, LLMConfig, KnowledgeBaseConfig


def main():
    """
    演示故障诊断智能体的基本使用方法
    """
    print("="*60)
    print("故障诊断智能体使用示例")
    print("="*60)
    
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  错误: 未设置 OPENAI_API_KEY 环境变量")
        print("\n请先设置环境变量:")
        print("  export OPENAI_API_KEY='your-api-key-here'")
        print("\n或创建 .env 文件:")
        print("  OPENAI_API_KEY=your-api-key-here")
        return
    
    # 1. 配置智能体
    print("\n步骤1: 配置智能体...")
    
    llm_config = LLMConfig(
        provider="openai",
        model_name="gpt-3.5-turbo",
        temperature=0.7,
        max_tokens=2000
    )
    
    kb_config = KnowledgeBaseConfig(
        persist_directory="./chroma_db",
        collection_name="wind_power_knowledge"
    )
    
    agent_config = AgentConfig(
        name="故障诊断智能体",
        description="风力发电机组故障诊断专家",
        llm_config=llm_config,
        knowledge_base_config=kb_config
    )
    
    # 2. 创建智能体实例
    print("步骤2: 创建智能体实例...")
    agent = FaultDiagnosisAgent(agent_config)
    
    # 3. 加载知识库（可选）
    print("步骤3: 加载知识库...")
    knowledge_dir = os.path.join(project_root, "knowledge")
    if os.path.exists(knowledge_dir):
        try:
            count = agent.knowledge_base.add_documents_from_directory(knowledge_dir)
            print(f"  ✓ 成功加载 {count} 个文档片段")
        except Exception as e:
            print(f"  ⚠️  加载知识库时出错: {str(e)}")
    else:
        print("  ⚠️  知识库目录不存在")
    
    # 4. 进行故障诊断
    print("\n步骤4: 执行故障诊断...")
    print("-"*60)
    
    # 示例1: 详细诊断
    print("\n【示例1: 详细诊断】")
    query = "齿轮箱运行时产生异常振动，振动值超过正常范围30%左右"
    print(f"\n故障描述: {query}")
    
    result = agent.process(
        query=query,
        equipment_model="示例-2.0MW",
        operating_time="约18000小时"
    )
    
    print("\n诊断结果:")
    print(result['diagnosis'])
    
    if result.get('references'):
        print("\n参考文档片段:")
        for i, ref in enumerate(result['references'][:2], 1):
            print(f"\n  {i}. {ref}")
    
    # 示例2: 快速诊断
    print("\n" + "="*60)
    print("\n【示例2: 快速诊断】")
    symptom = "发电机温度过高"
    print(f"\n故障症状: {symptom}")
    
    quick_result = agent.quick_diagnosis(symptom)
    print("\n快速诊断结果:")
    print(quick_result)
    
    print("\n" + "="*60)
    print("示例运行完成！")
    print("="*60)
    
    print("\n💡 提示:")
    print("  - 详细诊断会使用知识库提供更准确的建议")
    print("  - 快速诊断适合紧急情况下的初步判断")
    print("  - 可以通过提供更多参数（设备型号、运行时长等）提高诊断准确度")
    
    print("\n⚠️  重要声明:")
    print("  本系统提供的诊断建议仅供参考，不能替代专业人员的现场判断。")
    print("  实际操作前务必遵循安全规程和制造商指导。")


if __name__ == "__main__":
    main()
