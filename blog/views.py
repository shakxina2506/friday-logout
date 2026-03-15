from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, 'home.html', context={})


@login_required
def about(request):
    return render(request, 'about.html', context={})


@login_required
def contact(request):
    return render(request, 'contact.html', context={})


def register(request):
    form=UserCreationForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
           form.save()
           return redirect('login')
    else:
           form=UserCreationForm()
    context = {'form':form}
    return render(request, 'register.html', context)


@login_required
def profile(request):
    user=request.user
    context={'user':user}
    return render(request, 'profile.html',context)