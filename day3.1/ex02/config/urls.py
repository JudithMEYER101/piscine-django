from django.contrib import admin
from django.urls import path

from articles.views import (
    AddFavouriteView,
    ArticleDetailView,
    ArticleListView,
    CustomLoginView,
    CustomLogoutView,
    FavouritesView,
    HomeView,
    PublicationsView,
    PublishView,
    RegisterView,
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
    path("register/", RegisterView.as_view(), name="register"),
    path("publish/", PublishView.as_view(), name="publish"),
    path("articles/<int:pk>/favourite/", AddFavouriteView.as_view(), name="add_favourite"),
]