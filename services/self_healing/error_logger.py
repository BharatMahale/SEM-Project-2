import datetime


def log_error(error_message: str):
    with open("logs/errors.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {error_message}\n")