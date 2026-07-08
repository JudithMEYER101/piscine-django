from django.conf.urls.i18n import i18n_patterns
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
]

urlpatterns += i18n_patterns(
    path("", HomeView.as_view(), name="home"),
    path("articles/", ArticleListView.as_view(), name="articles"),
    path("articles/<int:pk>/", ArticleDetailView.as_view(), name="article_detail"),
    path("articles/<int:pk>/favourite/", AddFavouriteView.as_view(), name="add_favourite"),
    path("publications/", PublicationsView.as_view(), name="publications"),
    path("favourites/", FavouritesView.as_view(), name="favourites"),
    path("publish/", PublishView.as_view(), name="publish"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
)