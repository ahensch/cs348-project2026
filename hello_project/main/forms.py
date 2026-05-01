from django import forms
from .models import Person, PledgeSemester
import datetime

class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['first_name', 'last_name', 'email', 'status', 'major', 'pledge_semester']
        widgets = {
            'first_name':      forms.TextInput(attrs={'class': 'form-control'}),
            'last_name':       forms.TextInput(attrs={'class': 'form-control'}),
            'email':           forms.EmailInput(attrs={'class': 'form-control'}),
            'status':          forms.Select(attrs={'class': 'form-select'}),
            'major':           forms.TextInput(attrs={'class': 'form-control'}),
            'pledge_semester': forms.Select(attrs={'class': 'form-select'}),
        }


class PledgeSemesterForm(forms.ModelForm):
    current_year = datetime.datetime.now().year
    year_choices = [(y, y) for y in range(current_year - 5, current_year + 6)]

    year = forms.ChoiceField(
        choices=year_choices,
        initial=current_year,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = PledgeSemester
        fields = ['season', 'year', 'name']
        widgets = {
            'season': forms.Select(attrs={'class': 'form-select'}),
            'name':   forms.TextInput(attrs={
                          'class': 'form-control',
                          'placeholder': 'Optional — leave blank to auto-name e.g. "Fall 2026"'
                      }),
        }