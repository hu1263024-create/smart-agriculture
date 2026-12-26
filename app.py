

import streamlit as st

from agent import AgricultureAgent
from voice_assistant import speech_to_text, text_to_speech

st.set_page_config(
    page_title="Smart Agriculture AI",
    page_icon="🌱",
    layout="wide"
)

@st.cache_resource
def load_agent():
    return AgricultureAgent()

agent = load_agent()

st.title("🌱 AI Smart Agriculture Assistant")

st.caption(
    "AI-powered farming | RAG | Voice Assistant | "
    "Crop Recommendation | Weather Monitoring"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose Module",
    [
        "Home",
        "AI Agriculture Chatbot",
        "Voice Assistant",
        "Crop Recommendation",
        "Weather Monitoring"
    ]
)

# HOME
if page == "Home":

    st.header("Welcome to Smart Agriculture AI")

    st.write(
        "An intelligent agriculture platform "
        "designed to help farmers make informed decisions."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info("🤖 AI Agriculture Chatbot")
        st.info("🎤 Voice Assistant")
        st.info("🌾 Crop Recommendation")

    with col2:
        st.info("🌦️ Live Weather Monitoring")
        st.info("📚 RAG Knowledge Retrieval")
        st.info("💡 Farming Guidance")

    st.subheader("System Modules")

    st.markdown("""
    - AI answers agricultural questions.
    - RAG retrieves relevant agriculture knowledge.
    - Voice assistant accepts spoken questions.
    - Crop recommendation evaluates soil and climate inputs.
    - Weather monitoring retrieves current weather.
    """)

# AI CHATBOT
elif page == "AI Agriculture Chatbot":

    st.header("🤖 Agriculture AI Chatbot")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask your agriculture question..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):
                answer = agent.ask_question(question)

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# VOICE ASSISTANT
elif page == "Voice Assistant":

    st.header("🎤 Agriculture Voice Assistant")

    st.write(
        "Click the microphone and ask your "
        "agriculture-related question."
    )

    # Direct microphone recording
    audio_file = st.audio_input(
        "🎙️ Click to record your question"
    )

    if audio_file:

        st.audio(audio_file)

        if st.button("Submit Voice Question"):

            with st.spinner("Recognizing your voice..."):

                audio_file.seek(0)
                question = speech_to_text(audio_file)

            st.session_state.voice_question = question

    question = st.session_state.get(
        "voice_question",
        ""
    )

    if question:

        st.subheader("📝 Recognized Question")
        st.write(question)

        if st.button("Ask Agriculture AI"):

            with st.spinner("AI is thinking..."):

                answer = agent.ask_question(question)

            st.subheader("🤖 AI Assistant Response")
            st.write(answer)

            audio = text_to_speech(answer)

            if audio:
                st.subheader("🔊 Voice Response")

                st.audio(
                    audio.getvalue(),
                    format="audio/mp3"
                )

                st.success("AI voice response generated!")

            st.session_state.voice_question = ""

# CROP RECOMMENDATION
elif page == "Crop Recommendation":

    st.header("🌾 Crop Recommendation System")

    st.write(
        "Enter soil nutrient and climate information "
        "to receive a demonstration crop recommendation."
    )

    col1, col2 = st.columns(2)

    with col1:

        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            value=50.0
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            value=40.0
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            value=40.0
        )

        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

    with col2:

        temperature = st.number_input(
            "Temperature (°C)",
            value=25.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=100.0
        )

    if st.button("Recommend Crop"):

        with st.spinner("Analyzing crop suitability..."):

            result = agent.crop_advice(
                nitrogen,
                phosphorus,
                potassium,
                ph,
                temperature,
                humidity,
                rainfall
            )

        st.success(
            "Recommended Crop: " +
            result["recommended_crop"].upper()
        )

        st.metric(
            "Model Confidence",
            f'{result["confidence"]}%'
        )

        st.warning(
            "This is a demonstration prediction. "
            "Verify recommendations using regional "
            "agricultural data and soil testing."
        )

# WEATHER MONITORING
elif page == "Weather Monitoring":

    st.header("🌦️ Live Weather Monitoring")

    city = st.text_input(
        "Enter City",
        value="Mumbai"
    )

    if st.button("Check Weather"):

        with st.spinner("Fetching weather information..."):

            result = agent.weather_advice(city)

        if "error" in result:

            st.error(result["error"])

        else:

            st.subheader(
                f'Weather in {result["city"]}'
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Temperature",
                f'{result["temperature"]} °C'
            )

            col2.metric(
                "Humidity",
                f'{result["humidity"]}%'
            )

            col3.metric(
                "Pressure",
                f'{result["pressure"]} hPa'
            )

            st.write(
                "Weather:",
                result["description"].title()
            )

            st.write(
                "Wind Speed:",
                result["wind_speed"],
                "m/s"
            )

st.sidebar.divider()

st.sidebar.caption(
    "AI Smart Agriculture System | Python + Streamlit"
)
