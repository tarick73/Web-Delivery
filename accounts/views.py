from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import ClientSignUpForm


def register(request):
    if request.method == 'POST':
        form = ClientSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = ClientSignUpForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    profile = getattr(request.user, 'profile', None)
    if profile and profile.role == 'worker':
        return redirect('staff_parcels_list')
    else:
        return redirect('client_parcels_list')
