from django.contrib import admin
from django.urls import path

from articles.views import (
    ArticleDetailView,
    ArticleListView,
    CustomLoginView,
    CustomLogoutView,
    FavouritesView,
    HomeView,
    PublicationsView,
)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="home"),
    path("articles/", ArticleListView.as_view(), name="articles"),
    path("articles/<int:pk>/", ArticleDetailView.as_view(), name="article_detail"),
    path("publications/", PublicationsView.as_view(), name="publications"),
    path("favourites/", FavouritesView.as_view(), name="favourites"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
]