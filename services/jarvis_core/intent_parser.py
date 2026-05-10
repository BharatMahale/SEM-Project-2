def parse_intent(user_input: str, context=None) -> dict:
    text = user_input.lower().strip()

    intent_data = {
        "intent": "UNKNOWN",
        "entity": None,
        "raw": user_input,
        "context": context
    }

    # PRIORITY INTENTS FIRST (NO elif)
    
    # EXIT
    if "exit" in text or "stop" in text:
        intent_data["intent"] = "EXIT"
        return intent_data

    # MEMORY RECALL (context-based)
    if context:
        if "what did i say" in text:
            intent_data["intent"] = "RECALL_LAST"
            return intent_data

    # GENERAL MEMORY
    if "remember" in text:
        intent_data["intent"] = "MEMORY_RECALL"
        return intent_data

    # OPEN (dynamic)
    if "open" in text:
        intent_data["intent"] = "OPEN_APP"
        intent_data["entity"] = text.replace("open", "").strip()
        return intent_data
    
    # FILE / FOLDER SEARCH
    if (
        "find file" in text or
        "search file" in text or
        "find folder" in text or
        "search folder" in text or
        "locate" in text or
        "where is" in text
    ):

        intent_data["intent"] = "SEARCH_FILE"

        entity = text

        keywords = [
            "find file",
            "search file",
            "find folder",
            "search folder",
            "locate",
            "where is"
        ]

        for k in keywords:
            entity = entity.replace(k, "")

        intent_data["entity"] = entity.strip()

        return intent_data

    # SEARCH
    if "search" in text or "find" in text:
        intent_data["intent"] = "SEARCH"
        intent_data["entity"] = text.replace("search", "").replace("find", "").strip()
        return intent_data

    # GREETING
    if "hello" in text or "hi" in text:
        intent_data["intent"] = "GREETING"
        return intent_data

    # FILE
    if "list files" in text:
        intent_data["intent"] = "LIST_FILES"
        return intent_data

    if "create file" in text:
        intent_data["intent"] = "CREATE_FILE"
        intent_data["entity"] = text.replace("create file", "").strip()
        return intent_data

    # EMAIL
    if "send mail" in text or "send email" in text:
        intent_data["intent"] = "SEND_EMAIL"
        intent_data["entity"] = text
        return intent_data

    # TASK
    if "schedule task" in text:
        intent_data["intent"] = "SCHEDULE_TASK"
        intent_data["entity"] = {"time": "18:00"}
        return intent_data

    # WHATSAPP
    if "whatsapp" in text:
        intent_data["intent"] = "SEND_WHATSAPP"
        intent_data["entity"] = {
            "phone": "+919999999999",
            "message": "Hello from Jarvis"
        }
        return intent_data

    return intent_data