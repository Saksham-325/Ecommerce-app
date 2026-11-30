from django import forms

class Signup(form.forms)
username = forms.CharField(max_length=150)
email = form.EmailField()
password = forms.CharField(widget=forms.PasswordInput,validators=[validate_password],)
confirm_password = forms.CharField(widget=forms.PasswordInput)
