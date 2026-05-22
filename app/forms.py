from django import forms


class RegistrationForm(forms.Form):
    username = forms.CharField(max_length=20, label='Логин')
    password = forms.CharField(
        widget=forms.PasswordInput, label='Пароль'
    )
    last_name = forms.CharField(max_length=50, label='ФИО')