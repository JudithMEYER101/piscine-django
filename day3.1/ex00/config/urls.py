from django.contrib import admin
from django.urls import path

from articles.views import ArticleListView, CustomLoginView, HomeView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="home"),
    path("articles/", ArticleListView.as_view(), name="articles"),
    path("login/", CustomLoginView.as_view(), name="login"),
]