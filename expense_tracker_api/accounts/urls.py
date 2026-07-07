from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import (
    RegisterView,
    CurrentUserView,
    ProfileView,
    CategoryListCreateView,
    TransactionListCreateView,
    DashboardView,
    CategoryReportView,
    MonthlyReportView,
    TransactionDetailView
)
from rest_framework_simplejwt.views import (TokenObtainPairView, TokenRefreshView)

urlpatterns = [
    path("register/",RegisterView.as_view(), name="register"),

    path("me/", CurrentUserView.as_view(), name="current-user"),

    path("login/", TokenObtainPairView.as_view(), name="login"),

    path("profile/",ProfileView.as_view(), name="profile"),

    path("categories/",CategoryListCreateView.as_view(), name="categories"),

    path("transactions/", TransactionListCreateView.as_view(), name="transactions"),

    path("dashboard/", DashboardView.as_view(), name="dashboard"),

    path("reports/categories/", CategoryReportView.as_view(),),

    path("reports/monthly/", MonthlyReportView.as_view(),),

    path("transactions/<int:pk>/",TransactionDetailView.as_view(),),

]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )