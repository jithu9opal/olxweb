from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Prdouct(models.Model):
    Ad_title = models.CharField(max_length=25)
    price = models.IntegerField()
    details = models.TextField()
    imgages = models.ImageField(upload_to='olx_images',null=True,blank=True)
    cat=models.ForeignKey('Category',on_delete=models.CASCADE,null=True,blank=True)
    us = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    
    
    def __str__(self):
        return self.Ad_title

class Category(models.Model):
    ad_Category = models.CharField(max_length=25)
    def __str__(self):
        return self.ad_Category 
    
class Profile(models.Model):
    image=models.ImageField(upload_to='pro_pic')
    phone=models.CharField(max_length=18)
    us=models.OneToOneField(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.us.username
    
    
   