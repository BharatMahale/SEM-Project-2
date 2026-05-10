class ContextManager:
    def __init__(self):
        self.history = []

    def add(self, user, jarvis):
        self.history.append({
            "user": user,
            "jarvis": jarvis
        })

        if len(self.history) > 10:
            self.history.pop(0)

    def get_context(self):
        return self.history