import streamlit as st
from libretranslatepy import LibreTranslateAPI

lt = LibreTranslateAPI("http://localhost:5001")

st.title("English ↔ Japanese Translator")

if "direction" not in st.session_state:
    st.session_state.direction = "en→ja"
if "translation" not in st.session_state:
    st.session_state.translation = ""

source_lang, target_lang = ("en", "ja") if st.session_state.direction == "en→ja" else ("ja", "en")
source_label = "English" if source_lang == "en" else "Japanese"
target_label = "Japanese" if target_lang == "ja" else "English"

left, mid, right = st.columns([5, 1, 5])

with left:
    st.subheader(source_label)
    input_text = st.text_area("", height=300, key="input", label_visibility="collapsed")

with mid:
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    if st.button("⇄"):
        st.session_state.direction = "ja→en" if st.session_state.direction == "en→ja" else "en→ja"
        st.session_state.translation = ""
        st.rerun()

with right:
    st.subheader(target_label)
    st.text_area("", value=st.session_state.translation, height=300, key="output", label_visibility="collapsed")

_, btn_col, _ = st.columns([4, 2, 4])
with btn_col:
    if st.button("Translate", use_container_width=True):
        if input_text.strip():
            with st.spinner("Translating..."):
                try:
                    st.session_state.translation = lt.translate(input_text, source_lang, target_lang)
                    st.rerun()
                except Exception as e:
                    st.error(f"Translation failed: {e}")
        else:
            st.warning("Please enter some text.")
