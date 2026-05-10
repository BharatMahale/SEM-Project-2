from services.voice.voice_engine import VoiceEngine
from services.jarvis_core.orchestrator import JarvisOrchestrator
import threading

voice = VoiceEngine()
jarvis = JarvisOrchestrator()

WAKE_WORD = "hey jarvis"

print("🚀 Jarvis Ultra Mode Activated...")

def listen_loop():
    while True:
        text = voice.listen()

        if not text:
            continue

        # 🔥 INTERRUPT IF USER SPEAKS AGAIN
        if voice.speaking:
            voice.stop()

        # 🔥 WAKE WORD DETECTION
        if WAKE_WORD in text:
            command = text.replace(WAKE_WORD, "").strip()

            if not command:
                voice.speak("Yes Sir")
                continue

            # PROCESS IN SEPARATE THREAD
            threading.Thread(target=process_command, args=(command,)).start()


def process_command(command):
    print(f"\n🧠 Processing: {command}")
    response = jarvis.handle_input(command, mode="text")
    voice.speak(response)


# 🔥 START LISTENING THREAD
threading.Thread(target=listen_loop).start()

# KEEP MAIN THREAD ALIVE
while True:
    pass