from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from users.models import CustomUser
from captcha.fields import CaptchaField

BLOODTYPE = (
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    )

class CustomRegisterForm(UserCreationForm):
    photo = forms.ImageField(required=True)
    blood_type = forms.ChoiceField(choices=BLOODTYPE, required=True)
    pin_code = forms.CharField(required=True)
    captcha = CaptchaField()

    class Meta:
        model = CustomUser
        fields = (
            'photo',
            'username',
            'password1',
            'password2',
            'first_name',
            'last_name',
            'email',
            'blood_type',
            'pin_code'
        )

    def save(self, commit=True):
        user = super(CustomRegisterForm, self).save(commit=False)
        if commit:
            user.save()
        return user 

class CustomLoginForm(AuthenticationForm):
    captcha = CaptchaField()