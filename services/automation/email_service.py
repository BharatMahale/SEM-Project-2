import smtplib
from email.mime.text import MIMEText


def send_email(to_email, subject, message):
    try:
        sender_email = "your_email@gmail.com"
        sender_password = "your_app_password"  # Use App Password (important)

        msg = MIMEText(message)
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = to_email

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()

        return f"Email sent to {to_email}"

    except Exception as e:
        return str(e)
    
