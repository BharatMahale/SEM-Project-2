from jarvis_backend.interfaces.voice.listener import record_audio, speech_to_text, save_audio
from jarvis_backend.interfaces.voice.wake_word import detect_wake_word
from jarvis_backend.interfaces.voice.voice_auth import authenticate

def run_jarvis():

    audio = record_audio()
    text = speech_to_text(audio)

    if not detect_wake_word(text):
        print("❌ Wake word not detected")
        return

    print("✅ Wake word detected")

    # Save audio for voice auth
    save_audio(audio)

    if authenticate("temp.wav"):
        print("🤖 Hello Sir")
    else:
        print("❌ Voice not recognized")


if __name__ == "__main__":
    run_jarvis()