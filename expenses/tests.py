from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from expenses.models import Expense, Category
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User

User = get_user_model()

class ExpenseListCreateViewTests(APITestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(username="alice", password="testpass123")
        self.user2 = User.objects.create_user(username="bob", password="testpass123")

        self.category1 = Category.objects.create(user=self.user1, name="food")
        self.expense_a = Expense.objects.create(user=self.user1, category=self.category1,amount=100,date="2026-07-01", description="lunch")

    def test_authenticated_user_can_list_own_expenses(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get("/expenses/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["description"], "lunch")
        

    def test_user_cannot_see_other_users_expenses(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.get("/expenses/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 0)

    def test_create_expense_assigns_logged_in_user(self):
        self.client.force_authenticate(user=self.user1)

        payload = { "category_name": "food", "amount": 300, "date": "2026-08-05", "description": "fruits", }

        response = self.client.post("/expenses/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Expense.objects.get(id=response.data["id"]).user,self.user1)

    def test_create_expense_with_new_category_creates_category(self):
        self.client.force_authenticate(user=self.user1)
        payload = { "category_name": "transport", "amount": 199, "date": "2026-08-05", "description": "bus fare", }
        response = self.client.post("/expenses/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Category.objects.filter(user=self.user1, name="transport").exists())

    def test_unauthenticated_get_returns_401(self):
        response = self.client.get("/expenses/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_unauthenticated_post_returns_401(self):
        payload = { "category_name": "food", "amount": 199, "date": "2026-08-05", "description": "lunch", }
        response = self.client.post("/expenses/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_month_without_year_returns_400(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.get("/expenses/?month=7")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_expense_negative_amount_rejected(self):
        self.client.force_authenticate(user=self.user1)
        payload = { "category_name": "food", "amount": -50, "date": "2026-08-05", "description": "breakfast", }
        response = self.client.post("/expenses/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class ExpenseDetailViewTests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="alice", password="testpass123")
        self.user2 = User.objects.create    _user(username="bob", password="testpass123")
        
        self.category1 = Category.objects.create(user=self.user1, name="food")
        self.expense_a = Expense.objects.create(user=self.user1, category=self.category1,amount=100,date="2026-07-01", description="lunch")
        

    def test_user_cannot_access_other_users_expense(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.get(f"/expenses/{self.expense_a.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_cannot_update_other_users_expense(self):
        self.client.force_authenticate(user=self.user2)
        payload = { "category_name": "food", "amount": 999, "date": "2026-08-05", "description": "hacked", }
        response = self.client.put(f"/expenses/{self.expense_a.id}/", payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

        self.expense_a.refresh_from_db()
        self.assertEqual(self.expense_a.amount, 100)
        self.assertEqual(self.expense_a.description, "lunch")

    def test_user_cannot_delete_other_users_expense(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.delete(f"/expenses/{self.expense_a.id}/")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Expense.objects.filter(id=self.expense_a.id).exists())


        

