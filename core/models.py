from django.db import models

class Donor(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    blood_group = models.CharField(max_length=5)
    organ = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.organ} ({self.blood_group})"

class Recipient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    blood_group = models.CharField(max_length=5)
    organ = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - needs {self.organ} ({self.blood_group})"
