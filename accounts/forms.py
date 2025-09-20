from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Record

from django import forms

from django.contrib.auth.forms import AuthenticationForm
from django.forms.widgets import PasswordInput, TextInput
# Register/Create a user

class CreateUserForm(UserCreationForm):

    class Meta:
         model=User
         fields=['username', 'password1', 'password2']

         
 # login a User
class LoginForm(AuthenticationForm):
     
     username = forms.CharField(widget=TextInput())
     password = forms.CharField(widget=PasswordInput())


# Creating a record
class CreateRecordForm(forms.ModelForm):
     class Meta:

          model = Record
          fields= ['customer_fullname', 'address', 'email', 'phone', 'date_of_birth']

          # Adding widgets to customize field rendering
          widgets = {
            'date_of_birth': forms.DateInput(
                attrs={
                    'type': 'date',          # Enables calendar picker
                    'class': 'form-control', # Bootstrap styling (optional)
                    'placeholder': 'Select date of birth'
                 }
               ),
          }


# Updating a record

class UpdateRecordForm(forms.ModelForm):

     class Meta:

          model=Record
          fields=['customer_fullname', 'address', 'email', 'phone', 'date_of_birth',]

          widgets = {
            'date_of_birth': forms.DateInput(
                attrs={
                    'type': 'date',          # Calendar picker will Enables 
                    'class': 'form-control', # Bootstrap styling
                    'placeholder': 'Select date of birth'
                 }
               ),
          }

     



         