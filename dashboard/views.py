from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
# Create your views here.
@login_required
def inicio(request):
    return render(request, "dashboard/inicio.html")