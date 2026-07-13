from django.shortcuts import render, redirect, get_object_or_404
from .forms import InputForm
from django.contrib.auth.decorators import login_required
from .models import Expense, Category

from django.contrib.auth import login
from .forms import SignupForm


@login_required
def create_expense(request):

    if request.method == 'POST':
        form = InputForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            category_name = form.cleaned_data["category"].strip().lower()
            category,_= Category.objects.get_or_create(user=request.user, name=category_name)
            expense.category = category
            expense.user = request.user
            expense.save()
            return redirect('list_expense')
    else:
        form = InputForm()
    return render(request, 'create-expense.html',{"form":form})


@login_required
def list_expense(request):
    expenses = Expense.objects.filter(user=request.user)
    return render(request, 'expense-list.html', {'expenses': expenses})


@login_required
def update_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == "POST":
        form = InputForm(request.POST, instance = expense)

        if form.is_valid(): 
            expense = form.save(commit=False)
            category_name = form.cleaned_data["category"].strip().lower()
            category,_ = Category.objects.get_or_create(user=request.user, name=category_name)
            expense.category = category
            expense.user = request.user
            expense.save()

            # form.save()
            return redirect("list_expense")
    else:
        form = InputForm(instance=expense)
    return render(request, "update-list.html",{"form":form})

@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == "POST":
        expense.delete()
        return redirect("list_expense")
    return render(request, "delete-expense.html", {"expense": expense})

    
def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("list_expense")
    else:
        form = SignupForm()
    return render(request, "signup.html", {"form": form})

