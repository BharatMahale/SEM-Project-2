import random

def generate_response(result: dict) -> str:
    base = result.get("message", "Something went wrong.")

    prefixes = [
        "",
        "Alright, ",
        "Got it, ",
        "Sure, ",
        "Okay, ",
    ]

    suffixes = [
        "",
        " Sir.",
        ".",
    ]

    return random.choice(prefixes) + base + random.choice(suffixes)