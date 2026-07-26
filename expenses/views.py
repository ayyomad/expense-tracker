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

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, F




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

  


class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.query_params.get("month")
        year = request.query_params.get("year")
        category = request.query_params.get("category")

        if not month or not year:
            return Response({"error": "month and year are required"}, status=400)

        try: 
            month = int(month)
            year = int(year)
        except ValueError: return Response({"error":"month and year must be integers"},status=400)


        expenses = Expense.objects.filter(user=request.user, date__month=month, date__year=year,)
        if category:
            try:
                category = int(category)
            except ValueError:
                return Response(
                    {"error": "category must be an integer"},status=400,)

            expenses = expenses.filter(category=category)

        total = expenses.aggregate(total=Sum("amount"))

        response = {"month":month,
        "year":year,
        "total_expense":total["total"] or 0,
        }

        if not category:
            category_breakdown = (expenses.values(category_name=F("category__name")).annotate(total=Sum("amount")).order_by("category"))

            response["category_breakdown"] = category_breakdown
        else:
            response["category"] = category

        return Response(response)                


class YearlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        year = request.query_params.get("year")
        category = request.query_params.get("category")

        if not year:
            return Response({"error":"year is a required field"}, status=400)
        try:
            year=int(year)
        except ValueError:
            return Response(
                {"error": "year must be integer"},
                status=400,
            )

        expenses = Expense.objects.filter(user=request.user, date__year=year)
        if category:
            try:
                category = int(category)
            except ValueError:
                return Response(
                    {"error": "category must be an integer"},
                    status=400,
                    )

            expenses = expenses.filter(category=category)

        total = expenses.aggregate(total=Sum("amount"))

        response = {
            "year":year,
            "total_expense": total["total"] or 0,
        }

        if not category:
            category_breakdown = (
                expenses.values(category_name=F("category__name"))
                .annotate(total=Sum("amount"))
                .order_by("category")
            )
            response["category_breakdown"] = category_breakdown
        else:
            response["category"] = category

        return Response(response)
