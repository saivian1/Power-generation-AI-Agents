# 🌬️ Power Generation AI Agents

<div align="center">

**将风电行业与大模型结合的开源智能体工具包**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/saivian1/Power-generation-AI-Agents/graphs/commit-activity)

[English](#english) | [中文](#chinese)

</div>

---

## <a name="chinese"></a>🎯 项目简介

这是一个将风电行业知识与大语言模型（LLM）深度结合的开源项目，旨在构建可复用的智能体工具包，为风电行业提供"乐高积木"式的AI解决方案。

### 核心价值

- 🏆 **技术品牌**：为个人和团队建立技术旗舰项目
- 🧩 **模块化设计**：提供可组合、可扩展的智能体组件
- 🌐 **行业应用**：推动AI技术在风电行业的实际落地
- 🤝 **社区驱动**：聚集行业力量，共同构建生态

### 项目特点

- ✅ **简洁架构**：清晰的目录结构，易于理解和扩展
- ✅ **生产就绪**：基于成熟的开源框架（LangChain、ChromaDB、Gradio）
- ✅ **知识驱动**：采用RAG（检索增强生成）技术，结合领域知识库
- ✅ **安全第一**：所有示例数据完全脱敏，包含明确的安全声明
- ✅ **快速上手**：提供详细文档和可运行示例

---

## 📁 项目结构

```
Power-generation-AI-Agents/
├── agents/                 # 智能体实现
│   ├── base_agent.py      # 智能体基类
│   └── fault_diagnosis_agent.py  # 故障诊断智能体
├── core/                   # 核心模块
│   ├── config.py          # 配置管理
│   ├── llm_client.py      # 大模型客户端
│   └── knowledge_base.py  # 知识库管理
├── examples/               # 示例和演示
│   └── gradio_demo.py     # Gradio Web界面演示
├── knowledge/              # 知识库文档（脱敏）
│   ├── fault_cases.md     # 故障案例库
│   └── maintenance_guide.md  # 维护指南
├── docs/                   # 文档目录
├── requirements.txt        # 项目依赖
└── README.md              # 项目说明
```

---

## 🚀 快速开始

### 1. 环境准备

**系统要求：**
- Python 3.8 或更高版本
- pip 包管理器

**克隆仓库：**
```bash
git clone https://github.com/saivian1/Power-generation-AI-Agents.git
cd Power-generation-AI-Agents
```

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置API密钥

创建 `.env` 文件并添加你的OpenAI API密钥：

```bash
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

或者导出环境变量：

```bash
export OPENAI_API_KEY='your-api-key-here'
```

### 4. 运行示例

**启动Gradio演示界面：**

```bash
cd examples
python gradio_demo.py
```

然后在浏览器中打开 `http://localhost:7860` 即可使用。

---

## 🤖 智能体介绍

### 1️⃣ 故障诊断智能体

**功能：**
- 分析风力发电机组故障现象
- 基于历史案例和维护手册提供诊断建议
- 识别可能的故障原因
- 提供详细的处理措施和预防建议

**使用场景：**
- 现场故障快速诊断
- 维护人员培训
- 故障案例学习

**代码示例：**

```python
from agents.fault_diagnosis_agent import FaultDiagnosisAgent
from core.config import AgentConfig, LLMConfig, KnowledgeBaseConfig

# 配置智能体
llm_config = LLMConfig(
    provider="openai",
    model_name="gpt-3.5-turbo"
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

# 创建智能体
agent = FaultDiagnosisAgent(agent_config)

# 加载知识库
agent.knowledge_base.add_documents_from_directory("./knowledge")

# 进行故障诊断
result = agent.process(
    query="齿轮箱运行时产生异常振动，振动值超过正常范围30%",
    equipment_model="某型-2.0MW",
    operating_time="运行约18000小时"
)

print(result['diagnosis'])
```

### 🔜 即将推出的智能体

- **规程问答智能体**：回答运维规程相关问题
- **报告生成智能体**：自动生成维护报告和分析报告
- **性能分析智能体**：分析机组性能数据，提供优化建议

---

## 🛠️ 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| **LLM框架** | LangChain | 大模型应用开发框架 |
| **向量数据库** | ChromaDB | 存储和检索文档向量 |
| **Web界面** | Gradio | 快速构建演示界面 |
| **语言模型** | OpenAI GPT | 可替换为其他模型 |
| **文档处理** | PyPDF, python-docx | 支持多种文档格式 |

---

## 📖 使用指南

### 自定义知识库

1. **准备文档**：将你的文档（.txt, .pdf, .docx, .md）放在 `knowledge/` 目录
2. **脱敏处理**：确保所有敏感信息已被移除或替换
3. **加载知识库**：智能体会自动加载和索引文档

```python
# 添加单个文档
agent.knowledge_base.add_documents_from_directory("./your_docs")

# 添加文本
agent.knowledge_base.add_text(
    text="你的文档内容",
    metadata={"source": "manual", "date": "2024-01-01"}
)
```

### 扩展新的智能体

继承 `BaseAgent` 类创建新的智能体：

```python
from agents.base_agent import BaseAgent

class YourCustomAgent(BaseAgent):
    def _get_system_prompt(self) -> str:
        return "你的智能体系统提示..."
    
    def process(self, query: str, **kwargs):
        # 实现你的处理逻辑
        context = self._retrieve_context(query)
        response = self.llm_client.generate_with_context(
            query=query,
            context=context,
            system_prompt=self.system_prompt
        )
        return {"result": response}
```

---

## ⚠️ 安全声明

**重要提示：**

1. **数据脱敏**：本项目所有示例数据均为虚构和脱敏处理，仅用于演示和教学目的
2. **专业指导**：本系统提供的建议仅供参考，不能替代专业技术人员的判断
3. **安全第一**：实际操作前务必遵循安全规程和设备制造商的官方指导
4. **责任免除**：使用本系统产生的任何后果由使用者自行承担

**数据安全实践：**
- ✅ 移除所有真实设备序列号和编号
- ✅ 使用通用的设备型号名称
- ✅ 删除所有个人和企业信息
- ✅ 使用虚构的时间和地点
- ✅ 添加明确的免责声明

---

## 🤝 参与贡献

我们欢迎所有形式的贡献！

### 如何贡献

1. **Fork** 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的改动 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 **Pull Request**

### 贡献方向

- 🐛 报告和修复Bug
- ✨ 提出新功能建议
- 📝 改进文档
- 🧪 添加测试用例
- 🤖 实现新的智能体
- 📚 扩充知识库（脱敏后）

---

## 📚 文档

- [安装指南](docs/installation.md)（即将推出）
- [开发指南](docs/development.md)（即将推出）
- [API文档](docs/api.md)（即将推出）
- [FAQ](docs/faq.md)（即将推出）

---

## 📄 许可证

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 🙏 致谢

- [LangChain](https://github.com/langchain-ai/langchain) - 强大的LLM应用框架
- [ChromaDB](https://github.com/chroma-core/chroma) - 高效的向量数据库
- [Gradio](https://github.com/gradio-app/gradio) - 简洁的Web界面工具
- 所有贡献者和支持者

---

## 📞 联系方式

- **Issues**: [GitHub Issues](https://github.com/saivian1/Power-generation-AI-Agents/issues)
- **Pull Requests**: [GitHub Pull Requests](https://github.com/saivian1/Power-generation-AI-Agents/pulls)

---

## 🌟 Star History

如果这个项目对你有帮助，请给它一个 ⭐️ Star！

---

<div align="center">

**⚡ 让AI为风电行业赋能 ⚡**

Made with ❤️ by the Community

</div>

---

## <a name="english"></a>🎯 Project Introduction (English)

An open-source AI agent toolkit that combines wind power industry knowledge with Large Language Models (LLMs), designed to build reusable intelligent agent components providing "Lego-style" AI solutions for the wind power industry.

### Core Values

- 🏆 **Technical Brand**: Build flagship technical projects for individuals and teams
- 🧩 **Modular Design**: Provide composable and extensible agent components
- 🌐 **Industry Applications**: Drive practical AI implementation in wind power
- 🤝 **Community Driven**: Unite industry forces to build an ecosystem together

### Key Features

- ✅ **Clean Architecture**: Clear directory structure, easy to understand and extend
- ✅ **Production Ready**: Based on mature open-source frameworks (LangChain, ChromaDB, Gradio)
- ✅ **Knowledge Driven**: Uses RAG (Retrieval-Augmented Generation) with domain knowledge base
- ✅ **Security First**: All sample data fully anonymized with clear safety statements
- ✅ **Quick Start**: Detailed documentation and runnable examples

### Quick Start

```bash
# Clone repository
git clone https://github.com/saivian1/Power-generation-AI-Agents.git
cd Power-generation-AI-Agents

# Install dependencies
pip install -r requirements.txt

# Set API key
export OPENAI_API_KEY='your-api-key-here'

# Run demo
cd examples
python gradio_demo.py
```

Visit `http://localhost:7860` in your browser to use the demo.

### Available Agents

- **Fault Diagnosis Agent**: Analyze and diagnose wind turbine faults
- Coming soon: Regulation Q&A Agent, Report Generation Agent, Performance Analysis Agent

### Contributing

Contributions are welcome! Please feel free to submit Issues and Pull Requests.

### License

This project is licensed under the MIT License - see the LICENSE file for details.

---

<div align="center">

**⚡ Empowering Wind Power with AI ⚡**

</div>
