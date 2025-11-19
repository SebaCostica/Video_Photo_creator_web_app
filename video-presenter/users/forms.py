from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import TextInput

from users.models import UserExtend


class UserExtendForm(UserCreationForm):
    class Meta:
        model = UserExtend
        fields = ['username', 'first_name', 'last_name', 'email', 'phone']
        widgets = {
            'username': TextInput(attrs={'placeholder': 'Introduce-ti numele utilizator', 'class': 'form-control'}),
            'first_name': TextInput(attrs={'placeholder': 'Introduce-ti numele', 'class': 'form-control'}),
            'last_name': TextInput(attrs={'placeholder': 'Inroduce-ti prenumele', 'class': 'form-control'}),
            'email': TextInput(attrs={'placeholder': 'Introduce-ti adresa de email', 'class': 'form-control'}),
            'phone': TextInput(attrs={'placeholder': 'Introduce-ti numarul de telefon', 'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        super(UserExtendForm, self).__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['class'] = 'form-control'

    def clean_email(self):

        email = self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Utilizator cu aceasta adresa de mail exista, va rugam reintroduc-ti adresa "
                                        "de email")
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Nume de utilizator deja existent va rugam alegeti alt nume de utilizator")
        return username

