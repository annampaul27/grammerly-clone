import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

st.set_page_config(
    page_title="NeuroCorrect AI",
    page_icon="📝",
    layout="wide"
)

# ------------------------
# CUSTOM CSS
# ------------------------
st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}

.hero {
    background: white;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 8px 30px rgba(0,0,0,0.05);
}

.hero h1 {
    color: #111827;
    font-size: 3rem;
    font-weight: 800;
}

.hero p {
    color: #6b7280;
    font-size: 1.1rem;
}

.stTextArea textarea {
    border-radius: 15px !important;
    border: 2px solid #d1d5db !important;
    font-size: 16px !important;
    padding: 15px !important;
}

.stTextArea textarea:focus {
    border: 2px solid #16a34a !important;
    box-shadow: 0px 0px 12px rgba(22,163,74,0.25);
}

.stButton button {
    width: 100%;
    background-color: #16a34a;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 12px;
    border: none;
    height: 55px;
}

.stButton button:hover {
    background-color: #15803d;
}

.metric-card {
    background: white;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.04);
}

.metric-card h2 {
    color: #16a34a;
    margin-bottom: 5px;
}

.metric-card p {
    color: #64748b;
}

.output-box {
    background: white;
    border-left: 5px solid #16a34a;
    padding: 20px;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ------------------------
# MODEL
# ------------------------
@st.cache_resource
def load_model():
    model_name = "prithivida/grammar_error_correcter_v1"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

tokenizer, model = load_model()

# ------------------------
# HEADER
# ------------------------
st.markdown("""
<div class="hero">
<h1>📝 NeuroCorrect AI</h1>
<p>
AI-powered grammar, spelling and writing enhancement tool.
Write confidently and communicate clearly.
</p>
</div>
""", unsafe_allow_html=True)

# ------------------------
# STATS
# ------------------------
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="metric-card">
    <h2>Grammar</h2>
    <p>AI Correction</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="metric-card">
    <h2>Spelling</h2>
    <p>Error Detection</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="metric-card">
    <h2>Clarity</h2>
    <p>Readability Improvement</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ------------------------
# EDITOR
# ------------------------
left, right = st.columns(2)

with left:
    input_text = st.text_area(
        "Input Text",
        height=450,
        placeholder="Type or paste your text here..."
    )

corrected_text = ""

with right:
    output_placeholder = st.empty()

# ------------------------
# BUTTON
# ------------------------
if st.button("✨ Correct Text"):

    if input_text.strip():

        with st.spinner("Analyzing and correcting..."):

            batch = tokenizer(
                "gec: " + input_text,
                return_tensors="pt",
                truncation=True,
                padding=True,
                max_length=512
            )

            generated = model.generate(
                **batch,
                max_length=512
            )

            corrected_text = tokenizer.decode(
                generated[0],
                skip_special_tokens=True
            )

        grammar_score = max(
            70,
            min(
                100,
                int(
                    100 - abs(len(input_text)-len(corrected_text))/5
                )
            )
        )

        with right:
            st.text_area(
                "Corrected Text",
                corrected_text,
                height=450
            )

            st.download_button(
                "📄 Download TXT",
                corrected_text,
                file_name="corrected_text.txt"
            )

        st.success("Correction completed successfully!")

        st.markdown("### Writing Statistics")

        a, b, c = st.columns(3)

        with a:
            st.metric(
                "Grammar Score",
                f"{grammar_score}%"
            )

        with b:
            st.metric(
                "Words",
                len(corrected_text.split())
            )

        with c:
            st.metric(
                "Characters",
                len(corrected_text)
            )

    else:
        st.warning("Please enter some text.")

# ------------------------
# FEATURES
# ------------------------
st.markdown("---")

st.subheader("Why NeuroCorrect AI?")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("✅ Grammar Correction")

with col2:
    st.info("✅ Spelling Fixes")

with col3:
    st.info("✅ Readability Improvement")

col4, col5, col6 = st.columns(3)

with col4:
    st.info("✅ AI Suggestions")

with col5:
    st.info("✅ Download Results")

with col6:
    st.info("✅ Fast Processing")

st.markdown(
    "<center><br><b>NeuroCorrect AI</b> • Grammarly-Inspired Writing Assistant</center>",
    unsafe_allow_html=True
)