from django.db import models

class Record(models.Model):
    accountcreation_date = models.DateTimeField(auto_now_add=True)
    customer_fullname = models.CharField(max_length=100)
    address=models.CharField(max_length=400)
    email = models.EmailField(max_length=255, unique=True)
    phone = models.CharField(max_length=20, unique=True)
    date_of_birth=models.DateField(null=True, blank=True)

   # country=models.CharField(max_length=50)
    #pincode=models.CharField(max_length=10)
    

    def __str__(self):
        return self.customer_fullname 

