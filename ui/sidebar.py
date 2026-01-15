import streamlit as st
import os
import uuid
import time

def render_sidebar():
    with st.sidebar:
        st.markdown("## 💠 控制台菜单 (MENU)")
        
        # 1. 设置与 API
        with st.expander("⚙️ 系统设置 (SETTINGS)", expanded=True):
            provider_options = [
                "演示模式 (Demo)", 
                "OpenAI (Official)", 
                "Azure OpenAI", 
                "Volcengine (DeepSeek)",
                "Google Gemini",
                "Moonshot (Kimi)",
                "Aliyun DashScope (Qwen)",
                "SiliconFlow (Cloud)",
                "Ollama (Local)"
            ]
            config_mode = st.selectbox("AI 服务商", provider_options, index=3) # Default to Volcengine

            # ---------------- PRESETS ----------------
            presets = {
                "Volcengine (DeepSeek)": {
                    "base": "https://ark.cn-beijing.volces.com/api/v3",
                    "model": "deepseek-v3-2-251201",
                    "key": "d8311ce4-8b8a-4678-9f9e-350cbd22ab63",
                    "msg": "🟢 Volcengine 在线"
                },
                "Google Gemini": {
                    "base": "https://generativelanguage.googleapis.com/v1beta/openai/",
                    "model": "gemini-1.5-flash",
                    "key": "",
                    "msg": "✨ Google Gemini 在线"
                },
                "Moonshot (Kimi)": {
                    "base": "https://api.moonshot.cn/v1",
                    "model": "moonshot-v1-8k",
                    "key": "",
                    "msg": "🌙 Kimi AI 在线"
                },
                "Aliyun DashScope (Qwen)": {
                    "base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
                    "model": "qwen-plus",
                    "key": "",
                    "msg": "🦄 通义千问 在线"
                },
                "SiliconFlow (Cloud)": {
                    "base": "https://api.siliconflow.cn/v1",
                    "model": "deepseek-ai/DeepSeek-V3",
                    "key": "",
                    "msg": "☁️ SiliconFlow 在线"
                },
                "Ollama (Local)": {
                    "base": "http://localhost:11434/v1",
                    "model": "llama3",
                    "key": "ollama",
                    "msg": "🦙 本地 Ollama 在线"
                }
            }
            # ----------------------------------------
            
            if config_mode == "OpenAI (Official)":
                api_key = st.text_input("API Key", type="password")
                if api_key: 
                    os.environ["OPENAI_API_KEY"] = api_key
                    st.caption("🟢 OpenAI 在线")
                    
            elif config_mode == "Azure OpenAI":
                st.text_input("接口地址 (Endpoint)")
                st.text_input("API Key", type="password")
                st.text_input("部署名称 (Deployment)")
                
            elif config_mode in presets:
                p = presets[config_mode]
                base_url = st.text_input("Base URL", value=p["base"])
                model_name = st.text_input("Model Name", value=p["model"])
                api_key = st.text_input("API Key", type="password", value=p["key"])

                if api_key and base_url:
                    os.environ["OPENAI_API_TYPE"] = "openai"
                    os.environ["OPENAI_API_KEY"] = api_key
                    os.environ["OPENAI_BASE_URL"] = base_url
                    os.environ["OPENAI_MODEL_NAME"] = model_name
                    st.caption(p["msg"])
                    
            else:
                os.environ["MAF_DEMO_MODE"] = "true"
                st.caption("🟡 演示模式运行中")

            st.markdown("---")
            if st.button("🔄 重置系统"):
                st.session_state.workflow_state = "INIT"
                st.session_state.messages = []
                st.session_state.artifacts = {}
                st.rerun()

        # 2. 功能介绍
        with st.expander("📘 功能使用说明 (GUIDE)"):
            st.markdown("""
            ### 🔑 API 配置指南
            
            **1. OpneAI 模式 (推荐)**
            - **API Key**: 以 `sk-` 开头的字符串。
            - *获取方式*: 登录 OpenAI Platform -> API Keys 中创建。
            
            **2. Azure OpenAI 模式**
            - **接口地址**: 形如 `https://{your-resource}.openai.azure.com/`
            - **API Key**: Azure 门户提供的 32 位密钥。
            - **部署名称**: 您在 Azure AI Studio 中创建的模型部署名 (如 `gpt-4`)。
            
            ---
            ### 🤖 智能体工作流
            
            1. **🧠 产品经理**: 输入需求，生成 PRD。
               - *需点击 ✅ 批准*
            2. **📐 架构师**: 生成技术设计。
               - *需点击 ✅ 批准*
            3. **🔨 工程师**: 自动写代码。
            4. **🛡️ QA 测试**: 生成测试报告。
            """)

        # 3. 发布
        st.markdown("### 📦 交付 (DELIVERY)")
        if st.button("🔨 编译为 EXE"):
            st.info("正在启动构建序列...")
            time.sleep(1)
            st.success("构建功能就绪 (演示版)。")
        
        st.markdown("---")
        if "execution_id" in st.session_state:
            st.caption(f"SESSION ID: `{st.session_state.execution_id[:8]}`")
