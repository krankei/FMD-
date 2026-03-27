from django.shortcuts import render
from .models import Profile

def discover(request):
    users = Profile.objects.all()
    return render(request, 'discover.html', {'users': users})