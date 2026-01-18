from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class customUser(AbstractUser):
    USER_TYPES=[
        ('Student','teacher'),
        ('Teacher','teacher')
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(null=True, choices=USER_TYPES)

    def __str__(self):
        return f"{self.full_name}-{self.user_types}"

class Student(models.Model):
    DEPT_TYPES=[
        ('CSE','cse'),
        ('EEE','eee'),
        ('CIVIL','civil'),
        ('SWE','swe'),
    ]
    name=models.CharField(max_length=100 , null=True)
    dept_type=models.CharField(null=True, choices=DEPT_TYPES)
    date=models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name