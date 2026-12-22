
import re
import streamlit as st
from julag2p import transcribe

st.set_page_config(
    page_title="JulaG2P",
    page_icon="🔤",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #edf5fa, #ffffff, #eff9f7);
}
.main .block-container {
    max-width: 900px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #153b59, #176b78);
    padding: 2rem;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 2.7rem;
    margin-bottom: 5px;
}
.hero p {
    color: #e0f2f5;
    font-size: 1.1rem;
}
.result-card {
    background: #eaf5f7;
    border: 1px solid #c8e3e7;
    border-left: 5px solid #16818a;
    padding: 18px;
    border-radius: 12px;
    margin-top: 15px;
}
.result-label {
    color: #426574;
    font-weight: bold;
    font-size: 0.85rem;
    margin-bottom: 8px;
}
.result-text {
    color: #123c56;
    font-family: monospace;
    font-size: 1.4rem;
    overflow-wrap: anywhere;
}
.about-card {
    background: #f0f5fa;
    border: 1px solid #dbe6ef;
    border-radius: 15px;
    padding: 20px;
    margin-top: 30px;
}
.about-card h3 {
    color: #173e5b;
}
.about-card p {
    color: #52697b;
}
.about-card a {
    color: #087b85;
    font-weight: bold;
    text-decoration: none;
}
.footer-note {
    color: #778797;
    font-size: 0.82rem;
    text-align: center;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>JulaG2P</h1>
    <p>Jula Grapheme-to-Phoneme Converter</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Enter Jula text")

text = st.text_area(
    "Jula input",
    placeholder="Muso bɛ baara kɛ",
    height=130
)

st.caption("Special letters to copy: ɛ   ɔ   ɲ   ŋ")

if text.strip():
    clean = re.sub(r'[.,;:!?"«»“”()…]', " ", text).strip()

    try:
        if clean:
            transcription = transcribe(clean)

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">IPA TRANSCRIPTION</div>
                <div class="result-text">[{transcription}]</div>
            </div>
            """, unsafe_allow_html=True)

    except ValueError as error:
        st.error(f"I can only read Jula letters. {error}")

st.markdown("""
<div class="about-card">
    <h3>About the developer</h3>
    <p><b>Nassirou Kagambega</b></p>
    <p>Developer of JulaG2P</p>
    <p>
        <a href="mailto:nassiroukagambega222@gmail.com">
        nassiroukagambega222@gmail.com
        </a>
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer-note">
    Experimental version: check results before using them in research.
    Spelling follows Niggli (ed.) 2016, SIL International.
    <br>Written tones are retained; tones are not predicted.
</div>
""", unsafe_allow_html=True)
