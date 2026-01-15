import asyncio
import os
from dotenv import load_dotenv
from workflow.main_flow import SoftwareDevelopmentWorkflow

def main():
    # 1. 加载环境变量
    load_dotenv()
    
    # 2. 检查 API Key (如果不存在，将自动进入 Demo 模式)
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("AZURE_OPENAI_API_KEY"):
        print("⚠️ 未找到 API Key。系统将运行在 [演示模式] (Demo Mode)。")
        os.environ["MAF_DEMO_MODE"] = "true"

    # 3. 获取用户输入
    user_request = input("✨ 请输入您想要开发的软件需求 (中文): ")
    if not user_request:
        print("需求不能为空。")
        return

    # 4. 运行工作流
    workflow = SoftwareDevelopmentWorkflow()
    asyncio.run(workflow.run(user_request))

if __name__ == "__main__":
    main()
