from django import forms
from . import models

class TaskForm(forms.ModelForm):
    class Meta:
        model = models.Task
        exclude = ['user']

        widgets = {
            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'due_time': forms.TimeInput(attrs={
                'type': 'time'
            }),
        }