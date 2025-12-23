"""
命令行示例
CLI Example

演示如何通过命令行使用故障诊断智能体。
"""

import os
import sys
import argparse

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from agents.fault_diagnosis_agent import FaultDiagnosisAgent
from core.config import AgentConfig, LLMConfig, KnowledgeBaseConfig


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="风电故障诊断智能体命令行工具")
    parser.add_argument(
        "query",
        type=str,
        help="故障现象描述"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="示例机型",
        help="设备型号"
    )
    parser.add_argument(
        "--time",
        type=str,
        default="",
        help="运行时长"
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="使用快速诊断模式（不使用知识库）"
    )
    parser.add_argument(
        "--load-kb",
        action="store_true",
        help="加载知识库文档"
    )
    
    args = parser.parse_args()
    
    # 检查API密钥
    if not os.getenv("OPENAI_API_KEY"):
        print("错误: 未设置 OPENAI_API_KEY 环境变量")
        print("请执行: export OPENAI_API_KEY='your-api-key'")
        sys.exit(1)
    
    print("初始化故障诊断智能体...")
    
    # 配置智能体
    llm_config = LLMConfig(
        provider="openai",
        model_name="gpt-3.5-turbo",
        temperature=0.7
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
    
    agent = FaultDiagnosisAgent(agent_config)
    
    # 加载知识库（如果需要）
    if args.load_kb:
        print("加载知识库...")
        knowledge_dir = os.path.join(project_root, "knowledge")
        if os.path.exists(knowledge_dir):
            count = agent.knowledge_base.add_documents_from_directory(knowledge_dir)
            print(f"✓ 已加载 {count} 个文档片段")
        else:
            print("警告: 知识库目录不存在")
    
    print("\n" + "="*60)
    print("故障诊断开始")
    print("="*60)
    
    # 执行诊断
    if args.quick:
        print("\n[快速诊断模式]\n")
        result = agent.quick_diagnosis(args.query)
        print(result)
    else:
        print("\n[详细诊断模式]\n")
        kwargs = {
            "equipment_model": args.model
        }
        if args.time:
            kwargs["operating_time"] = args.time
        
        result = agent.process(args.query, **kwargs)
        
        print(result['diagnosis'])
        
        if result.get('references'):
            print("\n" + "-"*60)
            print("参考文档:")
            print("-"*60)
            for i, ref in enumerate(result['references'], 1):
                print(f"\n{i}. {ref}")
    
    print("\n" + "="*60)
    print("诊断完成")
    print("="*60)
    
    print("\n⚠️  免责声明: 诊断建议仅供参考，实际操作请遵循安全规程。")


if __name__ == "__main__":
    main()
