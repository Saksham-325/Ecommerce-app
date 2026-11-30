from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class Signup(form.forms)
username = forms.CharField(max_length=150)
email = form.EmailField()
password = forms.CharField(widget=forms.PasswordInput,validators=[validate_password],)
confirm_password = forms.CharField(widget=forms.PasswordInput)

def clean_username()