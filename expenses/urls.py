from django.urls import path
from .import views

urlpatterns = [
    path('create/',views.create_expense, name='create_expense'),
    path('',views.list_expense, name='list_expense'),
    path('<int:pk>/delete/',views.delete_expense, name='delete_expense'),
    path('<int:pk>/update/',views.update_expense, name='update_expense'),
    path("signup/", views.signup, name="signup"),


]