from django.db import models

# Create your models here.
class mystudent(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100 , null=True )
    age = models.IntegerField()
    address = models.CharField(max_length=100)
    email = models.EmailField (max_length=100, null=True )
    pincode = models.IntegerField(default=12345)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"