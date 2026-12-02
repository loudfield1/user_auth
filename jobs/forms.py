from .models import Job
from django import forms
from .models import Application
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    ROLE_CHOICES = [
        ("Employer", "Employer"),
        ("Candidate", "Candidate"),
    ]

    role = forms.ChoiceField(choices=ROLE_CHOICES)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
            "role",
        ]

    def save(self, commit=True):
        user = super().save(commit=commit)

        if commit:
            role = self.cleaned_data["role"]
            group, created = Group.objects.get_or_create(name=role)
            user.groups.add(group)

        return user
    

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            "title",
            "company",
            "description",
            "location",
        ]
        
class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_letter"]
        widgets = {
            "cover_letter": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Tell the employer why you're interested in this job...",
                }
            )
        }