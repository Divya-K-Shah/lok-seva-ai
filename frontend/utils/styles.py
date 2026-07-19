import streamlit as st

def inject_global_styles():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&family=Rajdhani:wght@500;600;700&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

    /* ══════════════════════════════════════════════════════════════
       ROOT DESIGN VARIABLES — INDIA TRICOLOR
       Saffron : #FF9933  |  White : #FFFFFF  |  India-Green : #138808
       Navy authority accent (Ashoka): #0A3160
    ══════════════════════════════════════════════════════════════ */
    :root {
        /* Surfaces */
        --bg-main:         #F8F9FA;   /* clean neutral white — no green tint */
        --bg-card:         #FFFFFF;
        --border-color:    #DEE2E6;   /* neutral border */

        /* Tricolor brand */
        --saffron:         #E8710A;   /* India flag saffron — slightly deeper, not neon */
        --saffron-light:   #FF9933;   /* lighter saffron for text/glow */
        --saffron-dark:    #C05E08;   /* hover / shade */
        --india-green:     #0F7A00;   /* India flag green — slightly darker, rich */
        --india-green-dk:  #0B5E00;   /* hover / shade */
        --navy:            #0A3160;   /* Ashoka-wheel authority navy */
        --navy-dark:       #061E3E;   /* deeper navy */
        --navy-mid:        #1A4A8A;   /* mid navy for gradients */

        /* Semantic aliases — preserved for all page files */
        --primary-blue:    #0A3160;
        --secondary-gold:  #E8710A;
        --accent-teal:     #0F7A00;
        --green-success:   #0F7A00;
        --red-danger:      #C0392B;

        /* Text */
        --text-dark:       #0D1829;   /* near-black navy */
        --text-body:       #1A2E3B;   /* dark slate */
        --text-muted:      #5C6F80;   /* muted blue-grey */
        --input-bg:        #FFFFFF;
    }

    /* ── BASE APPLICATION ── */
    html, body, [data-testid="stAppViewContainer"] {
        background: var(--bg-main) !important;
        color: var(--text-body) !important;
        font-family: 'Inter', sans-serif !important;
    }
    [data-testid="stHeader"]  { background: transparent !important; }
    [data-testid="stSidebar"] {
        background: var(--navy) !important;
        border-right: 3px solid var(--saffron) !important;
    }
    /* Tricolor top-stripe on the sidebar */
    [data-testid="stSidebar"]::before {
        content: '';
        display: block;
        height: 4px;
        background: linear-gradient(to right,
            var(--saffron)     33.3%,
            #FFFFFF            33.3% 66.6%,
            var(--india-green) 66.6%);
    }
    .block-container { padding: 2.5rem 3.5rem !important; max-width: 1400px; }

    /* ── TYPOGRAPHY ── */
    h1, h2, h3, h4 {
        font-family: 'Outfit', sans-serif !important;
        color: var(--navy) !important;
        letter-spacing: -0.02em;
        font-weight: 700 !important;
    }

    /* ── PRIMARY BUTTONS (India Green) ── */
    .stButton > button {
        background: var(--india-green) !important;
        color: white !important;
        border: 1.5px solid var(--india-green) !important;
        border-radius: 8px !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.02em !important;
        padding: 0.6rem 1.6rem !important;
        box-shadow: 0 4px 12px rgba(19, 136, 8, 0.18) !important;
        transition: background 0.2s, transform 0.15s, box-shadow 0.2s !important;
    }
    .stButton > button:hover {
        background: var(--india-green-dk) !important;
        border-color: var(--india-green-dk) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 8px 20px rgba(19, 136, 8, 0.28) !important;
    }

    /* Secondary / outline button */
    .secondary-btn-container .stButton > button {
        background: transparent !important;
        color: var(--india-green) !important;
        border: 1.5px solid var(--india-green) !important;
        box-shadow: none !important;
    }
    .secondary-btn-container .stButton > button:hover {
        background: rgba(19, 136, 8, 0.06) !important;
        border-color: var(--india-green-dk) !important;
    }

    /* Saffron CTA buttons (citizen / track / submit) */
    .track-btn-container .stButton > button,
    .citizen-btn-container .stButton > button,
    .submit-btn-container .stButton > button {
        background: var(--saffron) !important;
        border-color: var(--saffron) !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(255, 153, 51, 0.22) !important;
    }
    .track-btn-container .stButton > button:hover,
    .citizen-btn-container .stButton > button:hover,
    .submit-btn-container .stButton > button:hover {
        background: var(--saffron-dark) !important;
        border-color: var(--saffron-dark) !important;
        box-shadow: 0 8px 20px rgba(255, 153, 51, 0.32) !important;
        color: white !important;
    }

    /* ── INPUTS & FORM CONTROLS ── */
    input, textarea, select,
    .stTextInput input, .stTextArea textarea,
    .stSelectbox div, .stSelectbox span, .stSelectbox select,
    div[data-baseweb="select"] *, [data-testid="stSelectbox"] *,
    div[class*="-singleValue"], div[class*="-singleValue"] *,
    .stSelectbox div[class^="st-"], .stSelectbox span[class^="st-"] {
        color: #0D1F12 !important;
        -webkit-text-fill-color: #0D1F12 !important;
    }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: var(--input-bg) !important;
        border: 1.5px solid var(--border-color) !important;
        border-radius: 8px !important;
        padding: 0.5rem !important;
        font-size: 1rem !important;
        transition: border-color 0.2s, box-shadow 0.2s !important;
    }
    .stSelectbox > div > div {
        background: var(--input-bg) !important;
        border: 1.5px solid var(--border-color) !important;
        border-radius: 8px !important;
        font-size: 1rem !important;
        transition: border-color 0.2s, box-shadow 0.2s !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--india-green) !important;
        box-shadow: 0 0 0 3px rgba(19, 136, 8, 0.15) !important;
    }

    /* Dropdown listbox */
    div[role="listbox"] {
        background-color: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
    }
    div[role="option"]          { background-color: var(--bg-card) !important; }
    div[role="option"] *        { color: var(--text-dark) !important; }
    div[role="option"]:hover,
    div[role="option"][aria-selected="true"] {
        background-color: #E8F5E9 !important;
    }

    /* Input labels */
    label[data-testid="stWidgetLabel"] p {
        color: var(--text-dark) !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }

    /* ── HERO BANNER — NAVY BASE WITH TRICOLOR ACCENTS ── */
    /* Text is ALWAYS white-on-dark; tricolor shown as side bars + border */
    .hero-wrap {
        background: linear-gradient(120deg, var(--navy-dark) 0%, var(--navy) 55%, #0D3D1A 100%);
        border: none;
        border-left: 6px solid var(--saffron-light);
        border-right: 6px solid var(--india-green);
        border-radius: 16px;
        padding: 3.5rem 3rem;
        margin-bottom: 2.5rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 12px 40px rgba(6, 30, 62, 0.35), 0 4px 16px rgba(10, 49, 96, 0.20);
    }
    /* Saffron glow — top-left */
    .hero-wrap::before {
        content: '';
        position: absolute;
        width: 420px; height: 420px;
        background: radial-gradient(circle, rgba(232,113,10,0.22) 0%, rgba(232,113,10,0) 65%);
        top: -120px; left: -80px;
        border-radius: 50%;
        pointer-events: none;
        z-index: 1;
    }
    /* Green glow — bottom-right */
    .hero-wrap::after {
        content: '';
        position: absolute;
        width: 420px; height: 420px;
        background: radial-gradient(circle, rgba(15,122,0,0.20) 0%, rgba(15,122,0,0) 65%);
        bottom: -140px; right: -80px;
        border-radius: 50%;
        pointer-events: none;
        z-index: 1;
    }
    .hero-tag {
        font-size: .8rem; letter-spacing: .22em; text-transform: uppercase;
        color: var(--saffron-light); margin-bottom: .8rem; font-weight: 700;
        position: relative; z-index: 2;
    }
    .hero-title {
        font-family: 'Outfit', sans-serif; font-size: 3.2rem; font-weight: 800;
        line-height: 1.15; color: #FFFFFF; margin-bottom: .8rem;
        position: relative; z-index: 2;
        text-shadow: 0 2px 12px rgba(0,0,0,0.40);
    }
    .hero-title span { color: var(--saffron-light); }  /* brand name in saffron */
    .hero-sub {
        color: rgba(255,255,255,0.88); font-size: 1.05rem;
        max-width: 620px; line-height: 1.70;
        position: relative; z-index: 2;
    }

    /* ── PORTAL ACCESS CARDS ── */
    .portal-card {
        background: var(--bg-card) !important;
        border: 1.5px solid var(--border-color) !important;
        border-top: 4px solid var(--saffron) !important;
        border-radius: 16px !important;
        padding: 2.2rem !important;
        text-align: center !important;
        box-shadow: 0 6px 18px rgba(19, 136, 8, 0.06) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        height: 100% !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
    }
    .portal-card:hover {
        transform: translateY(-8px) !important;
        border-color: var(--navy) !important;
        border-top-color: var(--saffron-light) !important;
        box-shadow: 0 20px 32px rgba(10, 49, 96, 0.14) !important;
    }
    .portal-icon {
        font-size: 3.2rem !important;
        color: var(--navy) !important;
        margin-bottom: 1.2rem !important;
        transition: transform 0.3s ease, color 0.3s ease !important;
    }
    .portal-card:hover .portal-icon {
        transform: scale(1.1) rotate(2deg) !important;
        color: var(--saffron) !important;
    }
    .portal-title {
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        color: var(--navy) !important;
        margin-bottom: 0.8rem !important;
    }
    .portal-desc {
        font-size: 0.95rem !important;
        color: var(--text-body) !important;
        line-height: 1.6 !important;
        margin-bottom: 1.5rem !important;
        flex-grow: 1 !important;
    }

    /* ── CUSTOM CARDS ── */
    .lk-card {
        background: var(--bg-card);
        border: 1.5px solid var(--border-color);
        border-left: 4px solid var(--navy);
        border-radius: 12px;
        padding: 1.8rem 2.2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(10,49,96,0.06);
        transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;
    }
    .lk-card:hover {
        border-left-color: var(--saffron);
        box-shadow: 0 8px 20px rgba(10, 49, 96, 0.12);
        transform: translateY(-2px);
    }

    /* ── STAT TILES ── */
    .stat-tile {
        background: var(--bg-card);
        border: 1.5px solid var(--border-color);
        border-top: 4px solid var(--navy);
        border-radius: 12px;
        padding: 1.5rem 1rem;
        text-align: center;
        box-shadow: 0 2px 8px rgba(10,49,96,0.06);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .stat-tile:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(10, 49, 96, 0.12);
        border-top-color: var(--saffron);
    }
    .stat-tile .num {
        font-family: 'Outfit', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        color: var(--navy);
        line-height: 1.1;
    }
    .stat-tile .lbl {
        font-size: 0.8rem;
        font-weight: 700;
        color: var(--text-muted);
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-top: 0.4rem;
    }

    /* ── BADGES & STATUSES ── */
    .badge { display:inline-block; padding:.25rem .75rem; border-radius:99px; font-size:.78rem; font-weight:700; letter-spacing:.05em; text-transform:uppercase; }
    .badge-pending  { background:#FFF3E0; color:#E65100; border: 1px solid #FFCC80; }
    .badge-progress { background:#E8F5E9; color:#1B5E20; border: 1px solid #A5D6A7; }
    .badge-resolved { background:#E8F5E9; color:#138808; border: 1px solid #81C784; }
    .badge-escalate { background:#FFF8E1; color:#FF6F00; border: 1px solid #FFE082; }

    /* ── COMPLAINT ID ── */
    .complaint-id { font-family:'Outfit',sans-serif; font-size:2.2rem; font-weight:800; color:var(--saffron); letter-spacing:.02em; }

    /* ── STREAMLIT METRICS ── */
    [data-testid="stMetricValue"] { color: var(--india-green) !important; font-family:'Outfit',sans-serif !important; font-weight:800 !important; }
    [data-testid="stMetricLabel"] p { color: var(--text-muted) !important; font-weight:600 !important; }

    /* ── STEPPER TIMELINE ── */
    .stepper-wrapper {
        display: flex;
        justify-content: space-between;
        margin-top: 2rem;
        margin-bottom: 2.5rem;
        position: relative;
    }
    .stepper-wrapper::before {
        content: '';
        position: absolute;
        top: 25px; left: 0;
        width: 100%; height: 4px;
        background-color: var(--border-color);
        z-index: 1;
    }
    .stepper-progress {
        position: absolute;
        top: 25px; left: 0;
        height: 4px;
        background: linear-gradient(to right, var(--saffron), var(--india-green));
        z-index: 1;
        transition: width 0.4s ease;
    }
    .stepper-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        position: relative;
        z-index: 2;
        flex: 1;
    }
    .stepper-item .step-counter {
        width: 50px; height: 50px;
        border-radius: 50%;
        background-color: #ffffff;
        border: 3px solid var(--border-color);
        display: flex; justify-content: center; align-items: center;
        font-weight: 700; font-size: 1.2rem;
        color: var(--text-muted);
        transition: all 0.3s ease;
    }
    .stepper-item.completed .step-counter {
        background-color: var(--india-green);
        border-color: var(--india-green);
        color: #ffffff;
    }
    .stepper-item.active .step-counter {
        background-color: #ffffff;
        border-color: var(--saffron);
        color: var(--saffron);
        box-shadow: 0 0 0 5px rgba(255, 153, 51, 0.18);
    }
    .stepper-item .step-name {
        margin-top: 0.6rem; font-size: 0.85rem; font-weight: 700;
        text-transform: uppercase; letter-spacing: 0.05em;
        color: var(--text-muted);
    }
    .stepper-item.completed .step-name { color: var(--india-green); }
    .stepper-item.active .step-name    { color: var(--saffron); }

    /* ── TRICOLOR DIVIDER ── */
    .tri-divider {
        height: 3px;
        background: linear-gradient(to right,
            var(--saffron)     33.3%,
            #e0e0e0            33.3% 66.6%,
            var(--india-green) 66.6%);
        border: none; border-radius: 2px; margin: 1.5rem 0;
    }

    /* ── MISC ── */
    .divider { height:1px; background:var(--border-color); margin:1.5rem 0; }
    .muted { color:var(--text-muted); font-size:.85rem; }
    hr { border-color: var(--border-color) !important; }

    /* ── RESPONSIVE ── */
    @media (max-width: 768px) {
        .block-container { padding: 1rem 1.5rem !important; }
        .hero-wrap { padding: 2rem 1.5rem !important; margin-bottom: 1.5rem; }
        .hero-title { font-size: 2.2rem !important; }
        .hero-sub { font-size: 0.95rem !important; }
        .stat-tile { padding: 1rem 0.8rem !important; }
        .stat-tile .num { font-size: 1.8rem !important; }
    }
    </style>
    """, unsafe_allow_html=True)
