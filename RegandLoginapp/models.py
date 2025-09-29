from django.db import models
class Srireg(models.Model):
    fname=models.CharField(max_length=10)
    lname=models.CharField(max_length=10)
    uname=models.CharField(max_length=10,primary_key=True)
    password=models.CharField(max_length=10)

    def __str__(self):
        return self.uname
    
