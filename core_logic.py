import io
from gtts import gTTS

class EchoVerseClient:
    """Handles both tone adaptation and text-to-speech."""
    
    def __init__(self):
        # Voice mapping for gTTS, which uses language and top-level domain
        self.voice_mapping = {
            "Lisa": {"lang": "en", "tld": "com", "slow": False},
            "Michael": {"lang": "en", "tld": "co.uk", "slow": False}, 
            "Allison": {"lang": "en", "tld": "ca", "slow": False}
        }
    
    def rewrite_text_with_tone(self, text: str, tone: str) -> str:
        """
        Rewrites text with the specified tone using a rule-based system.
        """
        if not text.strip():
            return ""
        
        if tone == "Suspenseful":
            adaptations = {
                ".": "...",
                "said": "whispered",
                "walked": "crept",
                "looked": "peered",
                "went": "ventured"
            }
            adapted_text = text
            for old, new in adaptations.items():
                adapted_text = adapted_text.replace(f" {old} ", f" {new} ")
            return f"In the shadows of uncertainty, {adapted_text} Something sinister lurked in the darkness."
        
        elif tone == "Inspiring":
            adapted_text = text.replace("can't", "can").replace("impossible", "possible").replace("difficult", "challenging")
            return f"Here's an inspiring story that will uplift your spirit: {adapted_text} Remember, every challenge is an opportunity to grow and achieve greatness!"
        
        else:  # Neutral
            return text
    
    def text_to_speech(self, text: str, voice: str) -> bytes:
        """
        Convert text to speech using Google Text-to-Speech (gTTS).
        
        Returns:
            bytes: Audio data in MP3 format.
        """
        if not text.strip():
            raise ValueError("Text cannot be empty.")
        
        voice_config = self.voice_mapping.get(voice, self.voice_mapping["Lisa"])
        
        # Create gTTS object
        tts = gTTS(
            text=text,
            lang=voice_config["lang"],
            tld=voice_config["tld"],
            slow=voice_config["slow"]
        )
        
        # Use a BytesIO stream to store the audio data in-memory
        audio_stream = io.BytesIO()
        tts.write_to_fp(audio_stream)
        
        # Reset stream position to the beginning before reading
        audio_stream.seek(0)
        
        return audio_stream.read()