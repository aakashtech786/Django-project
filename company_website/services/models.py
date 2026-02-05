from django.db import models

# Create your model class here.
class Employee(models.Model):
    
    
    empname=models.CharField(max_length=70)    #Attribute/field/column-2
    empemail=models.EmailField(max_length=70)  #Attribute/field/column-3
    emppass=models.CharField(max_length=70)    #Attribute/field/column-4
    
    
   
     

    
     
        
          
           

