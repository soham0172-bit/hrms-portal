from django.db import models

class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    mobile = models.CharField(max_length=20, blank=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name or self.username


class CandidateApplication(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    position = models.CharField(max_length=120)
    resume = models.FileField(upload_to="resumes/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
