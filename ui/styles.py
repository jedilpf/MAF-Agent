def get_css():
    return """
<style>
    /* === NEXUS DESIGN SYSTEM === */
    :root {
        --bg-app: #020617;       /* slate-950 */
        --bg-panel: #0f172a;     /* slate-900 */
        --border-main: #1e293b;  /* slate-800 */
        --primary: #a855f7;      /* purple-500 */
        --primary-dim: rgba(168, 85, 247, 0.2);
        --text-main: #f8fafc;    /* slate-50 */
        --text-muted: #94a3b8;   /* slate-400 */
        --success: #10b981;      /* emerald-500 */
        --warning: #f59e0b;      /* amber-500 */
    }

    /* Global Reset & Font */
    .stApp {
        background-color: var(--bg-app);
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(88, 28, 135, 0.15) 0%, transparent 40%),
            radial-gradient(circle at 90% 80%, rgba(15, 23, 42, 0.5) 0%, transparent 40%);
        color: var(--text-main);
        font-family: 'Inter', 'Segoe UI', 'Roboto', sans-serif;
    }
    
    /* Remove standard Streamlit padding for App-like feel */
    .trbbox { display: none; }
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 5rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0B0F17;
        border-right: 1px solid var(--border-main);
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: var(--text-muted);
    }

    /* Headers */
    .scifi-header {
        font-family: 'Inter', sans-serif;
        font-weight: 900;
        font-size: 2.5rem;
        background: linear-gradient(to right, #fff, #94a3b8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: left;
        letter-spacing: -0.05em;
        margin-bottom: 0.5rem;
        border: none;
        text-shadow: none;
    }
    .scifi-sub {
        text-align: left;
        color: var(--text-muted);
        font-size: 1rem;
        font-weight: 500;
        letter-spacing: 0.05em;
        margin-bottom: 2rem;
        text-transform: uppercase;
    }

    /* Cards (Agent Containers) */
    .agent-card {
        background-color: rgba(15, 23, 42, 0.6); /* slate-900/60 */
        border: 1px solid var(--border-main);
        border-radius: 1.5rem; /* Nexus Rounded Look */
        padding: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        backdrop-filter: blur(12px);
        height: 520px;
        position: relative;
        overflow: hidden;
    }
    
    .agent-card:hover {
        border-color: rgba(168, 85, 247, 0.5); /* purple-500/50 */
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2), 0 10px 10px -5px rgba(0, 0, 0, 0.1);
        transform: translateY(-2px);
    }

    /* Remove Old Role Borders */
    .card-pm, .card-arch, .card-eng, .card-qa, .card-manager { border-top: 1px solid var(--border-main); }

    /* Icons and Titles */
    .role-header {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        gap: 0.5rem;
        margin-bottom: 1.5rem;
    }
    .role-icon {
        background: var(--primary);
        width: 32px; height: 32px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        box-shadow: 0 4px 12px rgba(168, 85, 247, 0.3);
    }
    .role-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: white;
    }

    /* Status Badges */
    .status-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        text-align: center;
        width: auto;
        display: inline-flex;
        align-items: center;
        justify-content: center;
    }
    .status-active { 
        background: rgba(168, 85, 247, 0.1); 
        color: var(--primary); 
        border: 1px solid rgba(168, 85, 247, 0.2);
        animation: pulse-purple 2s infinite; 
    }
    .status-waiting { 
        background: rgba(148, 163, 184, 0.1); 
        color: var(--text-muted); 
        border: 1px solid rgba(148, 163, 184, 0.2); 
    }
    .status-done { 
        background: rgba(16, 185, 129, 0.1); 
        color: var(--success); 
        border: 1px solid rgba(16, 185, 129, 0.2); 
    }

    @keyframes pulse-purple {
        0% { box-shadow: 0 0 0 0 rgba(168, 85, 247, 0.4); }
        70% { box-shadow: 0 0 0 6px rgba(168, 85, 247, 0); }
        100% { box-shadow: 0 0 0 0 rgba(168, 85, 247, 0); }
    }

    /* Terminal Window */
    .terminal-window {
        background: #0f172a;
        border: 1px solid var(--border-main);
        border-radius: 1rem;
        padding: 1.5rem;
        font-family: 'JetBrains Mono', 'Consolas', monospace;
        color: var(--text-muted);
        box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.05);
    }
    .log-timestamp { opacity: 0.5; font-size: 0.8em; margin-right: 0.5rem; }
    
    /* Buttons */
    .stButton > button {
        background-color: var(--bg-panel);
        color: var(--text-main);
        border: 1px solid var(--border-main);
        border-radius: 0.75rem;
        font-weight: 600;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        border-color: var(--primary);
        color: var(--primary);
        background-color: rgba(15, 23, 42, 0.8);
    }
    
    /* Primary Action Button Override */
    button[kind="primary"] {
        background: var(--primary) !important;
        color: white !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(168, 85, 247, 0.4);
    }
    button[kind="primary"]:hover {
        opacity: 0.9;
        transform: translateY(-1px);
    }

    /* Input Fields */
    .stTextInput > div > div > input {
        background-color: rgba(15, 23, 42, 0.5);
        border: 1px solid var(--border-main);
        border-radius: 0.75rem;
        color: white;
        padding: 1rem;
    }
    .stTextInput > div > div > input:focus {
        border-color: var(--primary);
        box-shadow: 0 0 0 2px rgba(168, 85, 247, 0.2);
    }
    
    /* Config Container */
    .config-container {
        background: var(--bg-panel);
        border: 1px solid var(--border-main);
        border-radius: 1.5rem;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2);
    }
    
    /* Particles */
    .particles {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        z-index: -1;
        overflow: hidden;
        pointer-events: none;
    }
    .particle {
        position: absolute;
        width: 2px; height: 2px;
        background: white;
        border-radius: 50%;
        opacity: 0;
        animation: float 10s infinite;
    }
    @keyframes float {
        0% { transform: translateY(0) translateX(0); opacity: 0; }
        10% { opacity: 1; }
        90% { opacity: 1; }
        100% { transform: translateY(-100px) translateX(20px); opacity: 0; }
    }

</style>
"""

def get_particles_html():
    return """
<div class="particles">
    <div class="particle" style="left: 10%; top: 90%; animation-duration: 7s; animation-delay: 0s;"></div>
    <div class="particle" style="left: 30%; top: 80%; animation-duration: 9s; animation-delay: 2s;"></div>
    <div class="particle" style="left: 70%; top: 95%; animation-duration: 11s; animation-delay: 1s;"></div>
    <div class="particle" style="left: 50%; top: 85%; animation-duration: 8s; animation-delay: 4s;"></div>
    <div class="particle" style="left: 20%; top: 60%; animation-duration: 12s; animation-delay: 1s;"></div>
    <div class="particle" style="left: 80%; top: 70%; animation-duration: 6s; animation-delay: 3s;"></div>
</div>
"""
