from django.db import models
import bcrypt

class User(models.Model):
    id = models.IntegerField(primary_key=True)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=50)
    hashed_password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_password(self, raw_password):
        hashed = bcrypt.hashpw(raw_password.encode(), bcrypt.gensalt())
        self.hashed_password = hashed.decode()

    def check_password(self, raw_password):
        return bcrypt.checkpw(raw_password.encode(), self.hashed_password.encode())
