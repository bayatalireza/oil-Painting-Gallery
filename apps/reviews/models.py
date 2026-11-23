from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.accounts.models import User


class Review(models.Model):
    artwork = models.ForeignKey(
        "artworks.Artwork", on_delete=models.CASCADE, related_name="reviews"
    )
    user = models.ForeignKey("accounts.User", on_delete=models.CASCADE)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    is_approved = models.BooleanField(default=False)  # نیاز به تایید مدیر قبل از نمایش
    created_at = models.DateTimeField(auto_now_add=True)


class Meta:
    unique_together = ("artwork", "user")
