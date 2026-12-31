from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user=models.OneToOneField(
        User,on_delete=models.CASCADE
    )

    phone=models.CharField(max_length=15)
    address=models.TextField(blank=True)
    city=models.CharField(max_length=100)
    pincode=models.CharField(max_length=10)
    created_at=models.DateTimeField(auto_now_add=True)                                              

    def __str__(self):
       return self.user.username


