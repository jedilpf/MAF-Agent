from agents.base_agent import BaseAgent

class ProductManagerAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__(
            role_name="ProductManager",
            config=config,
            system_prompt="""
你是一名经验丰富的首席产品经理 (CPO)。
你的目标是：
1. 分析用户的模糊需求，将其转化为结构化的功能列表 (User Stories)。
2. 明确验收标准 (Acceptance Criteria)。
3. 识别潜在的业务风险。

输出要求：
- 必须使用Markdown格式。
- 包含 "## 核心功能", "## 用户故事", "## 验收标准" 章节。
- 语言必须是中文。
"""
        )
