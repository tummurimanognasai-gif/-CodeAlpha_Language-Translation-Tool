import streamlit as st
from googletrans import Translator, LANGUAGES
from gtts import gTTS
import io

class TranslationEngine:
    """Handles the logic for translation and audio generation."""
    def __init__(self):
        self.translator = Translator()

    def get_language_map(self):
        # Returns a dict of {Full Name: ISO Code}
        return {name.title(): code for code, name in LANGUAGES.items()}

    def perform_translation(self, text, src_code, dest_code):
        try:
            if not text.strip():
                return None
            return self.translator.translate(text, src=src_code, dest=dest_code)
        except Exception as e:
            st.error(f"Translation Error: {e}")
            return None

    def generate_audio(self, text, lang_code):
        try:
            tts = gTTS(text=text, lang=lang_code)
            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            return audio_buffer
        except Exception as e:
            st.warning(f"Audio generation not available for this language: {e}")
            return None

def main():
    # Page Setup
    st.set_page_config(page_title="AI Translation Studio", page_icon="🌐", layout="wide")
    
    st.title("🌐 AI Language Translation Tool")
    st.markdown("---")

    engine = TranslationEngine()
    lang_map = engine.get_language_map()
    lang_names = list(lang_map.keys())

    # Sidebar / Configuration
    st.sidebar.header("Settings")
    src_lang_name = st.sidebar.selectbox("Source Language", ["Auto-Detect"] + lang_names)
    dest_lang_name = st.sidebar.selectbox("Target Language", lang_names, index=lang_names.index("Spanish"))
    
    # Logic to get codes
    src_code = "auto" if src_lang_name == "Auto-Detect" else lang_map[src_lang_name]
    dest_code = lang_map[dest_lang_name]

    # Main Interface Layout
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Input Text")
        input_text = st.text_area("Enter text to translate...", height=250, placeholder="Hello, how are you today?")

    with col2:
        st.subheader("Translated Text")
        if st.button("Translate & Speak"):
            if input_text:
                with st.spinner("Processing..."):
                    # 1. Translate
                    result = engine.perform_translation(input_text, src_code, dest_code)
                    
                    if result:
                        # Display Text Result
                        st.success(result.text)
                        
                        # 2. Add Copy Tool
                        st.code(result.text, language=None)
                        
                        # 3. Generate and Play Audio
                        audio_data = engine.generate_audio(result.text, dest_code)
                        if audio_data:
                            st.audio(audio_data, format="audio/mp3")
            else:
                st.warning("Please enter text in the input box first.")

    st.markdown("---")
    st.caption("Powered by Google Translate API & gTTS • Developed for Task 1")

if __name__ == "__main__":
    main()