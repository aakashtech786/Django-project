from django import forms

class Std(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'Enter your name'}))
    email = forms.EmailField(max_length=100,widget=forms.EmailInput(attrs={'class':'form-control','placeholder': 'Enter your Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder': 'Enter your Password'}))