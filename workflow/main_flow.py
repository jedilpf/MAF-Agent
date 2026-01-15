import asyncio
import uuid
import logging
from typing import Dict, Any

from infrastructure.persistence import WorkflowPersistence
from agents.product_manager import ProductManagerAgent
from agents.architect import ArchitectAgent
from agents.engineer import EngineerAgent
from agents.qa import QAAgent

logger = logging.getLogger("maf_workflow")

class SoftwareDevelopmentWorkflow:
    """
    [Enterprise] 软件开发工作流编排器。
    管理 Agent 之间的协作、状态流转和人机回环。
    """
    def __init__(self):
        self.persistence = WorkflowPersistence()
        self.pm = ProductManagerAgent()
        self.architect = ArchitectAgent()
        self.engineer = EngineerAgent()
        self.qa = QAAgent()
        
        # 简单的状态上下文
        self.context: Dict[str, Any] = {}
        self.execution_id = str(uuid.uuid4())

    async def run(self, initial_request: str):
        """运行完整工作流"""
        print(f"🚀 启动工作流 (ID: {self.execution_id})")
        print(f"📝 用户需求: {initial_request}\n")
        
        self.context["user_request"] = initial_request
        self.persistence.save_checkpoint(self.execution_id, "START", self.context)

        # ----------------------------------------------------
        # Phase 1: 需求分析 (Product Manager)
        # ----------------------------------------------------
        logger.info("Entering Phase 1: Planning")
        print("\n--- 🤖 [PM] 产品经理正在分析需求... ---")
        
        prd_content = await self.pm.chat(f"用户需求如下: {initial_request}. 请生成PRD。")
        self.context["prd"] = prd_content
        print(f"\n📄 [PM] 需求文档 (Preview):\n{prd_content[:200]}...\n")
        
        if not await self._human_approval("需求文档"):
            print("❌ 用户拒绝了需求文档。流程终止。")
            return

        self.persistence.save_checkpoint(self.execution_id, "PLANNING_COMPLETE", self.context)

        # ----------------------------------------------------
        # Phase 2: 架构设计 (Architect)
        # ----------------------------------------------------
        logger.info("Entering Phase 2: Design")
        print("\n--- 🤖 [Architect] 架构师正在设计系统... ---")
        
        design_content = await self.architect.chat(
            f"基于以下需求文档，请进行架构设计:\n\n{prd_content}"
        )
        self.context["design"] = design_content
        print(f"\n📐 [Architect] 设计方案 (Preview):\n{design_content[:200]}...\n")
        
        if not await self._human_approval("架构设计"):
            print("❌ 用户拒绝了架构设计。流程终止。")
            return

        self.persistence.save_checkpoint(self.execution_id, "DESIGN_COMPLETE", self.context)

        # ----------------------------------------------------
        # Phase 3: 编码实现 (Engineer)
        # ----------------------------------------------------
        logger.info("Entering Phase 3: Coding")
        print("\n--- 🤖 [Engineer] 工程师正在编写代码... ---")
        
        code_content = await self.engineer.chat(
            f"需求文档:\n{prd_content}\n\n架构设计:\n{design_content}\n\n请编写代码。"
        )
        self.context["code"] = code_content
        print(f"\n💻 [Engineer] 代码产出 (Preview):\n{code_content[:200]}...\n")
        
        self.persistence.save_checkpoint(self.execution_id, "CODING_COMPLETE", self.context)

        # ----------------------------------------------------
        # Phase 4: 质量保障 (QA)
        # ----------------------------------------------------
        logger.info("Entering Phase 4: QA")
        print("\n--- 🤖 [QA] 质量专家正在审查... ---")
        
        qa_report = await self.qa.chat(
            f"请审查以下代码:\n\n{code_content}"
        )
        print(f"\n🐛 [QA] 审查报告:\n{qa_report}\n")

        print("\n✅ 工作流执行完毕!")

    async def _human_approval(self, artifact_name: str) -> bool:
        """[Enterprise] 人机回环审批"""
        while True:
            choice = input(f"\n👤 [Human] 您通过 '{artifact_name}' 吗? (y/n): ").strip().lower()
            if choice == 'y':
                return True
            elif choice == 'n':
                return False
            else:
                print("请输入 y 或 n。")
