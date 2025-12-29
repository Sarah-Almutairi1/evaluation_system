from django.conf import settings
from django.db import models

class Evaluation(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
    
    evaluator = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="evaluations"
    )
    
    employee_no = models.BigIntegerField(verbose_name="الرقم الوظيفي")
    c1 = models.FloatField(verbose_name="المعيار 1")
    c2 = models.FloatField(verbose_name="المعيار 2")
    c3 = models.FloatField(verbose_name="المعيار 3")
    c4 = models.FloatField(verbose_name="المعيار 4")
    
    total = models.FloatField(default=0, verbose_name="المجموع")
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.PENDING
    )
    
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        null=True, 
        blank=True, 
        on_delete=models.SET_NULL, 
        related_name="reviewed_evaluations"
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        # حساب المجموع التلقائي
        self.total = (self.c1 * 0.3) + (self.c2 * 0.4) + (self.c3 * 0.2) + (self.c4 * 0.1)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"تقييم #{self.id} - {self.employee_no}"