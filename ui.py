import streamlit as st
import requests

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
    background-color: #1e293b;
    color: white;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #22c55e, #3b82f6);
    color: white;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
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
    background-color: #020617;
}

/* Card Style */
.card {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 10px;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Repo Analyzer")

repo_url = st.sidebar.text_input("🔗 Enter GitHub Repo URL")

if "files" not in st.session_state:
    st.session_state.files = []

if st.sidebar.button("🚀 Load Repository"):
    res = requests.get(
        "http://127.0.0.1:8000/load_repo",
        params={"repo_url": repo_url}
    )
    st.session_state.files = res.json()["files"]

selected_file = None

if st.session_state.files:
    selected_file = st.sidebar.selectbox("📁 Select File", st.session_state.files)

# ---------------- MAIN TITLE ----------------
st.markdown("<h1>📊 Smart Repo Analyzer Dashboard</h1>", unsafe_allow_html=True)

# ---------------- MAIN CONTENT ----------------
if selected_file:

    st.markdown(f"### 📄 Selected File: `{selected_file}`")

    # Fetch analysis
    res2 = requests.get(
        "http://127.0.0.1:8000/analyze",
        params={"file_path": selected_file}
    )

    analysis = res2.json()["analysis"]
    lines = analysis.split("\n")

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
            st.code(code, language="python")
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