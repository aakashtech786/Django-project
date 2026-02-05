from django.shortcuts import render # import render() to send data to HTML page
from services.forms import emp      #Import emp Form  from forms.py file
from .models import Employee        #Import Employee model from models.py file

# Create your views here.
def service(request):
    if request.method == 'POST':  #Check if form is submitted using the POST method
       
        fm = emp(request.POST)    #Store all form-related code structure and data
        if fm.is_valid():         #Check if entered form data is valid
            #Get cleaned data 
            nm = fm.cleaned_data['name']     #Get the input name from cleaned daa
            em = fm.cleaned_data['email']    #Get the input email from cleaned data
            pw = fm.cleaned_data['password'] #Get the input password from cleaned data

          #Creates an object and assigns cleaned form data to model fields
            reg = Employee(
               empname=nm,   #Assign the input name to the empname field
               empemail=em,  #Assign the input email to the empemail field
               emppass=pw    #Assign the input password to the emppass field
 
               )
            #Save data in database
            reg.save()
            
    else:
     fm = emp() # Creates empty form if request is GET(page opened normally)
       

    # send the form object to the HTML template
    return render(request, 'services/detail.html', {'form': fm})
