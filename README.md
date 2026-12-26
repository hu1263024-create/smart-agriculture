
# 🌱 Smart Agriculture AI Agent

## 📌 Project Overview

Smart Agriculture AI Agent is an AI-powered agriculture
assistance system developed using Python and Streamlit.

The system helps farmers make better farming decisions
using Artificial Intelligence, Machine Learning,
Retrieval-Augmented Generation (RAG), Voice Assistance,
Crop Recommendation, and Weather Monitoring.

## 🚀 Features

### 1. AI Agriculture Chatbot
- Answers agriculture-related questions.
- Uses Google Gemini AI.
- Provides farming guidance and suggestions.

### 2. RAG (Retrieval-Augmented Generation)
- Retrieves relevant agricultural information.
- Uses Sentence Transformers for text embeddings.
- Uses FAISS for similarity search.
- Provides relevant knowledge to the AI chatbot.

### 3. Voice Assistant
- Converts voice recordings into text.
- Accepts spoken agriculture questions.
- Generates AI responses.
- Converts AI responses into speech.

### 4. Crop Recommendation
- Recommends suitable crops based on:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
  - Soil pH
  - Temperature
  - Humidity
  - Rainfall
- Uses Random Forest Machine Learning.

### 5. Weather Monitoring
- Retrieves live weather information.
- Displays temperature.
- Displays humidity.
- Displays atmospheric pressure.
- Displays wind speed.
- Shows weather conditions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application |
| Google Gemini | AI chatbot |
| FAISS | Vector similarity search |
| Sentence Transformers | Text embeddings |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| NumPy | Numerical operations |
| SpeechRecognition | Voice recognition |
| gTTS | Text-to-speech |
| OpenWeatherMap | Weather API |

## 📂 Project Structure

```text
Smart Agriculture AI Agent/
│
├── app.py
├── agent.py
├── rag.py
├── voice_assistant.py
├── crop_recommendation.py
├── weather.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Open Project in VS Code

Open the project folder in Visual Studio Code.

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows CMD:

```cmd
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Configure API Keys

Create a `.env` file in the project directory.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
WEATHER_API_KEY=your_weather_api_key
```

Get your Gemini API key:

https://aistudio.google.com/apikey

Get your OpenWeatherMap API key:

https://openweathermap.org/api

### Step 7: Run the Application

Execute:

```bash
python -m streamlit run app.py
```

The application will open in your default browser.

## 🖥️ Application Modules

### Home
Displays the Smart Agriculture AI dashboard.

### AI Agriculture Chatbot
Provides AI-powered answers to farming questions.

### Voice Assistant
Allows farmers to ask questions using voice recordings.

### Crop Recommendation
Predicts suitable crops using soil and climate parameters.

### Weather Monitoring
Displays current weather information for a selected city.

## 🤖 System Architecture

```text
              USER
                |
                v
        STREAMLIT APPLICATION
                |
                v
          AI AGENT (agent.py)
                |
       ---------------------
       |         |         |
       v         v         v
      RAG      CROP      WEATHER
   (rag.py)  RECOMMEND.  MONITORING
       |         |         |
       v         v         v
     FAISS    RANDOM    OPENWEATHER
    SEARCH    FOREST       API
       |
       v
   GEMINI AI
       |
       v
   AI RESPONSE
       |
       v
      USER
```

The Voice Assistant provides an additional
voice-based interaction interface.

## 📊 Machine Learning

The crop recommendation module uses a Random Forest
Classifier to predict a crop from soil and climate
parameters.

The current implementation uses a small demonstration
dataset.

For practical agricultural use, train and validate the
model using a larger, reliable regional dataset.

## 🔐 Security

- Store API keys in the `.env` file.
- Never publish API keys on GitHub.
- Add `.env` to `.gitignore`.
- Do not share private credentials.

## ⚠️ Limitations

- Crop recommendations are based on demonstration data.
- RAG currently uses a starter agriculture knowledge base.
- Weather information requires an internet connection.
- Voice recognition requires internet access.
- AI-generated agricultural advice should be verified
  with qualified agricultural experts.

## 🔮 Future Enhancements

- Plant disease detection using deep learning.
- Fertilizer recommendation system.
- Soil quality prediction.
- Multilingual voice assistant.
- Crop price prediction.
- Satellite-based crop monitoring.
- Rainfall forecasting.
- Farmer notification system.
- Mobile application integration.

## 🎯 Project Objective

The main objective is to develop an intelligent
agriculture assistant that combines Artificial
Intelligence and Machine Learning to support farmers
in crop selection, agricultural information retrieval,
voice interaction, and weather-based decisions.

## 👨‍💻 Project Information

Project Name: Smart Agriculture AI Agent

Domain: Artificial Intelligence and Machine Learning

Programming Language: Python

Framework: Streamlit

Project Type: AI-Based Agriculture Application

## 📜 License

This project is developed for educational and
academic purposes.
