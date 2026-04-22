from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Quiz


class SignUpForm(UserCreationForm):
    pass


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['title', 'description', 'pass_percentage']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter a quiz title'}),
            'description': forms.Textarea(
                attrs={
                    'rows': 6,
                    'placeholder': 'Describe the quiz topic, audience, or what learners should expect.',
                }
            ),
            'pass_percentage': forms.NumberInput(attrs={'min': 0, 'max': 100}),
        }
