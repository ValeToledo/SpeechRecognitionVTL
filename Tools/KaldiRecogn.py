import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import whisper
import pyaudio, json, wave, tempfile, os

# ===============================
# GOOGLE SPEECH API (requiere internet)
# ===============================
def google_live():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Habla en coreano (Google)...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language="ko-KR")
        print("✅ Google:", text, "\n")
    except Exception as e:
        print("❌ Error Google:", e, "\n")


# ===============================
# VOSK OFFLINE (Modelo Coreano)
# ===============================
def vosk_live(model_path="model-ko"):
    model = Model(model_path)
    rec = KaldiRecognizer(model, 16000)

    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000,
                    input=True, frames_per_buffer=8000)
    stream.start_stream()

    print("\n🎤 Habla en coreano (Vosk)...")

    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            print("✅ Vosk:", result["text"], "\n")
            break  # rompe después de una frase

    stream.stop_stream()
    stream.close()
    p.terminate()


# ===============================
# WHISPER (Grabación temporal + transcripción)
# ===============================
def whisper_live():
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000,
                    input=True, frames_per_buffer=1024)

    print("\n🎤 Habla en coreano (Whisper, grabando 5 segs)...")
    frames = []
    for _ in range(0, int(16000 / 1024 * 5)):  # grabar 5 segundos
        data = stream.read(1024, exception_on_overflow=False)
        frames.append(data)

    stream.stop_stream()
    stream.close()
    p.terminate()

    # Guardar audio temporal
    tmp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    wf = wave.open(tmp_wav.name, 'wb')
    wf.setnchannels(1)
    wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
    wf.setframerate(16000)
    wf.writeframes(b''.join(frames))
    wf.close()

    # Transcripción con Whisper
    model = whisper.load_model("small")  # "tiny", "small", "medium", "large"
    result = model.transcribe(tmp_wav.name, language="ko")
    print("✅ Whisper:", result["text"], "\n")

    os.remove(tmp_wav.name)


# ===============================
# CONSOLA INTERACTIVA
# ===============================
def menu():
    while True:
        print("=== Reconocimiento de voz en Coreano ===")
        print("1. Google Speech API (requiere internet)")
        print("2. Vosk (offline, requiere modelo coreano)")
        print("3. Whisper (grabación 5 segs)")
        print("4. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            google_live()
        elif opcion == "2":
            vosk_live()
        elif opcion == "3":
            whisper_live()
        elif opcion == "4":
            print("👋 Saliendo...")
            break
        else:
            print("❌ Opción inválida\n")


if __name__ == "__main__":
    menu()
