from django.contrib import admin
from .models import Evaluation

@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ('id', 'employee_no', 'evaluator', 'total', 'status', 'created_at')
    list_filter = ('status', 'evaluator')
    search_fields = ('employee_no', 'evaluator__username')
    readonly_fields = ('total', 'created_at')