import os


def auto_fix(error_message: str) -> str:

    # VERY SAFE FIXES ONLY
    if "No module named" in error_message:
        try:
            module = error_message.split("'")[1]
            os.system(f"pip install {module}")
            return f"Attempted to install missing module: {module}"
        except:
            return "Auto-fix failed"

    return "No safe auto-fix available"