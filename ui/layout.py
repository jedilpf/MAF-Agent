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
    if "active_tab" not in st.session_state:
        st.session_state.active_tab = "ProductManager"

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
    st.markdown('<div class="agent-box">', unsafe_allow_html=True)
    st.markdown("### ⚙️ Agent 配置")
    st.write(f"正在配置: **{agent_name}**")
    
    cfg = st.session_state.agent_configs.get(agent_name, {})
    
    model = st.selectbox("模型", ["gpt-4", "gpt-3.5-turbo", "deepseek-v3"], key=f"model_{agent_name}")
    temp = st.slider("温度", 0.0, 1.0, cfg.get("temperature", 0.7), key=f"temp_{agent_name}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", use_container_width=True):
            st.session_state.agent_configs[agent_name] = {
                "model": model,
                "temperature": temp
            }
            del st.session_state.editing_agent
            st.rerun()
    
    with col2:
        if st.button("❌ 取消", use_container_width=True):
            del st.session_state.editing_agent
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# === WORKFLOW PROGRESS ===
def render_workflow_progress():
    workflow_state = st.session_state.workflow_state
    
    # Calculate progress percentage (0-100)
    progress_map = {
        "WAITING": 0,
        "PLANNING": 25,
        "DESIGN": 50,
        "CODING": 75,
        "QA": 90,
        "FINISHED": 100
    }
    progress = progress_map.get(workflow_state, 0)
    
    # Steps config
    steps = [
        {"key": "PLANNING", "icon": "🧠", "label": "需求分析"},
        {"key": "DESIGN", "icon": "📐", "label": "系统设计"},
        {"key": "CODING", "icon": "🔨", "label": "代码开发"},
        {"key": "QA", "icon": "🛡", "label": "质量测试"}
    ]
    
    # Build HTML for Stepper
    # Structure: Wrapper -> [LineBG, LineFill, StepItem1, StepItem2...]
    
    html = '<div class="stepper-wrapper">'
    
    # The Lines
    # Calculate fill width: roughly progress% + some adjustment?
    # Simplification: The CSS var --progress will handle it if we used CSS vars, 
    # but here we use inline style width.
    html += '<div class="stepper-line-bg"></div>'
    html += f'<div class="stepper-line-fill" style="width: {progress}%;"></div>'
    
    # The Steps
    for step in steps:
        is_done = progress_map.get(step["key"], 0) < progress
        is_active = workflow_state == step["key"]
        
        state_class = ""
        if is_active:
            state_class = "active"
        elif is_done:
            state_class = "done"
        else:
            state_class = "wait"
            
        html += f'''
        <div class="step-item {state_class}">
            <div class="step-circle">{step["icon"]}</div>
            <div class="step-label">{step["label"]}</div>
        </div>
        '''
    
    html += '</div>'
    
    # Force single line to avoid any markdown issues (being paranoid)
    html = html.replace('\n', '').replace('    ', ' ')
    
    st.markdown(html, unsafe_allow_html=True)

# === NAVIGATION TABS ===
def render_navigation_tabs():
    agents = [
        {"key": "ProductManager", "icon": "🧠", "label": "产品经理", "subtitle": "需求分析"},
        {"key": "Architect", "icon": "📐", "label": "系统架构师", "subtitle": "架构设计"},
        {"key": "Engineer", "icon": "🔨", "label": "开发工程师", "subtitle": "代码实现"},
        {"key": "QA", "icon": "🛡", "label": "测试工程师", "subtitle": "质量保证"}
    ]
    
    # Wrapper start
    st.markdown('<div class="tabs-container">', unsafe_allow_html=True)
    
    if "active_tab" not in st.session_state:
        st.session_state.active_tab = "ProductManager"
    
    # We use columns inside the wrapper to place buttons?
    # Streamlit buttons in columns usually have wide margins.
    # Let's try putting them side-by-side using columns but with gap trick.
    
    cols = st.columns(len(agents))
    for idx, agent in enumerate(agents):
        with cols[idx]:
            # Button Label: Icon + Name
            label = f"{agent['icon']} {agent['label']}"
            if st.button(label, key=f"tab_{agent['key']}", use_container_width=True):
                st.session_state.active_tab = agent["key"]
                st.rerun()
                
    st.markdown('</div>', unsafe_allow_html=True)

