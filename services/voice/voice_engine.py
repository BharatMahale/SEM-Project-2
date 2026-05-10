import speech_recognition as sr
import pyttsx3
import threading

class VoiceEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.mic = sr.Microphone()

        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 170)

        self.speaking = False

    # 🎤 CONTINUOUS LISTEN
    def listen(self):
        try:
            with self.mic as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                audio = self.recognizer.listen(source, phrase_time_limit=2)

            text = self.recognizer.recognize_google(audio)
            print(f"🗣 You said: {text}")
            return text.lower()

        except:
            return None

    # 🗣 NON-BLOCKING SPEAK
    def speak(self, text):
        if self.speaking:
            self.engine.stop()

        def run():
            self.speaking = True
            self.engine.say(text)
            self.engine.runAndWait()
            self.speaking = False

        threading.Thread(target=run, daemon=True).start()

    # ✋ STOP SPEAKING (INTERRUPT)
    def stop(self):
        if self.speaking:
            self.engine.stop()
            self.speaking = False