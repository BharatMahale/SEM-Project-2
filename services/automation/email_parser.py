def parse_email_command(text: str) -> dict:
    text = text.lower()

    # VERY BASIC VERSION (we upgrade later with AI)
    if "john" in text:
        to_email = "john@gmail.com"
    else:
        to_email = "example@gmail.com"

    subject = "Regarding your request"
    message = text.replace("send mail", "").strip()

    return {
        "to": to_email,
        "subject": subject,
        "message": message
    }