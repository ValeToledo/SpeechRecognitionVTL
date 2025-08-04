import pyttsx3

def Speak(Text: str):
    engine = pyttsx3.init()
    engine.say(Text)
    engine.runAndWait()
    engine.stop()