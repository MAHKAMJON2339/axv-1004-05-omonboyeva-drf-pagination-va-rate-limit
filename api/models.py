# Loyiha: DRF Pagination va Rate Limiting (Throttling) Yangiliklar API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class NewsArticle(models.Model):
    title = models.CharField(max_length=220)
    summary = models.TextField(blank=True)
    category = models.CharField(max_length=60, default="IT")
    views_count = models.PositiveIntegerField(default=0)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="news_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"NewsArticle #{self.pk}"
