from django.db import models
from django.core.validators import MinLengthValidator,MaxLengthValidator

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50,validators=[MinLengthValidator(5),MaxLengthValidator(20)])
    age=models.IntegerField()
    image=models.ImageField(upload_to='images',null=True)
    email=models.EmailField(unique=True)
    message=models.TextField()
    is_delete = models.BooleanField(default=False,blank=True)
    delete_time = models.DateTimeField(null=True,blank=True)
    def __str__(self):
        return self.name
    