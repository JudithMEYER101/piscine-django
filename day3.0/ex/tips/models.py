from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    @property
    def reputation(self):
        tips = self.tips.all()
        upvotes = sum(tip.upvotes.count() for tip in tips)
        downvotes = sum(tip.downvotes.count() for tip in tips)
        return upvotes * 5 - downvotes * 2

    def can_downvote_tip(self):
        return self.reputation >= 15 or self.has_perm("tips.can_downvote")


    def can_delete_tip(self):
        return self.reputation >= 30 or self.has_perm("tips.delete_tip")


class Tip(models.Model):
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tips",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    upvotes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="upvoted_tips",
        blank=True,
    )
    downvotes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="downvoted_tips",
        blank=True,
    )

    class Meta:
        permissions = [
            ("can_downvote", "Can downvote tips"),
        ]

    def __str__(self):
        return self.content[:50]

    def upvote_count(self):
        return self.upvotes.count()

    def downvote_count(self):
        return self.downvotes.count()