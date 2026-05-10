from services.automation.email_parser import parse_email_command

def route_command(intent_data: dict) -> dict:
    intent = intent_data.get("intent")
    entity = intent_data.get("entity")

    command = {
        "action": "UNKNOWN",
        "data": None
    }

    # OPEN APP (UNIFIED)
    if intent == "OPEN_APP":
        return {
            "action": "OPEN_APP",
            "data": entity
        }

    #  SEARCH
    elif intent == "SEARCH":
        command["action"] = "SEARCH_WEB"
        command["data"] = entity

    #  GREETING
    elif intent == "GREETING":
        command["action"] = "GREET_USER"

    #  EXIT
    elif intent == "EXIT":
        command["action"] = "EXIT_SYSTEM"

    # FILE COMMANDS
    elif intent == "LIST_FILES":
        command["action"] = "LIST_FILES"

    elif intent == "CREATE_FILE":
        command["action"] = "CREATE_FILE"
        command["data"] = entity

    elif intent == "SEND_EMAIL":
        command["action"] = "SEND_EMAIL"
        command["data"] = parse_email_command(entity)

    elif intent == "MEMORY_RECALL":
        return {
            "action": "RECALL_MEMORY",
            "data": None
        }
    
    # SEARCH FILE
    elif intent == "SEARCH_FILE":
        command["action"] = "SEARCH_FILE"
        command["data"] = entity

    elif intent == "RECALL_LAST":
        return {
            "action": "RECALL_LAST",
            "data": None
        }

    return command