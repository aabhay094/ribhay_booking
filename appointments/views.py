"""
EDIT GUIDE: Teeno pages (home, developers, success) ka logic yaha hai.
- home()       -> '/'  form dikhata hai aur POST pe save karke success pe bhejta hai
- developers() -> '/developers/' saare Developer objects dikhata hai
- success()    -> '/success/' thank-you page
"""
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AppointmentForm
from .models import Developer


def home(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
        else:
            messages.error(request, 'Form me kuch fields sahi se nahi bhare gaye hain, dobara check karein.')
    else:
        form = AppointmentForm()

    return render(request, 'home.html', {'form': form})


def developers(request):
    devs = Developer.objects.all()
    return render(request, 'developers.html', {'developers': devs})


def success(request):
    return render(request, 'success.html')
