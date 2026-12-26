
import speech_recognition as sr
from gtts import gTTS
import io


def speech_to_text(audio_file):

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        return text

    except sr.UnknownValueError:
        return "Sorry, I could not understand the audio."

    except sr.RequestError:
        return "Speech recognition service is unavailable."

    except Exception as e:
        return f"Audio error: {str(e)}"


def text_to_speech(text, language="en"):

    try:
        speech = gTTS(
            text=text,
            lang=language
        )

        audio_buffer = io.BytesIO()

        speech.write_to_fp(audio_buffer)

        audio_buffer.seek(0)

        return audio_buffer

    except Exception as e:
        print("Voice generation error:", e)
        return None
