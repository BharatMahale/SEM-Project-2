import os


def list_files(path="."):
    try:
        files = os.listdir(path)
        return f"Files: {files}"
    except Exception as e:
        return str(e)


def create_file(name):
    try:
        with open(name, "w") as f:
            f.write("")
        return f"File {name} created"
    except Exception as e:
        return str(e)