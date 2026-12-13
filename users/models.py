from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    photo = models.ImageField(upload_to='users/', null=True)
    BLOODTYPE = {
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    }
    blood_type = models.CharField(choices=BLOODTYPE, verbose_name='Группа крови - на рукаве')
    pin_code = models.CharField(max_length=99, verbose_name='Твой порядковый номер - на рукаве')

    def __str__(self):
        return self.username