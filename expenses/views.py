from django.shortcuts import render, redirect, get_object_or_404
from .forms import InputForm
from django.contrib.auth.decorators import login_required
from .models import Expense

@login_required
def create_expense(request):

    if request.method == 'POST':
        form = InputForm(request.POST, user=request.user)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = InputForm(user=request.user)
    return render(request, 'create-expense.html',{"form":form})


@login_required
def list_expense(request):
    expenses = Expense.objects.filter(user=request.user)
    return render(request, 'expense-list.html', {'expenses': expenses})


@login_required
def update_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == "POST":
        form = InputForm(request.POST, instance = expense, user=request.user)

        if form.is_valid(): 
            form.save()
            return redirect("expense_list")
    else:
        form = InputForm(instance=expense, user=request.user)
    return render(request, "update-list.html",{"form":form})

@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == "POST":
        expense.delete()
        return redirect("expense_list")
    return render(request, "delete-expense.html", {"expense": expense})

            


    

