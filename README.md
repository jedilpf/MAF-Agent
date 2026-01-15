# Microsoft Agent Framework (Enterprise Workflow)

这是一个基于 Multi-Agent 架构的企业级软件开发工作流系统。

## 🌟 核心特性

- **多智能体协作**: 包含 PM、架构师、工程师、QA 四个专门角色。
- **企业级规范**: 强制全中文输出，集成 PEP8 规范提醒。
- **可观测性**: 集成 OpenTelemetry，追踪 Agent 思考链路 (Infrastructure Layer)。
- **状态持久化**: 支持断点续传 (SQLite Checkpoints)。
- **人机回环**: 关键节点 (需求/设计) 需要人工审批 (Human-in-the-loop)。

## 🚀 快速开始

### 1. 配置环境

首先，将 `.env.example` 复制为 `.env` 并填入您的 API Key：

```bash
cp .env.example .env
# 编辑 .env 文件，填入 OPENAI_API_KEY
```

### 2. 运行系统

确保您已激活虚拟环境：
```bash
.\.venv\Scripts\Activate.ps1
```

运行主程序：
```bash
python main.py
```

### 3. 操作流程

1. 输入您的需求 (例如："帮我写一个贪吃蛇游戏")。
2. **产品经理** 会生成 PRD，请在终端输入 `y` 确认。
3. **架构师** 会生成设计文档，请输入 `y` 确认。
4. **工程师** 和 **QA** 将自动完成开发和测试。

## 📁 目录结构

- `agents/`: 智能体定义 (PM, Architect, Engineer, QA)
- `workflow/`: 工作流编排逻辑
- `infrastructure/`: 基础设施 (日志、持久化)
- `main.py`: 入口脚本
