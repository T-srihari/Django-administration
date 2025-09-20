from django.http import HttpResponse
from django.shortcuts import render
from .models import mystudent


# Create your views here.
def home(request):
    return render(request, 'home.html')
def mystudent(request):
    mystudent.objects.create(first_name='sai',age='22',address='bangalore',email='sai@gmail.com', last_name='kumar'),
    return HttpResponse("createmydata.html")
    
