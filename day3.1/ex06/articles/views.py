from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, RedirectView
from django.shortcuts import redirect

from .forms import ArticleCreateForm, FavouriteCreateForm, RegisterForm
from .models import Article, UserFavouriteArticle

class HomeView(RedirectView):
    pattern_name = "articles"


class ArticleListView(ListView):
    model = Article
    template_name = "articles/articles.html"
    context_object_name = "articles"

    def get_queryset(self):
        return Article.objects.all().order_by("-created")


class ArticleDetailView(DetailView):
    model = Article
    template_name = "articles/detail.html"
    context_object_name = "article"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["already_favourite"] = False

        if self.request.user.is_authenticated:
            context["already_favourite"] = UserFavouriteArticle.objects.filter(
                user=self.request.user,
                article=self.object
            ).exists()

        return context


class PublicationsView(LoginRequiredMixin, ListView):
    model = Article
    template_name = "articles/publications.html"
    context_object_name = "articles"

    def get_queryset(self):
        return Article.objects.filter(author=self.request.user)


class FavouritesView(LoginRequiredMixin, ListView):
    model = UserFavouriteArticle
    template_name = "articles/favourites.html"
    context_object_name = "favourites"

    def get_queryset(self):
        return UserFavouriteArticle.objects.filter(user=self.request.user)


class CustomLoginView(LoginView):
    template_name = "articles/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("home")


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("home")

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "articles/register.html"
    success_url = reverse_lazy("home")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return RedirectView.as_view(pattern_name="home")(request, *args, **kwargs)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class PublishView(LoginRequiredMixin, CreateView):
    model = Article
    form_class = ArticleCreateForm
    template_name = "articles/publish.html"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("article_detail", kwargs={"pk": self.object.pk})


class AddFavouriteView(LoginRequiredMixin, CreateView):
    model = UserFavouriteArticle
    form_class = FavouriteCreateForm
    template_name = "articles/add_favourite.html"

    def form_valid(self, form):
        if UserFavouriteArticle.objects.filter(
            user=self.request.user,
            article_id=self.kwargs["pk"]
        ).exists():
            return redirect(
                "article_detail",
                pk=self.kwargs["pk"]
            )

        form.instance.user = self.request.user
        form.instance.article_id = self.kwargs["pk"]

        return super().form_valid(form)

    def get_success_url(self):
        return reverse("article_detail", kwargs={"pk": self.kwargs["pk"]})