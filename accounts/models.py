from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    is_student = models.BooleanField(default=False)
    is_staff_user = models.BooleanField(default=False)

    def __str__(self):
        return self.username
