import re
import streamlit as st
from julag2p import transcribe

st.title("JulaG2P")
st.write("Rule-based transcription of Jula. Written tones are kept; none are predicted.")

text = st.text_area("Type Jula text", placeholder="Muso bɛ baara kɛ")
st.caption("Special letters to copy: ɛ ɔ ɲ ŋ")

if text.strip():
    clean = re.sub(r'[.,;:!?"«»“”()…]', " ", text).strip()
    try:
        if clean:
            st.code(f"[{transcribe(clean)}]", language=None)
    except ValueError as error:
        st.error(f"I can only read Jula letters. {error}")

st.caption("Experimental version: check results before using them in research. "
           "Spelling follows Niggli (ed.) 2016, SIL International.")
