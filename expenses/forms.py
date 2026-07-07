from django import forms
from .models import Expense,Category
from django.core.exceptions import ValidationError
from datetime import date


class InputForm(forms.ModelForm):
    def clean_date(self):
        value = self.cleaned_data["date"]

        if value > date.today():
            raise ValidationError("Future dates are not allowed.")

        return value
    class Meta:
        model = Expense
        fields = ['category', 'amount', 'date', 'description']
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user:
            self.fields["category"].queryset = Category.objects.filter(
                user=user
            )
