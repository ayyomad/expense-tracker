from django.contrib.auth import get_user_model
from .models import Profile
from rest_framework import serializers
from .models import (Transaction, Category)

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=6
    )

    class Meta:
        model = User
        fields = [
            "email",
            "username",
            "password",
        ]

    def create(self, validated_data):

        return User.objects.create_user(
            email=validated_data["email"],
            username=validated_data["username"],
            password=validated_data["password"]
        )


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "username",
        ]

class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile

        fields = [
            "avatar",
            "bio",
            "preferred_currency",
        ]
class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category

        fields = [
            "id",
            "name",
            "type",
        ]

class TransactionSerializer(serializers.ModelSerializer):

    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    category_type = serializers.CharField(
        source="category.type",
        read_only=True
    )

    class Meta:
        model = Transaction

        fields = [
            "id",
            "category",
            "category_name",
            "category_type",
            "amount",
            "note",
            "date",
        ]

    def validate_amount(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Amount must be greater than zero."
            )

        return value

    def validate_category(self, category):

        request = self.context["request"]

        if category.owner != request.user:
            raise serializers.ValidationError(
                "Invalid category."
            )

        return category