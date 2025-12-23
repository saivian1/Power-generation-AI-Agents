# 教程：创建你的第一个智能体

本教程将指导你创建一个自定义的风电智能体。

## 目标

创建一个"规程问答智能体"，用于回答风电运维规程相关的问题。

## 步骤

### 1. 创建智能体类

在 `agents/` 目录下创建新文件 `regulation_qa_agent.py`：

```python
"""
规程问答智能体
Regulation Q&A Agent
"""

from typing import Dict, Any
from agents.base_agent import BaseAgent
from core.config import AgentConfig


class RegulationQAAgent(BaseAgent):
    """规程问答智能体"""
    
    def __init__(self, config: AgentConfig):
        super().__init__(config)
    
    def _get_system_prompt(self) -> str:
        """获取系统提示"""
        return """你是一个风力发电运维规程专家。你的任务是：

1. 准确理解用户关于运维规程的问题
2. 基于提供的规程文档给出准确答案
3. 引用具体的规程条款和章节
4. 如果规程中没有明确规定，要说明这一点

注意事项：
- 回答要准确、专业
- 引用具体的规程条款
- 使用清晰的中文
- 强调安全和合规性

**免责声明**：本系统提供的解释仅供参考，实际操作请遵循官方规程文档。"""
    
    def process(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        处理规程问答请求
        
        Args:
            query: 用户问题
            **kwargs: 其他参数
        
        Returns:
            回答结果
        """
        # 从知识库检索相关规程
        context_docs = self._retrieve_context(query, k=5)
        
        # 生成回答
        response = self.llm_client.generate_with_context(
            query=query,
            context=context_docs,
            system_prompt=self.system_prompt
        )
        
        return {
            "answer": response,
            "query": query,
            "sources": [doc[:100] + "..." for doc in context_docs[:3]]
        }
```

### 2. 准备知识文档

在 `knowledge/` 目录下创建规程文档 `operations_regulations.md`：

```markdown
# 风力发电机组运维规程（示例）

## 免责声明
本文档为虚构示例，仅用于演示。实际操作请遵循官方规程。

## 第一章 总则

### 1.1 目的
本规程旨在规范风力发电机组的运行维护工作，确保设备安全、可靠运行。

### 1.2 适用范围
适用于XX型风力发电机组的日常运行维护。

## 第二章 安全规定

### 2.1 基本要求
- 所有作业人员必须持证上岗
- 高空作业必须使用安全带和防坠器
- 恶劣天气禁止登塔作业

### 2.2 电气安全
- 停电检修必须执行挂牌上锁制度
- 验电后方可作业
- 使用合格的绝缘工具

... （更多内容）
```

### 3. 使用新智能体

创建使用示例 `examples/regulation_qa_demo.py`：

```python
"""规程问答智能体演示"""

import os
import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from agents.regulation_qa_agent import RegulationQAAgent
from core.config import AgentConfig, LLMConfig, KnowledgeBaseConfig


def main():
    # 配置
    config = AgentConfig(
        name="规程问答智能体",
        description="风电运维规程问答专家",
        llm_config=LLMConfig(),
        knowledge_base_config=KnowledgeBaseConfig()
    )
    
    # 创建智能体
    agent = RegulationQAAgent(config)
    
    # 加载知识库
    knowledge_dir = project_root / "knowledge"
    agent.knowledge_base.add_documents_from_directory(str(knowledge_dir))
    
    # 测试问答
    questions = [
        "高空作业需要注意什么？",
        "停电检修的流程是什么？",
        "恶劣天气下可以登塔吗？"
    ]
    
    for question in questions:
        print(f"\n问题: {question}")
        result = agent.process(question)
        print(f"回答: {result['answer']}")
        print("-" * 60)


if __name__ == "__main__":
    main()
```

### 4. 运行测试

```bash
python examples/regulation_qa_demo.py
```

## 扩展功能

### 添加引用追踪

```python
def process(self, query: str, **kwargs) -> Dict[str, Any]:
    # 使用 search_with_score 获取相似度分数
    docs_with_scores = self.knowledge_base.search_with_score(query, k=5)
    
    context_docs = [doc.page_content for doc, score in docs_with_scores]
    
    response = self.llm_client.generate_with_context(
        query=query,
        context=context_docs,
        system_prompt=self.system_prompt
    )
    
    # 添加来源信息
    sources = []
    for doc, score in docs_with_scores[:3]:
        sources.append({
            "content": doc.page_content[:200],
            "score": score,
            "metadata": doc.metadata
        })
    
    return {
        "answer": response,
        "query": query,
        "sources": sources
    }
```

### 添加缓存功能

```python
from functools import lru_cache

class RegulationQAAgent(BaseAgent):
    
    @lru_cache(maxsize=100)
    def _cached_retrieve(self, query: str, k: int = 5):
        """缓存检索结果"""
        return self._retrieve_context(query, k)
    
    def process(self, query: str, **kwargs) -> Dict[str, Any]:
        context_docs = self._cached_retrieve(query)
        # ... 其余代码
```

## 最佳实践

1. **清晰的系统提示**：明确智能体的角色和职责
2. **合理的上下文数量**：通常3-5个文档片段即可
3. **错误处理**：添加try-except捕获异常
4. **日志记录**：记录关键操作和错误
5. **测试**：编写单元测试验证功能

## 下一步

- 为智能体添加Gradio界面
- 实现更复杂的查询处理逻辑
- 集成到生产环境
- 添加监控和分析功能

## 参考资源

- [LangChain文档](https://python.langchain.com/)
- [ChromaDB文档](https://docs.trychroma.com/)
- [项目示例代码](../examples/)
