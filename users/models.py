from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """ Модель Пользователь """
    username = models.CharField(max_length=50, verbose_name='Name', blank=True, null=True)
    email = models.EmailField(unique=True, max_length=50, verbose_name='Email')

    USERNAME_FIELD = 'email'  # Авторизация по email
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
