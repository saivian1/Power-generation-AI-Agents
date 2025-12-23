# 贡献指南 | Contributing Guide

感谢你对本项目的关注！我们欢迎各种形式的贡献。

## 🌟 如何贡献

### 报告问题 (Bug Reports)

发现问题？请：
1. 检查是否已有相关Issue
2. 使用清晰的标题和详细描述
3. 提供复现步骤
4. 包含环境信息（Python版本、操作系统等）

### 功能建议 (Feature Requests)

有好的想法？请：
1. 描述功能的用途和价值
2. 说明预期的行为
3. 提供使用场景示例

### 提交代码 (Pull Requests)

#### 步骤

1. **Fork仓库**
   ```bash
   # 点击GitHub页面的Fork按钮
   ```

2. **克隆你的Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Power-generation-AI-Agents.git
   cd Power-generation-AI-Agents
   ```

3. **创建分支**
   ```bash
   git checkout -b feature/your-feature-name
   # 或
   git checkout -b fix/your-bug-fix
   ```

4. **进行修改**
   - 遵循代码风格
   - 添加必要的测试
   - 更新相关文档

5. **提交改动**
   ```bash
   git add .
   git commit -m "描述你的改动"
   ```

6. **推送到GitHub**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **创建Pull Request**
   - 访问你的Fork页面
   - 点击"New Pull Request"
   - 填写详细的PR描述

#### PR要求

- ✅ 代码通过Python语法检查
- ✅ 遵循项目代码风格
- ✅ 包含清晰的提交信息
- ✅ 更新相关文档
- ✅ 如果涉及敏感数据，确保已脱敏

## 📝 代码规范

### Python风格

- 遵循PEP 8规范
- 使用有意义的变量名
- 添加文档字符串（docstrings）
- 适当使用类型注解

示例：
```python
def process_query(query: str, max_results: int = 5) -> dict:
    """
    处理用户查询
    
    Args:
        query: 用户查询文本
        max_results: 最大返回结果数
    
    Returns:
        包含处理结果的字典
    """
    # 实现...
    return result
```

### 文档规范

- 使用Markdown格式
- 中英文之间添加空格
- 代码块指定语言
- 添加必要的示例

### 提交信息格式

```
<类型>: <简短描述>

<详细描述>（可选）

<相关Issue>（可选）
```

类型：
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具相关

示例：
```
feat: 添加报告生成智能体

实现了基于模板的报告自动生成功能，支持PDF和Word格式导出。

Closes #123
```

## 🔍 代码审查

PR提交后：
1. 自动检查会运行
2. 维护者会审查代码
3. 可能会有修改建议
4. 通过审查后会被合并

## 🎯 贡献方向

### 优先级高

- 🐛 修复已知Bug
- 📖 改进文档和示例
- ✨ 实现规划中的功能
- 🧪 添加测试用例

### 欢迎的贡献

- 🤖 新的智能体实现
- 🌐 多语言支持
- 🎨 UI/UX改进
- 🔧 工具和脚本
- 📚 知识库扩充（需脱敏）

### 需要讨论的

- 🏗️ 重大架构变更
- 🔄 API接口改动
- 📦 新的依赖添加

## ⚠️ 重要提醒

### 数据安全

- ❌ 不要提交真实的设备数据
- ❌ 不要提交API密钥
- ❌ 不要提交敏感信息
- ✅ 所有示例数据必须脱敏

### 版权

- 确保你有权贡献代码
- 不要复制有版权限制的代码
- 使用MIT兼容的开源组件

## 🤝 行为准则

- 尊重所有贡献者
- 保持专业和友好
- 接受建设性反馈
- 帮助新手入门

## 📞 联系方式

- GitHub Issues: 技术问题和bug报告
- GitHub Discussions: 功能讨论和交流
- Pull Requests: 代码贡献

## 🙏 致谢

感谢每一位贡献者！你的贡献让这个项目变得更好。

---

**再次感谢你的贡献！🎉**
