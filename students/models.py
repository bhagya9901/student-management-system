from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=100)
    roll_no=models.IntegerField(unique=True)
    marks=models.IntegerField()
    subjects=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    address=models.TextField()

    def __str__(self):
        return self.name