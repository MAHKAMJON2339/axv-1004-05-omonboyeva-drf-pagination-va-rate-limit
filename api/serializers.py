# Loyiha: DRF Pagination va Rate Limiting (Throttling) Yangiliklar API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import NewsArticle

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )

class NewsArticleSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source="owner.username", read_only=True)

    class Meta:
        model = NewsArticle
        fields = "__all__"
        read_only_fields = ["id", "owner", "created_at", "updated_at"]
