from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom user model.

    For now we just extend AbstractUser to allow future customization.
    """

    # True when this account was created from a guest checkout and the user has
    # not explicitly registered with a real password yet.
    is_guest = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.username