# === AGENT PANEL ===
def render_agent_panel(agent_key: str):
    agent_info = {
        "ProductManager": {
            "icon": "🧠",
            "title": "Product Manager", 
            "subtitle": "需求分析 & PRD",
            "artifact_key": "prd",
            "workflow_state": "PLANNING"
        },
        "Architect": {
            "icon": "📐",
            "title": "System Architect",
            "subtitle": "系统架构 & 技术选型",
            "artifact_key": "design",
            "workflow_state": "DESIGN"
        },
        "Engineer": {
            "icon": "🔨",
            "title": "Senior Engineer",
            "subtitle": "全栈开发 & 代码实现",
            "artifact_key": "code",
            "workflow_state": "CODING"
        },
        "QA": {
            "icon": "🛡",
            "title": "QA Engineer",
            "subtitle": "质量保证 & 测试报告",
            "artifact_key": "qa_report",
            "workflow_state": "QA"
        }
    }
    
    info = agent_info.get(agent_key, {})
    is_active = st.session_state.workflow_state == info.get("workflow_state")
    is_done = info.get("artifact_key") in st.session_state.artifacts
    
    # Status Tag HTML
    if is_active:
        status_html = '<span class="status-tag active">Processing</span>'
    elif is_done:
        status_html = '<span class="status-tag done">Completed</span>'
    else:
        status_html = '<span class="status-tag wait">Waiting</span>'
    
    st.markdown('<div class="agent-box">', unsafe_allow_html=True)
    
    # Header
    st.markdown(f'''
    <div class="agent-header-row">
        <div class="agent-avatar">{info.get("icon")}</div>
        <div style="flex:1">
            <div style="font-size:1.8rem; font-weight:800; color:white;">{info.get("title")}</div>
            <div style="color:#94a3b8; font-size:0.9rem;">{info.get("subtitle")}</div>
        </div>
        <div>{status_html}</div>
        <div></div> 
    </div>
    ''', unsafe_allow_html=True) 
    # Empty div at end just for spacing balance if needed
    
    # Config button (Top right in header? Hard with streamlit constraints. Keep separating config)
    col_cfg, _ = st.columns([1, 5])
    with col_cfg:
        if st.button("⚙️ Configure", key=f"config_{agent_key}"):
            st.session_state.editing_agent = agent_key
            st.rerun()

    # Content
    if is_active:
        container = st.empty()
        st.session_state.agent_containers[agent_key] = container
        container.info("⏳ AI Agent is thinking...")
    
    if is_done:
        artifact_key = info.get("artifact_key")
        content = st.session_state.artifacts.get(artifact_key, "")
        st.markdown("##### 📄 Output Artifact")
        with st.expander("Expand to view details", expanded=True):
            st.markdown(f"```\n{content[:1000]}...\n```") 
            # Use markdown code block for cleaner look than text_area
    
    st.markdown('</div>', unsafe_allow_html=True)

