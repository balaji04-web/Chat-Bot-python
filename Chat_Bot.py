import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()    
    
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.....")
        recognizer.adjust_for_ambient_noise(source,duration=0.5)
        audio = recognizer.listen(source)
    try:
        print("Regonizing....")
        query=recognizer.recognize_google(audio, language = 'en-US')
        query=query.lower()
        print(query)
        if 'hello' in query:
            speak("hi")
        elif 'what' in query:
            speak("po daaaaaa deeeiii")
    except Exception as e:
        speak("Say that again please")
        
        
speak("HI BALAJI")
while True:
    listen()