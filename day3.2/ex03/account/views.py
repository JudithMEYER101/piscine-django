from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.http import JsonResponse
from django.views.generic import TemplateView, View


class AccountView(TemplateView):
    template_name = "account/account.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = AuthenticationForm()
        return context


class AjaxLoginView(View):
    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return JsonResponse({
                "success": True,
                "username": user.username,
            })

        return JsonResponse({
            "success": False,
            "errors": form.errors,
        })


class AjaxLogoutView(View):
    def post(self, request):
        logout(request)

        return JsonResponse({
            "success": True,
        })