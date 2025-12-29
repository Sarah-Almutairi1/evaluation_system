from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        EVALUATOR = "evaluator", "Evaluator"
        ADMIN = "admin", "Admin"
    
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
    
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.EVALUATOR)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    
    def __str__(self):
        return f"{self.username} ({self.role})"