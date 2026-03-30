import streamlit as st
import nltk
import random
import speech_recognition as sr

from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

# Télécharger ressources nltk (une seule fois)
nltk.download('punkt')
nltk.download('stopwords')

# -------------------------------
# Charger et préparer les données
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
# Fonction reconnaissance vocale
# -------------------------------
def speech_to_text():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        st.info("🎤 Parlez maintenant...")
        audio = recognizer.listen(source)
    
    try:
        text = recognizer.recognize_google(audio, language="fr-FR")
        return text
    except sr.UnknownValueError:
        return "Je n'ai pas compris 😕"
    except sr.RequestError:
        return "Erreur du service vocal"

# -------------------------------
# Interface Streamlit
# -------------------------------
st.title("🎙️ Chatbot Vocal")

st.write("💬 Entrez un texte ou utilisez votre voix")

# Champ texte
user_text = st.text_input("Tapez votre message")

# Bouton vocal
if st.button("🎤 Parler"):
    user_text = speech_to_text()
    st.write("🗣️ Vous avez dit :", user_text)

# Réponse chatbot
if user_text:
    response = chatbot_response(user_text)
    st.success("🤖 Réponse : " + response)