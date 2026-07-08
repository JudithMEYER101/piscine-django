from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Article, UserFavouriteArticle


class AccessRestrictionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

        self.article = Article.objects.create(
            title="Test Article",
            author=self.user,
            synopsis="A test synopsis",
            content="A test content",
        )

    def test_favourites_view_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse("favourites"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        print("anonymous user cannot access favourites view: passed")

    def test_publications_view_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse("publications"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        print("anonymous user cannot access publications view: passed")

    def test_publish_view_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse("publish"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        print("anonymous user cannot access publish view: passed")

    def test_favourites_view_is_accessible_to_logged_in_users(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("favourites"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "articles/favourites.html")

        print("logged user can access favourites view: passed")

    def test_publications_view_is_accessible_to_logged_in_users(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("publications"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "articles/publications.html")

        print("logged user can access publications view: passed")

    def test_publish_view_is_accessible_to_logged_in_users(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("publish"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "articles/publish.html")

        print("logged user can access publish view: passed")


class RegisterRestrictionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

    def test_logged_in_user_cannot_access_register_form(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(reverse("register"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("home"))

        print("logged user cannot access register form: passed")


class FavouriteDuplicateTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

        self.article = Article.objects.create(
            title="Test Article",
            author=self.user,
            synopsis="A test synopsis",
            content="A test content",
        )

    def test_logged_in_user_cannot_add_same_article_twice_to_favourites(self):
        self.client.login(username="testuser", password="testpass123")

        self.client.post(reverse("add_favourite", kwargs={"pk": self.article.pk}))
        self.client.post(reverse("add_favourite", kwargs={"pk": self.article.pk}))

        favourites_count = UserFavouriteArticle.objects.filter(
            user=self.user,
            article=self.article,
        ).count()

        self.assertEqual(favourites_count, 1)

        print("logged user cannot add same article twice to favourites: passed")