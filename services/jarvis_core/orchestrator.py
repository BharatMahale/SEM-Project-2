from services.jarvis_core.intent_parser import parse_intent
from services.jarvis_core.command_router import route_command
from services.jarvis_core.executor import execute_command
from services.jarvis_core.response import generate_response
from services.jarvis_core.ai_engine import process_with_ai
from services.memory.memory_manager import MemoryManager
from services.memory.context_manager import ContextManager


class JarvisOrchestrator:
    def __init__(self):
        self.memory = MemoryManager()
        self.context = ContextManager()

    def handle_input(self, user_input: str, mode="voice"):

        print(f"\n🧠 Processing: {user_input}")

        # GET CONTEXT
        memory_context = self.memory.get_recent_context()
        runtime_context = self.context.get_context()
        full_context = memory_context + runtime_context

        # UNDERSTAND INTENT WITH CONTEXT
        intent_data = parse_intent(user_input, context=full_context)

        # ROUTE
        command = route_command(intent_data)

        print("Intent:", intent_data)
        print("Command:", command)

        # EXECUTE OR AI
        if command.get("action") in [None, "UNKNOWN"]:
            # Use AI Brain with context
            ai_result = process_with_ai(user_input, context=full_context)

            if ai_result["status"] == "error":
                result = {
                    "status": "success",
                    "message": "I'm having trouble thinking right now."
                }
            else:
                result = ai_result
        else:
            result = execute_command(command, runtime_context)

        # GENERATE RESPONSE
        response = generate_response(result)

        # SAVE MEMORY
        if command["action"] not in ["RECALL_LAST", "RECALL_MEMORY"]:
            self.memory.save_conversation(user_input, response)

        # SAVE RUNTIME CONTEXT
        self.context.add(user_input, response)

        # OUTPUT
        self.output_response(response, mode)

        return response

    def output_response(self, response, mode):
        print(f"🤖 Jarvis: {response}")

        if mode == "voice":
            pass

    def speak(self, text):
        try:
            import pyttsx3
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("⚠️ Voice error:", e)