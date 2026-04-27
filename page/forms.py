from django import forms
from . models import Employe
class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields=['name','age','phone','Email']
