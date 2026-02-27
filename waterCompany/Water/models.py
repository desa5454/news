from django.db import models

# Create your models here.

class Catagory(models.Model):
    name=models.CharField(max_length=200)

    def __str__(self):
       return self.name




class water(models.Model):
    brand=models.CharField(max_length=100)
    image=models.URLField(null=True,
        blank=True)
    image2=models.ImageField(null=True , 
        blank=True)

    def __str__(self):
        return self.brand

class news(models.Model):
    title=models.CharField(max_length=500)
    summary=models.TextField(null=True)
    detail=models.TextField(null=True)
    published_date = models.DateTimeField(auto_now_add=True)  # Timestamp when news is published
    modified_date = models.DateTimeField(auto_now=True) 
    status = models.CharField(null=True,
        max_length=10, 
        choices=[('draft', 'Draft'), ('published', 'Published'), ('archived', 'Archived')],
        default='draft'
    
    ) 
    list=models.ForeignKey(Catagory, on_delete=models.SET_NULL,null=True)
    def __str__(self):
        return self.title
    
