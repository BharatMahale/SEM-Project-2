import os
import webbrowser
import subprocess


def open_application(app_name: str):
    try:
        app_name = app_name.lower()

        if "chrome" in app_name:
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

        elif "notepad" in app_name:
            os.system("notepad")

        elif "cmd" in app_name:
            os.system("start cmd")

        elif "youtube" in app_name:
            webbrowser.open("https://www.youtube.com")

        elif "google" in app_name:
            webbrowser.open("https://www.google.com")

        else:
            return f"Application {app_name} not configured"

        return f"Opening {app_name}"

    except Exception as e:
        return str(e)