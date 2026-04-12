from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)  # add email on top of default fields

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']  # password1/2 = enter + confirm