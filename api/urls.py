# Loyiha: DRF Pagination va Rate Limiting (Throttling) Yangiliklar API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NewsArticleViewSet, RegisterView

router = DefaultRouter()
router.register(r"news", NewsArticleViewSet, basename="news")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("", include(router.urls)),
]
