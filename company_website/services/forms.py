
#import forms module from django
from django import forms

#creates a form class named 'emp'
class emp(forms.Form):
    #creates html input with type='text'
    name = forms.CharField(error_messages={'required':'Enter name!'})
    email = forms.EmailField(error_messages={'required':'Enter Email!'})
    password = forms.CharField(widget=forms.PasswordInput,error_messages={'required':'Enter password!'})




