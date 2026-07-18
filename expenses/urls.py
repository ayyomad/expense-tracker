from django.urls import path
from .views import ExpenseDetailView, ExpenseListCreateView
from .import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("expenses/", ExpenseListCreateView.as_view(), name="list_expense"),
    path("expenses/<int:pk>/", ExpenseDetailView.as_view(), name="expense_detail"),
]