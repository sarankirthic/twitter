from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from user.forms import UserRegistrationForm, ProfileUpdateForm


# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Account created for {user.username}')
            return redirect('login')
        else:
            form = UserRegistrationForm()
    else:
        form = UserRegistrationForm()
        return render(request, 'users/register.html', {"form": form})


@login_required
def profile(request):
    if request.method == 'POST':
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if p_form.is_valid():
            p_form.save()
            messages.success(request, f'Profile updated!')
            return redirect('profile')

        else:
            p_form = ProfileUpdateForm(instance=request.user.profile)
        return render(request, 'users/profile.html', {'p_form': p_form})
