from django.contrib.auth import get_user_model
from .models import Profile

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import (Category, Transaction)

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

        return Transaction.objects.filter(
            owner=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            owner=self.request.user
        )