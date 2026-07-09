from django.contrib import admin
from django.urls import path

from account.views import AccountView, AjaxLoginView, AjaxLogoutView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("account", AccountView.as_view(), name="account"),
    path("account/login", AjaxLoginView.as_view(), name="ajax_login"),
    path("account/logout", AjaxLogoutView.as_view(), name="ajax_logout"),
]