from services.memory.memory_manager import MemoryManager
# from multiprocessing import context
# from unittest import result
from services.self_healing.error_logger import log_error
from services.self_healing.error_analyzer import analyze_error
from services.self_healing.auto_fixer import auto_fix
from services.automation.whatsapp_service import send_whatsapp_message
from services.automation.email_service import send_email
from services.automation.task_scheduler import schedule_task_at
from services.automation.system_control import open_application
from services.automation.file_manager import list_files, create_file
import webbrowser
import os
from services.file_explorer.file_search import (
    search_file,
    search_recycle_bin
)


def execute_command(command: dict, context=None) -> dict:
    action = command.get("action")
    data = command.get("data")

    result = {
        "status": "success",
        "message": ""
    }

    try:
        # 🔥 UNIFIED OPEN APP
        if action == "OPEN_APP":
            app = data.lower()

            if "youtube" in app:
                webbrowser.open("https://www.youtube.com")
                result["message"] = "Opening YouTube"

            elif "google" in app:
                webbrowser.open("https://www.google.com")
                result["message"] = "Opening Google"

            elif "linkedin" in app:
                webbrowser.open("https://www.linkedin.com")
                result["message"] = "Opening LinkedIn"

            elif "chrome" in app:
                os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
                result["message"] = "Opening Chrome"

            else:
                webbrowser.open(f"https://www.google.com/search?q={app}")
                result["message"] = f"Searching {app}"

            return result

        #  SEARCH
        elif action == "SEARCH_WEB":
            query = data.replace(" ", "+")
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            result["message"] = f"Searching for {data}"

        #  GREETING
        elif action == "GREET_USER":
            result["message"] = "Hello Sir"

        #  OPEN ANY APP
        elif action == "OPEN_APP_GENERIC":
            result["message"] = open_application(data)

        #  EXIT
        elif action == "EXIT_SYSTEM":
            result["message"] = "Exit command received. (Disabled in UI mode)"
            result["status"] = "exit"

        # LIST FILES
        elif action == "LIST_FILES":
            result["message"] = list_files()

        # CREATE FILE
        elif action == "CREATE_FILE":
            result["message"] = create_file(data)

        # SEND EMAIL
        elif action == "SEND_EMAIL":
            to_email = data.get("to")
            subject = data.get("subject")
            message = data.get("message")

            result["message"] = send_email(to_email, subject, message)

        # SCHEDULE TASK
        elif action == "SCHEDULE_TASK":
            time_str = data.get("time", "18:00")

            result["message"] = schedule_task_at(
                time_str,
                print,
                "Task executed by Jarvis"
            )

        elif action == "SEND_WHATSAPP":
            phone = data.get("phone")
            message = data.get("message")

            result["message"] = send_whatsapp_message(phone, message)

        # RECALL LAST MEMORY
        elif action == "RECALL_LAST":
            if context and len(context) > 0:
                last = context[-1]
                result["message"] = f"You said: {last['user']}"
            else:
                result["message"] = "No previous memory found"

        # RECALL MEMORY
        elif action == "RECALL_MEMORY":
            memory = MemoryManager()
            past = memory.get_recent_context(limit=2)

            if not past:
                result["message"] = "I don't remember anything yet."
            else:
                last = past[-1]["user"]
                result["message"] = f"You said: {last}"

        # SEARCH FILE
        elif action == "SEARCH_FILE":
            files = search_file(data)
            recycle_files = search_recycle_bin(data)

            response = ""

            if files:
                response += "Found files:\n"

                for f in files[:5]:
                    response += f"{f}\n"

            if recycle_files:
                response += "\nFound in Recycle Bin:\n"

                for f in recycle_files[:5]:
                    response += f"{f}\n"

            if not files and not recycle_files:
                response = "No matching file found in system"

            result["message"] = response

        #  UNKNOWN
        else:
            result["status"] = "error"
            result["message"] = "I don't understand that command"

    except Exception as e:
        error_msg = str(e)

    # Log error
        log_error(error_msg)

    # Analyze error
        analysis = analyze_error(error_msg)

    # Try auto fix
        fix_result = auto_fix(error_msg)

        result["status"] = "error"
        result["message"] = f"{analysis} | Fix Attempt: {fix_result}"

    return result