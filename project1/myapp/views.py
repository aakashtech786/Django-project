from django.shortcuts import render

# Create your views here.
def akp(request):
    return render(request,'myapp/django.html',{'nm':'ABikash'})