from django.urls import path
from .views import views,ExpenseDetailView, ExpenseListCreateView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('create/',views.create_expense, name='create_expense'),
    path('',ExpenseListCreateView.as_view(), name='list_expense'),
    path('<int:pk>/delete/',views.delete_expense, name='delete_expense'),
    path('<int:pk>/update/',views.update_expense, name='update_expense'),
    path("signup/", views.signup, name="signup"),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),


]