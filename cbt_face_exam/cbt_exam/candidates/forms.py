from django import forms
from .models import Candidate

class CandidateRegistrationForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'registration_id', 'photo']
