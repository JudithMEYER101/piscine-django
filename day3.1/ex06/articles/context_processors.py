from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _


def menu_login_form(request):
    form = AuthenticationForm()

    form.fields["username"].widget.attrs.update({
        "class": "form-control",
        "placeholder": _("username"),
    })

    form.fields["password"].widget.attrs.update({
        "class": "form-control",
        "placeholder": _("password"),
    })

    return {
        "menu_login_form": form
    }