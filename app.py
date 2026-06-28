import streamlit as st
from groq import Groq
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="wide"
)

# Session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar
st.sidebar.title("⚙️ Settings")

api_key = st.sidebar.text_input(
    "Enter Your Groq API Key",
    type="password"
)

st.sidebar.info(
    "Create your free API key from: https://console.groq.com/"
)

languages = [
    "English",
    "Urdu",
    "Hindi",
    "Arabic",
    "French",
    "Spanish",
    "German",
    "Chinese",
    "Japanese",
    "Turkish",
    "Italian",
    "Russian",
    "Korean"
]

st.title("🌍 AI Language Translator")
st.write(
    "Translate text into multiple languages using Groq AI."
)

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        languages
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        languages,
        index=1
    )

text = st.text_area(
    "Enter Text",
    height=180,
    placeholder="Type something here..."
)

if st.button("🚀 Translate", use_container_width=True):

    if not api_key:
        st.error("Please enter your Groq API Key.")
        st.stop()

    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    try:
        client = Groq(api_key=api_key)

        prompt = f"""
        Translate the following text from {source_lang} to {target_lang}.
        Keep the meaning exactly the same.
        Only return the translated text.

        Text:
        {text}
        """

        with st.spinner("Translating..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        translated_text = (
            response.choices[0].message.content
        )

        st.success("Translation Complete!")

        st.text_area(
            "Translated Text",
            translated_text,
            height=180
        )

        # Save History
        st.session_state.history.append(
            {
                "Time": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "From": source_lang,
                "To": target_lang,
                "Original": text,
                "Translation": translated_text
            }
        )

        # Download Button
        st.download_button(
            label="📥 Download Translation",
            data=translated_text,
            file_name="translation.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Error: {e}")

# Translation History
st.divider()
st.subheader("🕒 Translation History")

if st.session_state.history:

    df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download History CSV",
        data=csv,
        file_name="translation_history.csv",
        mime="text/csv"
    )

else:
    st.info("No translations yet.")