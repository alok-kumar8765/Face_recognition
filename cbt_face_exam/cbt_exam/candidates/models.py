# Create your models here.
from django.db import models

class Candidate(models.Model):
    name = models.CharField(max_length=100)
    registration_id = models.CharField(max_length=50, unique=True)
    photo = models.ImageField(upload_to='candidate_photos/')
    face_encoding = models.BinaryField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.registration_id} - {self.name}"
