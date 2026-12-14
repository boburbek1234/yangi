from django.db import models

class Worker(models.Model):
     ism = models.CharField(max_length=100)
     familiya = models.CharField(max_length=100)
     yosh = models.IntegerField()
     telefon = models.CharField(max_length=20)
     lavozim = models.CharField(max_length=100)
     manzil = models.TextField()
     rasm = models.ImageField(upload_to='workers/')

     def __str__(self):
         return self.ism