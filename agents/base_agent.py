import logging
import os
import json
from typing import Optional
from openai import AsyncOpenAI, AsyncAzureOpenAI

# 获取我们在 infrastructure/telemetry.py 配置的 tracer
from infrastructure.telemetry import tracer

logger = logging.getLogger("maf_agent")

class BaseAgent:
    """
    [Enterprise] 基础智能体类 (Base Agent).
    使用原生 OpenAI/Azure SDK 实现，以确在 Python 3.8 环境下的最大稳定性。
    强制要求中文输出。
    """
    def __init__(self, role_name: str, system_prompt: str, config: Optional[dict] = None):
        self.role_name = role_name
        self.config = config or {}
        self.client = None # Prevent AttributeError in Demo Mode
        self._configure_client()
        
        # 强制注入中文指令
        self.system_prompt = f"""
{system_prompt}

[IMPORTANT]
Language Requirement: You function within a CHINESE software development team. 
ALL your thoughts, outputs, documentations, and code comments MUST be in CHINESE (Simplified).
Do NOT speak English unless writing specific code keywords or standard libraries.
"""

    def _configure_client(self):
        """
        [Enterprise] 配置 AI Client 适配层.
        根据 provider 类型自动适配不同的 SDK 初始化策略。
        """
        provider = self.config.get("provider", "openai").lower()
        api_key = self.config.get("api_key") or os.getenv("OPENAI_API_KEY")
        base_url = self.config.get("base_url") or os.getenv("OPENAI_BASE_URL")
        
        self.provider = provider
        
        logger.info(f"Agent {self.role_name} initializing for provider: {provider}")

        # Check for Mock Mode
        if os.getenv("MAF_DEMO_MODE") == "true":
             return

        # 1. Azure OpenAI Adaptation
        if provider == "azure" or os.getenv("OPENAI_API_TYPE") == "azure":
            self.deployment = self.config.get("model") or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
            endpoint = base_url or os.getenv("AZURE_OPENAI_ENDPOINT")
            api_key = api_key or os.getenv("AZURE_OPENAI_API_KEY")
            
            if not all([self.deployment, endpoint, api_key]):
                logger.warning(f"Agent {self.role_name}: Azure credentials missing.")
                return

            self.client = AsyncAzureOpenAI(
                api_key=api_key,
                api_version="2023-05-15",
                azure_endpoint=endpoint
            )
            
        # 2. DeepSeek / Moonshot / Aliyun (OpenAI Compatible)
        elif provider in ["deepseek", "volcengine", "moonshot", "aliyun", "siliconflow"]:
            if not api_key: 
                logger.warning(f"Agent {self.role_name}: API Key missing for {provider}.")
                return
                
            # DeepSeek Specific Optimizations (Example)
            default_headers = {}
            if provider == "deepseek":
                default_headers = {"X-DeepSeek-App": "Nexus-OS"}
            
            self.client = AsyncOpenAI(
                api_key=api_key, 
                base_url=base_url,
                default_headers=default_headers
            )
            
        # 3. Ollama (Local)
        elif provider == "ollama":
            base_url = base_url or "http://localhost:11434/v1"
            self.client = AsyncOpenAI(
                api_key="ollama", 
                base_url=base_url
            )
            
        # 4. Standard OpenAI (Default)
        else:
            if not api_key:
                logger.warning(f"Agent {self.role_name}: OpenAI API key missing.")
                return
            self.client = AsyncOpenAI(api_key=api_key, base_url=base_url)

    def register_callback(self, callback):
        """Register an async callback for event emission"""
        self.event_callback = callback

    async def _emit(self, event_type: str, data: dict):
        """Emit an event via the registered callback"""
        if hasattr(self, 'event_callback') and self.event_callback:
            await self.event_callback(self.role_name, event_type, data)

    async def chat_with_stream(self, user_input: str, context: Optional[dict] = None):
        """
        [NEW] 执行流式对话 (Streaming Chat)
        Returns: AsyncGenerator producing text chunks
        """
        # Demo Mode Logic
        if not self.client:
            # Simulate streaming in demo mode
            full_response = self._get_mock_response(user_input)
            import asyncio
            for char in full_response:
                yield char
                # await asyncio.sleep(0.005) # simulate typing speed
            return

        with tracer.start_as_current_span(f"{self.role_name}.chat_stream") as span:
            span.set_attribute("user.input", user_input)
            logger.info(f"[{self.role_name}] Stream Request: {user_input[:50]}...")
            
            try:
                messages = [
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_input}
                ]
                
                default_env_model = os.getenv("OPENAI_MODEL_NAME", "gpt-4")
                model = self.config.get("model") or (self.deployment if "azure" in self.provider else default_env_model)
                temp = self.config.get("temperature", 0.7)
                
                # [STREAMING CALL]
                await self._emit("thought", {"content": f"Thinking about: {user_input[:50]}...", "status": "thinking"})
                
                stream = await self.client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=temp,
                    max_tokens=4000, # Increase limit for long content
                    stream=True # Enable Streaming
                )
                
                full_content = ""
                async for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        content = chunk.choices[0].delta.content
                        full_content += content
                        yield content
                
                logger.info(f"[{self.role_name}] Stream Complete. Total length: {len(full_content)}")
                span.set_attribute("agent.response_length", len(full_content))
                await self._emit("thought", {"content": "Task completed.", "status": "idle"})
                
            except Exception as e:
                err_msg = f"LLM Stream Failed: {str(e)}"
                logger.error(err_msg)
                span.record_exception(e)
                yield f"\n[SYSTEM ERROR]: {err_msg}"

    async def chat(self, user_input: str, context: Optional[dict] = None) -> str:
        """
        [Backward Compatibility] 执行非流式对话，但内部使用流式聚合。
        """
        full_response = ""
        async for chunk in self.chat_with_stream(user_input, context):
            full_response += chunk
        return full_response

    def _get_mock_response(self, user_input: str) -> str:
        """生成模拟响应"""
        if self.role_name == "ProductManager":
            return """## 核心功能
1. 游戏开始界面
2. 蛇的移动控制 (上下左右)
3. 食物随机生成
4. 得分统计

## 用户故事
- 作为玩家，我希望通过键盘控制蛇的移动。
- 作为玩家，我希望吃到食物后蛇身变长。

## 验收标准
- 撞墙或撞到自己，游戏结束。
"""
        elif self.role_name == "SoftwareArchitect":
            return """## 技术选型
- 语言: Python 3.10
- GUI库: Pygame (轻量级，适合2D游戏)

## 架构设计
- `SnakeGame`: 游戏主循环类
- `Snake`: 蛇实体类
- `Food`: 食物实体类

## 目录结构
```
snake_game/
├── main.py
├── game.py
└── entities/
    ├── snake.py
    └── food.py
```
"""
        elif self.role_name == "SoftwareEngineer":
            return """File: snake_game/main.py
```python
import pygame
# 初始化游戏...
print("Snake Game Started")
```

File: snake_game/game.py
```python
class SnakeGame:
    def __init__(self):
        # 游戏逻辑...
        pass
```
(此处省略具体实现，仅作演示)
"""
        elif self.role_name == "QASpecialist":
            return """## 代码审查
- 代码结构清晰，符合架构设计。
- 只有少量硬编码配置，建议提取到配置文件。

## 测试计划
- [x] 测试蛇的移动方向控制。
- [x] 测试吃到食物后的长度增加。
- [x] 测试碰撞检测逻辑。

## 结论
代码质量合格，**PASS**。
"""
        return "Simulated Response"
