import streamlit as st
import requests
import time
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Repo Analyzer", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}

/* Title */
h1 {
    text-align: center;
    color: #4f46e5;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0f1724;
    color: #e6eef8;
}

/* Restrict sidebar text coloring to labels/captions only (avoid overriding input/select internals) */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] .stText {
    color: #cbd5e1 !important;
}

/* Inputs, selects and textareas in sidebar should be light background with dark text for readability */
section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] textarea,
section[data-testid="stSidebar"] select {
    background: #ffffff !important;
    color: #0b1220 !important;
    border-radius: 8px !important;
    padding: 8px !important;
    border: 1px solid rgba(0,0,0,0.08) !important;
}

/* Streamlit renders selectboxes/comboboxes as divs — make those readable too */
section[data-testid="stSidebar"] div[role="combobox"],
section[data-testid="stSidebar"] div[role="listbox"],
section[data-testid="stSidebar"] .stSelectbox > div {
    background: #ffffff !important;
    color: #0b1220 !important;
    border-radius: 8px !important;
    padding: 6px 10px !important;
    border: 1px solid rgba(0,0,0,0.08) !important;
}

/* The visible selected value sometimes appears inside a button/div — target that too */
section[data-testid="stSidebar"] .stSelectbox button,
section[data-testid="stSidebar"] .stSelectbox div[role="button"] {
    color: #0b1220 !important;
}

/* Placeholder color */
section[data-testid="stSidebar"] ::placeholder {
    color: #94a3b8 !important;
    opacity: 1 !important;
}

/* Streamlit slider and small captions */
section[data-testid="stSidebar"] .stSlider,
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] .stText {
    color: #cbd5e1 !important;
}

/* Ensure sidebar labels and captions remain legible */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .css-1r6slb0 {
    color: #cbd5e1 !important;
}

/* Buttons */
.stButton>button {
    /* Default button style (main area) */
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 8px;
    padding: 8px 12px;
    font-weight: 600;
    border: none;
    box-shadow: 0 2px 6px rgba(0,0,0,0.15);
}

/* Sidebar primary action button -- makes Load Repository visually distinct */
section[data-testid="stSidebar"] .stButton>button {
    /* Strong green gradient for primary sidebar action */
    background: linear-gradient(90deg, #16a34a, #059669);
    color: white;
    border-radius: 12px;
    padding: 12px 16px;
    font-weight: 700;
    font-size: 15px;
    box-shadow: 0 6px 18px rgba(5,150,105,0.18);
    border: 1px solid rgba(255,255,255,0.04);
}

section[data-testid="stSidebar"] .stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(5,150,105,0.18);
}

