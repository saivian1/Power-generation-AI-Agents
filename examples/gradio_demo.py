"""
故障诊断智能体Gradio演示
Fault Diagnosis Agent Gradio Demo

使用Gradio构建的Web界面，演示故障诊断智能体的功能。
"""

import os
import sys
import gradio as gr

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from agents.fault_diagnosis_agent import FaultDiagnosisAgent
from core.config import AgentConfig, LLMConfig, KnowledgeBaseConfig


def initialize_agent():
    """初始化故障诊断智能体"""
    # 配置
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
    
    agent = FaultDiagnosisAgent(agent_config)
    
    # 加载知识库（如果还未加载）
    knowledge_dir = os.path.join(project_root, "knowledge")
    if os.path.exists(knowledge_dir):
        try:
            count = agent.knowledge_base.add_documents_from_directory(knowledge_dir)
            print(f"已加载 {count} 个文档片段到知识库")
        except Exception as e:
            print(f"加载知识库时出错: {str(e)}")
    
    return agent


def diagnose_fault(symptom, equipment_model, operating_time, environment, error_codes):
    """
    故障诊断函数
    
    Args:
        symptom: 故障现象描述
        equipment_model: 设备型号
        operating_time: 运行时长
        environment: 环境条件
        error_codes: 错误代码
    
    Returns:
        诊断结果
    """
    if not symptom:
        return "请输入故障现象描述"
    
    try:
        # 构建额外参数
        kwargs = {}
        if equipment_model:
            kwargs["equipment_model"] = equipment_model
        if operating_time:
            kwargs["operating_time"] = operating_time
        if environment:
            kwargs["environment"] = environment
        if error_codes:
            kwargs["error_codes"] = error_codes
        
        # 调用智能体进行诊断
        result = agent.process(symptom, **kwargs)
        
        # 格式化输出
        output = f"## 诊断结果\n\n{result['diagnosis']}\n\n"
        
        if result['references']:
            output += "### 参考文档\n\n"
            for i, ref in enumerate(result['references'], 1):
                output += f"{i}. {ref}\n\n"
        
        return output
        
    except Exception as e:
        return f"诊断过程中出错: {str(e)}\n\n请检查：\n1. 是否已设置 OPENAI_API_KEY 环境变量\n2. 网络连接是否正常"


def quick_diagnose(symptom):
    """快速诊断函数"""
    if not symptom:
        return "请输入故障症状"
    
    try:
        result = agent.quick_diagnosis(symptom)
        return result
    except Exception as e:
        return f"快速诊断过程中出错: {str(e)}"


# 初始化智能体
agent = initialize_agent()

# 创建Gradio界面
with gr.Blocks(title="风电故障诊断智能体", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🔧 风电故障诊断智能体
    
    ## 功能介绍
    这是一个基于大语言模型和知识库的风力发电机组故障诊断系统。
    
    **主要功能：**
    - 🎯 详细诊断：基于知识库提供全面的故障分析和处理建议
    - ⚡ 快速诊断：提供快速初步诊断意见
    
    **使用方法：**
    1. 在"故障现象"中详细描述观察到的异常情况
    2. 填写可选的设备信息（有助于更准确的诊断）
    3. 点击"开始诊断"获取详细分析，或"快速诊断"获取初步建议
    
    ---
    
    ⚠️ **重要声明**
    - 本系统提供的诊断建议仅供参考，不能替代专业人员的现场判断
    - 所有示例数据均为虚构，用于演示目的
    - 实际操作前务必遵循安全规程和制造商指导
    """)
    
    with gr.Tab("详细诊断"):
        with gr.Row():
            with gr.Column(scale=1):
                symptom_input = gr.Textbox(
                    label="故障现象描述",
                    placeholder="请详细描述观察到的故障现象，如：齿轮箱运行时产生异常振动，振动值超过正常范围...",
                    lines=5
                )
                
                with gr.Accordion("可选信息（可提高诊断准确度）", open=False):
                    equipment_model_input = gr.Textbox(
                        label="设备型号",
                        placeholder="如：某型-2.0MW"
                    )
                    operating_time_input = gr.Textbox(
                        label="运行时长",
                        placeholder="如：运行约18000小时"
                    )
                    environment_input = gr.Textbox(
                        label="环境条件",
                        placeholder="如：夏季高温，环境温度35℃"
                    )
                    error_codes_input = gr.Textbox(
                        label="错误代码",
                        placeholder="如：E-1234, W-5678"
                    )
                
                diagnose_btn = gr.Button("🔍 开始诊断", variant="primary")
                
                gr.Examples(
                    examples=[
                        ["齿轮箱运行时产生异常振动，振动值比正常高出30%左右，最近还发现有异响"],
                        ["发电机定子温度持续升高，现在已经达到95℃，比平时高很多"],
                        ["机组无法正常对风，偏航系统不工作，误差超过15度"],
                        ["叶片表面有结冰现象，功率输出下降超过50%"],
                        ["主机架位置传来异常噪音，轴承温度也比平时高"]
                    ],
                    inputs=[symptom_input],
                    label="示例故障"
                )
            
            with gr.Column(scale=1):
                diagnosis_output = gr.Markdown(label="诊断结果")
        
        diagnose_btn.click(
            fn=diagnose_fault,
            inputs=[
                symptom_input,
                equipment_model_input,
                operating_time_input,
                environment_input,
                error_codes_input
            ],
            outputs=diagnosis_output
        )
    
    with gr.Tab("快速诊断"):
        with gr.Row():
            with gr.Column(scale=1):
                quick_symptom_input = gr.Textbox(
                    label="故障症状",
                    placeholder="简要描述主要症状...",
                    lines=3
                )
                quick_diagnose_btn = gr.Button("⚡ 快速诊断", variant="primary")
                
                gr.Examples(
                    examples=[
                        ["齿轮箱异常振动和噪音"],
                        ["发电机温度过高"],
                        ["偏航系统故障"],
                        ["叶片结冰"],
                        ["主轴承异响"]
                    ],
                    inputs=[quick_symptom_input],
                    label="快速诊断示例"
                )
            
            with gr.Column(scale=1):
                quick_diagnosis_output = gr.Textbox(
                    label="快速诊断结果",
                    lines=15
                )
        
        quick_diagnose_btn.click(
            fn=quick_diagnose,
            inputs=quick_symptom_input,
            outputs=quick_diagnosis_output
        )
    
    gr.Markdown("""
    ---
    
    ## 📚 关于项目
    
    这是一个开源的风电AI智能体项目，旨在将风电行业知识与大语言模型结合。
    
    **技术栈：**
    - LangChain - 大模型应用框架
    - ChromaDB - 向量数据库
    - Gradio - Web界面
    - OpenAI GPT - 语言模型
    
    **项目特点：**
    - 🔧 可扩展的智能体架构
    - 📖 基于知识库的RAG系统
    - 🎯 专业的风电领域应用
    - 🔒 注重数据安全和隐私保护
    
    **GitHub：** [saivian1/Power-generation-AI-Agents](https://github.com/saivian1/Power-generation-AI-Agents)
    
    **许可证：** MIT License
    
    **贡献：** 欢迎提交Issue和Pull Request！
    """)


if __name__ == "__main__":
    # 检查环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  警告: 未检测到 OPENAI_API_KEY 环境变量")
        print("请设置环境变量: export OPENAI_API_KEY='your-api-key'")
        print("或创建 .env 文件并添加: OPENAI_API_KEY=your-api-key")
    
    # 启动Gradio应用
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