# === DASHBOARD ===
def render_dashboard():
    # Title Section
    st.markdown('<div class="header-container">', unsafe_allow_html=True)
    st.markdown('<h1 class="scifi-title">MAF WORKFLOW</h1>', unsafe_allow_html=True)
    st.markdown('<div class="scifi-subtitle">Microsoft Agent Framework · Enterprise Edition</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Stepper
    render_workflow_progress()
    
    # Tabs
    render_navigation_tabs()
    
    # Main Agent View
    render_agent_panel(st.session_state.active_tab)
    
    # Generated Files
    if st.session_state.generated_files:
        st.markdown("### 📦 Workspace Files")
        for fname, content in st.session_state.generated_files.items():
            with st.expander(f"📄 {fname}"):
                st.code(content, language="python")

    # Logs & Footer Controls
    render_logs_and_controls()

# === LOGS & CONTROLS ===
def render_logs_and_controls():
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col_log, col_ctrl = st.columns([2, 1])
    
    with col_log:
        st.markdown("##### 📟 System Kernel Logs")
        if st.session_state.kernel_logs:
            log_html = '<div class="console-box">'
            for log in st.session_state.kernel_logs[-8:]:
                color = "#94a3b8"
                if log["level"] == "ERROR": color = "#ef4444"
                elif log["level"] == "SUCCESS": color = "#10b981"
                
                log_html += f'<div style="margin-bottom:4px"><span style="color:#64748b; margin-right:8px">[{log["timestamp"]}]</span><span style="color:{color}">[{log["source"]}] {log["message"]}</span></div>'
            log_html += '</div>'
            st.markdown(log_html, unsafe_allow_html=True)
        else:
            st.info("System Ready.")
            
    with col_ctrl:
        st.markdown("##### 🎮 Command Center")
        user_req = st.text_input("Mission Objective:", placeholder="Build a snake game...")
        
        if st.button("🚀 IGNITE WORKFLOW", type="primary", use_container_width=True):
            if st.session_state.workflow_state in ["WAITING", "FINISHED"]:
                if user_req:
                    st.session_state.context = {"user_request": user_req}
                    st.session_state.workflow_state = "PLANNING"
                    st.session_state.active_tab = "ProductManager"
                    st.session_state.auto_run = True
                    add_kernel_log("SYSTEM", f"Mission Started: {user_req}", "INFO")
                    st.rerun()
                else:
                    st.toast("Please input a mission objective.", icon="⚠️")
            else:
                st.session_state.auto_run = True
                st.rerun()
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("⏸ PAUSE", use_container_width=True):
                st.session_state.auto_run = False
                add_kernel_log("SYSTEM", "Workflow Paused", "WARNING")
                st.rerun()
        with c2:
            if st.button("⏹ ABORT", use_container_width=True):
                st.session_state.workflow_state = "WAITING"
                st.session_state.auto_run = False
                add_kernel_log("SYSTEM", "Workflow Aborted", "ERROR")
                st.rerun()

# === EXECUTE STEP (CORE ENGINE) ===
async def execute_current_step():
    step = st.session_state.workflow_state
    
    def get_agent_config(agent_key):
        return st.session_state.agent_configs.get(agent_key, {})
    
    add_kernel_log("ORCHESTRATOR", f"Executing Phase: {step}", "INFO")
    
    async def run_agent_stream(agent, prompt, agent_name):
        full_text = ""
        container = st.session_state.agent_containers.get(agent_name)
        
        # Switch to the active agent's tab
        tab_map = {
            "ProductManager": "ProductManager",
            "Architect": "Architect",
            "Engineer": "Engineer",
            "QA": "QA"
        }
        if agent_name in tab_map:
            st.session_state.active_tab = tab_map[agent_name]
        
        # Just use regular chat method
        full_text = await agent.chat(prompt)
        
        if container:
            container.success("✅ Protocol Complete")
            with container.expander("View Output"):
                st.text(full_text[:300] + ("..." if len(full_text) > 300 else ""))
        
        add_kernel_log(agent_name, "Task Completed", "SUCCESS")
        return full_text
    
    if step == "PLANNING" and "prd" not in st.session_state.context:
        pm = ProductManagerAgent(config=get_agent_config("ProductManager"))
        prd = await run_agent_stream(pm, f"Create PRD for: {st.session_state.context.get('user_request')}", "ProductManager")
        st.session_state.context["prd"] = prd
        st.session_state.artifacts["prd"] = prd
        st.session_state.workflow_state = "DESIGN"
    
    elif step == "DESIGN" and "design" not in st.session_state.context:
        arch = ArchitectAgent(config=get_agent_config("Architect"))
        design = await run_agent_stream(arch, f"Design based on: {st.session_state.context['prd']}", "Architect")
        st.session_state.context["design"] = design
        st.session_state.artifacts["design"] = design
        st.session_state.workflow_state = "CODING"
    
    elif step == "CODING" and "code" not in st.session_state.context:
        eng = EngineerAgent(config=get_agent_config("Engineer"))
        code = await run_agent_stream(eng, f"Code based on: {st.session_state.context['design']}", "Engineer")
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
                add_kernel_log("FS", f"Persisted {len(files)} files", "SUCCESS")
        except Exception as e:
            add_kernel_log("FS", f"Write Error: {e}", "ERROR")
        
        st.session_state.workflow_state = "QA"
    
    elif step == "QA" and "qa_report" not in st.session_state.context:
        qa = QAAgent(config=get_agent_config("QA"))
        report = await run_agent_stream(qa, f"Review code: {st.session_state.context['code']}", "QA")
        st.session_state.context["qa_report"] = report
        st.session_state.artifacts["qa_report"] = report
        st.session_state.workflow_state = "FINISHED"
        st.session_state.auto_run = False
        add_kernel_log("SYSTEM", "Workflow Operation Successful", "SUCCESS")
