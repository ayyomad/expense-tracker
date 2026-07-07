from django.shortcuts import render, redirect
from .forms import InputForm
from django.contrib.auth.decorators import login_required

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
        form = InputForm()
    return render(request, 'create-expense.html',{"form":form})