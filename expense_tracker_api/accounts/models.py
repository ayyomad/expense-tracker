from django.db import models
from django.contrib.auth.models import AbstractUser

from .managers import UserManager


class User(AbstractUser):

    email = models.EmailField(
        unique=True
    )

    objects = UserManager()

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True
    )

    bio = models.TextField(
        blank=True
    )

    preferred_currency = models.CharField(
        max_length=10,
        default="INR"
    )

    def __str__(self):
        return f"{self.user.email} Profile"
    
class Category(models.Model):

    INCOME = "income"
    EXPENSE = "expense"

    CATEGORY_TYPES = [
        (INCOME, "Income"),
        (EXPENSE, "Expense"),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="categories"
    )

    name = models.CharField(
        max_length=100
    )

    type = models.CharField(
        max_length=20,
        choices=CATEGORY_TYPES
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
    
class Transaction(models.Model):
    class Meta:

        ordering = ["-date"]

        indexes = [
        models.Index(fields=["owner"]),
        models.Index(fields=["date"]),
        models.Index(fields=["category"]),
    ]   

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    note = models.TextField(
        blank=True
    )

    date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.category.name} - {self.amount}"