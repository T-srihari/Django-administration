from django.urls import path
from.views import home,mystudent
urlpatterns = [
    path('home/',home),
    path('mystudent/',mystudent),
    
]