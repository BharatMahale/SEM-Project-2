import pywhatkit


def send_whatsapp_message(phone, message):
    try:
        pywhatkit.sendwhatmsg_instantly(phone, message, wait_time=10)
        return "WhatsApp message sent"
    except Exception as e:
        return str(e)