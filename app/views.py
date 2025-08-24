from django.shortcuts import render, get_object_or_404, redirect



# Create your views here.

def homePage(request):
    return render(request, "client/homePage.html")

def addFile(request):
    return render(request, 'client/addFile.html')

def homePage(request):
    return render(request, 'client/homePage.html')