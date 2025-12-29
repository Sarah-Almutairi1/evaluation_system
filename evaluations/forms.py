from django import forms
from .models import Evaluation

class EvaluationForm(forms.ModelForm):
    class Meta:
        model = Evaluation
        fields = ['employee_no', 'c1', 'c2', 'c3', 'c4']
        widgets = {
            'employee_no': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل الرقم الوظيفي'
            }),
            'c1': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'step': '0.1'
            }),
            'c2': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'step': '0.1'
            }),
            'c3': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'step': '0.1'
            }),
            'c4': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'step': '0.1'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        
        # تحقق من أن القيم بين 0 و 100
        for field in ['c1', 'c2', 'c3', 'c4']:
            value = cleaned_data.get(field)
            if value is not None and (value < 0 or value > 100):
                self.add_error(field, 'القيمة يجب أن تكون بين 0 و 100')
        
        return cleaned_data