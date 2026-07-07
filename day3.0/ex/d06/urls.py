from django.contrib import admin
from django.urls import path

from tips.views import (
    home,
    login_view,
    logout_view,
    register_view,
    upvote_tip,
    downvote_tip,
    delete_tip,
)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("tip/<int:tip_id>/upvote/", upvote_tip, name="upvote_tip"),
    path("tip/<int:tip_id>/downvote/", downvote_tip, name="downvote_tip"),
    path("tip/<int:tip_id>/delete/", delete_tip, name="delete_tip"),
]