from vosk import Model, KaldiRecognizer
import pyaudio
from Tools.RootVoiceCommands import ActiveCommand, FormatString, IsDeactiveCommand
from Tools.StringNumsToInt import words_to_number_Es_En, words_to_number_Ko
from Tools.SpeechSyntesizerVTL import Speak

model = Model(r'F:\Python\Es')
recognizer = KaldiRecognizer(model, 16000)

cap = pyaudio.PyAudio()
stream = cap.open(format=pyaudio.paInt16, channels=1, rate= 16000, input=True, frames_per_buffer=8192)
stream.start_stream
print("INIT ...")
#Speak("Hola, mi nombre es MÓNICA")
textoObtenido = ""
flagWhile = True
flagWaitForAssitantName = False
while flagWhile:
    try :
        data = stream.read(4096) 
        if recognizer.AcceptWaveform(data):
            textoReconocido = recognizer.Result()
            textoObtenido = FormatString(textoReconocido)
            sizetext = len(textoObtenido)
            if sizetext > 2:
                textoObtenido = textoObtenido.lstrip()
                sizetext = len(textoObtenido)
                if ActiveCommand(textoObtenido):
                    flagWaitForAssitantName = True
                    print("Comando de activacion Reconocida -> diga algun comando")
                else:
                    if flagWaitForAssitantName:
                        flagWaitForAssitantName = False    
                        print("Listen OUT")
                print(textoObtenido)
                if IsDeactiveCommand(textoObtenido):
                    flagWhile = False
                value = words_to_number_Es_En(textoObtenido, "es")
                print(f"Value = {value}")
    except Exception as e:
       print(f"Error : {e}") 
       flagWhile = False
print("Fin while")