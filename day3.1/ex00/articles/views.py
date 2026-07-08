from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views.generic import ListView, RedirectView

from .models import Article


class HomeView(RedirectView):
    pattern_name = "articles"


class ArticleListView(ListView):
    model = Article
    template_name = "articles/articles.html"
    context_object_name = "articles"


class CustomLoginView(LoginView):
    template_name = "articles/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("home")