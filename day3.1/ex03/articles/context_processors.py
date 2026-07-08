from django.contrib.auth.forms import AuthenticationForm


def menu_login_form(request):
    return {
        "menu_login_form": AuthenticationForm()
    }