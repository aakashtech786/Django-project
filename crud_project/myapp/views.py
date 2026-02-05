from django.shortcuts import render
from myapp.models import User
from myapp.forms import Std

# Create your views here.
def add_show(request):
    if request.method == 'POST':

        fm = Std(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            em = fm.cleaned_data['email']
            pw = fm.cleaned_data['password']
        
        reg = User(studentname=nm,studentemail=em,studentpassword=pw)
    
        reg.save()
        
        stud = User.objects.all()
        fm = Std()

    else:
         fm = Std()
         stud = User.objects.all()
      

    return render(request, 'myapp/addandshow.html',{'form': fm,'stu':stud})