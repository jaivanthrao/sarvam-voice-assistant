import speech_recognition as sr
import pyttsx3

print("SARVAM VOICE ASSISTANT")
print("Telugu | Hindi | English")

engine = pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

speak("Hello! Welcome to Sarvam Assistant")
