from django.db import models

class Conversation(models.Model):
    user_input = models.TextField()
    jarvis_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_input} -> {self.jarvis_response}"