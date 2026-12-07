from django.db import models

# Create your models here.

class Student(models.Model):
   first_name = models.CharField(max_length=100)
   middle_name = models.CharField(max_length=100, blank=True, null=True)
   last_name = models.CharField(max_length=100)
   age = models.IntegerField()
   course = models.CharField(max_length=100)
   email = models.EmailField(
      default="example@example.com",
      unique=True
      )
   year_level = models.IntegerField(
      default=1
      )
   student_id = models.CharField(
      max_length=20, 
      unique=True
      )  

   def __str__(self):
      full_name = " ".join(
         part for part in (self.first_name, self.middle_name, self.last_name)
         if part
      )
      return f"{self.student_id} - {full_name}"
