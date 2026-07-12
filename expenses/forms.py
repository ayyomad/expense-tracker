from django import forms
from .models import Expense,Category
from django.core.exceptions import ValidationError
from datetime import date


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class InputForm(forms.ModelForm):
    def clean_date(self):
        value = self.cleaned_data["date"]

        if value > date.today():
            raise ValidationError("Future dates are not allowed.")

        return value
    category = forms.CharField(max_length=50)


    class Meta:
        model = Expense
        fields = ['amount', 'date', 'description']

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username","email"]

