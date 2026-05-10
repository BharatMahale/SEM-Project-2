import speech_recognition as sr


def listen_continuous():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)

        while True:
            print("🎤 Listening...")

            try:
                audio = recognizer.listen(source, timeout=5)
                command = recognizer.recognize_google(audio)

                print(f"🗣 You said: {command}")
                return command.lower()

            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                print("❌ Didn't catch that")
                continue
            except Exception as e:
                print("⚠️ Error:", e)
                continue