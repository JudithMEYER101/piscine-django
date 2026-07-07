from django import forms
from django.contrib.auth import authenticate, get_user_model
from .models import Tip

User = get_user_model()


class RegisterForm(forms.Form):
    username = forms.CharField(
        label="Username",
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={"required": "required"}),
        error_messages={"required": "Username is required."},
    )
    password = forms.CharField(
        label="Password",
        required=True,
        widget=forms.PasswordInput(attrs={"required": "required"}),
        error_messages={"required": "Password is required."},
    )
    password_confirm = forms.CharField(
        label="Password confirmation",
        required=True,
        widget=forms.PasswordInput(attrs={"required": "required"}),
        error_messages={"required": "Password confirmation is required."},
    )

    def clean_username(self):
        username = self.cleaned_data["username"]

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("This username is already used.")

        return username

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            self.add_error("password_confirm", "Passwords are different.")

        return cleaned_data

class LoginForm(forms.Form):
    username = forms.CharField(
        label="Username",
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={"required": "required"}),
        error_messages={"required": "Username is required."},
    )
    password = forms.CharField(
        label="Password",
        required=True,
        widget=forms.PasswordInput(attrs={"required": "required"}),
        error_messages={"required": "Password is required."},
    )

    def clean(self):
        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        self.user = None

        if username and password:
            self.user = authenticate(username=username, password=password)

            if self.user is None:
                raise forms.ValidationError("Invalid username or password.")

        return cleaned_data

class TipForm(forms.ModelForm):
    class Meta:
        model = Tip
        fields = ["content"]
        labels = {
            "content": "Your tip",
        }