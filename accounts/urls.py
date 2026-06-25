from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import (
    RegisterView,
    CurrentUserView,
    ProfileView,
    CategoryListCreateView,
    TransactionListCreateView,
)

urlpatterns = [
    path("register/",RegisterView.as_view(), name="register"),

    path("me/", CurrentUserView.as_view(), name="current-user"),

    path("profile/",ProfileView.as_view(), name="profile"),

    path("categories/",CategoryListCreateView.as_view(), name="categories"),

    path("transactions/", TransactionListCreateView.as_view(), name="transactions"),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )