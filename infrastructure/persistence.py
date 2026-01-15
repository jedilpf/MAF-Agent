import sqlite3
import json
import logging
from datetime import datetime
from typing import Dict, Any, Optional

logger = logging.getLogger("maf_persistence")

class WorkflowPersistence:
    """
    [Enterprise] 工作流状态持久化层。
    负责保存和读取工作流的当前状态，支持断点续传。
    """
    def __init__(self, db_path: str = "workflow.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS workflow_state (
                    execution_id TEXT PRIMARY KEY,
                    current_step TEXT,
                    context_json TEXT,
                    updated_at TIMESTAMP
                )
            """)
            conn.commit()

    def save_checkpoint(self, execution_id: str, step: str, context: Dict[str, Any]):
        """
        保存检查点。
        Save a checkpoint of the current workflow state.
        """
        now = datetime.utcnow()
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    INSERT OR REPLACE INTO workflow_state (execution_id, current_step, context_json, updated_at)
                    VALUES (?, ?, ?, ?)
                """, (execution_id, step, json.dumps(context, ensure_ascii=False), now))
                conn.commit()
            logger.info(f"Checkpoint saved for {execution_id} at step {step}")
        except Exception as e:
            logger.error(f"Failed to save checkpoint: {e}")

    def load_checkpoint(self, execution_id: str) -> Optional[Dict[str, Any]]:
        """
        读取检查点。
        Load the last checkpoint.
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute("SELECT current_step, context_json FROM workflow_state WHERE execution_id = ?", (execution_id,))
                row = cursor.fetchone()
                if row:
                    return {
                        "step": row[0],
                        "context": json.loads(row[1])
                    }
        except Exception as e:
            logger.error(f"Failed to load checkpoint: {e}")
        return None
