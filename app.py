import streamlit as st
import io
from core_logic import EchoVerseClient

# Initialize the client
client = EchoVerseClient()

# --- UI Configuration ---
st.set_page_config(
    page_title="EchoVerse - AI Audiobook Creator",
    layout="wide"
)

st.title("🗣️ EchoVerse: AI-Powered Audiobook Creator")
st.markdown("Transform your text into expressive, natural-sounding audiobooks with customizable tone and voice.")

# --- Sidebar for Options ---
with st.sidebar:
    st.header("Settings")
    tones = ["Neutral", "Suspenseful", "Inspiring"]
    selected_tone = st.selectbox("1. Select Narration Tone:", tones)

    voices = ["Lisa", "Michael", "Allison"]
    selected_voice = st.selectbox("2. Select Narrator Voice:", voices)

# --- Main Content Area ---
st.subheader("Input Text")
input_text = st.text_area(
    "Paste your text below or upload a .txt file.", 
    height=200, 
    placeholder="Enter text to convert..."
)

uploaded_file = st.file_uploader("Upload a .txt file:", type="txt")

if uploaded_file:
    string_io = io.StringIO(uploaded_file.getvalue().decode("utf-8"))
    input_text = string_io.read()
    st.text_area("Uploaded Text:", value=input_text, height=200, disabled=True)

# --- Generate Button ---
if st.button("Generate Audiobook", type="primary", use_container_width=True):
    if not input_text:
        st.warning("Please enter some text or upload a file to begin.")
    else:
        with st.spinner("Processing..."):
            try:
                # Step 1: Tone-Adaptive Text Rewriting
                rewritten_text = client.rewrite_text_with_tone(input_text, selected_tone)

                # Step 2: High-Quality Voice Narration
                audio_data = client.text_to_speech(rewritten_text, selected_voice)

                st.success("Audiobook successfully generated!")

                # --- Side-by-Side Text Comparison ---
                st.subheader("Text Comparison")
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("##### Original Text")
                    st.text_area("Original", value=input_text, height=250, disabled=True)
                with col2:
                    st.markdown(f"##### Rewritten Text ({selected_tone})")
                    st.text_area("Rewritten", value=rewritten_text, height=250, disabled=True)

                # --- Audio Output ---
                st.subheader("Audio Output")
                st.audio(audio_data, format="audio/mp3")

                # --- Downloadable Output ---
                st.download_button(
                    label="Download Audiobook as MP3",
                    data=audio_data,
                    file_name=f"echoverse_audiobook_{selected_tone.lower()}.mp3",
                    mime="audio/mp3"
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")

# Footer
st.markdown("---")
st.markdown(
    "**EchoVerse** - Powered by Google Text-to-Speech | Transform your text into engaging audiobooks with AI-driven tone adaptation and natural voice synthesis."
)
