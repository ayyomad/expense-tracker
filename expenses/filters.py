import django_filters
from .models import Expense


class ExpenseFilter(django_filters.FilterSet):
    category = django_filters.NumberFilter(field_name="category_id")
    month = django_filters.NumberFilter(field_name="date__month")
    year = django_filters.NumberFilter(field_name="date__year")

    class Meta:
        model = Expense
        fields = ["category", "month", "year"]