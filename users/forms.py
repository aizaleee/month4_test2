from django.contrib.auth.models import User
from django import forms



class RegisterForm(forms.Form):
    password = forms.CharField(widget=forms.PasswordInput, min_length=3, required=True)
    password_repeat = forms.CharField(widget=forms.PasswordInput, min_length=3, required=True)
    class Meta:
        model = User
        fields = ["username", "email", "password", 'password_repeat']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_repeat = cleaned_data.get("password_confirm")

        if password and password_repeat and password != password_repeat:
            raise forms.ValidationError("Passwords do not match")


class LoginForm(forms.Form):
    username = forms.CharField(max_length=255, required=True)
    password = forms.CharField(max_length=255, min_length=3, required=True)
