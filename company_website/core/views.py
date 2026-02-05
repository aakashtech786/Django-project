from django.shortcuts import render

# Create your views here.
def contact(request):
    return render(request,'core/contact.html')

def home(request):
    return render(request,'core/home.html')