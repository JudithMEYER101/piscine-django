from django.contrib.auth.forms import AuthenticationForm


def menu_login_form(request):
    form = AuthenticationForm()
    form.fields["username"].widget.attrs.update({
        "class": "form-control",
        "placeholder": "username",
    })
    form.fields["password"].widget.attrs.update({
        "class": "form-control",
        "placeholder": "password",
    })

    return {
        "menu_login_form": form
    }