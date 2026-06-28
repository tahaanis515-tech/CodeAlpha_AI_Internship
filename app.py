# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 14:55:32 2026

@author: TAHA
"""

import streamlit as st
from deep_translator import GoogleTranslator

# 1. Set up the page title and description
st.set_page_config(page_title="AI Translation Tool", page_icon="🌐")
st.title("🌐 AI Language Translation Tool")
st.write("A clean, interactive translation app built for the CodeAlpha AI Internship.")
st.write("---")

# 2. Define our language options (Display Name: ISO Code)
languages = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Hindi": "hi"
}

# 3. Create two columns side-by-side for language selection
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("From (Source Language):", list(languages.keys()), index=0)
with col2:
    target_lang = st.selectbox("To (Target Language):", list(languages.keys()), index=1)

# 4. Create the text area for user input
text_to_translate = st.text_area("Enter the text you want to translate:", placeholder="Type your sentence here...")

st.write("---")

# 5. Add the translation execution logic
if st.button("Translate Now", use_container_width=True):
    if not text_to_translate.strip():
        st.warning("Please enter some text to translate!")
    else:
        with st.spinner("Translating... Please wait."):
            try:
                # Get the correct short codes for the selected languages
                src_code = languages[source_lang]
                tgt_code = languages[target_lang]
                
                # Call the deep-translator API wrapper
                translated_text = GoogleTranslator(source=src_code, target=tgt_code).translate(text_to_translate)
                
                # Display the output clearly in a success container
                st.success(f"**Translated Text ({target_lang}):**")
                
                # Bonus feature: displaying it inside st.code makes it easily copyable with one click!
                st.code(translated_text, language="text")
                
            except Exception as e:
                st.error(f"An error occurred: {e}")