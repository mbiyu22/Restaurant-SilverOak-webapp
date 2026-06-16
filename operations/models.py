from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class silverMenu(models.Model):
    menuItem=models.CharField(max_length=255)
    price=models.PositiveIntegerField()
    description=models.CharField(max_length=1000 ,default='')
    image=models.ImageField(null=True,blank=True,upload_to="images/")
    def __str__(self):
        return f"{self.menuItem} - {self.description}"

class reservationForm(models.Model):
    firstName=models.CharField(max_length=200)
    lastName=models.CharField(max_length=200)
    phoneNumber=PhoneNumberField()
    guestNumber=models.PositiveIntegerField()
    comment=models.TextField()
    reservationDate=models.DateField()
    reservationTime=models.TimeField()
    def __str__(self):
        return f"{self.firstName}-{self.lastName}-{self.phoneNumber}-{self.comment}"