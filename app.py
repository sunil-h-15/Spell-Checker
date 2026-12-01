
import streamlit as st
import re
from textblob import TextBlob

st.set_page_config(
    page_title="Spell Checker",
    page_icon="📝",
    layout="centered"
)

# Attractive UI design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0e7ff, #f3e8ff, #dbeafe);
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

h1 {
    color: #312e81 !important;
    text-align: center;
    font-size: 48px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #312e81 !important;
    font-weight: 800 !important;
}

p {
    color: #475569;
}

.stTextArea textarea {
    background-color: white !important;
    border: 2px solid #c7d2fe !important;
    border-radius: 12px !important;
    color: #1e293b !important;
    font-size: 22px !important;
}

.stTextArea label {
    font-size: 19px !important;
    font-weight: bold !important;
    color: #312e81 !important;
}

.stButton button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    font-size: 18px !important;
    min-height: 43px;
}

.stButton button:hover {
    background: #4338ca;
}

.stDownloadButton button {
    background: #059669 !important;
    color: white !important;
    border-radius: 10px;
    border: none;
    font-size: 18px !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Application title
st.markdown(
    "<h1>📝 Spell Checker App</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>"
    "✨ Check spelling mistakes and improve your English text."
    "</p>",
    unsafe_allow_html=True
)

st.divider()

# Input area
text = st.text_area(
    "✍️ Enter your text below:",
    height=200,
    placeholder="Type or paste your paragraph here..."
)

# Function to check spelling
def check_spelling(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)
    mistakes = {}

    for word in words:
        corrected = str(TextBlob(word).correct())

        if word.lower() != corrected.lower():
            mistakes[word] = corrected

    return mistakes

# Function to correct spelling
def correct_text(text):
    return str(TextBlob(text).correct())

# Check spelling button
if st.button("🔍 Check Spelling", use_container_width=True):

    if text.strip() == "":
        st.warning("Please enter some text first.")

    else:
        mistakes = check_spelling(text)

        if not mistakes:
            st.success("🎉 No spelling mistakes found!")

        else:
            st.markdown(
                "<h3 style='color:#b91c1c;'>❌ Misspelled Words</h3>",
                unsafe_allow_html=True
            )

            st.markdown(
                f"<p style='color:#b91c1c; font-size:24px; font-weight:bold;'>"
                f"⚠️ Found {len(mistakes)} misspelled words.</p>",
                unsafe_allow_html=True
            )

            for word, suggestion in mistakes.items():
                st.markdown(
                    f"<p style='font-size:22px; font-weight:bold; color:#b91c1c;'>"
                    f"{word}</p>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<p style='color:#1d4ed8; font-size:22px; font-weight:bold;'>"
                    f"💡 Suggestion: {suggestion}</p>",
                    unsafe_allow_html=True
                )

        # Corrected text
        st.markdown(
            "<h3 style='color:#047857;'>✅ Corrected Text</h3>",
            unsafe_allow_html=True
        )

        corrected = correct_text(text)

        st.text_area(
            "Corrected result:",
            value=corrected,
            height=150,
            key="corrected_result"
        )

        st.download_button(
            label="📥 Download Corrected Text",
            data=corrected,
            file_name="corrected_text.txt",
            mime="text/plain",
            use_container_width=True
        )

# Clear input
if st.button("🗑️ Clear Text", use_container_width=True):
    st.rerun()

st.divider()

# Footer
st.markdown(
    "<p style='text-align:center;color:#6366a5;'>"
    "💜 Spell Checker Application | Developed using Python and TextBlob"
    "</p>",
    unsafe_allow_html=True
)
