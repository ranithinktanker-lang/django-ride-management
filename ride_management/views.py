from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    # return HttpResponse("Welcome to the Ride Management System!" + "<br>" + '<a href="https://www.w3schools.com/django">Django</a>')
    params = {'name': 'John Doe',"page_title": "Home Page"}
    return render(request, 'index.html', params)

def about(request):
    return HttpResponse("This is the about page of the Ride Management System." + "<br>" + '<a href="/"><button>index</button></a>')
    # return render(request, 'about.html')