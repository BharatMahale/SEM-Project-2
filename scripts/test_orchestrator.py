import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jarvis_backend.config.settings')
django.setup()

from services.jarvis_core.orchestrator import JarvisOrchestrator

jarvis = JarvisOrchestrator()

while True:
    user_input = input("You: ")
    response = jarvis.handle_input(user_input, mode="text")
    print("Jarvis:", response)



# temporary
from services.jarvis_core.intent_parser import parse_intent
from services.jarvis_core.command_router import route_command
from services.jarvis_core.executor import execute_command

while True:
    text = input("You: ")
    
    intent = parse_intent(text)
    command = route_command(intent)
    result = execute_command(command)

    print("Result:", result)