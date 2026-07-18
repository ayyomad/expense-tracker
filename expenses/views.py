from django.shortcuts import render, redirect
from .models import Expense
from .serializers import ExpenseSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import ExpenseFilter
from rest_framework.exceptions import ValidationError

class ExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = ExpenseFilter
    search_fields = ["description"]
    ordering_fields = ["amount", "date", "created_at"]

    def get_queryset(self):
        queryset = Expense.objects.filter(user=self.request.user)

        month = self.request.query_params.get("month")
        year = self.request.query_params.get("year")
        if (month and not year) or (year and not month):
            raise ValidationError(
                "Both 'month' and 'year' must be provided together."
            )

        return queryset
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)
    
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

  