/* Smaller secondary buttons (if any) */
.stButton>button.secondary {
    background: linear-gradient(90deg, #94a3b8, #64748b);
}

/* Metrics */
.stMetric {
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    padding: 10px;
    border-radius: 10px;
    color: white;
}

/* Code Block */
.stCodeBlock {
    border-radius: 10px;
    background-color: #0b1220;
    color: #e6eef8;
}

/* Card Style */
.card {
    background-color: #0f1724;
    padding: 18px;
    border-radius: 12px;
    color: #e6eef8;
    border: 1px solid rgba(255,255,255,0.04);
}
/* Live dot */
.live-dot {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
        background: #ef4444;
        box-shadow: 0 0 6px rgba(239,68,68,0.7);
        animation: pulse 1.6s infinite;
}

@keyframes pulse {
    0% { transform: scale(0.9); opacity: 0.7; }
    50% { transform: scale(1.1); opacity: 1; }
    100% { transform: scale(0.9); opacity: 0.7; }
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Repository Analyzer")

repo_url = st.sidebar.text_input("🔗 Enter GitHub Repo URL")

# Real-time UI controls (UI-only, no backend changes)
real_time = st.sidebar.checkbox("🔁 Real-time Mode", value=False,
                                help="Auto-refresh the UI at the chosen interval")
refresh_interval = st.sidebar.slider("⏱ Refresh Interval (seconds)", 5, 60, 10)

# File search/filter UI
file_search = st.sidebar.text_input("🔎 Search files")

if "files" not in st.session_state:
    st.session_state.files = []

if st.sidebar.button("🚀 Load Repository"):
    try:
        res = requests.get(
            "http://127.0.0.1:8000/load_repo",
            params={"repo_url": repo_url},
            timeout=5,
        )
        res.raise_for_status()
        st.session_state.files = res.json().get("files", [])
        st.session_state.last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    except requests.exceptions.RequestException as e:
        st.error(f"Could not reach backend API: {e}")
        st.session_state.files = []

selected_file = None

if st.session_state.files:
    # apply search filter for nicer UX
    filtered = st.session_state.files
    if file_search:
        filtered = [f for f in filtered if file_search.lower() in f.lower()]
    selected_file = st.sidebar.selectbox("📁 Select File", filtered)

    # display last-updated info in sidebar
    last = st.session_state.get("last_updated", "Never")
    st.sidebar.caption(f"Last updated: {last}")

# ---------------- MAIN TITLE ----------------
# Header with live indicator and last-updated timestamp
live_html = ""
if real_time:
    live_html = "<span class='live-dot'></span>"

last = st.session_state.get("last_updated", "Never")
st.markdown(f"<h1>{live_html}📊 Repository Analyzer Dashboard <small style='color:#cbd5e1;font-weight:400'>— last {last}</small></h1>", unsafe_allow_html=True)

# If real-time is enabled, inject a lightweight JS reload interval (UI-only)
if real_time:
    st.markdown(f"<script>setInterval(()=>{{window.location.reload();}}, {int(refresh_interval)*1000});</script>", unsafe_allow_html=True)

# ---------------- MAIN CONTENT ----------------
if selected_file:

    st.markdown(f"### 📄 Selected File: `{selected_file}`")

    # Fetch analysis
    try:
        res2 = requests.get(
            "http://127.0.0.1:8000/analyze",
            params={"file_path": selected_file},
            timeout=5,
        )
        res2.raise_for_status()
        analysis = res2.json().get("analysis", "No analysis returned by backend")
    except requests.exceptions.RequestException as e:
        analysis = f"Error: could not reach backend API: {e}"
    lines = analysis.split("\n")

    # update last-updated timestamp when analysis is fetched
    st.session_state.last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Extract metrics
    total_lines = [l for l in lines if "Total Lines" in l]
    functions = [l for l in lines if "Functions" in l]
    classes = [l for l in lines if "Classes" in l]

    # ---------------- METRICS ----------------
    colA, colB, colC = st.columns(3)

    with colA:
        if total_lines:
            st.metric("📄 Lines", total_lines[0].split(":")[1].strip())

    with colB:
        if functions:
            st.metric("🔧 Functions", functions[0].split(":")[1].strip())

    with colC:
        if classes:
            st.metric("🏗 Classes", classes[0].split(":")[1].strip())

    st.divider()

    # ---------------- SPLIT VIEW ----------------
    col1, col2 = st.columns([2, 1])

    # -------- LEFT: CODE --------
    with col1:
        st.subheader("🧾 Source Code")
        try:
            with open(selected_file, "r", encoding="utf-8") as f:
                code = f.read()
            # show a compact preview with option to expand
            pre = st.empty()
            with pre.container():
                st.code(code if len(code) < 10000 else code[:10000] + "\n\n... (truncated) ...", language="python")
                if len(code) >= 10000:
                    st.caption("File truncated for performance. Open locally for full view.")
        except:
            st.warning("Unable to display file")

    # -------- RIGHT: ANALYSIS --------
    with col2:
        st.subheader("📊 Insights")

        st.markdown(f"""
        <div class='card'>
        <pre>{analysis}</pre>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # ---------------- EXTRA INFO ----------------
    col3, col4 = st.columns(2)

    # Improvements
    with col3:
        st.subheader("⚠️ Improvements")
        improvements = [line for line in lines if "-" in line]
        for imp in improvements:
            st.write(f"✔ {imp}")

    # File info
    with col4:
        st.subheader("📌 File Insights")

        if ".py" in selected_file:
            st.success("Python File")
        elif ".json" in selected_file:
            st.warning("JSON Config File")
        elif ".md" in selected_file or ".txt" in selected_file:
            st.info("Documentation File")
        else:
            st.write("Other file type")

        st.write(f"📏 Total Lines: {len(lines)}")

    # Progress bar (cool effect)
    st.progress(min(len(lines) / 200, 1.0))