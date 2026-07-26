from django.urls import path
from .views import ExpenseDetailView, ExpenseListCreateView, RegisterView, MonthlyReportView, YearlyReportView
from .import views
from django.contrib.auth import views as auth_views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # path("signup/", views.signup, name="signup"),
    path("api/register/", RegisterView.as_view(), name="register"),
    # path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    # path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("expenses/", ExpenseListCreateView.as_view(), name="list_expense"),
    path("expenses/<int:pk>/", ExpenseDetailView.as_view(), name="expense_detail"),
    path("api/login/", TokenObtainPairView.as_view(), name="login"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("reports/monthly/", MonthlyReportView.as_view(), name="monthly-report"),
    path("reports/yearly/", YearlyReportView.as_view(), name="yearly-report"),
]