from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class BookingForm(forms.Form):
    user_name = forms.CharField(max_length=15)
    phone_number = forms.RegexField(regex=r"^[0-9]{10}$")
    user_email = forms.EmailField()
    total_person = forms.IntegerField(min_value=2, max_value=5)
    booking_data = forms.DateField()
