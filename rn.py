import streamlit as st
import nltk
import speech_recognition as sr

from nltk.tokenize import sent_tokenize

# Télécharger ressources NLTK (une seule fois)
import nltk

# Télécharger ressources nécessaires
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')
# -------------------------------
# Charger le fichier texte
# -------------------------------
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read().lower()

sentences = sent_tokenize(text)

# -------------------------------
# Fonction chatbot simple
# -------------------------------
def chatbot_response(user_input):
    user_input = user_input.lower()

    for sentence in sentences:
        if any(word in sentence for word in user_input.split()):
            return sentence

    return "Je ne comprends pas encore 😅"

# -------------------------------
# Fonction speech-to-text (audio file)
# -------------------------------
def speech_to_text_from_file(audio_file):
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio, language="fr-FR")
        return text

    except sr.UnknownValueError:
        return "Je n'ai pas compris 😕"
    except sr.RequestError:
        return "Erreur API Google 😢"
    except Exception as e:
        return f"Erreur : {e}"

# -------------------------------
# Interface Streamlit
# -------------------------------
st.set_page_config(page_title="Chatbot Vocal", layout="centered")

st.title("🎙️ Chatbot Vocal Intelligent")
st.write("💬 Écris ou envoie un audio pour discuter avec le bot")

# -------------------------------
# INPUT TEXTE
# -------------------------------
st.subheader("✍️ Entrée texte")

user_text = st.text_input("Tape ton message")

if user_text:
    response = chatbot_response(user_text)
    st.success("🤖 Réponse : " + response)

# -------------------------------
# INPUT AUDIO
# -------------------------------
st.subheader("🎧 Entrée vocale (fichier audio)")

audio_file = st.file_uploader("Upload un fichier audio (.wav)", type=["wav"])

if audio_file is not None:
    st.audio(audio_file)

    st.info("⏳ Transcription en cours...")

    user_text_audio = speech_to_text_from_file(audio_file)

    st.write("🗣️ Transcription :", user_text_audio)

    response = chatbot_response(user_text_audio)
    st.success("🤖 Réponse : " + response)