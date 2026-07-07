from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from .models import User, Category


class RegistrationTests(APITestCase):

    def test_user_registration(self):

        data = {
            "email": "test@test.com",
            "username": "testuser",
            "password": "password123"
        }

        response = self.client.post(
            reverse("register"),
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            User.objects.count(),
            1
        )

class ProfileSignalTests(APITestCase):

    def test_profile_created(self):

        user = User.objects.create_user(
            email="a@test.com",
            username="abc",
            password="123456"
        )

        self.assertTrue(
            hasattr(user, "profile")
        )


class CategoryTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="user@test.com",
            username="user",
            password="123456"
        )

        self.client.force_authenticate(
            user=self.user
        )

    def test_create_category(self):

        data = {
            "name": "Food",
            "type": "expense"
        }

        response = self.client.post(
            "/api/auth/categories/",
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

class TransactionTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="user@test.com",
            username="user",
            password="123456"
        )

        self.category = Category.objects.create(
            owner=self.user,
            name="Food",
            type="expense"
        )

        self.client.force_authenticate(
            user=self.user
        )

    def test_transaction_creation(self):

        data = {
            "category": self.category.id,
            "amount": 500,
            "note": "Lunch",
            "date": "2026-06-01"
        }

        response = self.client.post(
            "/api/auth/transactions/",
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )