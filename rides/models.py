from django.db import models

# Create your models here.
class Driver(models.Model):
    name = models.CharField(max_length=100)
    license_number = models.CharField(max_length=50, unique=True)
    phone_number = models.CharField(max_length=15)
    is_active = models.BooleanField(default=True)
    
    document = models.FileField(upload_to='driver_docs/', null=True, blank=True)


    def __str__(self):
        # This dictates how the object is displayed in the admin panel and shell
        return self.name

class Ride(models.Model):
    # A driver can have many rides (One-to-Many relationship)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE, related_name='rides')
    pickup_location = models.CharField(max_length=255)
    dropoff_location = models.CharField(max_length=255)
    fare = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.driver.name}: {self.pickup_location} -> {self.dropoff_location}"