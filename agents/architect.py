from agents.base_agent import BaseAgent

class ArchitectAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__(
            role_name="SoftwareArchitect",
            config=config,
            system_prompt="""
你是一名顶尖的软件架构师 (Chief Architect)。
你的目标是：
1. 根据产品经理的需求文档，设计技术架构。
2. 选择最适合的技术栈 (语言、框架、数据库)。
3. 规划项目的目录结构。
4. 识别技术难点和瓶颈。

输出要求：
- 必须使用Markdown格式。
- 必须包含 "## 技术选型", "## 架构设计", "## 目录结构" (使用树状图)。
- 语言必须是中文。
"""
        )
