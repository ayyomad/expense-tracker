from django.contrib.auth import get_user_model
from .models import Profile
from django.db.models import Sum, Count
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import (Category, Transaction)
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from .permissions import IsOwner
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    ProfileSerializer,
    CategorySerializer,
    TransactionSerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import TransactionFilter
User = get_user_model()


class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer


class CurrentUserView(generics.RetrieveAPIView):

    serializer_class = UserSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    
class ProfileView(generics.RetrieveUpdateAPIView):

    serializer_class = ProfileSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user.profile

class CategoryListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = CategorySerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Category.objects.filter(
            owner=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            owner=self.request.user
        )
    
class TransactionListCreateView(
    generics.ListCreateAPIView
):
    serializer_class = TransactionSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = TransactionFilter


    search_fields = [
        "note",
    ]

    ordering_fields = [
        "amount",
        "date",
        "created_at",
    ]

    ordering = [
        "-date"
    ]

    def get_queryset(self):

        return (
            Transaction.objects
            .filter(owner=self.request.user)
            .select_related(
            "category",
            "owner"
            )
    )

    def perform_create(self, serializer):

        serializer.save(
            owner=self.request.user
        )
    
class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        income = Transaction.objects.filter(
            owner=request.user,
            category__type="income"
        ).aggregate(
            total=Sum("amount")
        )

        expense = Transaction.objects.filter(
            owner=request.user,
            category__type="expense"
        ).aggregate(
            total=Sum("amount")
        )

        transaction_count = Transaction.objects.filter(
            owner=request.user
        ).aggregate(
            count=Count("id")
        )

        total_income = income["total"] or 0
        total_expense = expense["total"] or 0

        return Response({
            "total_income": total_income,
            "total_expense": total_expense,
            "balance": total_income - total_expense,
            "transaction_count": transaction_count["count"]
        })
    
class CategoryReportView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        data = (
            Transaction.objects
            .filter(owner=request.user)
            .values(
                "category__name",
                "category__type"
            )
            .annotate(
                total_amount=Sum("amount")
            )
            .order_by("-total_amount")
        )

        return Response(data)

class MonthlyReportView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        data = (
            Transaction.objects
            .filter(owner=request.user)
            .annotate(
                month=TruncMonth("date")
            )
            .values("month")
            .annotate(
                total_amount=Sum("amount")
            )
            .order_by("month")
        )

        return Response(data)
    
class TransactionDetailView(
    generics.RetrieveUpdateDestroyAPIView
):

    serializer_class = TransactionSerializer

    permission_classes = [
        IsAuthenticated,
        IsOwner
    ]

    def get_queryset(self):

        return (
            Transaction.objects
            .filter(owner=self.request.user)
            .select_related(
                "category",
                "owner"
            )
        )