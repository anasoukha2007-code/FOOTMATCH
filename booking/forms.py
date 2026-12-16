from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class PlayerSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Adresse e-mail")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {"username": "Nom d'utilisateur"}

class SearchForm(forms.Form):
    city = forms.CharField(required=False, label="Ville", max_length=100)
