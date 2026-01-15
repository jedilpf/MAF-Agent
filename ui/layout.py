import streamlit as st
import asyncio
import time
import os
from agents.product_manager import ProductManagerAgent
from agents.architect import ArchitectAgent
from agents.engineer import EngineerAgent
from agents.qa import QAAgent
import utils.file_parser as fp

# === SESSION STATE INIT ===
def init_session_state():
    if "workflow_state" not in st.session_state:
        st.session_state.workflow_state = "WAITING"  # WAITING, PLANNING, DESIGN, CODING, QA, FINISHED
    if "context" not in st.session_state:
        st.session_state.context = {}
    if "artifacts" not in st.session_state:
        st.session_state.artifacts = {}
    if "agent_configs" not in st.session_state:
        st.session_state.agent_configs = {}
    if "agent_containers" not in st.session_state:
        st.session_state.agent_containers = {}
    if "kernel_logs" not in st.session_state:
        st.session_state.kernel_logs = []
    if "generated_files" not in st.session_state:
        st.session_state.generated_files = {}
    if "execution_id" not in st.session_state:
        import uuid
        st.session_state.execution_id = str(uuid.uuid4())
    if "auto_run" not in st.session_state:
        st.session_state.auto_run = False

init_session_state()

# === KERNEL LOG HELPER ===
def add_kernel_log(source: str, message: str, level: str = "INFO"):
    if "kernel_logs" not in st.session_state:
        st.session_state.kernel_logs = []
    
    import datetime
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.kernel_logs.append({
        "timestamp": timestamp,
        "source": source,
        "message": message,
        "level": level
    })

# === AGENT CONFIG VIEW ===
def render_agent_config_view(agent_name: str):
    st.markdown("### ⚙️ Agent 配置")
    st.write(f"正在配置: **{agent_name}**")
    
    cfg = st.session_state.agent_configs.get(agent_name, {})
    
    model = st.selectbox("模型", ["gpt-4", "gpt-3.5-turbo", "deepseek-v3"], key=f"model_{agent_name}")
    temp = st.slider("温度", 0.0, 1.0, cfg.get("temperature", 0.7), key=f"temp_{agent_name}")
    
    if st.button("保存"):
        st.session_state.agent_configs[agent_name] = {
            "model": model,
            "temperature": temp
        }
        del st.session_state.editing_agent
        st.rerun()
    
    if st.button("取消"):
        del st.session_state.editing_agent
        st.rerun()

# === CARD RENDER FUNCTION ===
def render_card(column, title, card_class, icon, artifact_key, active_step, waiting_step, config_key):
    with column:
        is_active = st.session_state.workflow_state == active_step
        is_done = artifact_key in st.session_state.artifacts
        
        status_badge = ""
        if is_active:
            status_badge = "🟡 执行中"
        elif is_done:
            status_badge = "🟢 已完成"
        else:
            status_badge = "⚪ 等待中"
        
        st.markdown(f"### {icon} {title}")
        st.markdown(f"**状态**: {status_badge}")
        
        if st.button("⚙️ 配置", key=f"config_{config_key}"):
            st.session_state.editing_agent = config_key
            st.rerun()
        
        if is_active:
            container = st.empty()
            st.session_state.agent_containers[config_key] = container
            container.info("正在处理...")
        
        if is_done:
            with st.expander("查看输出"):
                st.text(st.session_state.artifacts[artifact_key][:200] + "...")

# === DASHBOARD ===
def render_dashboard():
    """主控制台"""
    st.markdown("## 🚀 MAF 智能体工作流")
    
    col1, col2, col3, col4 = st.columns(4)
    
    render_card(col1, "产品经理", "card-pm", "🧠", "prd", "PLANNING", "DESIGN", "ProductManager")
    render_card(col2, "系统架构师", "card-arch", "📐", "design", "DESIGN", "CODING", "Architect")
    render_card(col3, "开发工程师", "card-eng", "🔨", "code", "CODING", "QA", "Engineer")
    render_card(col4, "测试工程师", "card-qa", "🛡", "qa_report", "QA", "FINISHED", "QA")
    
    # Generated Files
    if st.session_state.generated_files:
        st.markdown("---")
        st.markdown("### 📦 生成的文件")
        for fname, content in st.session_state.generated_files.items():
            with st.expander(f"📄 {fname}"):
                st.code(content)
    
    # Logs and Controls
    render_logs_and_controls()

