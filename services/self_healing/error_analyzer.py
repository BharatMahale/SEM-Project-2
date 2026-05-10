def analyze_error(error_message: str) -> str:

    if "No module named" in error_message:
        return "Missing dependency. Try installing using pip."

    elif "Permission denied" in error_message:
        return "Permission issue. Try running with admin rights."

    elif "not found" in error_message:
        return "File or application not found. Check path."

    else:
        return "Unknown error. Please check logs or debug manually."