from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class SignupForm(UserCreationForm):
    user_type = forms.ChoiceField(choices=(
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
    ))
    profile_pic = forms.ImageField()
    address_line1 = forms.CharField()
    city = forms.CharField()
    state = forms.CharField()
    pincode = forms.CharField()

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2',
                  'user_type', 'profile_pic', 'address_line1', 'city', 'state', 'pincode']
