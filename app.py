import streamlit as st
import asyncio
import uuid
from dotenv import load_dotenv

# 导入 UI 模块
import ui.styles
import ui.sidebar
import ui.layout

# 页面配置
st.set_page_config(
    page_title="MAF 任务控制中心",
    page_icon="🌌",
    layout="wide",
    menu_items={
        'Get Help': 'https://www.google.com',
        'About': "## MAF 科幻仪表盘\n\n全自动 AI 软件开发流水线。"
    }
)

# 加载环境
load_dotenv()

# --- 注入样式 ---
st.markdown(ui.styles.get_css(), unsafe_allow_html=True)
st.markdown(ui.styles.get_particles_html(), unsafe_allow_html=True)

# --- Session State 初始化 ---
if "workflow_state" not in st.session_state:
    st.session_state.workflow_state = "INIT"
if "messages" not in st.session_state:
    st.session_state.messages = []
if "artifacts" not in st.session_state:
    st.session_state.artifacts = {}
if "execution_id" not in st.session_state:
    st.session_state.execution_id = str(uuid.uuid4())
if "agent_configs" not in st.session_state:
    st.session_state.agent_configs = {}
if "auto_run" not in st.session_state:
    st.session_state.auto_run = False
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "ProductManager"

# --- 渲染侧边栏 ---
ui.sidebar.render_sidebar()

# --- 主界面路由逻辑 ---
# 检查是否处于编辑模式
if "editing_agent" in st.session_state and st.session_state.editing_agent:
    # 渲染独立配置页面
    ui.layout.render_agent_config_view(st.session_state.editing_agent)
    
else:
    # 渲染标准仪表盘
    ui.layout.render_dashboard()
    
    # [Check Auto Run]
    # 在主循环末尾检查是否需要继续执行
    if st.session_state.get("auto_run", False) and st.session_state.workflow_state != "WAITING" and st.session_state.workflow_state != "FINISHED":
        asyncio.run(ui.layout.execute_current_step())
