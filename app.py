import streamlit as st
from vectorstore import VectorStore
from chatbot import Chatbot

GROQ_API_KEY = "API_Key"

st.set_page_config(page_title="DocMind", page_icon="🧠", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Inter:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"], .stApp {
    background: #06060e !important;
    color: #c9cad4;
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header, [data-testid="stToolbar"] { display: none !important; }
.block-container { padding: 0 1.5rem 5rem !important; max-width: 800px !important; }

.orb {
    position: fixed;
    border-radius: 50%;
    filter: blur(90px);
    pointer-events: none;
    z-index: 0;
    animation: drift 12s ease-in-out infinite alternate;
}
.orb-1 { width: 420px; height: 420px; background: #5b21b620; top: -100px; left: -120px; animation-delay: 0s; }
.orb-2 { width: 300px; height: 300px; background: #1d4ed820; top: 200px; right: -80px; animation-delay: -4s; }
.orb-3 { width: 250px; height: 250px; background: #0e749014; bottom: 100px; left: 30%; animation-delay: -8s; }

@keyframes drift {
    from { transform: translate(0, 0) scale(1); }
    to   { transform: translate(20px, 30px) scale(1.05); }
}

.page-inner { position: relative; z-index: 1; }
.hero-wrap { padding: 4rem 0 2.5rem; text-align: center; }

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #7c3aed;
    background: #7c3aed12;
    border: 1px solid #7c3aed30;
    padding: 5px 14px;
    border-radius: 100px;
    margin-bottom: 24px;
}
.hero-eyebrow::before {
    content: '';
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #7c3aed;
    box-shadow: 0 0 8px #7c3aed;
    animation: blink 2s ease-in-out infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 7vw, 4.2rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -1.5px;
    background: linear-gradient(140deg, #ffffff 0%, #c4b5fd 45%, #93c5fd 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 16px;
}

.hero-sub {
    font-size: 16px;
    color: #a0a0b8;
    line-height: 1.7;
    max-width: 440px;
    margin: 0 auto 2.5rem;
    font-weight: 300;
}

.pill-row {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 3rem;
}
.pill {
    font-size: 11px;
    color: #6b7280;
    background: #0f0f1a;
    border: 1px solid #1e1e30;
    border-radius: 100px;
    padding: 4px 12px;
    display: inline-flex;
    align-items: center;
    gap: 5px;
}
.pill b { color: #9ca3af; font-weight: 500; }

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent 0%, #1e1e30 30%, #1e1e30 70%, transparent 100%);
    margin: 2rem 0;
}

.section-label {
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #6b7280;
    margin-bottom: 10px;
}

/* ── Full upload zone dark override ── */
[data-testid="stFileUploader"],
[data-testid="stFileUploader"] > div,
[data-testid="stFileUploader"] > div > div,
[data-testid="stFileUploaderDropzone"] {
    background: #0c0c18 !important;
    border-radius: 16px !important;
}
[data-testid="stFileUploader"] {
    border: 1.5px dashed #3b3b55 !important;
    transition: border-color 0.25s !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: #7c3aed80 !important;
}
[data-testid="stFileUploaderDropzone"] * {
    color: #e2e2f0 !important;
}
[data-testid="stFileUploaderDropzone"] small {
    color: #6b7280 !important;
    font-size: 12px !important;
}
[data-testid="stFileUploaderDropzone"] button {
    background: #7c3aed22 !important;
    border: 1px solid #7c3aed50 !important;
    color: #a78bfa !important;
    border-radius: 10px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
    background: #7c3aed40 !important;
}


.ready-card {
    display: flex;
    align-items: center;
    gap: 14px;
    background: #0a1a12;
    border: 1px solid #14532d40;
    border-radius: 14px;
    padding: 14px 18px;
    margin: 14px 0;
}
.ready-icon {
    width: 36px; height: 36px;
    background: #14532d30;
    border: 1px solid #14532d60;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
}
.ready-text { font-size: 13px; color: #6b7280; line-height: 1.5; }
.ready-text strong { color: #86efac; font-weight: 500; display: block; }

.stTextInput > div > div > input {
    background: #0c0c18 !important;
    border: 1.5px solid #1e1e35 !important;
    border-radius: 14px !important;
    color: #e2e2f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 15px !important;
    padding: 15px 20px !important;
    caret-color: #7c3aed !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #7c3aed60 !important;
    box-shadow: 0 0 0 4px #7c3aed0f !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder { color: #2d2d45 !important; }

.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #6d28d9 0%, #1d4ed8 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 14px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: 0.3px !important;
    padding: 0.72rem 1.5rem !important;
    transition: filter 0.2s, transform 0.15s !important;
}
.stButton > button:hover {
    filter: brightness(1.12) !important;
    transform: translateY(-2px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

.chat-section { margin-top: 2rem; }

.msg-user {
    display: flex;
    justify-content: flex-end;
    margin-bottom: 20px;
    animation: fadeUp 0.3s ease;
}
.msg-user .bubble {
    background: linear-gradient(135deg, #4c1d95, #1e3a8a);
    border: 1px solid #5b21b640;
    color: #e9d5ff;
    border-radius: 20px 20px 5px 20px;
    padding: 13px 18px;
    max-width: 75%;
    font-size: 14px;
    line-height: 1.65;
}

.msg-bot {
    display: flex;
    align-items: flex-start;
    gap: 11px;
    margin-bottom: 24px;
    animation: fadeUp 0.3s ease;
}
.bot-avatar {
    width: 34px; height: 34px;
    border-radius: 11px;
    background: linear-gradient(135deg, #6d28d9, #1d4ed8);
    display: flex; align-items: center; justify-content: center;
    font-size: 17px;
    flex-shrink: 0;
    box-shadow: 0 0 14px #6d28d930;
}
.msg-bot .bubble {
    background: #0e0e1c;
    border: 1px solid #1a1a2e;
    color: #c9cad4;
    border-radius: 5px 20px 20px 20px;
    padding: 14px 18px;
    max-width: 83%;
    font-size: 14px;
    line-height: 1.75;
}
.model-chip {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #0c0c18;
    border: 1px solid #1a1a2e;
    border-radius: 6px;
    padding: 3px 9px;
    font-size: 10px;
    color: #374151;
    margin-top: 7px;
    letter-spacing: 0.3px;
}
.model-chip span { color: #7c3aed; font-weight: 600; }

.empty-hint {
    text-align: center;
    padding: 2.5rem 1rem;
    color: #1f2937;
}
.empty-hint .e-icon { font-size: 36px; margin-bottom: 10px; }
.empty-hint p { font-size: 13px; line-height: 1.7; }
.empty-hint em { color: #374151; }

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
</style>

<div class="orb orb-1"></div>
<div class="orb orb-2"></div>
<div class="orb orb-3"></div>
<div class="page-inner">
""", unsafe_allow_html=True)

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
if "chatbot" not in st.session_state:
    st.session_state["chatbot"] = None
if "last_uploaded" not in st.session_state:
    st.session_state["last_uploaded"] = None

st.markdown("""
<div class="hero-wrap">
    <div class="hero-eyebrow">Llama 3.3 · 70B · RAG</div>
    <div class="hero-title">Talk to your<br>documents.</div>
    <div class="hero-sub">Upload a PDF and Ask your Questions</div>
    
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-label">📄Upload Your PDF</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("", type="pdf", label_visibility="collapsed")

if uploaded_file:
    if st.session_state["last_uploaded"] != uploaded_file.name:
        with st.spinner("Indexing your document..."):
            with open("uploaded_document.pdf", "wb") as f:
                f.write(uploaded_file.read())
            vectorstore = VectorStore("uploaded_document.pdf")
            st.session_state["chatbot"] = Chatbot(vectorstore, GROQ_API_KEY)
            st.session_state["last_uploaded"] = uploaded_file.name
            st.session_state["chat_history"] = []

    st.markdown(f"""
    <div class="ready-card">
        <div class="ready-icon">✅</div>
        <div class="ready-text">
            <strong>{uploaded_file.name}</strong>
            Indexed and ready — ask anything about it below.
        </div>
    </div>
    <div class="divider"></div>
    <div class="section-label">💬 Your question</div>
    """, unsafe_allow_html=True)

    user_query = st.text_input("", placeholder="e.g. Summarize the key points...", label_visibility="collapsed")

    if st.button("Ask Llama →"):
        if user_query.strip():
            with st.spinner("Thinking..."):
                response, _ = st.session_state["chatbot"].respond(user_query)
                st.session_state["chat_history"].append((user_query, response))
        else:
            st.warning("Type a question first.")

    if st.session_state["chat_history"]:
        st.markdown('<div class="divider"></div><div class="chat-section">', unsafe_allow_html=True)
        for q, a in reversed(st.session_state["chat_history"]):
            st.markdown(f"""
            <div class="msg-user"><div class="bubble">{q}</div></div>
            <div class="msg-bot">
                <div class="bot-avatar">🧠</div>
                <div>
                    <div class="bubble">{a}</div>
                    <div class="model-chip">⚡ <span>Llama 3.3 70B</span> · Groq · ChromaDB</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="empty-hint">
            <div class="e-icon">💬</div>
            <p>Your conversation appears here.<br>Try <em>"What is this document about?"</em> to start.</p>
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("""
    <div class="empty-hint" style="margin-top:1rem">
        <div class="e-icon">📂</div>
        <p>Drop a PDF above.<br>Works with research papers, contracts, manuals, reports — any text-based PDF.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
