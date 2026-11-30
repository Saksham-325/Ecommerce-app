from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class Signup(form.forms)
username = forms.CharField(max_length=150)
email = form.EmailField()
password = forms.CharField(widget=forms.PasswordInput,validators=[validate_password],)
confirm_password = forms.CharField(widget=forms.PasswordInput)

def clean_username(self):
    username = self.cleaned_data['username']
    if User.objects.filter(username=username).exists():
        raise forms.ValidationError('That username is already taken ')
    return username

def clean (self)
cleaned_data = super().clean()
if cleaned_data.get("password") != cleaned_data.get("confirm_password"):
    raise forms.ValidationError('Password Doesnot match.')
return cleaned_data