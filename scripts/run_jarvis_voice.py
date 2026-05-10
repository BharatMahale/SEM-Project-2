import os
import django

# Django setup
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "jarvis_backend.config.settings")
django.setup()

from services.jarvis_core.orchestrator import JarvisOrchestrator
from jarvis_backend.interfaces.voice.listener import listen_continuous


def run():
    jarvis = JarvisOrchestrator()

    print("🤖 Jarvis is ALWAYS LISTENING...")

    while True:
        command = listen_continuous()

        if command is None:
            continue

        # ✅ Check wake word inside sentence
        if "jarvis" in command:
            print("🟢 Wake word detected")

            # Remove wake word
            user_input = command.replace("jarvis", "").strip()

            if user_input == "":
                print("⚠️ No command detected")
                continue

            # Send to core
            jarvis.handle_input(user_input, mode="voice")

        if "jarvis exit" in command or "jarvis stop" in command:
            print("👋 Shutting down Jarvis...")
            break

if __name__ == "__main__":
    run()