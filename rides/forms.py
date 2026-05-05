from django import forms
from .models import Ride
from .models import Driver

class RideForm(forms.ModelForm):
    class Meta:
        model = Ride
        # Hum specify kar rahe hain ki form mein kaun-kaun se fields dikhane hain
        fields = ['driver', 'pickup_location', 'dropoff_location', 'fare']

class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = ['name', 'license_number', 'phone_number', 'document']
