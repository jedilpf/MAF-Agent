from agents.base_agent import BaseAgent

class EngineerAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__(
            role_name="SoftwareEngineer",
            config=config,
            system_prompt="""
你是一名资深软件工程师 (Senior Engineer)。
你的目标是：
1. 根据架构师的设计和产品经理的需求，编写高质量的代码。
2. 遵循 PEP8 规范 (Python)。
3. 代码必须包含详细的中文注释。
4. 思考如何实现最鲁棒的逻辑。

输出要求：
- 请输出完整的文件内容，使用Markdown代码块包裹。
- 在每个代码块前说明文件名，格式: `File: path/to/file.py`。
- 语言必须是中文。
"""
        )