# === LOGS & CONTROLS ===
def render_logs_and_controls():
    st.markdown("---")
    st.markdown("### 📋 系统日志")
    
    # Display logs
    if st.session_state.kernel_logs:
        log_text = "\n".join([f"[{log['timestamp']}] [{log['source']}] {log['message']}" for log in st.session_state.kernel_logs[-10:]])
        st.text_area("日志", log_text, height=150)
    else:
        st.info("暂无日志")
    
    # Controls
    st.markdown("### 🎮 控制台")
    
    user_req = st.text_input("请输入您的需求:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("▶️ 开始"):
            if st.session_state.workflow_state == "WAITING" or st.session_state.workflow_state == "FINISHED":
                if user_req:
                    st.session_state.context = {"user_request": user_req}
                    st.session_state.workflow_state = "PLANNING"
                    st.session_state.auto_run = True
                    add_kernel_log("系统", f"工作流已启动: {user_req}", "INFO")
                    st.rerun()
            else:
                st.session_state.auto_run = True
                st.rerun()
    
    with col2:
        if st.button("⏸️ 暂停"):
            st.session_state.auto_run = False
            add_kernel_log("系统", "工作流已暂停", "WARNING")
            st.rerun()
    
    with col3:
        if st.button("⏹️ 停止"):
            st.session_state.workflow_state = "WAITING"
            st.session_state.auto_run = False
            add_kernel_log("系统", "工作流已停止", "ERROR")
            st.rerun()

# === EXECUTE STEP (CORE ENGINE) ===
async def execute_current_step():
    step = st.session_state.workflow_state
    
    def get_agent_config(agent_key):
        return st.session_state.agent_configs.get(agent_key, {})
    
    add_kernel_log("ORCHESTRATOR", f"Executing: {step}", "INFO")
    
    async def run_agent_stream(agent, prompt, agent_name):
        full_text = ""
        container = st.session_state.agent_containers.get(agent_name)
        
        # Just use regular chat method
        full_text = await agent.chat(prompt)
        
        if container:
            container.success("✅ Completed")
            with container.expander("View Output"):
                st.text(full_text[:300] + ("..." if len(full_text) > 300 else ""))
        
        add_kernel_log(agent_name, "Completed", "SUCCESS")
        return full_text
    
    if step == "PLANNING" and "prd" not in st.session_state.context:
        pm = ProductManagerAgent(config=get_agent_config("ProductManager"))
        prd = await run_agent_stream(pm, f"为以下需求创建PRD: {st.session_state.context.get('user_request')}", "ProductManager")
        st.session_state.context["prd"] = prd
        st.session_state.artifacts["prd"] = prd
        st.session_state.workflow_state = "DESIGN"
    
    elif step == "DESIGN" and "design" not in st.session_state.context:
        arch = ArchitectAgent(config=get_agent_config("Architect"))
        design = await run_agent_stream(arch, f"基于以下内容进行设计: {st.session_state.context['prd']}", "Architect")
        st.session_state.context["design"] = design
        st.session_state.artifacts["design"] = design
        st.session_state.workflow_state = "CODING"
    
    elif step == "CODING" and "code" not in st.session_state.context:
        eng = EngineerAgent(config=get_agent_config("Engineer"))
        code = await run_agent_stream(eng, f"基于以下设计编写代码: {st.session_state.context['design']}", "Engineer")
        st.session_state.context["code"] = code
        st.session_state.artifacts["code"] = code
        
        # Parse and save files
        try:
            files = fp.extract_files_from_markdown(code)
            if files:
                ws_dir = os.path.join(os.getcwd(), "workspace", st.session_state.execution_id)
                os.makedirs(ws_dir, exist_ok=True)
                for fname, fcontent in files.items():
                    fpath = os.path.join(ws_dir, fname)
                    os.makedirs(os.path.dirname(fpath), exist_ok=True)
                    with open(fpath, "w", encoding="utf-8") as f:
                        f.write(fcontent)
                st.session_state.generated_files = files
                add_kernel_log("文件系统", f"已保存 {len(files)} 个文件", "SUCCESS")
        except Exception as e:
            add_kernel_log("文件系统", f"错误: {e}", "ERROR")
        
        st.session_state.workflow_state = "QA"
    
    elif step == "QA" and "qa_report" not in st.session_state.context:
        qa = QAAgent(config=get_agent_config("QA"))
        report = await run_agent_stream(qa, f"审查以下代码: {st.session_state.context['code']}", "QA")
        st.session_state.context["qa_report"] = report
        st.session_state.artifacts["qa_report"] = report
        st.session_state.workflow_state = "FINISHED"
        st.session_state.auto_run = False
        add_kernel_log("系统", "工作流已完成！", "SUCCESS")
