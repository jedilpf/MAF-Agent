def get_css():
    return """
<style>
    /* === NEXUS DESIGN SYSTEM 2.0 === */
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;600;800&display=swap');

    :root {
        --bg-app: #020617;       /* slate-950 */
        --bg-panel: rgba(15, 23, 42, 0.7);     /* slate-900 with opacity */
        --border-main: rgba(148, 163, 184, 0.1);  /* slate-400 very subtle */
        --primary: #8b5cf6;      /* violet-500 */
        --primary-glow: rgba(139, 92, 246, 0.5);
        --secondary: #06b6d4;    /* cyan-500 */
        --text-main: #f8fafc;    /* slate-50 */
        --text-muted: #94a3b8;   /* slate-400 */
        --success: #10b981;      /* emerald-500 */
    }

    /* Global Reset */
    .stApp {
        background-color: var(--bg-app);
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(139, 92, 246, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 85% 30%, rgba(6, 182, 212, 0.08) 0%, transparent 50%);
        font-family: 'Inter', sans-serif;
    }

    .block-container {
        padding-top: 1.5rem !important;
        max-width: 1200px !important;
    }

    /* === HEADER STYLES === */
    .header-container {
        text-align: center;
        margin-bottom: 3rem;
        position: relative;
    }
    
    .scifi-title {
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        font-size: 3.5rem;
        background: linear-gradient(to right, #fff 20%, #8b5cf6 50%, #06b6d4 80%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.05em;
        text-shadow: 0 0 30px rgba(139, 92, 246, 0.3);
        margin: 0;
    }
    
    .scifi-subtitle {
        color: var(--text-muted);
        font-size: 0.9rem;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        margin-top: 0.5rem;
        opacity: 0.8;
    }

    /* === STEPPER COMPONENT (New Workflow Progress) === */
    .stepper-wrapper {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin: 0 auto 3rem auto;
        max-width: 900px;
        position: relative;
    }

    /* The connecting line background */
    .stepper-line-bg {
        position: absolute;
        top: 24px;
        left: 40px;
        right: 40px;
        height: 2px;
        background: #1e293b;
        z-index: 1;
    }

    /* The active connecting line */
    .stepper-line-fill {
        position: absolute;
        top: 24px;
        left: 40px;
        height: 2px;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        z-index: 2;
        transition: width 0.5s ease;
    }

    .step-item {
        position: relative;
        z-index: 5; /* Above lines */
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.8rem;
        width: 120px;
    }

    .step-circle {
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background: #0f172a;
        border: 2px solid #334155;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        transition: all 0.3s ease;
    }
    
    .step-label {
        font-size: 0.8rem;
        color: var(--text-muted);
        font-weight: 600;
        transition: color 0.3s ease;
    }

    /* Active Step State */
    .step-item.active .step-circle {
        border-color: var(--primary);
        background: #0f172a;
        box-shadow: 0 0 20px var(--primary-glow);
        transform: scale(1.1);
        color: white;
    }
    .step-item.active .step-label {
        color: white;
        text-shadow: 0 0 10px rgba(255,255,255,0.3);
    }

    /* Completed Step State */
    .step-item.done .step-circle {
        border-color: var(--success);
        background: rgba(16, 185, 129, 0.1);
        color: var(--success);
    }
    .step-item.done .step-label {
        color: var(--success);
    }

    /* === MODERN TABS (Pills) === */
    .tabs-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        padding: 0.5rem;
        background: rgba(15, 23, 42, 0.6);
        border-radius: 99px;
        border: 1px solid var(--border-main);
        backdrop-filter: blur(10px);
        margin-bottom: 2rem;
        width: fit-content;
        margin-left: auto;
        margin-right: auto;
    }

    .stButton button {
        background: transparent !important;
        border: 1px solid transparent !important;
        color: var(--text-muted) !important;
        border-radius: 99px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }

    .stButton button:hover {
        color: white !important;
        background: rgba(255,255,255,0.05) !important;
    }

    /* === AGENT CARD (Glassmorphism) === */
    .agent-box {
        background: rgba(30, 41, 59, 0.4);
        border: 1px solid rgba(255,255,255,0.05);
        border-radius: 24px;
        padding: 2rem;
        backdrop-filter: blur(20px);
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.3);
        margin-top: 1rem;
    }

    .agent-header-row {
        display: flex;
        align-items: center;
        gap: 1.5rem;
        margin-bottom: 2rem;
        border-bottom: 1px solid rgba(255,255,255,0.05);
        padding-bottom: 1.5rem;
    }

    .agent-avatar {
        width: 64px;
        height: 64px;
        border-radius: 18px;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        box-shadow: 0 10px 30px -10px var(--primary);
    }
    
    .status-tag {
        padding: 4px 12px;
        border-radius: 99px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }
    .status-tag.active { background: rgba(139, 92, 246, 0.2); color: #a78bfa; border: 1px solid rgba(139, 92, 246, 0.3); }
    .status-tag.done { background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); }
    .status-tag.wait { background: rgba(148, 163, 184, 0.1); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.1); }

    /* Controls Area */
    .console-box {
        background: #020617;
        border: 1px solid #1e293b;
        border-radius: 16px;
        padding: 1.5rem;
        font-family: 'JetBrains Mono', monospace;
        color: #94a3b8;
        font-size: 0.85rem;
    }

    /* Hide default Streamlit elements */
    [data-testid="stToolbar"] { visibility: hidden; }
    footer { visibility: hidden; }
    
</style>
"""

def get_particles_html():
    return ""
